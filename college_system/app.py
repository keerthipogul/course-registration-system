

from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# --- Database connection ---
db = mysql.connector.connect(
    host="localhost",
    user="appuser",
    password="app_password123",
    database="course_new"
)
@app.route('/')
def home():
    return "Flask app is running!"

cursor = db.cursor(dictionary=True)

# --- Register route ---
@app.route('/register', methods=['GET', 'POST'])
def register_student():
    if request.method == 'POST':
        student_id = request.form['student_id']
        course_id = request.form['course_id']
        
        # Insert registration
        cursor.execute(
            "INSERT INTO registration (student_id, course_id) VALUES (%s, %s)",
            (student_id, course_id)
        )
        db.commit()
        return redirect('/register')
    
    # Fetch students & courses
    cursor.execute("SELECT * FROM student")
    students = cursor.fetchall()
    
    cursor.execute("SELECT * FROM course WHERE seats > 0")
    courses = cursor.fetchall()
    
    # Fetch registrations
    cursor.execute("""
        SELECT r.reg_id, s.name AS student_name, c.name AS course_name
        FROM registration r
        JOIN student s ON r.student_id = s.student_id
        JOIN course c ON r.course_id = c.course_id
    """)
    registrations = cursor.fetchall()
    
    return render_template('register.html', students=students, courses=courses, registrations=registrations)
@app.route('/courses')
def show_courses():
    cursor.execute("SELECT * FROM course")
    courses = cursor.fetchall()
    return render_template('courses.html', courses=courses)
@app.route('/timetable')
def show_timetable():
    cursor.execute("""
        SELECT s.name AS student_name, c.name AS course_name, c.credits, c.seats, c.prerequisite
        FROM registration r
        JOIN student s ON r.student_id = s.student_id
        JOIN course c ON r.course_id = c.course_id
        ORDER BY s.name
    """)
    timetable = cursor.fetchall()
    return render_template('timetable.html', timetable=timetable)

if __name__ == "__main__":
    app.run(debug=True)
