# InternTrack

InternTrack is a Python-based desktop application designed to help college students organize internship opportunities, manage application records, and monitor their On-the-Job Training (OJT) application progress.

The system is primarily intended for students of the College of Computing Education (CCE) at the University of Mindanao.

**Development Status:** Work in Progress

## 1. Features Implemented

### Student Registration and Authentication

- Student account registration
- University email format validation
- Student ID and email duplicate validation
- Password hashing and verification
- Student login authentication
- Password visibility toggle
- Logout confirmation
- Permanent student account storage

### Student Dashboard

- Personalized student information
- Dynamic student avatar initials
- University of Mindanao campus banner
- Application overview interface
- Upcoming interview interface
- Recent applications table
- Interactive navigation bar
- Student profile dropdown
- Consistent black, yellow, and ivory theme

### Internship Browsing and Searching

- Display preset internship opportunities
- Display company logos and information
- Search by company name
- Search by internship position
- Search by location
- Real-time search filtering
- Dynamic search results counter
- Clear search functionality
- No-results handling
- Internship details dialog

### Database Integration

- SQLite database initialization
- Permanent student account storage
- Parameterized SQL queries
- Duplicate record prevention
- Database error handling
- Password security using PBKDF2 hashing

## 2. Technologies Used

| Technology         | Purpose                             |
| ------------------ | ----------------------------------- |
| Python             | Main programming language           |
| PyQt6              | Graphical user interface            |
| QSS                | Interface styling and customization |
| SQLite             | Local database management           |
| SQL                | Database operations                 |
| Visual Studio Code | Development environment             |
| Git                | Version control                     |
| GitHub             | Source code hosting                 |

## 3. Project Structure

```text
InternTrack/
├── assets/
│   ├── company_logo/
│   │   ├── aquila.jpg
│   │   ├── cento.jpg
│   │   ├── ideahub.png
│   │   ├── ingenuity.jpg
│   │   ├── innocube.jpg
│   │   ├── intelemon.jpg
│   │   ├── inventiv.jpg
│   │   ├── lane_systems.jpg
│   │   ├── rag.jpg
│   │   └── segworks.jpg
│   ├── cce_logo.png
│   ├── chevron_down.svg
│   ├── profile_chevron.svg
│   └── um_logo.webp
├── main.py
├── login.py
├── register.py
├── dashboard.py
├── dashboard.qss
├── database.py
├── internships.py
├── internships_page.py
├── internships.qss
├── styles.qss
├── user.py
├── requirements.txt
├── README.md
└── .gitignore
```

### File Descriptions

| File                | Description                                                          |
| ------------------- | -------------------------------------------------------------------- |
| main.py             | Handles application initialization, navigation, and student sessions |
| login.py            | Handles student login and authentication                             |
| register.py         | Handles student account registration and validation                  |
| dashboard.py        | Contains the student dashboard and navigation interface              |
| dashboard.qss       | Defines dashboard styling                                            |
| database.py         | Handles SQLite operations and password security                      |
| internships.py      | Contains preset internship records                                   |
| internships_page.py | Handles internship browsing, searching, and details                  |
| internships.qss     | Defines internship page and dialog styling                           |
| styles.qss          | Defines login and registration styling                               |
| user.py             | Contains existing student management functions                       |
| requirements.txt    | Lists required Python dependencies                                   |
| .gitignore          | Excludes unnecessary and sensitive local files                       |

The SQLite database file is automatically generated when the application runs and is excluded from version control.

## 4. How to Run the Application

### Requirements

- Python 3
- PyQt6
- Git (for cloning the repository)

### Installation

1. Clone the repository.

```bash
git clone https://github.com/louitopia/InternTrack.git
```

2. Navigate to the project directory.

```bash
cd InternTrack
```

3. Install the required dependencies.

```bash
pip install -r requirements.txt
```

4. Run the application.

```bash
python main.py
```

### Getting Started

1. Create a student account using a university email address.
2. Log in using your registered credentials.
3. Access the student dashboard.
4. Navigate to the Internships page.
5. Browse and search internship opportunities.
6. Select View Details to display internship information.

Use a password created specifically for InternTrack rather than your actual university account password.

## 5. Supported Academic Programs

InternTrack is designed for the following College of Computing Education programs:

- Bachelor of Science in Computer Science
- Bachelor of Science in Information Technology
- Bachelor of Multimedia Arts
- Bachelor of Library and Information System
- Bachelor of Science in Entertainment and Multimedia Computing

## 6. Preset Companies

The system includes preset internship records associated with the following companies:

1. Inventiv
2. Ingenuity Software
3. Lane Systems
4. Cento Software Solutions
5. Innocube Technologies
6. Segworks Technologies
7. Intelemon
8. IdeaHub Solutions
9. RAG IT Solutions
10. Aquila Softwares

These records are intended for academic demonstration purposes and do not represent verified active internship vacancies.

## 7. Application Statuses

The system is designed to support the following application statuses:

| Status              | Description                     |
| ------------------- | ------------------------------- |
| Pending             | Application has been recorded   |
| Under Review        | Application is being reviewed   |
| Interview Scheduled | An interview has been scheduled |
| Accepted            | Application has been accepted   |
| Rejected            | Application has been rejected   |

Application status management will be integrated in a later development milestone.

## 8. Database Structure

InternTrack uses SQLite for local data storage.

| Table        | Description                                     | Status      |
| ------------ | ----------------------------------------------- | ----------- |
| students     | Stores student accounts and profile information | Implemented |
| applications | Stores internship application records           | Planned     |
| attachments  | Stores supporting document information          | Planned     |
| interviews   | Stores interview schedules                      | Planned     |

### Database Features

- Automatic database initialization
- Unique student IDs and email addresses
- Secure password hashing
- Parameterized queries
- Transaction handling
- Database exception handling

## 9. Development Progress

### Phase 1: Project Foundation

- [x] Project structure setup
- [x] Student subsystem refinement
- [x] Preset internship data
- [x] PyQt6 environment setup
- [x] GUI assets preparation

### Phase 2: Student Authentication

- [x] Login interface
- [x] Registration interface
- [x] Page navigation
- [x] SQLite database integration
- [x] Functional student registration
- [x] Student input validation
- [x] Duplicate account prevention
- [x] Password hashing
- [x] Login authentication
- [x] Logout functionality

### Phase 3: Student Dashboard

- [x] Dashboard graphical interface
- [x] University campus banner
- [x] Horizontal navigation bar
- [x] Student avatar and profile dropdown
- [x] Application overview interface
- [x] Upcoming interview interface
- [x] Recent applications table
- [x] Unified application color palette
- [ ] Dynamic application statistics
- [ ] Dynamic upcoming interview information
- [ ] Dynamic recent applications

### Phase 4: Internship Browsing

- [x] Internship browsing interface
- [x] Company logo integration
- [x] Preset internship cards
- [x] Internship search functionality
- [x] Dynamic search results counter
- [x] Clear search functionality
- [x] Internship details dialog

### Phase 5: Internship Application Form

- [ ] Application form interface
- [ ] Auto-filled student information
- [ ] Application database integration
- [ ] Supporting document attachments
- [ ] Application input validation
- [ ] Save application records
- [ ] Duplicate application prevention

### Phase 6: Application Management

- [ ] My Applications interface
- [ ] View application details
- [ ] Manually add application records
- [ ] Search applications
- [ ] Filter applications by status
- [ ] Edit applications
- [ ] Delete applications
- [ ] Update application statuses
- [ ] Manage supporting documents
- [ ] Interview scheduling

### Phase 7: Student Profile Management

- [ ] View student profile
- [ ] Edit student profile
- [ ] Update contact information
- [ ] Manage technical skills
- [ ] Change account password

### Phase 8: Final Development

- [ ] Complete dashboard database integration
- [ ] Improve interface responsiveness
- [ ] Improve input validation and error handling
- [ ] Conduct final functional testing
- [ ] Fix remaining bugs
- [ ] Complete system documentation
- [ ] Prepare final application release

## 10. Current Limitations

- The system uses a local SQLite database.
- Internship opportunities are based on preset records.
- University email validation checks the email format but does not verify email ownership.
- Application records are intended for local tracking rather than direct submission to companies.
- Application management and document attachments are still under development.
- Dashboard application statistics are not yet connected to application records.
- Student profile editing and password management are not yet available.

## 11. Project Objectives

InternTrack aims to:

1. Provide students with an organized internship management system.
2. Simplify the process of browsing internship opportunities.
3. Allow students to record and monitor internship applications.
4. Provide centralized management of internship documents.
5. Help students keep track of interview schedules.
6. Implement permanent data storage using SQLite.
7. Provide a consistent and user-friendly desktop interface.
8. Apply Object-Oriented Programming, database management, and graphical user interface development concepts.

## 12. Current Development Priorities

The next development milestone focuses on implementing the internship application form.

Upcoming tasks include:

- Develop the application form interface.
- Integrate registered student information.
- Implement application database tables.
- Add supporting document attachments.
- Implement application saving and validation.
- Prevent duplicate application records.

## 13. Project Status

InternTrack is currently under active development. Features are implemented incrementally and tracked through Git commits.

The current version provides student registration, login authentication, permanent account storage, a personalized dashboard, and internship browsing and searching.

Future development will focus on completing internship application management, document attachments, interview scheduling, profile management, and dynamic dashboard information.

## 14. Developer

**John Louie T. Bingil**

Bachelor of Science in Computer Science

College of Computing Education

University of Mindanao

Developed as an academic project for CS 26 - Software Development Fundamentals.

---

InternTrack © 2026
