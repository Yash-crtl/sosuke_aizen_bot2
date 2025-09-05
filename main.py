import os
import requests
import schedule
import time
from dotenv import load_dotenv

# Load .env
load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def send_message(text):
    """
    Sends a message to Telegram via Sosuke Aizen bot.
    """
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": text,
        "parse_mode": "Markdown"
    }
    response = requests.post(url, data=data)
    if response.status_code == 200:
        print("✅ Message sent successfully!")
    else:
        print("❌ Failed to send message:", response.text)

# Daily greeting at 7:00 AM
def good_morning_message():
    message = (
        "🌅 *Good Morning Sir Yash!* ☀️\n\n"
        "⚡ Here are today's updates:\n"
        "📰 Anime news will arrive here soon!\n"
        "🎬 Trailers & teasers will be included\n"
        "📢 One Piece spoilers will come instantly!"
    )
    send_message(message)

# Schedule the job
schedule.every().day.at("07:00").do(good_morning_message)

# Start bot loop
print("🤖 Sosuke Aizen is running 24/7...")
while True:
    schedule.run_pending()
    time.sleep(1)
