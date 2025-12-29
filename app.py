from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Madhurima@14",
    database="taskdb"
)

# ---------------- DASHBOARD (FIRST PAGE) ----------------
@app.route('/')
def dashboard():
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT COUNT(*) AS total FROM tasks")
    total = cursor.fetchone()['total']

    cursor.execute("SELECT COUNT(*) AS completed FROM tasks WHERE status='Completed'")
    completed = cursor.fetchone()['completed']

    cursor.execute("SELECT COUNT(*) AS pending FROM tasks WHERE status='Pending'")
    pending = cursor.fetchone()['pending']

    return render_template(
        "dashboard.html",
        total=total,
        completed=completed,
        pending=pending
    )

# ---------------- TASK LIST ----------------
@app.route('/tasks')
def tasks():
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()
    return render_template("index.html", tasks=tasks)

# ---------------- ADD TASK ----------------
@app.route('/add', methods=['GET', 'POST'])
def add_task():
    if request.method == 'POST':
        title = request.form['title']
        desc = request.form['description']
        priority = request.form['priority']
        due_date = request.form['due_date']
        status = request.form['status']

        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO tasks (title, description, priority, due_date, status) VALUES (%s, %s, %s, %s, %s)",
            (title, desc, priority, due_date, status)
        )
        db.commit()
        return redirect(url_for('tasks'))

    return render_template("add_task.html")


# ---------------- EDIT TASK ----------------
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_task(id):
    cursor = db.cursor(dictionary=True)

    if request.method == 'POST':
        title = request.form['title']
        desc = request.form['description']
        status = request.form['status']

        cursor.execute(
            "UPDATE tasks SET title=%s, description=%s, status=%s WHERE id=%s",
            (title, desc, status, id)
        )
        db.commit()
        return redirect(url_for('tasks'))

    cursor.execute("SELECT * FROM tasks WHERE id=%s", (id,))
    task = cursor.fetchone()
    return render_template("edit_task.html", task=task)

# ---------------- DELETE TASK ----------------
@app.route('/delete/<int:id>')
def delete_task(id):
    cursor = db.cursor()
    cursor.execute("DELETE FROM tasks WHERE id=%s", (id,))
    db.commit()
    return redirect(url_for('tasks'))

# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)
