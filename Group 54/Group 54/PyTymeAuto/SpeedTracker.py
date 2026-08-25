import csv

# Base speed for sample, this is in meters per second and equals to 25 miles per hour.
baseSpeed = 11.176
mphBaseSpeed = 25

# This code will access the file that contains the data set.
file = r'/Users/cwm/Desktop/PyCharm/Group 54/PyTymeAuto/good_drive_1.csv'


# This code will read the file and allow the data set to be used.
def speed_calculate():
    with open(file, 'r') as data:
        data_reader = csv.reader(data, delimiter=',')

        # This code establishes the score and begins the process of going through the rows of data.
        first_row = True
        score = 100.0
        for row in data_reader:
            if first_row:
                first_row = False
                continue

            # This code will not only extract the acceleration and time.
            acceleration = row[4]
            time = row[0]

            # This will translate the speed from meters per second into miles per hour.
            # The equation for speed is speed = initial speed + (acceleration * time)
            speed = baseSpeed + (float(acceleration) * float(time))
            mphSpeed = speed * 2.237

            # This bit of code determines how much score is being taken off during the duration of the drive.
            if mphSpeed > mphBaseSpeed or mphSpeed < mphBaseSpeed:
                score -= 0.0008
            else:
                score += 0.0008
        # This prints the overall score.
        return f'{score:.0f}'
