# Gemini Generate Text (Python Tutorial)

A beginner-friendly Python project that demonstrates how to generate text using **Google Gemini**.  
Perfect for anyone exploring Large Language Models (LLMs).

---

## 🚀 Setup Guide

Follow these steps in your terminal:

```bash
# 1. Create a new project folder and enter it
mkdir gemini-generate-text && cd gemini-generate-text

# 2. Set up a virtual environment (isolates project dependencies)
python -m venv .venv

# 3a. Activate the environment (Mac/Linux)
source .venv/bin/activate

# 3b. Activate the environment (Windows PowerShell)
.venv\Scripts\Activate.ps1

# If creating from scratch:
# touch .gitignore .env .env.example requirements.txt generate_text_gemini.py

# 4. Populate .gitignore
Make sure to enter .env and other necessary files in .gitignore

# 5. Install dependencies
pip install -r requirements.txt
```

---

## 🔑 Configure Environment Variables

You’ll need a **Google API key**.

1. Copy `.env.example` -> `.env`:

```bash
cp .env.example .env
```

2. Open `.env` and replace the placeholder with your actual key:

```env
GOOGLE_API_KEY=your-api-key-here
```

⚠️ **Important:** Do not commit the `.env` file to GitHub as it holds secret key. Make sure it is listed in `.gitignore`.

---

## 📂 Project Structure

```
gemini-generate-text/
├── .venv/                   # Virtual environment
├── .env                     # Local secrets (ignored by git)
├── .env.example             # Example env file (safe to share)
├── .gitignore               # Files/folders Git should ignore
├── README.md                # This guide
├── generate_text_gemini.py  # Main tutorial script
└── requirements.txt         # Python dependencies
```

---

## ▶️ Run the Script

After setup, run the example script:

```bash
python generate_text_gemini.py
```

If everything is set up correctly, Gemini will generate a short response to the prompt defined inside the script.
