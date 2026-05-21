import csv
import requests
import time

# 🔑 Telegram bot details
BOT_TOKEN = "8560713438:AAEtBMD5RtfmPWNPT3Q55HjdMtqY0HT0WBM"
CHAT_ID = "@LittleBoyMCQ"   

CSV_FILE = "/storage/emulated/0/Android/data/ru.iiec.pydroid3/files/mcq.csv"


# 📊 Function to send poll
def send_poll(question, options, correct_option_id):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPoll"

    payload = {
        "chat_id": CHAT_ID,
        "question": question,
        "options": options,              # ✅ no json.dumps needed
        "type": "quiz",
        "correct_option_id": correct_option_id
    }

    try:
        r = requests.post(url, json=payload)   # ✅ use json=
        print("Sent:", question[:40], "->", r.status_code, r.text)

    except Exception as e:
        print("Error sending:", question, e)


# 🚀 Main function
def main():
    with open(CSV_FILE, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                question = row["Question"].strip()

                options = [
                    row["A"].strip(),
                    row["B"].strip(),
                    row["C"].strip(),
                    row["D"].strip()
                ]

                correct_option_id = int(row["Answer"].strip())

                if not question or len(options) != 4:
                    print("Skipping invalid row:", row)
                    continue

                send_poll(question, options, correct_option_id)

                time.sleep(5)  # ⚠️ delay to avoid Telegram limit

            except Exception as e:
                print("Error in row:", row, e)
                continue


if __name__ == "__main__":
    main()
