# 🏦 Nexus Digital Central Bank Corp

A robust, terminal-based Bank Management System built using Python and MySQL. This system emulates real-world banking operations, including secure user authentication, transactional ledger tracking, and an administrative oversight dashboard.

## 🚀 Key Features

- **Secure Authentication**: User passwords are encrypted using `bcrypt` before being stored in the database.
- **Transactional Integrity**: Uses MySQL relational tables linked via Foreign Keys to maintain flawless ledger records.
- **Customer Hub**: Allows users to Deposit, Withdraw, and view their real-time Balance Audit.
- **Passbook / Statement**: Displays a comprehensive transaction history with exact timestamps.
- **Admin Panel**: A secure portal (`0000000000`) for administrators to monitor all user accounts and export data into a CSV report.

---

## 🛠️ Tech Stack

- **Backend**: Python 3.14+
- **Database Engine**: MySQL (via XAMPP Control Panel)
- **Database Interface**: phpMyAdmin
- **Libraries used**: `mysql-connector-python`, `bcrypt`

---

## 💻 Database Architecture & Linking

The project utilizes a relational database structure inside MySQL (`bank_db`). The tables are linked seamlessly to ensure data integrity:

- **`accounts` Table**: Stores core user data (Account Number, Name, Hashed Password, Balance).
- **`transactions` Table**: Stores every financial movement, linked to the `accounts` table via a **Foreign Key** (`account_number`).

---

## 📥 Installation & Setup Guide

### 1. Prerequisites
Make sure you have **XAMPP** and **Python** installed on your system.

### 2. Clone the Repository
```bash
git clone [https://github.com/YOUR_GITHUB_USERNAME/Bnak-management-system.git](https://github.com/YOUR_GITHUB_USERNAME/Bnak-management-system.git)
cd Bnak-management-system