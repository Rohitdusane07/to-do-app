# ⚡ Real-Time To-Do Web App

A modern real-time To-Do web application built using Flask and Socket.IO.
This app allows users to manage tasks efficiently with instant updates across multiple tabs or devices.

---

## 🚀 Features

* ✅ Add tasks with date & time
* ✏ Edit existing tasks
* ❌ Delete tasks
* ✔ Mark tasks as completed
* 🔄 Real-time updates (no page refresh required)
* 🎨 Attractive UI with glow and floating effects

---

## 🛠 Tech Stack

* **Backend:** Flask, Flask-SocketIO
* **Frontend:** HTML, CSS, JavaScript
* **Real-time Communication:** WebSockets (Socket.IO)

---

## 📁 Project Structure

```
realtime-todo-app/
│
├── app.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```
git clone https://github.com/your-username/realtime-todo-app.git
cd realtime-todo-app
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the application

```
python app.py
```

### 4. Open in browser

```
http://127.0.0.1:5000
```

---

## 🧪 How to Use

1. Enter a task in the input field
2. Select date and time
3. Click **Add**
4. Manage tasks using:

   * ✔ Complete task
   * ✏ Edit task
   * ❌ Delete task
5. Open multiple tabs to see real-time updates

---

## 🔥 Real-Time Functionality

* Any action (add/edit/delete/complete) updates instantly across all open tabs
* No manual refresh needed
* Built using Socket.IO for live communication

---
