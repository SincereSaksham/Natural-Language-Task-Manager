from flask import Flask, render_template, request, jsonify
from models import db, Task
from parser import extract_task_info, extract_transcript_tasks
from datetime import datetime
from zoneinfo import ZoneInfo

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

    # Priority check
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
        priority = "P3"

    task = Task(
        title=parsed["title"],
        assignee=parsed["assignee"],
        due_datetime=parsed["due_text"],   # FIXED
        priority=priority
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({
        "id": task.id,
        "title": task.title,
        "assignee": task.assignee or "",
        "due_datetime": task.due_datetime or "",
        "priority": task.priority,
        "created_at": (task.created_at.replace(tzinfo=ZoneInfo("UTC"))
                       .astimezone(ZoneInfo("Asia/Kolkata"))
                       .strftime('%Y-%m-%d %I:%M %p')),
        "updated_at": (task.updated_at.replace(tzinfo=ZoneInfo("UTC"))
                       .astimezone(ZoneInfo("Asia/Kolkata"))
                       .strftime('%Y-%m-%d %I:%M %p'))
    })


@app.route('/parse-transcript', methods=['POST'])
def parse_transcript():
    data = request.get_json()
    transcript = data.get('transcript', "")

    try:
        tasks = extract_transcript_tasks(transcript)
        added = 0

        for t in tasks:
            task = Task(
                title=t["title"],
                assignee=t["assignee"],
                due_datetime=t["due_text"],      # FIXED
                priority=t.get("priority", "P3")
            )
            db.session.add(task)
            added += 1

        db.session.commit()

        return jsonify({"message": f"{added} tasks parsed and added."}), 200

    except Exception as e:
        print("Error in /parse-transcript:", e)
        return jsonify({"error": "Failed to parse transcript"}), 500


@app.route('/all')
def get_all_tasks():
    tasks = Task.query.order_by(Task.priority).all()
    result = []

    for task in tasks:
        result.append({
            "id": task.id,
            "title": task.title,
            "assignee": task.assignee or "",
            "due_datetime": task.due_datetime or "",
            "priority": task.priority,
            "is_completed": task.is_completed,
            "created_at": (task.created_at.replace(tzinfo=ZoneInfo("UTC"))
                           .astimezone(ZoneInfo("Asia/Kolkata"))
                           .strftime('%Y-%m-%d %I:%M %p')),
            "updated_at": (task.updated_at.replace(tzinfo=ZoneInfo("UTC"))
                           .astimezone(ZoneInfo("Asia/Kolkata"))
                           .strftime('%Y-%m-%d %I:%M %p'))
        })

    return jsonify(result)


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

    priority_value = data.get("priority", task.priority)
    task.priority = priority_value

    task.updated_at = datetime.now(ZoneInfo("UTC"))

    db.session.commit()
    return jsonify({"message": "Task updated successfully"})


if __name__ == '__main__':
    app.run(debug=True)
