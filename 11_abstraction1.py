from abc import ABC, abstractmethod

class Notification(ABC):

    @abstractmethod
    def send(self):
        pass

class EmailNotification(Notification):

    def send(self):
        print("Sending Email: Hello!")

class SMSNotification(Notification):

    def send(self):
        print("Sending SMS: Hello!")


e=EmailNotification()
e.send()

s=SMSNotification()
s.send()