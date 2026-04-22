# Student Guide — Telegram OpenAI Bot

> **KKR GenAI Innovations**
> *Future-proofing businesses and learners through AI*
> 🌐 https://kkrgenaiinnovations.com/

---

## What You Will Learn

By completing this project you will understand:

- How to create a Telegram Bot from scratch
- How to call the OpenAI (ChatGPT) API from Python
- How environment variables keep your API keys safe
- How conversation history works in a chatbot
- How to structure a real Python project

---

## How the Bot Works — Big Picture

```
You (Telegram App)
       │
       │  "What is AI?"
       ▼
Telegram Servers
       │
       │  Delivers message to our bot
       ▼
   bot.py (Our Python program)
       │
       │  Calls OpenAI API with the message
       ▼
  OpenAI Servers (ChatGPT)
       │
       │  Returns AI-generated reply
       ▼
   bot.py
       │
       │  Sends reply back to you
       ▼
Telegram Servers
       │
       ▼
You (see the reply in Telegram!)
```

Every time you send a message, this whole cycle happens in under 2 seconds.

---

## Understanding Each File

### `bot.py` — The Brain
This is the main file that runs everything. It:
- Registers all the commands (/start, /help, etc.)
- Receives messages from Telegram
- Sends messages to OpenAI
- Sends OpenAI's reply back to you

### `config.py` — Settings Loader
Reads your secret API keys from the `.env` file and makes them
available to `bot.py`. Also validates that you haven't forgotten anything.

### `.env` — Your Secrets (Not on GitHub!)
Holds your Telegram Bot Token and OpenAI API Key.
This file is in `.gitignore` so it is NEVER uploaded to GitHub.

### `.env.example` — A Template
A safe version of `.env` with fake placeholder values.
This IS on GitHub so other students know what to fill in.

### `requirements.txt` — Package List
Lists the Python packages this project needs.
Running `pip install -r requirements.txt` installs them all at once.

---

## Key Concepts Explained

### What is an API?
API = Application Programming Interface.
It's a way for two programs to talk to each other.

When our bot calls the OpenAI API, it's like calling a very smart friend:
- We send a message ("What is AI?")
- OpenAI processes it with their model
- They send a message back ("AI stands for...")

### What is an API Key?
An API key is like a password that identifies you to OpenAI.
- It proves you have an account
- It tracks how much you use the service (for billing)
- **Never share it publicly or commit it to GitHub**

### What is a Bot Token?
Telegram gives your bot a unique token when you create it via @BotFather.
It's like a key that lets your Python code control the Telegram bot account.

### What is Conversation History?
ChatGPT doesn't automatically remember previous messages.
We have to send the full conversation every time we call the API.

Our bot stores history like this:
```python
history = [
    {"role": "system",    "content": "You are a helpful assistant..."},
    {"role": "user",      "content": "What is AI?"},
    {"role": "assistant", "content": "AI stands for Artificial Intelligence..."},
    {"role": "user",      "content": "Can you give me an example?"},
    # ↑ this whole list is sent with every API call
]
```

### What is Temperature?
Temperature controls how creative/random the AI's responses are.
- `0.0` = Very focused, deterministic (same question → same answer)
- `0.7` = Balanced (our default)
- `1.0` = Very creative, sometimes random

---

## Common Errors and How to Fix Them

### Error: `TELEGRAM_BOT_TOKEN` not set
```
[ERROR] Missing required environment variables: TELEGRAM_BOT_TOKEN
```
**Fix:** Open your `.env` file and paste your Telegram bot token.

---

### Error: `openai.AuthenticationError`
```
openai.AuthenticationError: Incorrect API key provided
```
**Fix:** Your OpenAI API key is wrong. Check `.env` and make sure
you copied the full key (starts with `sk-`).

---

### Error: `openai.RateLimitError`
```
openai.RateLimitError: You exceeded your current quota
```
**Fix:** You've used up your free OpenAI credits.
Go to platform.openai.com to add billing or check your usage.

---

### Error: `ModuleNotFoundError: No module named 'telegram'`
```
ModuleNotFoundError: No module named 'telegram'
```
**Fix:** You forgot to install the packages.
Run: `pip install -r requirements.txt`

---

### Error: `python-telegram-bot` conflict
If you see errors about conflicting versions, make sure you're using
a virtual environment so packages don't clash with other projects.

---

## How to Customise the Bot

### Change the bot's personality
In your `.env` file, change `BOT_PERSONALITY`:
```
BOT_PERSONALITY=You are a funny pirate who answers every question with nautical references. Arrr!
```

### Use a more powerful model
In your `.env` file, change `OPENAI_MODEL`:
```
OPENAI_MODEL=gpt-4o
```
Note: gpt-4o is more capable but costs more per request.

### Change how many messages the bot remembers
In your `.env` file, change `MAX_HISTORY`:
```
MAX_HISTORY=20
```

### Add a new command
In `bot.py`, add a new handler function:
```python
async def cmd_joke(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """/joke — Tell a programming joke."""
    reply = ask_openai(update.effective_user.id, "Tell me a short programming joke.")
    await update.message.reply_text(reply)
```

Then register it in `main()`:
```python
app.add_handler(CommandHandler("joke", cmd_joke))
```

---

## Challenge Exercises for Students

### Beginner
1. Change the welcome message in `cmd_start` to include your own name
2. Add a `/quote` command that asks OpenAI for a motivational quote
3. Change `BOT_PERSONALITY` so the bot speaks like a teacher

### Intermediate
4. Add a `/translate` command: user sends "translate to Spanish: Hello"
5. Add a message counter that tracks how many messages each user has sent
6. Add a `/summary` command that summarises the conversation so far

### Advanced
7. Save conversation history to a SQLite database so it persists across restarts
8. Add rate limiting — max 10 messages per user per minute
9. Add an admin command that only responds to a specific user ID
10. Deploy the bot to a cloud server (AWS, GCP, Render, or Railway)

---

## Further Learning Resources

| Resource | Link | What You'll Learn |
|---|---|---|
| KKR GenAI Innovations | https://kkrgenaiinnovations.com/ | AI training & courses |
| Python-Telegram-Bot Docs | https://docs.python-telegram-bot.org/ | All Telegram bot features |
| OpenAI API Docs | https://platform.openai.com/docs | All OpenAI API features |
| OpenAI Cookbook | https://cookbook.openai.com/ | Practical OpenAI examples |
| Real Python | https://realpython.com/ | Python tutorials |

---

## Connect With KKR GenAI Innovations

| Platform | Link |
|---|---|
| 🌐 Website | https://kkrgenaiinnovations.com/ |
| 📘 Facebook | https://www.facebook.com/kkrgenaiinnovations |
| 📸 Instagram | https://www.instagram.com/kkrgenaiinnovations/ |
| 💼 LinkedIn | https://www.linkedin.com/company/kkr-genai-innovations/ |
| 🐦 Twitter/X | https://x.com/kkr_genai_ |
| 💬 WhatsApp | +1 470-861-6312 |
| 📧 Email | info@kkrgenaiinnovations.com |

---

*Made with ❤️ by KKR GenAI Innovations — Empowering the next generation of AI builders.*
