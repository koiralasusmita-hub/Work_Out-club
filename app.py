from flask import Flask, render_template, request, redirect
from workoutdb import WorkoutDB# importing the function from workout.py file

app = Flask(__name__)
db = WorkoutDB()

@app.route('/')
def board():
    return render_template("board.html", rows= db.board())

@app.route('/add', methods = ["POST"])
def add():
    db.add(request.form['exercise'], int(request.form['week']), int(request.form['weight']), int(request.form['sets']))
    return redirect("/")