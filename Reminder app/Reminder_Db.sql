-- --------------------------------------------------------
-- Database: reminder_app
-- --------------------------------------------------------
CREATE DATABASE IF NOT EXISTS reminder_app;
USE reminder_app;

-- --------------------------------------------------------
-- Table: users
-- --------------------------------------------------------
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    password VARCHAR(100) NOT NULL
);

-- Sample user data (passwords can be stored plain for now or hashed later)
INSERT INTO users (username, password) VALUES
('rahul', 'rahul123'),
('sneha', 'sneha123');

-- --------------------------------------------------------
-- Table: reminders
-- --------------------------------------------------------
CREATE TABLE IF NOT EXISTS reminders (
    reminder_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    title VARCHAR(100),
    description VARCHAR(255),
    reminder_date DATE,
    reminder_time TIME,
    status VARCHAR(20) DEFAULT 'Pending',
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- Sample reminder data
INSERT INTO reminders (user_id, title, description, reminder_date, reminder_time, status) VALUES
(1, 'Doctor Appointment', 'Visit Dr. Sharma at clinic', '2025-10-20', '10:30:00', 'Pending'),
(1, 'Pay Electricity Bill', 'Pay online before due date', '2025-10-18', '18:00:00', 'Pending'),
(2, 'Meeting with Team', 'Project discussion via Zoom', '2025-10-16', '14:00:00', 'Pending'),
(2, 'Buy Groceries', 'Milk, Eggs, Bread, Fruits', '2025-10-15', '17:30:00', 'Completed');
