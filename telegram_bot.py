from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import requests

TOKEN = "8328746656:AAHYX3HwSsClktmfsw46xg1cyI0rr0Avv3M"  # Replace with BotFather token
WEATHER_API_KEY = "a2a9ec1075962b671210bfa7682e7046"  # Replace with OpenWeather key

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello Avis 👋!\n"
        "Send me your 📍 location and I'll tell you the weather!"
    )

# Weather location handler
async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.location:
        lat = update.message.location.latitude
        lon = update.message.location.longitude

        url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={WEATHER_API_KEY}&units=metric"
        response = requests.get(url).json()

        city = response.get('name', 'Unknown place')
        temp = response['main']['temp']
        desc = response['weather'][0]['description'].title()
        humidity = response['main']['humidity']
        wind = response['wind']['speed']

        message = (
            f"📍 *Weather in {city}*\n"
            f"🌡️ Temperature: {temp}°C\n"
            f"🌥️ Condition: {desc}\n"
            f"💧 Humidity: {humidity}%\n"
            f"💨 Wind: {wind} m/s"
        )

        await update.message.reply_text(message, parse_mode="Markdown")

    else:
        await update.message.reply_text("Please send a valid location 📍")

# Echo text reply
async def reply_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    await update.message.reply_text(f"You said: {user_text}")

# Main function
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.LOCATION, weather))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply_text))

    print("✅ Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
