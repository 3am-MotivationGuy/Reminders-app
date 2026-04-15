import customtkinter


class SetReminders(customtkinter.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.grid_columnconfigure((0, 1), weight=1)


        self.my_font = customtkinter.CTkFont(size=20, family="Public Sans")

        #Title
        self.title = customtkinter.CTkLabel(self, text="Set Reminders", fg_color="grey20", corner_radius=6, font=self.my_font)
        self.title.grid(row=0, column=0, sticky="ew", padx=5, pady=5, columnspan=3)

        #Error label
        self.error_label = customtkinter.CTkLabel(self, text="", fg_color="red", corner_radius=6)

        #Setting reminder part
        #Creating the ui
        self.text = customtkinter.CTkEntry(self, placeholder_text="Reminder: ")
        self.time = customtkinter.CTkEntry(self, placeholder_text="Time: ")
        self.set_reminder = customtkinter.CTkButton(self, text="Set Reminder")

        #Placing the ui
        self.text.grid(row=1, column=0, padx=(10,5), pady=20, sticky="e")
        self.time.grid(row=1, column=1, padx=(5,10), pady=20, sticky="w")
        self.set_reminder.grid(row=2, column=0, columnspan=2, padx=10, pady=(0,20))


    def show_error(self, message):
        self.error_label.configure(text=message)
        self.error_label.grid(row=3, column=0, columnspan=2, padx=10, pady=(0,20))

    def clear_error(self):
        self.error_label.configure(text="")
        self.error_label.grid_forget()

