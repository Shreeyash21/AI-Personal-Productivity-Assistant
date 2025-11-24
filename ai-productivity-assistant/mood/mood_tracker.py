from database.db import Database
from datetime import date

class MoodTracker:
    def __init__(self):
        self.db = Database()

    def save_mood(self, mood):
        query = "INSERT INTO moods (date, mood) VALUES (?, ?)"
        self.db.execute(query, (str(date.today()), mood))
