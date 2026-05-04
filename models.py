from flask_sqlalchemy import SQLAlchemy
from datetime import date

db = SQLAlchemy()

class Habit(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200))
    category = db.Column(db.String(100))

class HabitLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    habit_id = db.Column(db.Integer)
    date = db.Column(db.Date, default=date.today)
    completed = db.Column(db.Boolean, default=False)

class Planner(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    day = db.Column(db.String(50))
    task = db.Column(db.String(200))