 Workout Club: Milestone 1
 Keep workout.py and Workout_log.csv in the same folder. Requires matplotlib: pip install matplotlib
Run: python3 workout.py
It reads the log into a dictionary: exercise -> weights by week.
Question 1: prints whether each exercise made progress, stayed the same, or dropped from week 1 to week 3.
Question 2: prints the average weight for each exercise over 3 weeks.
Question 3: prints the total weight lifted per exercise, then shows a bar chart (close it to finish).
SELF-CHECK asserts run before the chart and print "All checks passed".

Milestone 2: Wokout club board

A Flask web app that shows my gym workouts from a SQLite database. The board lists each exercise with its weeks, best weight, average weight and total sets, and a form adds a new workout.

This app runs locally only. It is not deployed.
Read through each files:
- app.py: the controller
- workoutdb.py: the model (all SQL)
- templates/board.html: the view
- migrate.py: builds the database from Workout_log.csv
Run:
1. Open a terminal in this folder (the one with app.py).
2. Set up Python and Flask:
3. Start the app:
   flask run
4. Open http://127.0.0.1:5001 in your browser.
5. The home page shows the workout board with table of my workout data.

The database (activity.sqlite3) is included, so the app works right away. Do not run migrate.py first, because it would add the CSV rows twice.

Patterns:
- MVC: app.py is the controller, workoutdb.py is the model, board.html is the view.
- Facade: WorkoutDB is the app's one door to the database.
- Adapter: board() turns database tuples into dictionaries the template reads by name.