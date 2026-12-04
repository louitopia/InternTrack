import sqlite3
import hashlib
import secrets
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "interntrack.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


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

        connection.commit()

    finally:
        connection.close()


def hash_password(password):
    salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        600000
    ).hex()

    return f"{salt}${password_hash}"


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

        cursor.execute(
            "SELECT id FROM students WHERE student_id = ?",
            (student_id,)
        )

        if cursor.fetchone():
            return False, "Student ID is already registered."

        cursor.execute(
            "SELECT id FROM students WHERE email = ?",
            (email,)
        )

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
        return False, "Student ID or email is already registered."

    except sqlite3.Error:
        connection.rollback()
        return False, "Unable to create account. Please try again."

    finally:
        connection.close()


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


if __name__ == "__main__":
    initialize_database()
    print("Database initialized successfully.")