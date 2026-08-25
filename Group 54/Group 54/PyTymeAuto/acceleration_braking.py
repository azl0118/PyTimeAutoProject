# Methods to calculate acceleration and braking scores
# @author Jadon Li

import csv

path = '/Users/cwm/Desktop/PyCharm/Group 54/PyTymeAuto/good_drive_1.csv'


def accel_calculate():
    # open csv acceleration file
    with open(path, 'r+') as data:
        # create reader object
        data_reader = csv.reader(data, delimiter=',')

        first_row = True
        a_score = 100.0

        # skip the title row
        for row in data_reader:
            if first_row:
                first_row = False
                continue
            # assign acceleration values to variable
            if float(row[4]) > 0:
                ac = float(row[4])
            if float(row[4]) < 0:
                pass
            # deduct points if acceleration/braking values exceed given range
            if 6.5 > ac > 5.4:
                a_score -= 0.001
            return a_score


def brake_calculate():
    # open csv acceleration file
    with open(path, 'r+') as data:
        # create reader object
        data_reader = csv.reader(data, delimiter=',')

        first_row = True
        b_score = 100.0
        # skip the title row
        for row in data_reader:
            if first_row:
                first_row = False
                continue
            # assign braking values to variable
            if float(row[4]) > 0:
                ac = float(row[4])
            if float(row[4]) < 0:
                pass
            else:
                br = float(row[4])
            # deduct points if acceleration/braking values exceed given range
            if br < -6.1:
                b_score -= 0.001
            return b_score
