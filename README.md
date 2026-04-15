# Reminders App
### Video URL: https://youtu.be/7SSi_6vbvKk
### Description: 

Like the title says, the project is a Reminders app. The app was coded using python, and stores the reminders using a json file. It was made for people like me who are VERY, and I mean **__VERY__** forgetful. I believe it can help make life easier for people like me, by allowing the app to remind us when we need to do something.
The code is split into three files, `Reminders.py`, `setreminders.py` and `showreminders.py`. The project uses 5 python libraries, two of which are installed externally. These are `plyer` for notifications, `customtkinter` for the ui, `uuid` for giving each reminder a unique id to help bring ease to the task of deleting a specific reminder, `datetime` for keeping track of the current time, and finally `json` for giving the code the ability to read and write json files to keep track of the reminders.
It also has an executable file which is used to actually run the app, inside the dist folder.

#### `Reminders.py`: 

The file `Reminders.py` contains the main work flow of the app. It contains the `App` class, which is a class extending the `CTk` class in the `customtkinter` library. The `customtkinter` library was used to make the ui of the app, and because it was easier to make the app look good, as compared to using `tkinter`.

The file consists of the following functions: 
- `__init__()`
- `load_reminders()`
- `add_reminder()`
- `parse_time()`
- `save_reminders()`
- `validate_time()`
- `refresh_reminders()`
- `delete_reminder()`
- `check_reminders()`

The `__init__()` function of the class sets up a window using the `CTk` class, and creates two frames using the `SetReminders` and `ShowReminders` classes. It then loads the already set reminders into the memory of the computer using the `json` library. Then it shows all the reminders, and starts to check for whether a reminder has to be activated or not.

The `load_reminders()` function uses the `json.load()` function to load all the reminders into a list, and returns that list to the calling function (in this case, the constructor function).

The `add_reminder()` function stores the title and time of the reminder entered by the user. If the user does not enter a time, or a title for the reminder, it shows an error using the `show_error()` function of the `SetReminders` class. It does the same if the user inputs incorrect time, or uses an invalid format for the time. If there are no errors in the user input, then it uses the `parse_time()` function to modify the time. Then, it uses the `uuid4()` function from the `uuid` library to generate a unique id for the reminder. Finally, it stores the reminder as a dictionary and appends that to the list of reminders, then calls the `save_reminders()` function to save the reminder to the json file, and the `refresh_reminders()` function to refresh the screen and show the newly added reminder. Then it resets the input fields to hold the placeholder text.

The `parse_time()` function takes the time input by the user as an arguement and compares that to the current time. If the time is before the current time, it changes the time to be used to the next day. If that time is yet to come in the current day, it stores the time as is, modifying it into the correct format while also storing the day, month and year, turning it into a timestamp to be used to activate the reminders.

The `save_reminders()` function opens the `reminders.json` file, empties the contents, and stores all the reminders stored in the list into the file using the `json.dump()` function.

The `validate_time()` function takes the time input by the user as an arguement and uses the `datetime.strptime()` function to check whether the time input by the user is valid, and in the correct format. If so, it returns `True`, else it returns `False`.

The `refresh_reminders()` function calls the `display_reminders()` function of the `ShowReminders` class to show the reminders again.

The `delete_reminder()` function takes in the id of the reminder to be deleted as an arguement. It creates a new list of reminders, and keeps only those reminders which do not have the same id as the reminder to be deleted. Then it calls the `save_reminders()` and `refresh_reminders()` functions.

The `check_reminders()` function stores the current time and checks if any reminder has to go off or not. If a reminder has to be activated, it sends a notification to the user, and then deletes the reminder. It finally calls itself again after 1000 ms or 1 second, so that it can check again.


#### `setreminders.py`: 

This file contains the `SetReminders` class, which is a class that extends the `CTkFrame` class of the `customtkinter` library. It is used to create a frame which allows the user to set a new reminder.

The class consists of the following functions: 
- `__init__()`
- `show_error()`
- `clear_error()`

The `__init__()` class creates a frame which has a label and two text fields for the user to enter the time and title of a reminder. It creates a button which uses the `add_reminder()` function from the `App` class to add the reminder. The frame also makes a placeholder label to show if any error has occured, which is only showed on the screen if there is an error.

The `show_error()` function takes a message as an arguement. It sets the text of the error label as the message, and places the error label inside the frame.

The `clear_error()` function removes the text of the error frame and uses the `grid_forget()` function to remove the error label from the screen.


#### `showreminders.py`:

This file contains the `ShowReminders` class, which extends the `CTkFrame` class of the `customtkinter` library. It was used to create the second frame of the ui, which was used to show the reminders which the user has set.

This class contains the following functions:
- `__init__()`
- `display_reminders()`

The `__init__()` function creates a new frame which only has a label.

The `display_reminders()` function has the job to show all the reminders inside the frame made by the `__init__()` class. It takes the list of reminders, and the function to be used when cancelling a reminder as the arguements. It first destroys (deletes) all the widgets currently inside the frame. Then, it iterates through the list of reminders, and creates a new widget for each reminder. It also creates the cancel button for each reminder, which calls the function it took as an arguement on the reminder.