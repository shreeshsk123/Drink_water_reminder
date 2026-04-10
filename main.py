import time
from plyer import notification

while True:
    print("please drink some water")
    notification.notify(title="Water Reminder",
                        message="Please drink some water",)
    time.sleep(1500)  # Wait for 1 hour (3600 seconds)