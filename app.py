from flask import Flask, render_template, request, redirect
from models import db, Habit, HabitLog, Planner
from datetime import date, timedelta

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite3'
app.secret_key = 'secret'

db.init_app(app)

with app.app_context():
    db.create_all()

# ---------------- Dashboard ----------------
@app.route('/')
def index():
    habits = Habit.query.all()
    today = date.today()

    completed = HabitLog.query.filter_by(date=today, completed=True).count()
    total = len(habits)
    percent = int((completed / total) * 100) if total > 0 else 0

    return render_template('index.html', habits=habits, today=today, percent=percent)

# ---------------- Add Habit ----------------
@app.route('/add', methods=['POST'])
def add_habit():
    name = request.form['name']
    category = request.form['category']
    db.session.add(Habit(name=name, category=category))
    db.session.commit()
    return redirect('/')

# ---------------- Complete Habit ----------------
@app.route('/complete/<int:id>')
def complete(id):
    log = HabitLog(habit_id=id, completed=True)
    db.session.add(log)
    db.session.commit()
    return redirect('/')

# ---------------- Delete ----------------
@app.route('/delete/<int:id>')
def delete(id):
    habit = Habit.query.get(id)
    db.session.delete(habit)
    db.session.commit()
    return redirect('/')

# ---------------- Planner ----------------
@app.route('/planner', methods=['GET','POST'])
def planner():
    if request.method == 'POST':
        day = request.form['day']
        task = request.form['task']
        db.session.add(Planner(day=day, task=task))
        db.session.commit()

    plans = Planner.query.all()
    return render_template('planner.html', plans=plans)

# ---------------- Achievements ----------------
def get_streak():
    logs = HabitLog.query.order_by(HabitLog.date.desc()).all()
    streak = 0
    for log in logs:
        if log.completed:
            streak += 1
        else:
            break
    return streak

@app.route('/achievements')
def achievements():
    streak = get_streak()
    return render_template('achievements.html', streak=streak)

if __name__ == '__main__':
    app.run(debug=True)