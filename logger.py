from datetime import datetime
import os

LOG_FILE = "logs/events.log"

os.makedirs("logs", exist_ok=True)

def log_event(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as file:
        file.write(f"{timestamp} - {message}\n")

if __name__ == "__main__":
    log_event("Smart Home system logger started")
    print("Logger ready")
