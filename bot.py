import config
from telebot import types
import telebot

bot = telebot.TeleBot(config.TOKEN)

phone_options = {
    "<10000": [
        "Samsung Galaxy A15 4/128GB",
        "Xiaomi Redmi Note 13 8/256GB",
        "Motorola Moto G54 Power 12/256GB",
        "Poco M6 Pro 8/256GB",
        "Realme C67 8/256GB"
    ],
    "10000-20000": [
        "Samsung Galaxy A55 5G 8/128GB",
        "Xiaomi Redmi Note 13 Pro 5G",
        "Poco X6 Pro 5G 12/512GB",
        "Nothing Phone (2a) 8/128GB",
        "Motorola Edge 40 Neo"
    ],
    "20000-35000": [
        "iPhone 13 128GB",
        "Samsung Galaxy S23 FE 8/128GB",
        "Google Pixel 8 8/128GB",
        "Xiaomi 13T Pro 12/512GB",
        "iPhone 14 128GB"
    ],
    "35000-50000": [
        "iPhone 15 128GB",
        "Samsung Galaxy S24 8/128GB",
        "OnePlus 12 16/512GB",
        "iPhone 15 Plus 128GB",
        "Samsung Galaxy S24+ 12/256GB"
    ],
    ">50000": [
        "iPhone 15 Pro Max 256GB",
        "Samsung Galaxy S24 Ultra 12/256GB",
        "iPhone 16 Pro 128GB",
        "Google Pixel 9 Pro XL",
        "Samsung Galaxy Fold 6"
    ]
}


@bot.message_handler(commands=['start'])
def welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    buttons = ["<10000", "10000-20000", "20000-35000", "35000-50000", ">50000"]
    markup.add(*[types.KeyboardButton(btn) for btn in buttons])

    bot.send_message(
        message.chat.id,
        f"Привіт, {message.from_user.first_name}! 😊\n\nЯ допоможу вибрати телефон. Вибери бюджет:",
        reply_markup=markup
    )


@bot.message_handler(content_types=['text'])
def send_phone_options(message):
    budget = message.text.strip()

    if budget in phone_options:
        phone_list = "\n".join([f"✅ {name}" for name in phone_options[budget]])
        bot.send_message(
            message.chat.id,
            f"Смартфони {budget} грн:\n\n{phone_list}"
        )
    else:
        bot.send_message(
            message.chat.id,
            "Вибери варіант з кнопок нижче ⬇️"
        )


if __name__ == "__main__":
    bot.polling(non_stop=True)