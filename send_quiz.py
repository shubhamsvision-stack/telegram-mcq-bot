import csv
import requests
import time
import json

# Telegram bot details
BOT_TOKEN = "8332719435:AAFPkl0dtQXuHQzBj7aamBfhv7CA5OY0Tzg"
CHAT_ID = "6619451011"
CSV_FILE = "/storage/emulated/0/Android/data/ru.iiec.pydroid3/files/mcq.csv"

# Function to send poll
def send_poll(question, options, correct_option_id):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPoll"
    payload = {
        "chat_id": CHAT_ID,
        "question": question,
        "options": json.dumps(options),   # ✅ Proper JSON encoding
        "type": "quiz",
        "correct_option_id": correct_option_id
    }
    try:
        r = requests.post(url, data=payload)
        print("Sent:", question[:40], "->", r.status_code, r.text)
    except Exception as e:
        print("Error sending:", question, e)

def main():
    with open(CSV_FILE, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                question = row["Question"].strip()
                options = [row["A"].strip(), row["B"].strip(), row["C"].strip(), row["D"].strip()]
                correct_option_id = int(row["Answer"].strip())

                if not question or len(options) != 4:
                    print("Skipping invalid row:", row)
                    continue

                send_poll(question, options, correct_option_id)
                time.sleep(5)

            except Exception as e:
                print("Error in row:", row, e)
                continue

if __name__ == "__main__":
    main()