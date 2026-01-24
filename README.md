# 🚀 Bridge News Bot

A robust Telegram automation tool that functions as a message bridge. It monitors multiple source channels and copies messages to a single target channel in real-time, with dynamic configuration managed via Google Sheets.

---

## ✨ Features

* **Dynamic Source Management**: Add, remove, or deactivate source channels instantly through Google Sheets without touching the code.
* **Clean Forwarding**: Unlike standard forwarding, this bot copies the message content, so it appears as a fresh post without the "Forwarded from" label.
* **Cloud-Ready Security**: Uses Base64 encoding for Telegram Sessions and Google Credentials, making it perfect for deployment on platforms like Heroku, Railway, or Render.
* **Auto-Sync Background Task**: Automatically refreshes the source list from the cloud every 10 minutes.

---

## 🛠 Prerequisites

1.  **Python 3.9+**
2.  **Telegram API Credentials**: Get your `API_ID` and `API_HASH` from [my.telegram.org](https://my.telegram.org).
3.  **Telegram String Session**: A Telethon `StringSession` for persistent login.
4.  **Google Service Account**: A `.json` key file from the Google Cloud Console (enabled for Google Sheets API).
5.  **Google Sheet**: A spreadsheet to manage your sources.

---

## ⚙️ Environment Variables

Create a `.env` file in the root directory:

| Variable | Description |
| :--- | :--- |
| `API_ID` | Your Telegram API ID. |
| `API_HASH` | Your Telegram API Hash. |
| `TELEGRAM_SESSION_BASE64` | Your Telethon String Session. |
| `GOOGLE_CREDENTIALS_BASE64` | Your Google Service Account JSON converted to Base64. |
| `GOOGLE_SHEET_ID` | The ID of your Google Sheet (found in the URL). |
| `SHEET_TAB_NAME` | The name of the tab (default: `Bridge News`). |
| `TARGET_CHANNEL_ID` | The ID of the destination Telegram channel. |

---

## 📊 Google Sheets Structure

The bot expects the following headers in your Google Sheet tab:

| Source Channel | Source Channel ID | Status |
| :--- | :--- | :--- |
| Example News | -100123456789 | aktif |
| Personal Blog | -100987654321 | non-aktif |

*Only channels marked as **aktif** (case-insensitive) will be monitored.*

---

## 🚀 Getting Started

1.  **Clone the project**
    ```bash
    git clone [https://github.com/yourusername/bridge-news-bot.git](https://github.com/yourusername/bridge-news-bot.git)
    cd bridge-news-bot
    ```

2.  **Install dependencies**
    ```bash
    pip install telethon gspread google-auth python-dotenv
    ```

3.  **Run the bot**
    ```bash
    python main.py
    ```

---

## 🛠 Technical Logic

* **Authentication**: The bot logs in using a session string to avoid repeated SMS verification.
* **Async Processing**: Uses `asyncio` to handle incoming messages and background sheet updates simultaneously.
* **Error Handling**: Basic try-except blocks handle API timeouts or sheet synchronization errors to ensure 24/7 uptime.

---

## ⚠️ Disclaimer
This tool is for educational purposes. Ensure you have the rights to the content you are copying. The developer is not responsible for any misuse or Telegram account bans.
