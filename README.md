# Telegram OpenAI Bot

> **Built by [KKR GenAI Innovations](https://kkrgenaiinnovations.com/)**
> *AI Solutions | Corporate Training | Kids AI Learning*

A fully working Telegram bot powered by OpenAI (ChatGPT). Send any message and get intelligent AI replies — with full conversation memory, multiple commands, and clean student-friendly code.

---

## What This Bot Does

| Feature | Description |
|---|---|
| 🤖 AI Chat | Powered by OpenAI — answers any question |
| 🧠 Memory | Remembers the full conversation (configurable) |
| ⌨️ Commands | `/start`, `/help`, `/chat`, `/reset`, `/about`, `/model`, `/example` |
| 🔐 Secure | API keys stored in `.env`, never in code |
| 📚 Educational | Every line of code has clear comments for students |

---

## Project Files — What Each One Does

```
telegram-openai-bot/
│
├── bot.py               ← Main program — runs the bot
├── config.py            ← Loads settings from .env
├── requirements.txt     ← Python packages to install
├── .env.example         ← Template for your secret keys
├── .gitignore           ← Tells Git which files to ignore
│
├── examples/
│   └── sample_conversations.md   ← Real output examples
│
└── docs/
    └── STUDENT_GUIDE.md          ← In-depth learning guide
```

---

## Step-by-Step Setup Guide

Follow every step carefully. Do NOT skip any step!

---

### STEP 1 — Install Python

You need Python 3.10 or newer.

1. Go to https://www.python.org/downloads/
2. Download the latest version for your OS
3. **On Windows:** tick the box that says **"Add Python to PATH"** before installing
4. Verify it worked — open a terminal and type:

```bash
python --version
```

Expected output:
```
Python 3.12.x
```

---

### STEP 2 — Get Your Telegram Bot Token

1. Open Telegram on your phone or computer
2. Search for **@BotFather** (the official Telegram bot creator)
3. Start a chat and send: `/newbot`
4. BotFather will ask for a **name** — type something like `My AI Bot`
5. BotFather will ask for a **username** — must end in `bot`, e.g. `myai_demo_bot`
6. BotFather will send you a message like:

```
Done! Congratulations on your new bot. You will find it at t.me/myai_demo_bot.
You can now add a description...

Use this token to access the HTTP API:
7123456789:AAHdqTcvCH1vGWJxfSeofSPs6mVvse69NNq

Keep your token secure and store it safely, it can be used by anyone to control your bot.
```

7. **Copy that long token** — you'll need it in Step 5

---

### STEP 3 — Get Your OpenAI API Key

1. Go to https://platform.openai.com/
2. Sign up for a free account (or log in if you have one)
3. Click your profile icon → **API Keys**
4. Click **"Create new secret key"**
5. Give it a name like `telegram-bot`
6. **Copy the key immediately** — OpenAI only shows it once!

The key looks like: `sk-proj-abc123...`

> **Free Credits:** New OpenAI accounts get free credits to start.
> The `gpt-4o-mini` model (our default) is very affordable.

---

### STEP 4 — Download the Project

**Option A — Using Git (recommended):**
```bash
git clone https://github.com/KKRGENAI/telegram-openai-bot.git
cd telegram-openai-bot
```

**Option B — Download ZIP:**
1. Go to the GitHub repository page
2. Click the green **"Code"** button → **"Download ZIP"**
3. Extract the ZIP file
4. Open a terminal in the extracted folder

---

### STEP 5 — Create Your .env File

The `.env` file holds your secret keys. It is NOT on GitHub (kept private).

1. In the project folder, find the file called `.env.example`
2. Make a copy of it and rename the copy to `.env`

**On Windows (Command Prompt):**
```cmd
copy .env.example .env
```

**On Mac/Linux:**
```bash
cp .env.example .env
```

3. Open `.env` in any text editor (Notepad, VS Code, etc.)
4. Replace the placeholder values with YOUR real keys:

```
TELEGRAM_BOT_TOKEN=7123456789:AAHdqTcvCH1vGWJxfSeofSPs6mVvse69NNq
OPENAI_API_KEY=sk-proj-your-actual-key-here
```

5. Save the file

> **Security Rule:** Never share your `.env` file with anyone.
> Never post it on GitHub, Discord, or social media.

---

### STEP 6 — Create a Virtual Environment

A virtual environment keeps this project's packages separate from other
Python projects on your computer.

```bash
# Create the virtual environment
python -m venv venv

# Activate it:

# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate
```

After activation, your terminal prompt will change to show `(venv)`:
```
(venv) C:\Users\YourName\telegram-openai-bot>
```

---

### STEP 7 — Install Required Packages

```bash
pip install -r requirements.txt
```

This installs:
- `python-telegram-bot` — handles Telegram communication
- `openai` — connects to ChatGPT
- `python-dotenv` — reads your `.env` file

Expected output (will take 1-2 minutes):
```
Collecting python-telegram-bot==21.6
  Downloading python_telegram_bot-21.6-py3-none-any.whl (760 kB)
Collecting openai==1.54.0
  ...
Successfully installed openai-1.54.0 python-telegram-bot-21.6 python-dotenv-1.0.1
```

---

### STEP 8 — Run the Bot

```bash
python bot.py
```

If everything is set up correctly, you will see:

```
============================================================
  KKR GenAI Innovations — Telegram OpenAI Bot
  https://kkrgenaiinnovations.com/
============================================================
  Model   : gpt-4o-mini
  History : 10 exchanges per user
  Status  : Starting up...
============================================================
  Bot is running! Press Ctrl+C to stop.
============================================================
2024-01-15 10:30:00 | INFO | httpx | HTTP Request: POST https://api.telegram.org/...
```

---

### STEP 9 — Test Your Bot

1. Open Telegram
2. Search for your bot by the username you chose in Step 2
   (e.g. `@myai_demo_bot`)
3. Click **Start** or type `/start`
4. You should see the welcome message!
5. Try typing: `What is artificial intelligence?`
6. The bot replies with a detailed AI-generated answer

---

### STEP 10 — Try All the Commands

| Command | What It Does |
|---|---|
| `/start` | Welcome message with intro |
| `/help` | List all commands |
| `/chat` | Start chatting (or just type normally) |
| `/reset` | Clear your conversation history |
| `/about` | Info about KKR GenAI Innovations |
| `/model` | See which OpenAI model is running |
| `/example` | See sample questions to ask |

---

## Output Examples

See the full output examples in [examples/sample_conversations.md](examples/sample_conversations.md)

Here is a quick example:

**You type:** `Explain neural networks in simple terms`

**Bot replies:**
```
A neural network is a system loosely inspired by how the human brain works.

Imagine you're trying to recognize whether an image is a cat or a dog.
A neural network would:

1. Take the image as input (millions of pixel values)
2. Pass it through multiple "layers" of mathematical calculations
3. Each layer detects increasingly complex features:
   - Layer 1: edges and colors
   - Layer 2: shapes (eyes, ears, fur texture)
   - Layer 3: object parts
   - Final layer: "this is a cat with 95% confidence" 🐱

The "learning" happens through training:
- Show the network 10,000 cat/dog images
- It adjusts its internal numbers (weights) to minimize mistakes
- After training, it can recognize cats in brand new images!

This is exactly how facial recognition, voice assistants, and
self-driving cars work under the hood.
```

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `AuthenticationError` | Check your `OPENAI_API_KEY` in `.env` |
| `RateLimitError` | Add billing at platform.openai.com |
| Bot doesn't respond | Check `TELEGRAM_BOT_TOKEN` in `.env` |
| `python: command not found` | Re-install Python and tick "Add to PATH" |
| Permission denied | On Mac/Linux: use `python3` instead of `python` |

For more detailed help: [docs/STUDENT_GUIDE.md](docs/STUDENT_GUIDE.md)

---

## Configuration Options

All settings are in your `.env` file:

```bash
# Which OpenAI model to use
OPENAI_MODEL=gpt-4o-mini       # fast and cheap (recommended for learning)
# OPENAI_MODEL=gpt-4o          # more powerful, costs more

# How many conversation turns to remember
MAX_HISTORY=10

# The bot's personality
BOT_PERSONALITY=You are a helpful AI assistant...
```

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

## License

This project is created and maintained by **KKR GenAI Innovations** for educational purposes.
Students are free to use, modify, and learn from this code.

© 2024 KKR GenAI Innovations. All rights reserved.

---

*Made with ❤️ by KKR GenAI Innovations — Empowering the next generation of AI builders.*
*🌐 https://kkrgenaiinnovations.com/*
