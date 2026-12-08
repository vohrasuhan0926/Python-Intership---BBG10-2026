#6. Notification , EmalNotification, and SMSNotifications (Ploymorphic Dispatch).

class Notification:
    def send(self):
        print("Sending a generic notification.")

class EmailNotification(Notification):
    def send(self):
        print("Sending an Email notification to your inbox.")

class SMSNotification(Notification):
    def send(self):
        print("Sending an SMS notification to your phone.")

# Test
notifications = [
    Notification(),
    EmailNotification(),
    SMSNotification()
]

for note in notifications:
    note.send()