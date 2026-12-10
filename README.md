<div align="center">

<img src="assets/interntrack_logo.png" width="110" alt="InternTrack Logo">

# InternTrack

**Your internship journey, organized in one place.**

A desktop-based internship application management system for students of the College of Computing Education, University of Mindanao.

![Python](https://img.shields.io/badge/Python-191B20?style=for-the-badge&logo=python&logoColor=F5C518)
![PyQt6](https://img.shields.io/badge/PyQt6-191B20?style=for-the-badge&logo=qt&logoColor=F5C518)
![SQLite](https://img.shields.io/badge/SQLite-191B20?style=for-the-badge&logo=sqlite&logoColor=F5C518)

[About](#about) · [Features](#features) · [Screenshots](#screenshots) · [Installation](#installation) · [Architecture](#system-architecture)

</div>

---

## About

**InternTrack** is a Python-based desktop application designed to help college students organize and monitor their internship and On-the-Job Training (OJT) applications.

It provides a centralized workspace for browsing internship opportunities, managing application records, tracking application statuses, and maintaining student profiles.

Built with Python, PyQt6, and SQLite, InternTrack combines local database management with a university-inspired graphical interface.

This project was developed as an academic requirement for CS 26 at the University of Mindanao, College of Computing Education.

> InternTrack is an independent academic project. It records internship applications locally and does not directly submit applications to companies.

---

## Features

### Student Authentication

- Student account registration
- Login and logout functionality
- University email format validation
- Duplicate student ID and email prevention
- Strict password validation
- Real-time password requirements checklist
- Password visibility toggle
- Secure password hashing using PBKDF2-HMAC-SHA256
- Post-login loading screen

### Dashboard

- Personalized student workspace
- Application overview and statistics
- Application status distribution
- Animated application counter
- Recent application records
- Quick navigation between pages
- Automatic profile information updates

### Internship Directory

- Browse preset internship opportunities
- View company information and logos
- Explore internship positions and descriptions
- Search by company, position, or location
- View detailed internship information
- Access internship application forms

### Application Management

- Create internship application records
- View saved applications
- Edit application information
- Delete application records
- Duplicate application prevention
- Automatically populated student information
- Application date validation
- Work arrangement selection
- Contact information and technical skills
- Additional application notes
- Confirmation before important actions

### Search and Filtering

- Real-time keyword search
- Case-insensitive matching
- Application status filtering
- Combined search and status filters
- Dynamic results counter
- Clear filters functionality
- Empty results handling

### Student Profile

- View personal information
- Edit personal and academic information
- Manage contact details
- Update technical skills
- Customize About Me information
- Character limits and validation
- Read-only student ID and university email
- Automatic profile synchronization

### User Interface

- University-inspired yellow and monochrome design
- Light and Dark modes
- Persistent theme preference
- Animated navigation indicator
- Lightweight hover and press effects
- Animated application statistics
- Subtle dialog entrance animations
- Centered post-login loading screen
- Custom confirmation, warning, and error dialogs
- Consistent typography and interface components

---

## Password Requirements

New student accounts must satisfy the following requirements:

- 8–20 characters
- At least one uppercase letter (A-Z)
- At least one lowercase letter (a-z)
- At least one number (0-9)
- At least one special character: `!@#$%^&*`
- No spaces or unsupported characters

The registration interface provides a real-time checklist that updates as the student enters their password.

Password requirements are enforced during registration and before account creation. Passwords are stored as salted hashes rather than plain text.

---

## Screenshots

InternTrack supports both Light and Dark modes. The following screenshots demonstrate the application using sample student information and application records.

### 01 / Student Login

<table>
<tr>
<td width="50%" align="center">
<strong>Light Mode</strong>
<br><br>
<img src="screenshots/login.png" alt="Light Mode Login">
</td>
<td width="50%" align="center">
<strong>Dark Mode</strong>
<br><br>
<img src="screenshots/login-dark.png" alt="Dark Mode Login">
</td>
</tr>
</table>

Students can securely access their accounts using their registered email and password.

### 02 / Student Registration

<table>
<tr>
<td width="50%" align="center">
<strong>Light Mode</strong>
<br><br>
<img src="screenshots/registration.png" alt="Light Mode Registration">
</td>
<td width="50%" align="center">
<strong>Dark Mode</strong>
<br><br>
<img src="screenshots/registration-dark.png" alt="Dark Mode Registration">
</td>
</tr>
</table>

The registration form includes input validation, password confirmation, and a real-time password requirements checklist.

### 03 / Loading Screen

<table>
<tr>
<td width="50%" align="center">
<strong>Light Mode</strong>
<br><br>
<img src="screenshots/loading-screen.png" alt="Light Mode Loading Screen">
</td>
<td width="50%" align="center">
<strong>Dark Mode</strong>
<br><br>
<img src="screenshots/loading-screen-dark.png" alt="Dark Mode Loading Screen">
</td>
</tr>
</table>

A dedicated loading screen appears after successful authentication before opening the student workspace.

### 04 / Dashboard Overview

<table>
<tr>
<td width="50%" align="center">
<strong>Light Mode</strong>
<br><br>
<img src="screenshots/overview.png" alt="Light Mode Dashboard">
</td>
<td width="50%" align="center">
<strong>Dark Mode</strong>
<br><br>
<img src="screenshots/overview-dark.png" alt="Dark Mode Dashboard">
</td>
</tr>
</table>

The dashboard displays application statistics, status distribution, recent applications, and personalized student information.

### 05 / Internship Directory

<table>
<tr>
<td width="50%" align="center">
<strong>Light Mode</strong>
<br><br>
<img src="screenshots/internships.png" alt="Light Mode Internships">
</td>
<td width="50%" align="center">
<strong>Dark Mode</strong>
<br><br>
<img src="screenshots/internships-dark.png" alt="Dark Mode Internships">
</td>
</tr>
</table>

Students can browse preset internship listings and search by company name, position, or location.

### 06 / Internship Details

<table>
<tr>
<td width="50%" align="center">
<strong>Light Mode</strong>
<br><br>
<img src="screenshots/internship-details.png" alt="Light Mode Internship Details">
</td>
<td width="50%" align="center">
<strong>Dark Mode</strong>
<br><br>
<img src="screenshots/internship-details-dark.png" alt="Dark Mode Internship Details">
</td>
</tr>
</table>

Detailed information about the selected internship is displayed before creating an application record.

### 07 / Application Form

<table>
<tr>
<td width="50%" align="center">
<strong>Light Mode</strong>
<br><br>
<img src="screenshots/application-form.png" alt="Light Mode Application Form">
</td>
<td width="50%" align="center">
<strong>Dark Mode</strong>
<br><br>
<img src="screenshots/application-form-dark.png" alt="Dark Mode Application Form">
</td>
</tr>
</table>

Students can record application details, work arrangements, technical skills, and additional notes.

### 08 / My Applications

<table>
<tr>
<td width="50%" align="center">
<strong>Light Mode</strong>
<br><br>
<img src="screenshots/applications.png" alt="Light Mode Applications">
</td>
<td width="50%" align="center">
<strong>Dark Mode</strong>
<br><br>
<img src="screenshots/applications-dark.png" alt="Dark Mode Applications">
</td>
</tr>
</table>

A centralized workspace for viewing, editing, searching, and deleting saved application records.

### 09 / Application Details

<table>
<tr>
<td width="50%" align="center">
<strong>Light Mode</strong>
<br><br>
<img src="screenshots/application-details.png" alt="Light Mode Application Details">
</td>
<td width="50%" align="center">
<strong>Dark Mode</strong>
<br><br>
<img src="screenshots/application-details-dark.png" alt="Dark Mode Application Details">
</td>
</tr>
</table>

Students can review the complete information of a saved internship application.

### 10 / Edit Application

<table>
<tr>
<td width="50%" align="center">
<strong>Light Mode</strong>
<br><br>
<img src="screenshots/edit-application.png" alt="Light Mode Edit Application">
</td>
<td width="50%" align="center">
<strong>Dark Mode</strong>
<br><br>
<img src="screenshots/edit-application-dark.png" alt="Dark Mode Edit Application">
</td>
</tr>
</table>

Existing application records can be updated without creating duplicate entries.

### 11 / Delete Application

<table>
<tr>
<td width="50%" align="center">
<strong>Light Mode</strong>
<br><br>
<img src="screenshots/delete-application.png" alt="Light Mode Delete Confirmation">
</td>
<td width="50%" align="center">
<strong>Dark Mode</strong>
<br><br>
<img src="screenshots/delete-application-dark.png" alt="Dark Mode Delete Confirmation">
</td>
</tr>
</table>

Application deletion requires confirmation to prevent accidental removal.

### 12 / Search and Filtering

<table>
<tr>
<td width="50%" align="center">
<strong>Light Mode</strong>
<br><br>
<img src="screenshots/search-filter.png" alt="Light Mode Search and Filter">
</td>
<td width="50%" align="center">
<strong>Dark Mode</strong>
<br><br>
<img src="screenshots/search-filter-dark.png" alt="Dark Mode Search and Filter">
</td>
</tr>
</table>

Application records can be filtered using keywords and application statuses.

### 13 / Student Profile

<table>
<tr>
<td width="50%" align="center">
<strong>Light Mode</strong>
<br><br>
<img src="screenshots/my-profile.png" alt="Light Mode Student Profile">
</td>
<td width="50%" align="center">
<strong>Dark Mode</strong>
<br><br>
<img src="screenshots/my-profile-dark.png" alt="Dark Mode Student Profile">
</td>
</tr>
</table>

Students can view their personal, academic, and professional information.

### 14 / Edit Profile

<table>
<tr>
<td width="50%" align="center">
<strong>Light Mode</strong>
<br><br>
<img src="screenshots/edit-profile.png" alt="Light Mode Edit Profile">
</td>
<td width="50%" align="center">
<strong>Dark Mode</strong>
<br><br>
<img src="screenshots/edit-profile-dark.png" alt="Dark Mode Edit Profile">
</td>
</tr>
</table>

Profile information can be updated with appropriate input validation and confirmation.

### 15 / Custom Dialogs

<table>
<tr>
<td width="50%" align="center">
<strong>Light Mode</strong>
<br><br>
<img src="screenshots/custom-dialog.png" alt="Light Mode Custom Dialog">
</td>
<td width="50%" align="center">
<strong>Dark Mode</strong>
<br><br>
<img src="screenshots/custom-dialog-dark.png" alt="Dark Mode Custom Dialog">
</td>
</tr>
</table>

Custom dialogs provide consistent confirmation, warning, error, and success messages throughout the application.

---

## Technology Stack

| Technology             | Purpose                         |
| ---------------------- | ------------------------------- |
| Python                 | Core programming language       |
| PyQt6                  | Desktop graphical interface     |
| Qt Style Sheets        | Interface styling               |
| SQLite                 | Local relational database       |
| hashlib                | Password hashing                |
| secrets                | Random password salt generation |
| QSettings              | Persistent theme preferences    |
| Qt Animation Framework | Interface animations            |
| Visual Studio Code     | Development environment         |
| Git                    | Version control                 |
| GitHub                 | Repository hosting              |
| Ruff                   | Development-time code analysis  |

---

## System Architecture

```mermaid
flowchart TD
    A[Launch InternTrack] --> B[Authentication]

    B --> C[Student Registration]
    B --> D[Student Login]

    C --> E[Input Validation]
    E --> F[Password Validation]
    F --> G[(SQLite Database)]

    D --> H[Verify Credentials]
    H --> G
    H -->|Successful Login| I[Loading Screen]
    H -->|Invalid Credentials| D

    I --> J[Student Dashboard]

    J --> K[Overview]
    J --> L[Internship Directory]
    J --> M[Application Management]
    J --> N[Student Profile]

    L --> O[Internship Details]
    O --> P[Application Form]

    M --> Q[View Applications]
    M --> R[Edit Applications]
    M --> S[Delete Applications]
    M --> T[Search and Filtering]

    N --> U[View Profile]
    N --> V[Edit Profile]

    K --> G
    P --> G
    Q --> G
    R --> G
    S --> G
    U --> G
    V --> G

    J --> W[Theme Management]
    J --> X[UI Animations]
    J --> Y[Custom Dialogs]
    J --> Z[Logout]

    Z --> D
```

InternTrack uses a modular architecture that separates interface components, database operations, validation, and reusable interface utilities into individual Python modules.

### System Components

| Component              | Responsibility                                |
| ---------------------- | --------------------------------------------- |
| Authentication         | Handles registration, login, and logout       |
| Student Dashboard      | Displays application summaries and navigation |
| Internship Directory   | Provides preset internship listings           |
| Application Management | Handles application CRUD operations           |
| Student Profile        | Manages student information                   |
| Database Management    | Handles persistent data storage               |
| Password Validation    | Enforces registration password requirements   |
| Theme Management       | Handles Light and Dark modes                  |
| Animation Management   | Provides lightweight interface animations     |
| Dialog Management      | Handles custom messages and confirmations     |

---

## CRUD Operations

InternTrack implements complete CRUD functionality for internship application records.

| Operation | Functionality                 | Status    |
| --------- | ----------------------------- | --------- |
| Create    | Add internship applications   | Completed |
| Read      | View applications and details | Completed |
| Update    | Edit application information  | Completed |
| Delete    | Remove saved applications     | Completed |

Student profiles support account creation, information retrieval, and profile updates.

---

## Object-Oriented Programming

InternTrack applies object-oriented programming principles through its Python and PyQt6 implementation.

| Concept             | Implementation                                            |
| ------------------- | --------------------------------------------------------- |
| Classes and Objects | Individual interface components and windows               |
| Encapsulation       | Related attributes and methods grouped within classes     |
| Inheritance         | Custom classes derived from PyQt6 widget classes          |
| Polymorphism        | Overridden Qt event-handling methods                      |
| Abstraction         | Reusable database, validation, and interface functions    |
| Modularity          | Separate Python modules for major system responsibilities |

The modular structure improves readability, maintainability, and future development.

---

## Database Design

InternTrack uses SQLite to store student accounts and internship application records locally.

### Students Table

| Field            | Data Type | Description                  |
| ---------------- | --------- | ---------------------------- |
| id               | INTEGER   | Primary key                  |
| first_name       | TEXT      | Student first name           |
| last_name        | TEXT      | Student last name            |
| student_id       | TEXT      | Unique university student ID |
| email            | TEXT      | Unique university email      |
| program          | TEXT      | Academic program             |
| year_level       | TEXT      | Current year level           |
| password_hash    | TEXT      | Hashed account password      |
| contact_number   | TEXT      | Student contact number       |
| technical_skills | TEXT      | Student technical skills     |
| about_me         | TEXT      | Personal description         |
| created_at       | TEXT      | Account creation timestamp   |

### Applications Table

| Field            | Data Type | Description                             |
| ---------------- | --------- | --------------------------------------- |
| id               | INTEGER   | Primary key                             |
| student_id       | INTEGER   | Foreign key referencing student account |
| internship_id    | INTEGER   | Preset internship identifier            |
| company          | TEXT      | Company name                            |
| position         | TEXT      | Internship position                     |
| location         | TEXT      | Internship location                     |
| application_date | TEXT      | Recorded application date               |
| contact_number   | TEXT      | Applicant contact number                |
| arrangement      | TEXT      | On-site, Hybrid, or Remote              |
| technical_skills | TEXT      | Application-related skills              |
| notes            | TEXT      | Additional application notes            |
| status           | TEXT      | Application status                      |
| created_at       | TEXT      | Record creation timestamp               |
| updated_at       | TEXT      | Last modification timestamp             |

### Entity Relationship Diagram

```mermaid
erDiagram
    STUDENTS ||--o{ APPLICATIONS : manages

    STUDENTS {
        INTEGER id PK
        TEXT first_name
        TEXT last_name
        TEXT student_id UK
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

### Application Statuses

| Status              | Description                                  |
| ------------------- | -------------------------------------------- |
| Pending             | Application record awaiting further progress |
| Under Review        | Application being reviewed                   |
| Interview Scheduled | Application with an arranged interview       |
| Accepted            | Successful application                       |
| Rejected            | Unsuccessful application                     |

The database supports these status values for displaying and filtering application records.

Student-controlled status updates are outside the current implementation.

### Data Integrity and Security

- Unique student identifiers and email addresses
- Foreign key constraints
- Duplicate application prevention
- Parameterized SQL queries
- Persistent local storage
- Input validation before database operations
- Salted password hashing
- Student-specific application records

The database is initialized automatically when the application starts.

Local database files are excluded from the repository to protect student information.

---

## Project Structure

```text
InternTrack/
│
├── assets/
│   ├── company_logo/
│   ├── interntrack_logo.png
│   ├── um_background.webp
│   └── Other interface assets
│
├── screenshots/
│   ├── Light Mode screenshots
│   └── Dark Mode screenshots
│
├── main.py
├── database.py
├── login.py
├── register.py
├── password_validation.py
│
├── dashboard.py
├── internships.py
├── internships_page.py
├── applications_page.py
├── application_form.py
├── application_updates.py
├── edit_application.py
│
├── profile_page.py
├── profile_updates.py
├── edit_profile.py
│
├── ui_theme.py
├── animations.py
├── dialog_theme.py
├── loading_screen.py
│
├── styles.qss
├── styles_dark.qss
├── dashboard.qss
├── dashboard_dark.qss
├── internships.qss
├── internships_dark.qss
├── applications.qss
├── applications_dark.qss
├── application_form.qss
├── application_form_dark.qss
├── profile.qss
├── profile_dark.qss
├── loading_screen.qss
├── loading_screen_dark.qss
│
├── requirements.txt
├── .gitignore
└── README.md
```

### Core Modules

| File                     | Responsibility                          |
| ------------------------ | --------------------------------------- |
| `main.py`                | Application entry point and navigation  |
| `database.py`            | Database initialization and operations  |
| `login.py`               | Student authentication                  |
| `register.py`            | Student account registration            |
| `password_validation.py` | Password requirements and validation    |
| `dashboard.py`           | Student dashboard and navigation        |
| `internships.py`         | Preset internship dataset               |
| `internships_page.py`    | Internship browsing and searching       |
| `applications_page.py`   | Application records and filtering       |
| `application_form.py`    | Application creation                    |
| `application_updates.py` | Application update and deletion         |
| `edit_application.py`    | Application editing interface           |
| `profile_page.py`        | Student profile display                 |
| `profile_updates.py`     | Student profile database operations     |
| `edit_profile.py`        | Student profile editing                 |
| `ui_theme.py`            | Centralized theme management            |
| `animations.py`          | Reusable interface animations           |
| `dialog_theme.py`        | Custom confirmation and message dialogs |
| `loading_screen.py`      | Post-login loading interface            |

### Stylesheets

The application uses separate QSS files for Light and Dark modes.

| Stylesheet             | Interface                       |
| ---------------------- | ------------------------------- |
| `styles.qss`           | Authentication                  |
| `dashboard.qss`        | Dashboard and shared components |
| `internships.qss`      | Internship directory            |
| `applications.qss`     | Application management          |
| `application_form.qss` | Application forms               |
| `profile.qss`          | Student profile                 |
| `loading_screen.qss`   | Loading screen                  |

Each stylesheet has a corresponding `_dark.qss` version.

---

## Installation

### Prerequisites

- Python 3.10 or later, compatible with PyQt6
- Git
- Windows desktop environment
- Visual Studio Code or another Python editor

### 1. Clone the Repository

```powershell
git clone https://github.com/louitopia/InternTrack.git
cd InternTrack
```

### 2. Create a Virtual Environment

```powershell
py -m venv .venv
```

### 3. Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. Run InternTrack

```powershell
python main.py
```

The application automatically creates its SQLite database on first launch.

### Alternative Installation

For users running Python through the Windows Python launcher without a virtual environment:

```powershell
py -m pip install -r requirements.txt
py main.py
```

If PowerShell prevents virtual environment activation, the application's virtual environment can also be used directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

---

## Using InternTrack

### Getting Started

1. Launch the application.
2. Register a student account using a university email address.
3. Create a password that satisfies the password requirements.
4. Log in with the registered credentials.
5. Access the student dashboard.

### Managing Applications

1. Navigate to the Internships page.
2. Browse or search for an internship.
3. Open the internship details.
4. Complete the application form.
5. Confirm the application record.
6. Manage saved records through My Applications.

### Managing Your Profile

1. Open the student profile dropdown.
2. Select My Profile or Edit Profile.
3. Update the available information.
4. Save and confirm the changes.

### Switching Themes

1. Open the student profile dropdown.
2. Select Switch to Dark Mode or Switch to Light Mode.
3. The selected theme is automatically saved.

---

## System Testing

Manual system testing was performed during development to verify the application's functionality.

| Test ID | Test Area                            | Status |
| ------- | ------------------------------------ | ------ |
| T01     | Student registration                 | Passed |
| T02     | Required field validation            | Passed |
| T03     | Duplicate account prevention         | Passed |
| T04     | University email validation          | Passed |
| T05     | Strict password validation           | Passed |
| T06     | Live password requirements checklist | Passed |
| T07     | Student authentication               | Passed |
| T08     | Invalid login handling               | Passed |
| T09     | Dashboard navigation                 | Passed |
| T10     | Application statistics               | Passed |
| T11     | Internship browsing                  | Passed |
| T12     | Internship searching                 | Passed |
| T13     | Application creation                 | Passed |
| T14     | Application retrieval                | Passed |
| T15     | Application editing                  | Passed |
| T16     | Application deletion                 | Passed |
| T17     | Duplicate application prevention     | Passed |
| T18     | Application filtering                | Passed |
| T19     | Student profile retrieval            | Passed |
| T20     | Student profile updates              | Passed |
| T21     | Database persistence                 | Passed |
| T22     | Student record isolation             | Passed |
| T23     | Light Mode                           | Passed |
| T24     | Dark Mode                            | Passed |
| T25     | Persistent theme preference          | Passed |
| T26     | Custom dialogs                       | Passed |
| T27     | Post-login loading screen            | Passed |
| T28     | UI animations                        | Passed |
| T29     | Logout confirmation                  | Passed |
| T30     | Application stability                | Passed |

These results reflect manual developer testing.

### Code Verification

Python syntax and installed dependencies can be checked using:

```powershell
py -m compileall -q .
py -m pip check
```

Optional static analysis using Ruff:

```powershell
py -m pip install ruff
py -m ruff check . --select F401,F811,F821,F841
```

### Database Integrity Check

The following command checks the SQLite database without modifying its records:

```powershell
py -c "import sqlite3; c=sqlite3.connect('file:interntrack.db?mode=ro', uri=True); print(c.execute('PRAGMA integrity_check').fetchall()); print(c.execute('PRAGMA foreign_key_check').fetchall()); c.close()"
```

---

## Development Journey

InternTrack was developed incrementally, starting with a console-based Python prototype before transitioning into a database-driven desktop application.

| Phase | Development Focus                  | Status      |
| ----- | ---------------------------------- | ----------- |
| 01    | Program planning and documentation | Completed   |
| 02    | Console-based prototype            | Completed   |
| 03    | Student account management         | Completed   |
| 04    | SQLite database integration        | Completed   |
| 05    | PyQt6 interface development        | Completed   |
| 06    | Internship directory               | Completed   |
| 07    | Application CRUD operations        | Completed   |
| 08    | Search and status filtering        | Completed   |
| 09    | Student profile management         | Completed   |
| 10    | Light and Dark modes               | Completed   |
| 11    | Interface refinements              | Completed   |
| 12    | UI animations                      | Completed   |
| 13    | Post-login loading screen          | Completed   |
| 14    | Custom dialogs                     | Completed   |
| 15    | Code cleanup and documentation     | Completed   |
| 16    | Enhanced password validation       | Completed   |
| 17    | System testing                     | Completed   |
| 18    | Final documentation                | In Progress |
| 19    | Version 1.0 release                | Pending     |

---

## Project Limitations

InternTrack currently focuses on the student subsystem.

- Internship listings are preset demonstration records, not verified live vacancies.
- Application records are stored locally.
- Applications are not transmitted to external companies.
- University email validation checks the address format, not email ownership.
- Company and HR account management are not implemented.
- Interview scheduling and document attachments are not implemented.
- Application status editing is not available in the current student interface.
- Password recovery and password changing are not implemented.

These features are outside the scope of the current academic version.

---

## Future Enhancements

Potential improvements beyond the current version include:

- Company and HR management subsystem
- Verified internship listings
- Application status management
- Interview scheduling
- Document attachment support
- Password recovery and password changing
- Application deadline reminders
- Application report exports
- Account management improvements

---

## Developer

**John Louie Bingil**

Bachelor of Science in Computer Science

College of Computing Education

University of Mindanao

[![GitHub](https://img.shields.io/badge/GitHub-louitopia-191B20?style=for-the-badge&logo=github&logoColor=F5C518)](https://github.com/louitopia)

---

## References

- [Python Documentation](https://docs.python.org/3/)
- [PyQt6 Documentation](https://www.riverbankcomputing.com/static/Docs/PyQt6/)
- [Qt Documentation](https://doc.qt.io/qt-6/)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
- [Git Documentation](https://git-scm.com/doc)
- [GitHub Documentation](https://docs.github.com/)
- [Ruff Documentation](https://docs.astral.sh/ruff/)

---

## Acknowledgments

- University of Mindanao
- College of Computing Education
- CS 26 instructors
- Python community
- Qt and PyQt6 community
- SQLite community

---

<div align="center">

<img src="assets/interntrack_logo.png" width="65" alt="InternTrack Logo">

**InternTrack**

Your internship journey, organized in one place.

Developed as an academic project · 2026

</div>
