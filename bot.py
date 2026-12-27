import os
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
import telebot
from telebot import types

TOKEN = os.environ.get("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("Не задана переменная окружения BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)


def get_main_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_id = types.KeyboardButton("Узнать мой Chat ID")
    markup.add(btn_id)
    return markup


@bot.message_handler(commands=["start", "id"])
def send_welcome_and_id(message):
    chat_id = message.chat.id
    text = (
        f"Привет! Твой Chat ID для Dota 2 Match Alert:\n\n"
        f"`{chat_id}`\n\n"
        f"Нажми на число, чтобы скопировать, и вставь его в `setup_id.bat`."
    )
    bot.send_message(
        chat_id,
        text,
        parse_mode="Markdown",
        reply_markup=get_main_keyboard(),
    )


@bot.message_handler(func=lambda message: message.text == "Узнать мой Chat ID")
def send_id_button(message):
    chat_id = message.chat.id
    bot.send_message(
        chat_id,
        f"Твой Chat ID: `{chat_id}`",
        parse_mode="Markdown",
    )


class HealthCheckHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")


def run_web_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), HealthCheckHandler)
    server.serve_forever()


if __name__ == "__main__":
    # Запускаем мини-сервер в фоне, чтобы Render видел открытый порт
    threading.Thread(target=run_web_server, daemon=True).start()
    print("Бот запущен...")
    while True:
        try:
            bot.infinity_polling(skip_pending=True, timeout=20, long_polling_timeout=20)
        except Exception as e:
            print(f"Ошибка polling: {e}. Перезапуск через 5 секунд...")
            time.sleep(5)
