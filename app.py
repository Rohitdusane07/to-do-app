from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import uuid

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app)

tasks = []

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('get_tasks')
def get_tasks():
    emit('load_tasks', tasks)

@socketio.on('add_task')
def add_task(data):
    task = {
        "id": str(uuid.uuid4()),
        "text": data['text'],
        "datetime": data['datetime'],
        "completed": False
    }
    tasks.append(task)
    emit('load_tasks', tasks, broadcast=True)

@socketio.on('toggle_task')
def toggle_task(task_id):
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = not task['completed']
    emit('load_tasks', tasks, broadcast=True)

@socketio.on('delete_task')
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t['id'] != task_id]
    emit('load_tasks', tasks, broadcast=True)

@socketio.on('edit_task')
def edit_task(data):
    for task in tasks:
        if task['id'] == data['id']:
            task['text'] = data['text']
            task['datetime'] = data['datetime']
    emit('load_tasks', tasks, broadcast=True)

if __name__ == '__main__':
    socketio.run(app, debug=True)