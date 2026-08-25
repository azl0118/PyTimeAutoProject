# Methods to calculate time score
# @author Jadon Li
# use date & time
# -10 points for every 15 minutes

import time


def print_datetime():
    import datetime
    current_time = datetime.datetime.now()
    print(current_time)


def return_datetime():
    import datetime
    current_time = datetime.datetime.now()
    return current_time


def convert_time(sec_in):
    seconds = sec_in % 60
    minutes = sec_in // 60
    minutes = minutes % 60
    hours = sec_in // 3600
    return "Total Driving Time: " + str(int(hours)) + ':' + str(int(minutes)) + ':' + str(int(seconds))


# combine the code into one method
def total_driving_time_and_score(trip_time):
    if trip_time > 28800:
        score_deduction = trip_time - 28800
        score_deduction = score_deduction // 900
        score = 100 - (score_deduction * 10)
    else:
        score = 100
    return score

