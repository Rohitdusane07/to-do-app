const socket = io();

const list = document.getElementById("taskList");

socket.emit("get_tasks");

socket.on("load_tasks", function(tasks) {
    list.innerHTML = "";

    tasks.forEach(task => {
        let li = document.createElement("li");

        if (task.completed) li.classList.add("completed");

        li.innerHTML = `
            <div>
                <strong>${task.text}</strong><br>
                <small>${task.datetime}</small>
            </div>
            <div>
                <button onclick="toggleTask('${task.id}')">✔</button>
                <button onclick="editTask('${task.id}', '${task.text}', '${task.datetime}')">✏</button>
                <button onclick="deleteTask('${task.id}')">❌</button>
            </div>
        `;

        list.appendChild(li);
    });
});

function addTask() {
    const text = document.getElementById("taskInput").value;
    const datetime = document.getElementById("taskTime").value;

    socket.emit("add_task", {text, datetime});
}

function toggleTask(id) {
    socket.emit("toggle_task", id);
}

function deleteTask(id) {
    socket.emit("delete_task", id);
}

function editTask(id, text, datetime) {
    const newText = prompt("Edit task:", text);
    const newTime = prompt("Edit datetime:", datetime);

    if (newText) {
        socket.emit("edit_task", {id, text: newText, datetime: newTime});
    }
}