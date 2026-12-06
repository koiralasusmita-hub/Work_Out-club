import os # work with file paths(in our computer)
import sqlite3 #work with databases
Base = os.path.dirname(os.path.abspath(__file__))# get the path of the current file and store it under base
DATA = os.path.join(Base, "data")
DB = os.path.join(Base, "activity.sqlite3") #creating a database file called activity.sqlite3 and storing it under the base path

class UseDatabase: #creating a class called UseDatabase

    def __init__(self, path): # defining the init method that takes the path as an argument and store it under self.path
        self.path = path #storing the path under self.path

    def __enter__(self): #defining the enter method that will be called and it will return cursor objects
        self.conn = sqlite3.connect(self.path) # creating a connection to the database and storing it under self.conn
        self.cursor = self.conn.cursor() #creating a cursor object that will be used to execute SQL commands and storing it under self.cursor
        return self.cursor
    
    def __exit__(self, exec_type, exc_value, traceback): #defining the exit method that will be called when the with statement is exited.
        self.conn.commit() # committing the changes to the database
        self.cursor.close() # closing the connection to the database
        self.conn.close() # closing the connection to the database

    
        
class WorkoutDB: #creating a class called database

    def __init__(self, path=DB):# defining the init method that takes the path as an argument
        self.path = path # storing the path under self.path
        with UseDatabase(self.path) as cursor: #we will use the UseDatabase class to create a connnection to the database and create a cursor object that will be used to execute sql commands.
            cursor.execute( """ create table if not exists WORKOUT(  
            exercise text not null,
            week integer not null,
            weight integer not null,
            sets integer not null) """) # creating a table if it doens't exist called workout with columns exercise, week, weight, and sets. 
    def add(self, exercise, week, weight, sets): #defining the add method that takes exercise, week, weight, and sets as arguments.
        with UseDatabase(self.path) as cursor:
            cursor.execute("insert into workout values(?, ?, ?, ?)", (exercise, week, weight, sets)) # use the the cursor object to execute an sql command that will insert the values of exercise, week, weight, and sets into the workout table. 
    def board(self): #defining the board method that will return a list of dictionaries that contains the exercise, weeks, best weight, average weight, and total sets for each exercise.
        with UseDatabase(self.path) as cursor: 
            cursor.execute("""select exercise, group_concat(week), max(weight), round(avg(weight), 1), sum(sets)
                            from workout group by exercise order by exercise""") #selecting the exercise, concatenating the weeks, getting the max weight, rounding the average weight to 1 decimal place, and summing the sets from the workout table and grouping them by exercise and ordering them by exercise. 
            rows = cursor.fetchall() #fetching all the rows from the cursor object and storing them under rows
        return [{ "exercise": e, "weeks": w, "best": b, "average": a, "sets": s} for e, w, b, a, s in rows] #returning a list of dictonaries that contains the exercise, weeks, best weight, average weight, and total sets for each exercise. 