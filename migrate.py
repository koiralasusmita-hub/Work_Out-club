import os
from workoutdb import WorkoutDB, Base      # the model, and the folder path

def read_workout_file():
    path = os.path.join(Base, "Workout_log.csv")
    library = {}
    with open(path) as file:
        lines = file.readlines()
    for line in lines[1:]:
        parts = line.strip().split(",")
        if parts[0] == "":
            continue
        exercise = parts[0]
        weights = []
        for w in parts[1:]:
            weights.append(int(w))
        library[exercise] = weights
    return library

db = WorkoutDB()                       # creates the database file and the table
library = read_workout_file()          # {"Leg_Press": [90, 100, 105], ...}
for exercise, weights in library.items():
    for week, weight in enumerate(weights, 1):     # week numbers 1, 2, 3
        db.add(exercise, week, weight, 3)             # save one row
print("Database built.")