from datetime import datetime
from plyer import notification
import time

class ReminderScheduler:
    def __init__(self, task_manager):
        self.task_manager = task_manager

    def start(self):
        while True:
            tasks = self.task_manager.get_tasks()
            now = datetime.now().strftime("%Y-%m-%d %H:%M")

            for task in tasks:
                if task['due_datetime'] == now:
                    notification.notify(
                        title="Task Reminder",
                        message=task['title'],
                        timeout=10
                    )

            time.sleep(60)
