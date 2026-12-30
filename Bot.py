
import os
import requests

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

def send_message(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    response = requests.post(
        url,
        json={
            "chat_id": CHAT_ID,
            "text": message
        },
        timeout=20
    )

    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    send_message(
        "💎 DIAMOND HUNTER\n\n"
        "Boti u lidh me sukses!\n"
        "Po përgatitet sistemi i njoftimeve për Z Route: Redemption."
    )
