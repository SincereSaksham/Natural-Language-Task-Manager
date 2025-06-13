from flask import Flask, render_template, request, jsonify
from models import db, Task
from parser import extract_task_info
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/add', methods=['POST'])
def add_task():
    data = request.get_json()
    text = data['text']
    parsed = extract_task_info(text)

    # Determine priority manually
    text_upper = text.upper()
    if "P1" in text_upper:
        priority = "P1"
    elif "P2" in text_upper:
        priority = "P2"
    elif "P3" in text_upper:
        priority = "P3"
    elif "P4" in text_upper:
        priority = "P4"
    else:
        priority = "P3"  # Default

    task = Task(
        title=parsed['title'],
        assignee=parsed['assignee'],
        due_datetime=parsed['due_datetime'],
        priority=priority
    )
    db.session.add(task)
    db.session.commit()

    return jsonify({
        "id": task.id,
        "title": task.title,
        "assignee": task.assignee,
        "due_datetime": task.due_datetime if task.due_datetime else "",
        "priority": task.priority
    })



@app.route('/all')
def get_all_tasks():
    tasks = Task.query.order_by(Task.priority).all()
    task_list = []
    for task in tasks:
        task_list.append({
            "id": task.id,
            "title": task.title,
            "assignee": task.assignee,
            "due_datetime": task.due_datetime if task.due_datetime else "",
            "priority": f"{task.priority}",
            "is_completed": task.is_completed
        })
    return jsonify(task_list)


# Routes for delete, update, complete will be added in next phase
@app.route('/complete/<int:task_id>', methods=['POST'])
def complete_task(task_id):
    task = Task.query.get_or_404(task_id)
    task.is_completed = True
    db.session.commit()
    return jsonify({"message": "Task marked as completed."})


@app.route('/delete/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return jsonify({"message": "Task deleted."})


@app.route('/update/<int:task_id>', methods=['POST'])
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.get_json()

    task.title = data.get("title", task.title)
    task.assignee = data.get("assignee", task.assignee)
    task.due_datetime = data.get("due_datetime", task.due_datetime)
    priority_value = data.get("priority", f"P{task.priority}")
    task.priority = int(priority_value[1]) if priority_value.startswith("P") else task.priority

    db.session.commit()
    return jsonify({"message": "Task updated successfully."})


if __name__ == '__main__':
    app.run(debug=True)
