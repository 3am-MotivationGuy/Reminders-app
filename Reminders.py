import customtkinter
import json
import uuid
from plyer import notification
from datetime import datetime, timedelta
from setreminders import SetReminders
from showreminders import ShowReminders


class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        #Setting up the main window
        self.title("Reminders")
        self.geometry("1280x720")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=4)
        self.grid_rowconfigure(1, weight=1)

        #Setting up the frames
        self.show_reminders = ShowReminders(self)
        self.set_reminders = SetReminders(self)
        self.show_reminders.grid(row=0, column=0, sticky="nsew", padx=20, pady=(20,10))
        self.set_reminders.grid(row=1, column=0, sticky="nsew", padx=20, pady=(10,20))
        self.set_reminders.set_reminder.configure(command=self.add_reminder)


        #Loading json
        self.reminders = self.load_reminders()

        #Showing reminders
        self.refresh_reminders()

        #Main checking loop
        self.check_reminders()


    #Taken with help of chatgpt
    def load_reminders(self):
        try:
            with open("reminders.json", "r") as file:
                reminders = json.load(file)
                return reminders
            
        except FileNotFoundError:
            return []
        
    #Made with help from chatgpt
    def add_reminder(self):
        title = self.set_reminders.text.get()
        time = self.set_reminders.time.get()

        if not title:
            self.set_reminders.show_error("Please enter a title")
            return
        
        if not time:
            self.set_reminders.show_error("Please enter a time")
            return
        if not self.validate_time(time):
            self.set_reminders.show_error("Invalid time (use HH:MM format)")
            return
        
        reminder_time = self.parse_time(time)
        reminder = {
            "id": str(uuid.uuid4()),
            "text": title,
            "time": reminder_time.strftime("%Y-%m-%d %H:%M")
        }

        self.reminders.append(reminder)
        self.save_reminders()
        self.refresh_reminders()

        self.set_reminders.text.delete(0, "end")
        self.set_reminders.time.delete(0, "end")    


    def save_reminders(self):
        with open("reminders.json", "w") as file:
            json.dump(self.reminders, file, indent=4)
    
    def validate_time(self, time):
        try:
            datetime.strptime(time,"%H:%M")
            return True
        except ValueError:
            return False

    def refresh_reminders(self):
        self.show_reminders.display_reminders(self.reminders, self.delete_reminder)

    def delete_reminder(self, reminder_id):
        self.reminders = [r for r in self.reminders if r["id"] != reminder_id]
        self.save_reminders()
        self.refresh_reminders()
 
    def check_reminders(self):
        now = datetime.now()
        to_delete = []

        for reminder in self.reminders:
            reminder_time = datetime.strptime(reminder["time"], "%Y-%m-%d %H:%M")

            if reminder_time <= now:
                notification.notify(
                    title="Reminder",
                    message=reminder["text"],
                    timeout=10
                )
                to_delete.append(reminder["id"])

        for rid in to_delete:
            self.delete_reminder(rid)

        self.after(1000, self.check_reminders)


    #Copied from chatgpt
    def parse_time(self, time):
        now = datetime.now()
        reminder_time = datetime.strptime(time, "%H:%M")
        reminder_time = now.replace(hour=reminder_time.hour, minute=reminder_time.minute, second=0, microsecond=0)

        if reminder_time <= now + timedelta(seconds=30):
            reminder_time += timedelta(days=1)

        return reminder_time







app = App()
app.mainloop()