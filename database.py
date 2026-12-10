import sqlite3
import hashlib
import secrets
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "interntrack.db"


# CONNECT TO DATABASE
def get_connection():
    connection = sqlite3.connect(DB_PATH)

    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# CREATE DATABASE TABLES
def initialize_database():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                student_id TEXT NOT NULL UNIQUE,
                email TEXT NOT NULL COLLATE NOCASE UNIQUE,
                program TEXT NOT NULL,
                year_level TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                contact_number TEXT DEFAULT '',
                technical_skills TEXT DEFAULT '',
                about_me TEXT DEFAULT '',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                internship_id INTEGER,
                company TEXT NOT NULL,
                position TEXT NOT NULL,
                location TEXT NOT NULL,
                application_date TEXT NOT NULL,
                contact_number TEXT DEFAULT '',
                arrangement TEXT NOT NULL CHECK (
                    arrangement IN (
                        'On-site',
                        'Hybrid',
                        'Remote'
                    )
                ),
                technical_skills TEXT DEFAULT '',
                notes TEXT DEFAULT '',
                status TEXT NOT NULL DEFAULT 'Pending'
                    CHECK (
                        status IN (
                            'Pending',
                            'Under Review',
                            'Interview Scheduled',
                            'Accepted',
                            'Rejected'
                        )
                    ),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (student_id)
                    REFERENCES students(id)
                    ON DELETE CASCADE
            )
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_applications_student_id
            ON applications(student_id)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_applications_status
            ON applications(student_id, status)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_applications_internship
            ON applications(student_id, internship_id)
        """)

        cursor.execute("""
            CREATE TRIGGER IF NOT EXISTS
            prevent_duplicate_application
            BEFORE INSERT ON applications
            FOR EACH ROW
            WHEN NEW.internship_id IS NOT NULL
            AND EXISTS (
                SELECT 1
                FROM applications
                WHERE student_id = NEW.student_id
                AND internship_id = NEW.internship_id
            )
            BEGIN
                SELECT RAISE(
                    ABORT,
                    'Duplicate internship application'
                );
            END
        """)

        cursor.execute("""
            CREATE TRIGGER IF NOT EXISTS
            prevent_duplicate_application_update
            BEFORE UPDATE OF student_id, internship_id
            ON applications
            FOR EACH ROW
            WHEN NEW.internship_id IS NOT NULL
            AND EXISTS (
                SELECT 1
                FROM applications
                WHERE student_id = NEW.student_id
                AND internship_id = NEW.internship_id
                AND id != OLD.id
            )
            BEGIN
                SELECT RAISE(
                    ABORT,
                    'Duplicate internship application'
                );
            END
        """)

        cursor.execute("""
            CREATE TRIGGER IF NOT EXISTS
            update_application_timestamp
            AFTER UPDATE OF
                company,
                position,
                location,
                application_date,
                contact_number,
                arrangement,
                technical_skills,
                notes,
                status
            ON applications
            FOR EACH ROW
            BEGIN
                UPDATE applications
                SET updated_at = CURRENT_TIMESTAMP
                WHERE id = NEW.id;
            END
        """)

        connection.commit()

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


# HASH PASSWORD
def hash_password(password):
    salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        600000
    ).hex()

    return f"{salt}${password_hash}"


# VERIFY PASSWORD
def verify_password(password, stored_hash):
    try:
        salt, saved_hash = stored_hash.split("$", 1)

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            bytes.fromhex(salt),
            600000
        ).hex()

        return secrets.compare_digest(
            password_hash,
            saved_hash
        )

    except ValueError:
        return False


# REGISTER STUDENT ACCOUNT
def create_student(
    first_name,
    last_name,
    student_id,
    email,
    program,
    year_level,
    password
):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id FROM students
            WHERE student_id = ?
        """, (student_id,))

        if cursor.fetchone():
            return False, "Student ID is already registered."

        cursor.execute("""
            SELECT id FROM students
            WHERE email = ?
        """, (email,))

        if cursor.fetchone():
            return False, "Email is already registered."

        password_hash = hash_password(password)

        cursor.execute("""
            INSERT INTO students (
                first_name,
                last_name,
                student_id,
                email,
                program,
                year_level,
                password_hash
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            first_name,
            last_name,
            student_id,
            email,
            program,
            year_level,
            password_hash
        ))

        connection.commit()

        return True, "Account created successfully!"

    except sqlite3.IntegrityError:
        connection.rollback()

        return False, (
            "Student ID or email is already registered."
        )

    except sqlite3.Error:
        connection.rollback()

        return False, (
            "Unable to create account. Please try again."
        )

    finally:
        connection.close()


# VALIDATE LOGIN CREDENTIALS
def authenticate_student(email, password):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM students
            WHERE email = ?
        """, (email.strip().lower(),))

        student = cursor.fetchone()

        if student is None:
            return None

        if not verify_password(
            password,
            student["password_hash"]
        ):
            return None

        student_data = dict(student)

        student_data.pop("password_hash")

        return student_data

    finally:
        connection.close()


# CHECK DUPLICATE APPLICATIONS
def application_exists(student_id, internship_id):
    if internship_id is None:
        return False

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id
            FROM applications
            WHERE student_id = ?
            AND internship_id = ?
            LIMIT 1
        """, (
            student_id,
            internship_id
        ))

        return cursor.fetchone() is not None

    finally:
        connection.close()


# SAVE INTERNSHIP APPLICATION
def create_application(
    student_id,
    internship_id,
    company,
    position,
    location,
    application_date,
    contact_number,
    arrangement,
    technical_skills,
    notes
):
    connection = None

    try:
        connection = get_connection()

        cursor = connection.cursor()

        cursor.execute("""
            SELECT id FROM students
            WHERE id = ?
        """, (student_id,))

        if cursor.fetchone() is None:
            return False, "Student account could not be found."

        if internship_id is not None:
            cursor.execute("""
                SELECT id
                FROM applications
                WHERE student_id = ?
                AND internship_id = ?
                LIMIT 1
            """, (
                student_id,
                internship_id
            ))

            if cursor.fetchone() is not None:
                return False, (
                    "You have already recorded an application "
                    "for this internship."
                )

        cursor.execute("""
            INSERT INTO applications (
                student_id,
                internship_id,
                company,
                position,
                location,
                application_date,
                contact_number,
                arrangement,
                technical_skills,
                notes,
                status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            student_id,
            internship_id,
            company,
            position,
            location,
            application_date,
            contact_number,
            arrangement,
            technical_skills,
            notes,
            "Pending"
        ))

        connection.commit()

        return True, "Application saved successfully!"

    except sqlite3.IntegrityError as error:
        if connection is not None:
            connection.rollback()

        if "Duplicate internship application" in str(error):
            return False, (
                "You have already recorded an application "
                "for this internship."
            )

        return False, (
            "The application contains invalid information."
        )

    except sqlite3.Error:
        if connection is not None:
            connection.rollback()

        return False, (
            "Unable to save application. Please try again."
        )

    finally:
        if connection is not None:
            connection.close()


if __name__ == "__main__":
    initialize_database()

    print("Database initialized successfully.")