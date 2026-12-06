<div align="center">

<img src="assets/interntrack_logo.png" width="120" alt="InternTrack Logo">

# InternTrack

**Your internship journey, organized in one place.**

A desktop-based internship application management system designed for students of the College of Computing Education, University of Mindanao.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyQt6](https://img.shields.io/badge/PyQt6-41CD52?style=for-the-badge&logo=qt&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Status](https://img.shields.io/badge/Status-In_Development-F5C518?style=for-the-badge)

[About](#about) · [Features](#features) · [Screenshots](#screenshots) · [Installation](#installation) · [Development](#development-roadmap)

</div>

---

## About

**InternTrack** is a Python-based desktop application developed to help college students organize, monitor, and manage their internship and On-the-Job Training (OJT) applications.

The system provides a centralized workspace where students can explore preset internship opportunities, record applications, manage application information, and maintain their student profiles.

Built using PyQt6 and SQLite, InternTrack combines a university-inspired graphical interface with persistent local data storage and student account management.

This project was developed as an academic requirement for CS 26 at the University of Mindanao, College of Computing Education.

> InternTrack is a local application tracking system. It does not directly submit applications to companies, and preset internship listings do not represent verified vacancies.

---

## Features

### Student Account Management

- Student registration and authentication
- University email format validation
- Secure password hashing
- Student-specific application records
- Login and logout functionality
- View student profile
- Edit personal, academic, and professional information
- Automatic profile updates across the interface

### Dashboard

- Personalized student workspace
- Dynamic application statistics
- Application status distribution
- Recent application records
- Quick access to internship and application pages
- University-inspired light-theme interface

### Internship Directory

- Browse preset internship listings
- View company logos and information
- Explore internship positions and descriptions
- Search by company, position, or location
- View detailed internship information
- Access internship application forms

### Application Management

- Create internship application records
- Automatically populate student information
- View saved applications
- Edit existing application information
- Delete application records with confirmation
- Prevent duplicate internship applications
- Validate application details
- Persistent SQLite storage

### Search and Filtering

- Real-time application search
- Case-insensitive keyword matching
- Filter applications by status
- Combined search and status filtering
- Dynamic results counter
- Clear filters functionality

### Student Profile

- Personal information
- Academic information
- Contact number
- Technical skills
- About Me section
- Editable profile information
- Read-only student ID and university email
- Automatic dashboard profile synchronization

---

## Screenshots

All screenshots use fictional student information for demonstration purposes.

### Authentication

<table>
  <tr>
    <td width="50%">
      <strong>Student Login</strong>
      <br><br>
      <img src="screenshots/login.png" alt="Student Login">
    </td>
    <td width="50%">
      <strong>Student Registration</strong>
      <br><br>
      <img src="screenshots/registration.png" alt="Student Registration">
    </td>
  </tr>
</table>

Students can create an account and securely access their personal internship workspace.

### Dashboard Overview

<img src="screenshots/overview.png" alt="InternTrack Dashboard Overview" width="100%">

The dashboard displays application statistics, recent records, and navigation to the main student workspace.

### Internship Directory

<img src="screenshots/internships.png" alt="Internship Directory" width="100%">

Students can browse internship listings and search for companies, positions, and locations.

### Internship Details and Application Form

<table>
  <tr>
    <td width="45%">
      <strong>Internship Details</strong>
      <br><br>
      <img src="screenshots/internship-details.png" alt="Internship Details">
    </td>
    <td width="55%">
      <strong>Application Form</strong>
      <br><br>
      <img src="screenshots/application-form.png" alt="Internship Application Form">
    </td>
  </tr>
</table>

Students can review internship information and create application records using automatically populated account details.

### My Applications

<img src="screenshots/applications.png" alt="My Applications Page" width="100%">

A centralized interface for viewing, editing, deleting, and monitoring saved internship applications.

### Search and Status Filtering

<img src="screenshots/search-filter.png" alt="Application Search and Filtering" width="100%">

Applications can be filtered by keyword and status without modifying the underlying records.

### Application Details and Editing

<table>
  <tr>
    <td width="50%">
      <strong>Application Details</strong>
      <br><br>
      <img src="screenshots/application-details.png" alt="Application Details">
    </td>
    <td width="50%">
      <strong>Edit Application</strong>
      <br><br>
      <img src="screenshots/edit-application.png" alt="Edit Application">
    </td>
  </tr>
</table>

Students can review and modify their saved application information.

### Delete Application

<div align="center">
  <img src="screenshots/delete-application.png" alt="Delete Application Confirmation" width="55%">
</div>

A confirmation dialog prevents accidental removal of application records.

### Student Profile Management

<table>
  <tr>
    <td width="50%">
      <strong>My Profile</strong>
      <br><br>
      <img src="screenshots/my-profile.png" alt="Student Profile">
    </td>
    <td width="50%">
      <strong>Edit Profile</strong>
      <br><br>
      <img src="screenshots/edit-profile.png" alt="Edit Student Profile">
    </td>
  </tr>
</table>

Students can maintain their personal, academic, and professional information directly within the application.

---

## Technology Stack

| Technology            | Purpose                             |
| --------------------- | ----------------------------------- |
| Python                | Core programming language           |
| PyQt6                 | Graphical user interface            |
| Qt Style Sheets (QSS) | Interface styling and customization |
| SQLite                | Local database management           |
| hashlib               | Password hashing                    |
| Visual Studio Code    | Development environment             |
| Git                   | Version control                     |
| GitHub                | Repository hosting                  |

---

## System Architecture

```mermaid
flowchart TD
    A[InternTrack] --> B[Authentication]
    A --> C[Student Workspace]

    B --> D[Login]
    B --> E[Registration]

    C --> F[Dashboard]
    C --> G[Internship Directory]
    C --> H[Application Management]
    C --> I[Student Profile]

    G --> J[Internship Details]
    J --> K[Application Form]

    H --> L[View Applications]
    H --> M[Edit Applications]
    H --> N[Delete Applications]
    H --> O[Search and Filtering]

    I --> P[View Profile]
    I --> Q[Edit Profile]

    D --> R[(SQLite Database)]
    E --> R
    F --> R
    K --> R
    H --> R
    I --> R
```

---

## CRUD Operations

InternTrack supports complete CRUD operations for internship application records.

| Operation | Implementation                       | Status    |
| --------- | ------------------------------------ | --------- |
| Create    | Record internship applications       | Completed |
| Read      | View application records and details | Completed |
| Update    | Edit saved application information   | Completed |
| Delete    | Remove application records           | Completed |

---

## Database

InternTrack uses SQLite to persist student account information and internship application records.

### Students

Stores registered student accounts, academic information, and professional profiles.

- Student ID
- First name and last name
- University email
- Academic program
- Year level
- Password hash
- Contact number
- Technical skills
- About Me

### Applications

Stores internship application records associated with registered students.

- Application ID
- Student reference
- Internship reference
- Company name
- Internship position
- Location
- Application date
- Contact number
- Work arrangement
- Technical skills
- Additional notes
- Application status

### Entity Relationship Diagram

```mermaid
erDiagram
    STUDENTS ||--o{ APPLICATIONS : records

    STUDENTS {
        INTEGER id PK
        TEXT student_id UK
        TEXT first_name
        TEXT last_name
        TEXT email UK
        TEXT program
        TEXT year_level
        TEXT password_hash
        TEXT contact_number
        TEXT technical_skills
        TEXT about_me
        TEXT created_at
    }

    APPLICATIONS {
        INTEGER id PK
        INTEGER student_id FK
        INTEGER internship_id
        TEXT company
        TEXT position
        TEXT location
        TEXT application_date
        TEXT contact_number
        TEXT arrangement
        TEXT technical_skills
        TEXT notes
        TEXT status
        TEXT created_at
        TEXT updated_at
    }
```

---

## Project Structure

```text
InternTrack/
│
├── assets/
│   ├── company_logo/
│   ├── interntrack_logo.png
│   ├── um_background.webp
│   ├── um_logo.webp
│   ├── cce_logo.png
│   ├── chevron_down.svg
│   └── profile_chevron.svg
│
├── screenshots/
│   ├── login.png
│   ├── registration.png
│   ├── overview.png
│   ├── internships.png
│   ├── internship-details.png
│   ├── application-form.png
│   ├── applications.png
│   ├── application-details.png
│   ├── edit-application.png
│   ├── delete-application.png
│   ├── search-filter.png
│   ├── my-profile.png
│   └── edit-profile.png
│
├── main.py
├── database.py
├── login.py
├── register.py
│
├── dashboard.py
├── dashboard.qss
│
├── internships.py
├── internships_page.py
├── internships.qss
│
├── application_form.py
├── application_form.qss
├── applications_page.py
├── applications.qss
├── application_updates.py
├── edit_application.py
│
├── profile_page.py
├── profile_updates.py
├── edit_profile.py
├── profile.qss
│
├── ui_theme.py
├── styles.qss
├── requirements.txt
├── .gitignore
└── README.md
```

The local `interntrack.db` database is initialized when the application runs and is excluded from version control.

---

## Module Overview

| File                     | Description                                                       |
| ------------------------ | ----------------------------------------------------------------- |
| `main.py`                | Application entry point and window navigation                     |
| `database.py`            | Database initialization, authentication, and application creation |
| `login.py`               | Student login interface                                           |
| `register.py`            | Student registration interface                                    |
| `dashboard.py`           | Main student workspace and dynamic application statistics         |
| `internships.py`         | Preset internship directory data                                  |
| `internships_page.py`    | Internship browsing, searching, and details                       |
| `application_form.py`    | Internship application form and validation                        |
| `applications_page.py`   | Application records, search, filtering, and management            |
| `application_updates.py` | Application update and deletion operations                        |
| `edit_application.py`    | Editable application information dialog                           |
| `profile_page.py`        | Student profile viewing                                           |
| `profile_updates.py`     | Student profile validation and database updates                   |
| `edit_profile.py`        | Student profile editing interface                                 |
| `ui_theme.py`            | Shared interface components and theme utilities                   |
| `*.qss`                  | Graphical interface styling                                       |

---

## Installation

### Prerequisites

- Python 3
- Git
- pip
- A desktop operating system compatible with PyQt6

### 1. Clone the repository

```bash
git clone https://github.com/louitopia/InternTrack.git
cd InternTrack
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

The SQLite database will be initialized automatically when the application starts.

### 5. Create a student account

Register using the required student information and a university-formatted email address.

Use a unique password specifically for InternTrack. Do not use your actual university account password.

---

## Security and Data Validation

- Salted password hashing
- Parameterized SQL queries
- Required field validation
- University email format validation
- Duplicate account prevention
- Duplicate application prevention
- Contact number validation
- Application date validation
- Student-specific record retrieval
- Account-specific update and deletion operations
- Confirmation before permanent deletion
- Local database files excluded from version control

University email validation checks the address format only. It does not verify ownership of the email account.

---

## Development Roadmap

### Completed

- [x] Project initialization
- [x] Console-based prototype
- [x] Student registration and authentication
- [x] SQLite database integration
- [x] PyQt6 graphical user interface
- [x] Student dashboard
- [x] Internship directory
- [x] Internship search functionality
- [x] Internship details dialog
- [x] Application form
- [x] Automatic student information population
- [x] Application validation
- [x] Duplicate application prevention
- [x] Application record viewing
- [x] Application search and status filtering
- [x] Application editing
- [x] Application deletion
- [x] Dynamic dashboard statistics
- [x] Light-theme interface redesign
- [x] Student profile viewing
- [x] Student profile editing
- [x] Application screenshots

### In Progress

- [ ] Final GUI refinements
- [ ] System testing and bug fixes
- [ ] Code organization and cleanup
- [ ] Final technical documentation

### Future Development

- [ ] Application status management
- [ ] Interview scheduling
- [ ] Supporting document attachments
- [ ] Password management

---

## Current Scope

The current version focuses exclusively on the student subsystem.

InternTrack is intended to demonstrate fundamental programming concepts, graphical interface development, database integration, data validation, and CRUD operations.

Company-side management, direct internship submissions, and other advanced functionalities are outside the scope of the current implementation.

---

## Author

**John Louie Bingil**

Bachelor of Science in Computer Science  
College of Computing Education  
University of Mindanao

[![GitHub](https://img.shields.io/badge/GitHub-louitopia-181717?style=flat-square&logo=github)](https://github.com/louitopia)

---

## Acknowledgments

Developed as part of the CS 26 academic requirements at the University of Mindanao.

University and company logos are used for academic demonstration and identification purposes.

---

<div align="center">

<img src="assets/interntrack_logo.png" width="50" alt="InternTrack Logo">

**InternTrack © 2026**

CS 26 Academic Project · University of Mindanao

</div>
