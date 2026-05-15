# 🎓 EduTrack — Pakistani Academic Management System

A full-featured desktop application for managing Pakistani schools, built with **PyQt5** and **SQL Server**. It covers everything from student enrollment and fee collection to exam scheduling, grading, and role-based access — all backed by ACID-compliant transactions.

---

## ✨ Features

- **Student Management** — Enroll, edit, and track students with full transaction support
- **Teacher & Staff Management** — Manage teacher profiles and class assignments
- **Class & Section Management** — Organize classes, sections, and academic years
- **Subject Management** — Configure subjects, categories, marks, and lab flags
- **Exam Scheduling** — Schedule exams with time slots, total/passing marks, and status tracking
- **Grade Management** — Record and view student grades per exam
- **Fee Collection System** — Process fee payments with transaction logging
- **Bulk Attendance** — Mark attendance for entire classes in one operation
- **Role-based Access Control** — Separate Admin and Teacher permission levels
- **Modern PyQt5 UI** — Clean, professional interface with gradient styling
- **SQL Server Backend** — Stored procedures and ACID-compliant transactions
- **Splash Screen & Login** — Animated login with attempt limiting (max 3 tries)

---

## 🗂️ Project Structure

```
├── main.py                          # Application entry point, splash screen
├── main_window.py                   # Main tabbed window (Admin/Teacher views)
├── login_window.py                  # Login screen with role selection
├── config.py                        # DB connection strings & app configuration
├── database_handler_transaction.py  # Database layer with transaction support
│
├── ── Dialogs ──
├── student_dialog.py                # Add/edit student form
├── teacher_dialog.py                # Add/edit teacher form
├── subject_dialog.py                # Add/edit subject form
├── exam_dialog.py                   # Add/edit exam form
├── grade_dialog.py                  # Record/edit student grades
├── class_section_dialog.py          # Manage classes and sections
├── transaction_dialogs.py           # Fee payment & bulk attendance dialogs
│
├── ── Tabs ──
├── subject_management_tab.py        # Subject listing & management tab
├── exam_management_tab.py           # Exam listing & management tab
├── exam_management.py               # Exam management logic
├── grade_management_tab.py          # Grade listing & management tab
│
├── ── Database & Build ──
├── complete_database.sql            # Full SQL Server schema + seed data
├── requirements.txt                 # Python dependencies
├── main.spec                        # PyInstaller build spec
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Windows 10 or 11
- Python 3.8+
- SQL Server Express 2019+ (free from Microsoft)
- ODBC Driver 17 for SQL Server

---

### Step 1 — Install SQL Server Express

1. Download [SQL Server Express](https://www.microsoft.com/en-us/sql-server/sql-server-downloads)
2. Install with default settings
3. Note your server name — it is usually `localhost\SQLEXPRESS`

Then install [ODBC Driver 17](https://learn.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server) if not already present.

---

### Step 2 — Set Up the Database

Open **SQL Server Management Studio (SSMS)** and run the schema script, or use the command line:

```cmd
sqlcmd -S localhost\SQLEXPRESS -E -i complete_database.sql
```

This creates the `PakistaniAcademicManagement` database with all tables, stored procedures, and default seed data.

---

### Step 3 — Set Up Python Environment

```cmd
# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

### Step 4 — Run the Application

```cmd
python main.py
```

---

## 🔐 Default Login Credentials

| Role    | Username  | Password     |
|---------|-----------|--------------|
| Admin   | `admin`   | `admin123`   |
| Teacher | `teacher` | `teacher123` |

> Change these credentials after first login for security.

---

## 🖥️ Application Modules

### Main Window Tabs

| Tab | Description |
|-----|-------------|
| Students | View, add, edit, and enroll students |
| Teachers | Manage teacher profiles |
| Classes & Sections | Organize academic structure |
| Subjects | Configure subjects and marking schemes |
| Exams | Schedule and manage exams |
| Grades | Record and view student results |
| Fee Management | Process and track fee payments |
| Attendance | Bulk attendance marking |

### Role-Based Access
- **Admin** — Full access to all tabs and management functions
- **Teacher** — Restricted access: grades, attendance, and exam results only

---

## 🗄️ Database Architecture

The system uses SQL Server with manual transaction control (`autocommit = False`). Key design choices:

- **Stored Procedures** for complex operations (enrollment, fee processing)
- **ACID Transactions** — every multi-step operation is wrapped with rollback on failure
- **Audit Logging** — operations logged with timestamps and user IDs
- **ID Conventions** — `STU001` for students, `TCH001` for teachers, `SUB001` for subjects, `E001` for exams

### Core Tables

| Table | Purpose |
|-------|---------|
| `Student` | Student profiles and enrollment status |
| `Teacher` | Teacher and staff records |
| `Class` | Class definitions |
| `Section` | Sections within classes |
| `Subject` | Subject catalog with marks configuration |
| `Exam` | Exam schedule with time slots and marks |
| `Grade` | Student results per exam |
| `FeeCollection` | Fee payment records |
| `Attendance` | Daily attendance per student |
| `AcademicYear` | Academic year definitions |
| `Users` | Login credentials with hashed passwords |

---

## ⚙️ Configuration

Edit `config.py` to change database connection settings:

```python
'DRIVER={ODBC Driver 17 for SQL Server};'
'SERVER=localhost\\SQLEXPRESS;'
'DATABASE=PakistaniAcademicManagement;'
'Trusted_Connection=yes;'
```

The app automatically tries multiple connection strings (SQLEXPRESS, default instance, older ODBC driver) and uses the first that succeeds. You can test your connection by running:

```cmd
python config.py
```

---

## 📦 Building a Standalone Executable

A `main.spec` file is included for [PyInstaller](https://pyinstaller.org/):

```cmd
pip install pyinstaller
pyinstaller main.spec
```

The `.exe` will appear in the `dist/` folder. SQL Server must still be installed and running on the target machine.

---

## ⚠️ Known Limitations

- Windows only (PyQt5 + pyodbc + SQL Server)
- No built-in PDF/Excel report export in this version
- Passwords are hashed with SHA-256 without salting
- Login locks after 3 failed attempts

---

## 📄 License

This project is for educational purposes. Feel free to use, modify, and build on it.
