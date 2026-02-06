import nest_asyncio
nest_asyncio.apply()

import telegram
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler
from telegram.ext.filters import Text, Command
import asyncio

TOKEN = "TelegrambotToken:"

async def handle_message(update, context):
    user_id = update.message.from_user.id
    message_text = update.message.text
    await context.bot.send_message(chat_id=user_id, text=f"پیام شما (ناشناس): {message_text}")

async def start(update, context):
    await context.bot.send_message(chat_id=update.message.chat_id, text="سلام! پیام خود را ارسال کنید.")

async def main():
    application = ApplicationBuilder().token(TOKEN).build()
    application.add_handler(MessageHandler(Text() & (~Command()), handle_message))
    application.add_handler(CommandHandler('start', start))

    await application.initialize()
    await application.run_polling()
    await application.idle()

if __name__ == '__main__':
    loop = asyncio.get_event_loop()
    loop.run_until_complete(main())
