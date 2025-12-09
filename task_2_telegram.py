import requests
import sys
import os

# КОНФИГУРАЦИЯ
# В реальном проекте эти данные лучше брать из .env, но для тестового можно хардкодом или через input
BOT_TOKEN = "ВАШ_ТОКЕН_БОТА"  # Вставьте сюда токен от BotFather
CHAT_ID = "ВАШ_CHAT_ID" # Вставьте ID чата (можно узнать через бота @userinfobot)
FILE_PATH = "message.txt"

def send_telegram_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text,
        "parse_mode": "Markdown"
    }
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        print("Сообщение успешно отправлено!")
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при отправке: {e}")

def main():
    if not os.path.exists(FILE_PATH):
        print(f"Файл {FILE_PATH} не найден.")
        return

    try:
        with open(FILE_PATH, 'r', encoding='utf-8') as f:
            text_content = f.read()
            
        if not text_content.strip():
            print("Файл пуст.")
            return

        send_telegram_message(text_content)

    except Exception as e:
        print(f"Ошибка чтения файла: {e}")

if __name__ == "__main__":
    main()