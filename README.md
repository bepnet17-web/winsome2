# WinsomePay Free Pillow Poster Bot

This project creates a branded educational poster using Python + Pillow and publishes it to a Telegram channel.

## Important
- This is a template-based graphic generator. It does **not** use AI image generation.
- No OpenAI API key is needed.
- The only Python dependency is Pillow.
- GitHub Actions runs twice daily at 1:00 PM and 5:00 PM India time, plus manual runs.

## GitHub setup

1. Upload the contents of this folder into your repository root. The `.github` folder must remain at the repository root.
2. Open **Settings → Secrets and variables → Actions → New repository secret**.
3. Add:
   - `TELEGRAM_BOT_TOKEN` = token from BotFather
   - `TELEGRAM_CHAT_ID` = your channel chat ID (for example, `-100...`)
4. Make sure the Telegram bot is an administrator of your channel and has permission to post messages.
5. Open **Actions → WinsomePay USDT Poster Bot → Run workflow**.

## Project structure

```text
WinsomePay-Free-Pillow-Bot/
├── .github/
│   └── workflows/
│       └── poster.yml
├── src/
│   └── generate_and_post.py
├── output/
├── requirements.txt
└── README.md
```

## Local test (optional)

```bash
python -m pip install -r requirements.txt
```

Set `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`, then run:

```bash
python src/generate_and_post.py
```

The generated JPG is saved in `output/`.
