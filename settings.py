from dotenv import load_dotenv
import os

# Environment variables
load_dotenv() 

TOKEN = os.getenv("TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
IS_ANONYMOUS = False
VOTE_SCHEDULER_SETTINGS = {
    "day_of_week": "tue",
    "hour": 10,
    "minute": 30
}