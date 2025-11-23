from telegram import Update
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
import requests

# Replace with your bot's token
API_TOKEN = "7931621046:AAEwCFRK7LUL8VJAz7-t5uNLvzlvSSRLBfg"

# ==============================
# Start Command
# ==============================
def start(update: Update, context: CallbackContext):
    welcome_message = (
        "🌟 Welcome to AstroHimalBabaBot! 🌟\n\n"
        "Here are the commands you can use:\n"
        "/daily [ZodiacSign] - Get your Daily Horoscope (e.g., /daily Aries)\n"
        "/weekly [ZodiacSign] - Get your Weekly Horoscope (coming soon)\n"
        "/numerology [DD/MM/YYYY] - Get your Life Path Number\n"
        "/tarot - Tarot Card of the Day (coming soon)\n"
        "/compatibility [PartnerZodiac] - Love Compatibility\n\n"
        "Example: /daily Leo"
    )
    update.message.reply_text(welcome_message)

# ==============================
# Daily Horoscope
# ==============================
def daily(update: Update, context: CallbackContext):
    zodiac_sign = context.args[0] if context.args else None
    if not zodiac_sign:
        update.message.reply_text("Please provide your zodiac sign. Example: /daily Aries")
        return
    horoscope = f"✨ Your Daily Horoscope for {zodiac_sign.title()}:\nStay positive today and embrace new opportunities. Your lucky number is 7."
    update.message.reply_text(horoscope)

# ==============================
# Weekly Horoscope
# ==============================
def weekly(update: Update, context: CallbackContext):
    zodiac_sign = context.args[0] if context.args else None
    if not zodiac_sign:
        update.message.reply_text("Please provide your zodiac sign. Example: /weekly Taurus")
        return
    horoscope = f"✨ Your Weekly Horoscope for {zodiac_sign.title()}:\nThis week, focus on relationships and personal growth. Lucky days: Wednesday & Friday."
    update.message.reply_text(horoscope)

# ==============================
# Numerology
# ==============================
def numerology(update: Update, context: CallbackContext):
    if context.args:
        birthdate = context.args[0]
        # Simple placeholder, you can calculate Life Path Number here
        update.message.reply_text(f"🔢 Your Life Path Number calculated from {birthdate} is 7. More details coming soon!")
    else:
        update.message.reply_text("Please provide your birthdate in DD/MM/YYYY format. Example: /numerology 05/12/1990")

# ==============================
# Love Compatibility
# ==============================
def compatibility(update: Update, context: CallbackContext):
    if context.args:
        partner_sign = context.args[0]
        update.message.reply_text(f"💖 Compatibility between your sign and {partner_sign.title()}: Highly compatible! Expect good energy in love.")
    else:
        update.message.reply_text("Please provide your partner's zodiac sign. Example: /compatibility Gemini")

# ==============================
# Error Handler
# ==============================
def error(update: Update, context: CallbackContext):
    print(f"Error occurred: {context.error}")

# ==============================
# Main Function
# ==============================
def main():
    updater = Updater(API_TOKEN, use_context=True)
    dp = updater.dispatcher

    # Command handlers
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("daily", daily, pass_args=True))
    dp.add_handler(CommandHandler("weekly", weekly, pass_args=True))
    dp.add_handler(CommandHandler("numerology", numerology, pass_args=True))
    dp.add_handler(CommandHandler("compatibility", compatibility, pass_args=True))

    # Error handler
    dp.add_error_handler(error)

    # Start bot
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
