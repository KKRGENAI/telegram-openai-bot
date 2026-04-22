"""
=============================================================
  KKR GenAI Innovations — Telegram OpenAI Bot
  bot.py  |  Main bot logic
  Website : https://kkrgenaiinnovations.com/
=============================================================

  HOW IT WORKS (Simple explanation for students)
  ───────────────────────────────────────────────
  1. User sends a message on Telegram
  2. This bot receives that message
  3. The message is forwarded to OpenAI (ChatGPT)
  4. OpenAI sends back a smart reply
  5. The bot forwards that reply to the user on Telegram

  COMMANDS SUPPORTED
  ──────────────────
  /start   — Welcome message and quick intro
  /help    — List all commands with descriptions
  /chat    — Start or continue chatting with AI
  /reset   — Clear your conversation history
  /about   — Learn about KKR GenAI Innovations
  /model   — Show the current OpenAI model in use
  /example — See example questions you can ask

  Any plain text message (without a command) is automatically
  treated as a chat message — no need to type /chat every time.
=============================================================
"""

import logging
from openai import OpenAI
from telegram import Update, BotCommand
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

import config

# ── Logging setup ─────────────────────────────────────────────
# This prints helpful info in the terminal so you can see what's happening
logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# ── OpenAI client ─────────────────────────────────────────────
openai_client = OpenAI(api_key=config.OPENAI_API_KEY)

# ── In-memory conversation history ────────────────────────────
# Key   = Telegram user ID (unique per user)
# Value = list of message dicts [{role, content}, ...]
#
# NOTE: This is stored in RAM. History is lost when you restart the bot.
#       For persistent storage, you would use a database (SQLite, Redis, etc.)
conversation_history: dict[int, list[dict]] = {}


# =============================================================
#  HELPER FUNCTIONS
# =============================================================

def get_history(user_id: int) -> list[dict]:
    """Return the conversation history for a user, creating it if needed."""
    if user_id not in conversation_history:
        # System message sets the bot's personality for this user
        conversation_history[user_id] = [
            {"role": "system", "content": config.BOT_PERSONALITY}
        ]
    return conversation_history[user_id]


def trim_history(user_id: int) -> None:
    """
    Keep only the system message + the last MAX_HISTORY exchanges.
    This prevents the list from growing forever and keeps API costs low.
    """
    history = conversation_history[user_id]
    system_msg = history[0]                            # Always keep the system prompt
    recent = history[1:]                               # Everything after system prompt
    if len(recent) > config.MAX_HISTORY * 2:          # *2 because each exchange = 2 msgs
        recent = recent[-(config.MAX_HISTORY * 2):]   # Keep only the newest messages
    conversation_history[user_id] = [system_msg] + recent


def ask_openai(user_id: int, user_message: str) -> str:
    """
    Send the conversation history + new user message to OpenAI.
    Returns the AI's text reply.
    """
    history = get_history(user_id)
    history.append({"role": "user", "content": user_message})

    try:
        response = openai_client.chat.completions.create(
            model=config.OPENAI_MODEL,
            messages=history,
            temperature=0.7,       # 0 = very focused/deterministic, 1 = very creative
            max_tokens=1024,       # Maximum length of the AI's reply
        )
        reply = response.choices[0].message.content.strip()
        history.append({"role": "assistant", "content": reply})
        trim_history(user_id)
        return reply

    except Exception as e:
        logger.error("OpenAI API error: %s", e)
        return (
            "Sorry, I ran into an error while contacting OpenAI. "
            "Please try again in a moment.\n\n"
            f"Error detail: {e}"
        )


# =============================================================
#  COMMAND HANDLERS
#  Each function below handles one /command
# =============================================================

async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """/start — Greet the user and show a quick intro."""
    user = update.effective_user
    name = user.first_name if user else "there"

    welcome_text = (
        f"👋 Hello, *{name}*! Welcome to the *KKR GenAI Innovations Bot*!\n\n"
        "I'm your AI-powered assistant, here to help you learn and explore "
        "the world of Artificial Intelligence. 🤖\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🚀 *What can I do?*\n"
        "• Answer your questions about AI, coding, and technology\n"
        "• Help you understand complex concepts simply\n"
        "• Have full conversations — I remember what we've talked about!\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "💡 *Getting Started*\n"
        "Just type any message and I'll reply!\n"
        "Or use /help to see all available commands.\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🌐 *KKR GenAI Innovations*\n"
        "https://kkrgenaiinnovations.com/\n\n"
        "_Your AI learning journey starts here!_ 🎓"
    )
    await update.message.reply_text(welcome_text, parse_mode="Markdown")
    logger.info("User %s started the bot.", user.id if user else "unknown")


async def cmd_help(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """/help — Show all available commands."""
    help_text = (
        "🤖 *KKR GenAI Bot — Command Guide*\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "📌 *Commands*\n\n"
        "/start   — Welcome message & intro\n"
        "/help    — Show this help guide\n"
        "/chat    — Chat with AI (or just type normally!)\n"
        "/reset   — Clear your chat history and start fresh\n"
        "/about   — Learn about KKR GenAI Innovations\n"
        "/model   — See which AI model is currently active\n"
        "/example — See example questions to get started\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "💬 *Tip:* You don't need to type /chat every time.\n"
        "Just send any message and the bot will reply!\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "❓ *Need more help?*\n"
        "Visit: https://kkrgenaiinnovations.com/\n"
        "WhatsApp: +1 470-861-6312"
    )
    await update.message.reply_text(help_text, parse_mode="Markdown")


async def cmd_about(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """/about — Show information about KKR GenAI Innovations."""
    about_text = (
        "🏢 *About KKR GenAI Innovations*\n\n"
        "We are a leading global IT solutions provider committed to "
        "revolutionizing the way businesses operate through innovative design, "
        "cutting-edge technology, and data-driven solutions.\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🎯 *Our Mission*\n"
        "Future-proof businesses and individuals by delivering AI-powered "
        "solutions, digital technologies, and training programs that prepare "
        "professionals and young learners for tomorrow's opportunities.\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🛠️ *What We Offer*\n"
        "• AI Solutions & Machine Learning\n"
        "• Data Analytics\n"
        "• Software & App Development\n"
        "• Cloud Management\n"
        "• Corporate AI Training\n"
        "• Kids AI Learning Programs\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "📱 *Connect With Us*\n"
        "🌐 Website:   https://kkrgenaiinnovations.com/\n"
        "📘 Facebook:  https://www.facebook.com/kkrgenaiinnovations\n"
        "📸 Instagram: https://www.instagram.com/kkrgenaiinnovations/\n"
        "💼 LinkedIn:  https://www.linkedin.com/company/kkr-genai-innovations/\n"
        "🐦 Twitter/X: https://x.com/kkr_genai_\n"
        "💬 WhatsApp:  +1 470-861-6312\n"
        "📧 Email:     info@kkrgenaiinnovations.com"
    )
    await update.message.reply_text(about_text, parse_mode="Markdown")


async def cmd_reset(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """/reset — Clear the user's conversation history."""
    user = update.effective_user
    if user and user.id in conversation_history:
        del conversation_history[user.id]
    await update.message.reply_text(
        "🔄 *Conversation reset!*\n\n"
        "Your chat history has been cleared. "
        "I've forgotten our previous conversation — let's start fresh!\n\n"
        "Type anything to begin a new chat. 💬",
        parse_mode="Markdown",
    )
    logger.info("User %s reset their conversation.", user.id if user else "unknown")


async def cmd_model(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """/model — Show the current OpenAI model being used."""
    await update.message.reply_text(
        f"🤖 *Current AI Model*\n\n"
        f"Model: `{config.OPENAI_MODEL}`\n"
        f"Max History: `{config.MAX_HISTORY}` exchanges\n\n"
        f"_You can change the model in the `.env` file._",
        parse_mode="Markdown",
    )


async def cmd_example(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """/example — Show sample questions the user can ask."""
    examples_text = (
        "💡 *Example Questions You Can Ask Me*\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🧠 *AI & Machine Learning*\n"
        "• What is artificial intelligence?\n"
        "• Explain neural networks in simple terms\n"
        "• What is the difference between AI and ML?\n"
        "• How does ChatGPT work?\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "💻 *Coding & Tech*\n"
        "• Write a Python function to sort a list\n"
        "• Explain what an API is\n"
        "• How do I use pandas to read a CSV file?\n"
        "• What is cloud computing?\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "🎓 *Learning & Career*\n"
        "• What skills do I need for a data science career?\n"
        "• How long does it take to learn Python?\n"
        "• What are the best AI courses for beginners?\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━\n"
        "Just copy-paste any question above or ask your own! 🚀"
    )
    await update.message.reply_text(examples_text, parse_mode="Markdown")


async def cmd_chat(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """/chat — Start a chat session (guide the user to just type)."""
    await update.message.reply_text(
        "💬 *Chat Mode Active!*\n\n"
        "You're all set! Just type your message and I'll reply.\n\n"
        "You don't even need to type /chat — any message you send "
        "will automatically be answered by the AI. 🤖\n\n"
        "Use /reset anytime to start a fresh conversation.",
        parse_mode="Markdown",
    )


# =============================================================
#  MESSAGE HANDLER — catches all plain text messages
# =============================================================

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle any regular text message by sending it to OpenAI and replying."""
    user = update.effective_user
    user_text = update.message.text

    if not user_text or not user_text.strip():
        return

    # Show a "typing..." indicator while we wait for OpenAI
    await update.message.chat.send_action("typing")

    logger.info("Message from user %s: %s", user.id if user else "?", user_text[:80])

    reply = ask_openai(user.id, user_text)
    await update.message.reply_text(reply)


# =============================================================
#  ERROR HANDLER
# =============================================================

async def handle_error(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Log errors and notify the user something went wrong."""
    logger.error("Update caused error: %s", context.error)
    if isinstance(update, Update) and update.message:
        await update.message.reply_text(
            "⚠️ Something went wrong on my end. Please try again!\n"
            "If the problem continues, contact: info@kkrgenaiinnovations.com"
        )


# =============================================================
#  MAIN — build and run the bot
# =============================================================

def main() -> None:
    """Entry point — validates config, builds the bot, and starts polling."""

    # Check all required environment variables are set
    config.validate_config()

    print("=" * 60)
    print("  KKR GenAI Innovations — Telegram OpenAI Bot")
    print("  https://kkrgenaiinnovations.com/")
    print("=" * 60)
    print(f"  Model   : {config.OPENAI_MODEL}")
    print(f"  History : {config.MAX_HISTORY} exchanges per user")
    print("  Status  : Starting up...")
    print("=" * 60)

    # Build the Telegram Application
    app = Application.builder().token(config.TELEGRAM_BOT_TOKEN).build()

    # Register command handlers
    app.add_handler(CommandHandler("start",   cmd_start))
    app.add_handler(CommandHandler("help",    cmd_help))
    app.add_handler(CommandHandler("chat",    cmd_chat))
    app.add_handler(CommandHandler("reset",   cmd_reset))
    app.add_handler(CommandHandler("about",   cmd_about))
    app.add_handler(CommandHandler("model",   cmd_model))
    app.add_handler(CommandHandler("example", cmd_example))

    # Register the plain-text message handler
    # filters.TEXT & ~filters.COMMAND means: text messages that are NOT commands
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Register the error handler
    app.add_error_handler(handle_error)

    print("  Bot is running! Press Ctrl+C to stop.")
    print("=" * 60)

    # Start polling (the bot keeps checking Telegram for new messages)
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
