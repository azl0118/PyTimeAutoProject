# Driver app/class for PyTyme Auto GUI
# @author Colin Moore

import tkinter, customtkinter, os

from PyTymeAuto.SpeedTracker import *
from PyTymeAuto.Time import *
from PyTymeAuto.acceleration_braking import *
from PIL import Image, ImageTk

# creates path for images
PATH = os.path.dirname(os.path.realpath(__file__))
# creates path for accel/brake data file
path = '/Users/cwm/Desktop/PyCharm/Group 54/PyTymeAuto/good_drive_1.csv'
# open data file
with open(path, 'r+') as data:
    # create reader object
    data_reader = csv.reader(data, delimiter=',')

# sets default theme and appearance
customtkinter.set_default_color_theme("dark-blue")
customtkinter.set_appearance_mode("System")


# driver class for app
class PyTymeApp(customtkinter.CTk):
    HEIGHT = 550
    WIDTH = 800

    # function to print string confirming successful button press
    @staticmethod
    def confirm_press():
        print("Pressed")

    # function for changing display appearance
    @staticmethod
    def swap_appearance(new_appearance_mode):
        customtkinter.set_appearance_mode(new_appearance_mode)

    # load image for returning to main page
    @staticmethod
    def load_image(pathx, image_size):
        return ImageTk.PhotoImage(Image.open(PATH + pathx).resize((image_size, image_size)))

    # method to initialize app and its values
    def __init__(self):
        super().__init__()

        # loads image to place on total score/main screen button
        self.main_image = self.load_image("/main.png", 20)

        # declares and init score values
        brake_score = int(brake_calculate())  # case with flawless braking
        accel_score = int(accel_calculate())  # case with flawless acceleration
        speed_score = int(speed_calculate())  # FINISH WHEN MITCHELL CODES
        time_score = total_driving_time_and_score(35000)  # case with trip time of 30000 seconds or ~9.7 hours
        habits_score = 88  # case with weather condition as "showers"
        total_score = brake_score + accel_score \
                      + speed_score + time_score + habits_score
        current_time = return_datetime()  # retrieves current time to display

        # window title and geometry, protocol for terminating
        self.title("Car Safety Report ©   " + str(current_time))
        self.geometry(f'{PyTymeApp.WIDTH}x{PyTymeApp.HEIGHT}+340+150')
        self.protocol("WM_DELETE_WINDOW", self.app_close)

        # configure layout for frames
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # creates left and right frames and respective grids
        self.fLeft = customtkinter.CTkFrame(master=self,
                                            width=180,
                                            corner_radius=0)
        self.fLeft.grid(row=0, column=0, sticky="nswe")

        # left frame config
        self.fLeft.grid_rowconfigure(0, minsize=10)
        self.fLeft.grid_rowconfigure(5, weight=1)
        self.fLeft.grid_rowconfigure(8, minsize=20)
        self.fLeft.grid_rowconfigure(11, minsize=10)

        self.fRight = customtkinter.CTkFrame(master=self)
        self.fRight.grid(row=0, column=1, sticky="nswe", padx=15, pady=15)

        # creates score heading
        self.score_label = customtkinter.CTkLabel(master=self.fLeft,
                                                  text="Score Categories",
                                                  text_font=("Helvetica Now", -20))
        self.score_label.grid(row=1, column=0, pady=10, padx=10)

        # creates braking button
        self.braking_button = customtkinter.CTkButton(master=self.fLeft,
                                                      text="Braking",
                                                      corner_radius=10,
                                                      text_font=("Helvetica Now", 15),
                                                      command=lambda: {self.confirm_press(),
                                                                       self.main_display.configure(
                                                                           text=str(brake_score)),
                                                                       self.lower_display.configure(
                                                                           text="Your Braking Score"),
                                                                       self.score_scale.set(brake_score / 100)})
        self.braking_button.grid(row=2, column=0, pady=10, padx=20)

        # creates accel. button
        self.accel_button = customtkinter.CTkButton(master=self.fLeft,
                                                    text="Acceleration",
                                                    corner_radius=10,
                                                    text_font=("Helvetica Now", 15),
                                                    command=lambda: {self.confirm_press(),
                                                                     self.main_display.configure(text=str(accel_score)),
                                                                     self.lower_display.configure(
                                                                         text='Your Acceleration Score'),
                                                                     self.score_scale.set(accel_score / 100)})
        self.accel_button.grid(row=3, column=0, pady=10, padx=20)

        # creates speed button
        self.speed_button = customtkinter.CTkButton(master=self.fLeft,
                                                    text="Speed",
                                                    corner_radius=10,
                                                    text_font=("Helvetica Now", 15),
                                                    command=lambda: {self.confirm_press(),
                                                                     self.main_display.configure(text=str(speed_score)),
                                                                     self.lower_display.configure(
                                                                         text='Your Speed Score'),
                                                                     self.score_scale.set(speed_score / 100)})
        self.speed_button.grid(row=4, column=0, pady=10, padx=20)

        # creates time button
        self.time_button = customtkinter.CTkButton(master=self.fLeft,
                                                   text="Time Patterns",
                                                   corner_radius=10,
                                                   text_font=("Helvetica Now", 15),
                                                   command=lambda: {self.confirm_press(),
                                                                    self.main_display.configure(text=str(time_score)),
                                                                    self.lower_display.configure(
                                                                        text='Your Time Score'),
                                                                    self.score_scale.set(time_score / 100)})
        self.time_button.grid(row=5, column=0, pady=10, padx=20, sticky="n")

        # creates habits button
        self.habits_button = customtkinter.CTkButton(master=self.fLeft,
                                                     text="Distracted Habits",
                                                     corner_radius=10,
                                                     text_font=("Helvetica Now", 15),
                                                     command=lambda: {self.confirm_press(),
                                                                      self.main_display.configure(
                                                                          text=str(habits_score)),
                                                                      self.lower_display.configure(
                                                                          text='Your Habits Score'),
                                                                      self.score_scale.set(habits_score / 100)})
        self.habits_button.grid(row=5, column=0, pady=60, padx=20, sticky="n")

        # creates total score button
        self.home_button = customtkinter.CTkButton(master=self.fLeft,
                                                   image=self.main_image,
                                                   text="Home",
                                                   corner_radius=10,
                                                   text_font=("Helvetica Now", 20),
                                                   command=lambda: {self.confirm_press(),
                                                                    self.main_display.configure(
                                                                        text=str(total_score)),
                                                                    self.lower_display.configure(
                                                                        text='Your Total Score'),
                                                                    self.score_scale.set(total_score / 500)})
        self.home_button.grid(row=6, column=0, pady=16, padx=20, sticky="n")

        # creates appearance label
        self.appearance_label = customtkinter.CTkLabel(master=self.fLeft,
                                                       text="Appearance:",
                                                       text_font=("Helvetica Now", 20), )
        self.appearance_label.grid(row=9, column=0, pady=5, padx=20, sticky="nwe")

        # creates appearance mode dropdown
        self.mode_dropdown = customtkinter.CTkOptionMenu(master=self.fLeft,
                                                         height=30,
                                                         values=["System", "Dark", "Light"],
                                                         command=self.swap_appearance)
        self.mode_dropdown.grid(row=10, column=0, pady=15, padx=20, sticky="nwe")

        # right frame config
        self.fRight.rowconfigure(0, weight=8)
        self.fRight.rowconfigure(6, weight=0)
        self.fRight.columnconfigure(0, weight=1)
        self.fRight.columnconfigure(4, weight=0)

        # display frame info
        self.fInfo = customtkinter.CTkFrame(master=self.fRight)
        self.fInfo.grid(row=0, column=0, columnspan=2, rowspan=4, pady=15, padx=15, sticky="nswe")

        # configure layout for display frame
        self.fInfo.rowconfigure(0, weight=2)
        self.fInfo.columnconfigure(0, weight=2)

        # creates progress bar for score(s)
        self.score_scale = customtkinter.CTkProgressBar(master=self.fInfo)
        self.score_scale.grid(row=1, column=0, sticky="nwe", padx=15, pady=15)

        # creates main score display
        self.main_display = customtkinter.CTkLabel(master=self.fInfo,
                                                   text=str(total_score),
                                                   text_font=("Helvetica Now", 125),
                                                   height=500,
                                                   corner_radius=5,
                                                   fg_color=("white", "gray38"),
                                                   justify=tkinter.LEFT)
        self.main_display.grid(column=0, row=0, sticky="nwe", padx=15, pady=15)

        # creates display for text describing score(s)
        self.lower_display = customtkinter.CTkLabel(master=self.fInfo,
                                                    text="Your Driver Score",
                                                    text_font=("Helvetica Now", 30),
                                                    height=100,
                                                    corner_radius=5,
                                                    fg_color=("white", "gray38"),
                                                    justify=tkinter.LEFT)
        self.lower_display.grid(column=0, row=8, sticky="nwe", padx=15, pady=15)

        # sets initial score seen (total score)
        self.score_scale.set(total_score / 500)

    # method to terminate program when called
    def app_close(self):
        self.destroy()


# main loop to run app and output current time/collect total active time
if __name__ == "__main__":
    print_datetime()  # prints time at app activation
    start_time = time.time()  # starts time on app activation
    app = PyTymeApp()
    app.mainloop()
    end_time = time.time()  # ends time on app termination
    print(convert_time(end_time - start_time))  # print total active time for score
