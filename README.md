# PyTyme Auto – Car Safety Report

PyTyme Auto is a Python-based automobile safety application designed to analyze driving behavior and produce a safety score for the driver.

The project focuses on several aspects of driving safety, including acceleration, braking, speed, driving time, and driving conditions. These categories are combined into an easy-to-read graphical interface that allows a driver to review their performance.

This project was developed as a team software project at Auburn University.

## Photos
<img width="577" height="599" alt="image" src="https://github.com/user-attachments/assets/f4fed347-62c0-4175-b69c-dd7e6fdc46da" />
<img width="1273" height="666" alt="image" src="https://github.com/user-attachments/assets/dceb7cb3-a6ae-4413-81b5-683a73939d79" />
<img width="1188" height="498" alt="image" src="https://github.com/user-attachments/assets/c1451edf-ff79-4637-a0c6-1d1e3fed78b1" />
<img width="770" height="581" alt="image" src="https://github.com/user-attachments/assets/10086143-6da9-4cab-822b-f24c8b390d1c" />
<img width="1294" height="718" alt="image" src="https://github.com/user-attachments/assets/8b77cd48-ba3f-485e-8c7b-1814b3db3c09" />
<img width="1389" height="790" alt="image" src="https://github.com/user-attachments/assets/9a950ef5-0b24-4afc-8ed7-fc6c1a4ec59a" />
<img width="1294" height="638" alt="image" src="https://github.com/user-attachments/assets/3ab22c5b-85ac-4976-bf0a-41830c0f5e8f" />
<img width="1277" height="481" alt="image" src="https://github.com/user-attachments/assets/cf8c3129-f892-4a07-9395-8ba055238c2a" />
<img width="1291" height="596" alt="image" src="https://github.com/user-attachments/assets/e14a823f-a02d-47f3-8ab1-3c9fc0de0c9a" />
<img width="1375" height="704" alt="image" src="https://github.com/user-attachments/assets/37967c52-36eb-478e-94b8-2ed81095b4b0" />
<img width="569" height="646" alt="image" src="https://github.com/user-attachments/assets/82f0d69f-32a2-485b-886d-0fd2aca4d6c0" />
<img width="1372" height="739" alt="image" src="https://github.com/user-attachments/assets/5043dcec-8269-4a3e-92eb-31e83f9873bb" />



## Features

* Graphical user interface for displaying driver safety information
* Overall driver safety score
* Acceleration scoring
* Braking scoring
* Speed tracking and scoring
* Driving time analysis
* Distracted driving / driving habits analysis
* Weather-based driving condition analysis
* CSV-based driving data processing
* Individual score categories displayed through the GUI

## How It Works

The application processes driving data and calculates scores for different categories of driver behavior.

### Acceleration and Braking

Acceleration data is read from a CSV file. The program analyzes acceleration values and deducts points when acceleration or braking exceeds defined safe ranges.

### Speed Tracking

The speed tracker uses acceleration and time data to estimate changes in vehicle speed.

The application compares the calculated speed against a base speed and adjusts the driver's score based on their ability to maintain the expected speed.

### Time Patterns

The application tracks the total amount of time spent driving.

Driving for more than eight hours results in deductions from the driver's Time Patterns score. Points are deducted for additional 15-minute intervals beyond the recommended driving period.

### Driving Habits and Conditions

The project includes functionality for retrieving weather information and using driving conditions as another factor in the driver's safety score.

Different weather conditions can result in deductions from the driver's score.

### Car Safety Report GUI

The PyTyme Auto graphical interface provides separate categories for:

* Braking
* Acceleration
* Speed
* Time Patterns
* Distracted Habits

Users can select a category to view its individual score. These scores contribute to the overall Car Safety Report.

## Technologies Used

* Python
* Tkinter
* CustomTkinter
* Beautiful Soup
* Requests
* Pillow
* CSV data processing

## Project Structure

```text
PyTymeAuto/
├── PyTymeGUI.py
├── acceleration_braking.py
├── SpeedTracker.py
├── Time.py
├── Habits.py
├── good_drive_1.csv
├── main.png
├── score.png
└── requirements.txt
```

### Main Files

**PyTymeGUI.py**
Creates the graphical user interface and combines the different scoring systems into the Car Safety Report.

**acceleration_braking.py**
Processes acceleration data and calculates acceleration and braking scores.

**SpeedTracker.py**
Calculates estimated vehicle speed and generates a speed score.

**Time.py**
Handles driving-time calculations and determines the Time Patterns score.

**Habits.py**
Retrieves weather information and calculates score adjustments based on driving conditions.

**good_drive_1.csv**
Contains sample driving and acceleration data used by the application.

## Installation

Clone or download the repository and navigate to the project directory.

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Run the application with:

```bash
python PyTymeGUI.py
```

> **Note:** The original project contains absolute file paths for the CSV dataset. These paths may need to be changed to match the location of `good_drive_1.csv` on your computer before running the application.

## Contributors

### Mitchell Saad

**Product Owner**

Contributed to the planning and development of the PyTyme Auto project.

### Jadon Li

**Scrum Master**

Contributed to the acceleration, braking, and driving-time scoring systems.

### Colin Moore

**Developer**

Contributed to the development of the PyTyme Auto graphical user interface.

### Matthew Sawyer

**Developer**

Contributed to the development of the PyTyme Auto project.

### Adam Lee

**Developer**

Contributed to the driving habits and weather-condition scoring functionality.

## Project Goal

PyTyme Auto was created to explore how vehicle and driving data could be transformed into understandable safety information.

The Car Safety Report is intended to give drivers a clearer picture of their driving behavior while also demonstrating how this information could potentially be useful to automobile manufacturers and insurance providers.

Future versions of the project could expand the system into a mobile application or integrate similar functionality directly into a vehicle's infotainment system.

## Academic Project

Developed by **Group 54** as a student software project at **Auburn University**.

## Contributors

* Mitchell Saad
* Jadon Li
* Colin Moore
* Matthew Sawyer
* Adam Lee
