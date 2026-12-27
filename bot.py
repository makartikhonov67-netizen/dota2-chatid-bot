import telebot
from telebot import types

TOKEN = "9235198435:AAGmhZHqx8wRMMsPkm0WpXlVUv0mZTSHNh0"
bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def start(message):
    chat_id = message.chat.id
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(types.KeyboardButton("Мой Chat ID"))

    bot.send_message(
        chat_id,
        f"Твой Chat ID: <code>{chat_id}</code>\n\nСкопируй его и вставь в setup_id.bat.",
        parse_mode="HTML",
        reply_markup=keyboard,
    )


@bot.message_handler(func=lambda msg: msg.text == "Мой Chat ID")
def send_id(message):
    chat_id = message.chat.id
    bot.send_message(chat_id, f"<code>{chat_id}</code>", parse_mode="HTML")


if __name__ == "__main__":
    print("Бот запущен...")
    bot.infinity_polling(skip_pending=True)