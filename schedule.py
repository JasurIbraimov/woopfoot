from apscheduler.schedulers.background import BackgroundScheduler
from bot import Bot
import settings as s

class Scheduler(BackgroundScheduler):
    def __init__(self, bot: Bot):
        super().__init__()

        self.add_job(
            bot.start_vote,
            trigger="cron",
            **s.VOTE_SCHEDULER_SETTINGS
        )