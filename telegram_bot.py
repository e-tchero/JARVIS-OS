import telebot
from ai_core import think
from system_control import shutdown, restart, sleep
from permissions import confirm

BOT_TOKEN = "YOUR_TOKEN"
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(func=lambda m: True)
def handle(msg):
    decision = think(msg.text)

    for step in decision["steps"]:
        if step == "shutdown" and confirm("shutdown"):
            shutdown()

    bot.reply_to(msg, "✅ Done")

bot.infinity_polling()
