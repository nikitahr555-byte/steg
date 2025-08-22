import telebot

API_TOKEN = "8223483272:AAEXEAWQOHCVjrT8n1KbIM6BnWqyPCVPB7g"   # <-- сюда вставь токен от BotFather
WEBAPP_URL = "https://yourdomain.com"  # <-- сюда URL Flask-приложения

bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    kb = telebot.types.InlineKeyboardMarkup()
    kb.add(
        telebot.types.InlineKeyboardButton(
            "Открыть Stego Mini App",
            web_app=telebot.types.WebAppInfo(WEBAPP_URL)
        )
    )
    bot.send_message(message.chat.id, "Привет! Жми кнопку ниже 👇", reply_markup=kb)

print("Бот запущен...")
bot.polling()
