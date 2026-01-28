from bot import Bot
from schedule import Scheduler


bot = Bot()
scheduler = Scheduler(bot)

scheduler.start()

bot.infinity_polling()
