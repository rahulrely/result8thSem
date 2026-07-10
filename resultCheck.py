import os
import requests

# Fetch environment variables from GitHub Secrets
BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

URL = "https://result2024.agrauniv.online/"
TARGET = "B.E. (COMPUTER SCIENCE ENGINEERING) - VIII SEMESTER"

# Mimic a real browser to avoid being blocked by the server
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}


def send_telegram(message):
    telegram_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    try:
        response = requests.post(
            telegram_url,
            data={"chat_id": CHAT_ID, "text": message},
            timeout=20,
        )
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Failed to send Telegram message: {e}")


def main():
    try:
        # Fetch the HTML page
        response = requests.get(URL, headers=HEADERS, timeout=20)

        # Ensure the website loaded successfully
        if response.status_code != 200:
            print(
                f"Website returned status code {response.status_code}. Might be down or blocking us."
            )
            return

        html_content = response.text

        # Check if the text exists in the page source
        if TARGET in html_content:
            message = (
                "🎉 RESULT AVAILABLE!\n\n"
                f"{TARGET}\n\n"
                f"Check here: {URL}"
            )
            send_telegram(message)
            print("Notification Sent successfully!")
        else:
            print(f"Not Yet. Checked at standard runtime.")

    except requests.exceptions.Timeout:
        print("Request timed out. The server might be overloaded.")
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()