from voice.speech_to_text import listen_command
from voice.text_to_speech import speak
from tasks.task_manager import TaskManager
from tasks.reminder_scheduler import ReminderScheduler
from mood.mood_tracker import MoodTracker

task_manager = TaskManager()
reminder_scheduler = ReminderScheduler(task_manager)
mood_tracker = MoodTracker()

def main():
    speak("Hello! Your AI Productivity Assistant is now active.")

    while True:
        speak("How can I help you?")
        command = listen_command()

        if not command:
            continue

        if "add task" in command:
            speak("What task do you want to add?")
            task = listen_command()
            speak("When is the due date? Format: YYYY-MM-DD HH:MM")
            due = listen_command()
            task_manager.add_task(task, due)
            speak("Task added successfully.")

        elif "show tasks" in command:
            tasks = task_manager.get_tasks()
            speak(f"You have {len(tasks)} tasks.")
            for t in tasks:
                speak(t['title'])

        elif "mood" in command:
            speak("How are you feeling?")
            mood = listen_command()
            mood_tracker.save_mood(mood)
            speak("Mood saved.")

        elif "summary" in command:
            summary = task_manager.daily_summary()
            speak(summary)

        elif "exit" in command or "quit" in command:
            speak("Goodbye!")
            break

if __name__ == "__main__":
    main()
