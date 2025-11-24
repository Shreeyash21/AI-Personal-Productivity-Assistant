from datetime import datetime

def format_datetime(date_string):
    try:
        return datetime.strptime(date_string, "%Y-%m-%d %H:%M")
    except:
        return None
