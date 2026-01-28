import telebot
import settings as s
from datetime import datetime, timedelta
from telebot import types

class Bot(telebot.TeleBot):
    def __init__(self):
        assert s.TOKEN is not None, "Не удалось найти TOKEN для Бота"
        super().__init__(s.TOKEN)

        self.vote_message: types.Message | None  = None
        self.votes = {}  
        
        self.message_handler(commands=["show"])(self.show_results)
        self.message_handler(commands=["vote"])(self.start_vote)

        filter = lambda poll: self.vote_message is not None and poll.poll_id == self.vote_message.poll.id # pyright: ignore[reportAttributeAccessIssue]
        self.poll_answer_handler(filter)(self.handle_poll_answer) 

    def start_vote(self, message: types.Message | None = None):
        self.vote_message = self.send_poll(
            str(s.CHAT_ID),
            "⚽️ / 🟥", 
            ["⚽️ Vaaaamooooos!", "🟥 S. Raamooooos!"], 
            s.IS_ANONYMOUS
        )

    def handle_poll_answer(self,  poll_answer: types.PollAnswer):
        user = poll_answer.user
        if user is not None:
            options = poll_answer.option_ids  
            self.votes[user.username or user.first_name] = options[0] if len(options) > 0 else -1  
            print(f"{user.username} проголосовал за {options}")

    def show_results(self, message: types.Message):
        if not self.votes:
            print("Пока никто не голосовал")
            return

        text = "Результаты голосования:\n"
        going = "Идут: "
        not_going = "Не идут: "
        for user, option in self.votes.items():
            if option == -1: 
                continue
            if option == 0: 
                going += f"\n@{user}"
            else: 
                not_going += f"\n@{user}"
        text += going + "\n" + not_going 

        self.send_message(message.chat.id, text)        