# ⏰ Reminder App

<div align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-green?style=for-the-badge)
![MySQL](https://img.shields.io/badge/MySQL-Database-orange?style=for-the-badge&logo=mysql)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

A desktop-based Reminder Management System developed using **Python, Tkinter, and MySQL** that allows users to securely manage their daily reminders through an intuitive graphical interface.

</div>

---

# 📖 Overview

The **Reminder App** is a GUI-based desktop application that helps users organize their daily schedules by creating, updating, tracking, and managing reminders.

The application includes a secure login system, user registration, reminder management, completion tracking, and MySQL database integration for persistent data storage.

---

# ✨ Features

- 👤 User Registration
- 🔐 Secure Login System
- ➕ Add New Reminder
- 📅 Date Selection
- ⏰ Time Scheduling
- 📝 Reminder Description
- 📋 View All Reminders
- ✅ Mark Reminder as Completed
- 🗑 Delete Reminder
- 💾 MySQL Database Integration
- 🖥 Clean Tkinter GUI

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Backend Logic |
| Tkinter | Desktop GUI |
| MySQL | Database |
| mysql-connector-python | Database Connectivity |
| tkcalendar | Date Picker |

---

# 📂 Project Structure

```
Reminder_py-main/
│
├── Reminder app/
│   ├── Reminder_app.py
│   └── Reminder_Db.sql
│
├── README.md
└── .gitignore
```

---

# ⚙ Installation

## 1. Clone Repository

```bash
git clone https://github.com/GamecraftRahul/Reminder_py.git
```

---

## 2. Move into Project

```bash
cd Reminder_py-main
```

---

## 3. Install Dependencies

```bash
pip install mysql-connector-python
pip install tkcalendar
```

---

## 4. Create Database

Open MySQL and execute:

```
Reminder app/Reminder_Db.sql
```

This will automatically create:

- Database
- Users Table
- Reminder Table
- Sample Records

---

## 5. Configure Database

Open:

```python
Reminder_app.py
```

Update:

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_PASSWORD",
    "database": "reminder_app"
}
```

---

## 6. Run

```bash
python Reminder_app.py
```

---

# 🗄 Database Schema

## Users

| Field | Type |
|--------|------|
| user_id | INT |
| username | VARCHAR(50) |
| password | VARCHAR(100) |

---

## Reminders

| Field | Type |
|--------|------|
| reminder_id | INT |
| user_id | INT |
| title | VARCHAR(100) |
| description | VARCHAR(255) |
| reminder_date | DATE |
| reminder_time | TIME |
| status | VARCHAR(20) |

---

# 🚀 Application Workflow

```
Start
   │
   ▼
Login / Register
   │
   ▼
Authentication
   │
   ▼
Dashboard
   │
   ├── Add Reminder
   ├── View Reminders
   ├── Delete Reminder
   └── Mark Completed
   │
   ▼
MySQL Database
```

---

# 📸 Main Modules

### 🔐 Authentication

- User Registration
- User Login
- Session Management

---

### 📝 Reminder Management

- Add Reminder
- View Reminders
- Delete Reminder
- Complete Reminder

---

### 💾 Database

- Store User Accounts
- Store Reminder Details
- Maintain Reminder Status

---

# 🎯 Future Improvements

- 🔔 Desktop Notification Alerts
- 📧 Email Reminder Support
- 📱 SMS Notifications
- 📲 Mobile Application
- 🌙 Dark Mode
- ✏ Edit Existing Reminders
- 🔍 Search & Filter
- 📅 Calendar View
- 📊 Reminder Analytics
- ☁ Cloud Database Support
- 🔐 Password Hashing & Encryption
- 👥 Multi-user Roles
- 📤 Export to PDF/Excel
- 🔄 Reminder Recurrence
- 🎙 Voice Reminder Creation

---

# 🤖 AI Enhancements

Future AI-powered features that can significantly improve the project:

- 🤖 AI Smart Reminder Suggestions
- 📅 Automatic Schedule Planning
- 🧠 Priority Prediction using Machine Learning
- 💬 Natural Language Reminder Creation
- 🎤 Voice-to-Reminder
- 🌐 Multi-language Support
- 😊 Mood-based Task Suggestions
- 📈 Productivity Analytics
- 🔍 Intelligent Duplicate Reminder Detection
- 📧 AI-generated Reminder Summaries
- 📅 Google Calendar Integration
- 📱 WhatsApp Reminder Notifications
- 🔔 AI Notification Timing Optimization

---

# 📈 Project Scope

This project can be extended into:

- Personal Productivity Assistant
- Student Planner
- Employee Task Manager
- Hospital Appointment Reminder
- Business Scheduler
- Office Task Management
- Smart AI Assistant
- Enterprise Reminder System
- Cross-platform Desktop Application
- Cloud-based Reminder Service

---

# 🎓 Learning Outcomes

This project demonstrates knowledge of:

- Python Programming
- Tkinter GUI Development
- MySQL Database Design
- CRUD Operations
- Authentication System
- Database Connectivity
- Event-driven Programming
- Desktop Application Development

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push your branch
5. Open a Pull Request

---

# 📄 License

This project is intended for educational and learning purposes.

---

# ⭐ Support

If you found this project useful:

- ⭐ Star the repository
- 🍴 Fork it
- 🛠 Contribute improvements
- 📢 Share it with others

---

<div align="center">

### ⭐ Thank You for Visiting the Project ⭐

**Happy Coding! 🚀**

</div>
