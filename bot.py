import telebot
from telebot import util
import config


class Car:
    def __init__(self, color: str, brand: str):
        """
        Initialize a Car object.
        """
        self.color = color
        self.brand = brand

    def info(self) -> str:
        """
        Return formatted information about the car.
        """
        return f"🚗 Car Information:\nBrand: {self.brand}\nColor: {self.color}"


class TelegramBot:
    def __init__(self, token: str):
        """
        Initialize the bot with a token.
        """
        self.bot = telebot.TeleBot(token)
        self.register_handlers()

    def register_handlers(self):
        """
        Register all message handlers.
        """

        @self.bot.message_handler(commands=['start'])
        def start_message(message):
            self.bot.reply_to(
                message,
                "Hello! 👋\n"
                "I am a simple echo bot.\n\n"
                "Use:\n"
                "/car color brand\n"
                "Example:\n"
                "/car red BMW"
            )

        @self.bot.message_handler(commands=['car'])
        def car_handler(message):
            """
            Reacts to the /car color brand command.
            """

            # Extract arguments after /car
            args = util.extract_arguments(message.text)

            if not args:
                self.bot.reply_to(
                    message,
                    "❗ Please provide color and brand.\nExample:\n/car red BMW"
                )
                return

            parts = args.split()

            # Validate number of arguments
            if len(parts) < 2:
                self.bot.reply_to(
                    message,
                    "❗ You must provide BOTH color and brand.\nExample:\n/car blue Audi"
                )
                return

            color = parts[0]
            brand = parts[1]

            # Create Car instance
            car = Car(color, brand)

            # Send car info
            self.bot.send_message(message.chat.id, car.info())

        @self.bot.message_handler(func=lambda message: True)
        def echo_message(message):
            """
            Echo handler — repeats whatever user sends.
            """
            self.bot.reply_to(message, message.text)

    def run(self):
        """
        Start polling.
        """
        print("Bot is running...")
        self.bot.infinity_polling()


if __name__ == "__main__":
    telegram_bot = TelegramBot(config.token)
    telegram_bot.run()