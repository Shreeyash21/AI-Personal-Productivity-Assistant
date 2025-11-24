from database.db import Database
from datetime import datetime

class TaskManager:
    def __init__(self):
        self.db = Database()

    def add_task(self, title, due_datetime):
        query = "INSERT INTO tasks (title, due_datetime, status) VALUES (?, ?, ?)"
        self.db.execute(query, (title, due_datetime, "pending"))

    def get_tasks(self):
        query = "SELECT * FROM tasks WHERE status='pending'"
        return self.db.fetch_all(query)

    def daily_summary(self):
        tasks = self.get_tasks()
        summary = f"You have {len(tasks)} tasks today. "

        for t in tasks:
            summary += f"{t['title']} is due at {t['due_datetime']}. "

        return summary
