import customtkinter

class ShowReminders(customtkinter.CTkFrame):
    def __init__(self, master, reminders=[]):
        super().__init__(master)

        self.grid_columnconfigure(0, weight=1)


        self.my_font = customtkinter.CTkFont(size=20, family="Public Sans")
        self.title = customtkinter.CTkLabel(self, text="Reminders", fg_color="grey20", corner_radius=6, font = self.my_font)
        self.title.grid(row=0, column=0, sticky="ew", padx=5, pady=5)


    def display_reminders(self, reminders, delete_callback):
        # Clear old widgets
        for widget in self.winfo_children():
            if widget != self.title:
                widget.destroy()

        for i, reminder in enumerate(reminders):
            frame = customtkinter.CTkFrame(self)
            frame.grid(row=i+1, column=0, sticky="ew", padx=10, pady=5)

            label = customtkinter.CTkLabel(frame, text=reminder["text"])
            label.pack(side="left", padx=10)

            time_label = customtkinter.CTkLabel(frame, text=reminder["time"])
            time_label.pack(side="left", padx=10)

            delete_btn = customtkinter.CTkButton(
                frame,
                text="❌",
                width=40,
                command=lambda r_id=reminder["id"]: delete_callback(r_id),
                fg_color="red"
            )
            delete_btn.pack(side="right", padx=10)