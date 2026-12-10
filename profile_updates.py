import sqlite3
import re

from database import get_connection


PROGRAMS = [
    "Bachelor of Science in Computer Science",
    "Bachelor of Science in Information Technology",
    "Bachelor of Multimedia Arts",
    "Bachelor of Library and Information System",
    "Bachelor of Science in Entertainment and Multimedia Computing"
]

YEAR_LEVELS = [
    "First Year",
    "Second Year",
    "Third Year",
    "Fourth Year",
    "Fifth Year"
]


# VALIDATE AND UPDATE PROFILE
def update_student_profile(
    student_id,
    first_name,
    last_name,
    program,
    year_level,
    contact_number,
    technical_skills,
    about_me
):
    first_name = first_name.strip()
    last_name = last_name.strip()
    contact_number = contact_number.strip()
    technical_skills = technical_skills.strip()
    about_me = about_me.strip()

    # CHECK REQUIRED INFORMATION
    if not first_name or not last_name:
        return False, "First name and last name are required."

    # CHECK INPUT LENGTH
    if len(first_name) > 80 or len(last_name) > 80:
        return False, "Names cannot exceed 80 characters."

    if program not in PROGRAMS:
        return False, "Please select a valid academic program."

    if year_level not in YEAR_LEVELS:
        return False, "Please select a valid year level."

    if contact_number:
        normalized = re.sub(
            r"[\s()-]",
            "",
            contact_number
        )

        if not re.fullmatch(
            r"\+?[0-9]{7,15}",
            normalized
        ):
            return False, "Please enter a valid contact number."

    # CHECK INPUT LENGTH
    if len(technical_skills) > 1000:
        return False, "Technical skills cannot exceed 1000 characters."

    if len(about_me) > 2000:
        return False, "About Me cannot exceed 2000 characters."

    connection = None

    # HANDLE POSSIBLE ERRORS
    try:
        # CONNECT TO DATABASE
        connection = get_connection()

        # EXECUTE DATABASE QUERY
        cursor = connection.execute("""
            UPDATE students
            SET
                first_name = ?,
                last_name = ?,
                program = ?,
                year_level = ?,
                contact_number = ?,
                technical_skills = ?,
                about_me = ?
            WHERE id = ?
        """, (
            first_name,
            last_name,
            program,
            year_level,
            contact_number,
            technical_skills,
            about_me,
            student_id
        ))

        if cursor.rowcount == 0:
            # ROLL BACK DATABASE CHANGES
            connection.rollback()

            return False, "Student account could not be found."

        # SAVE DATABASE CHANGES
        connection.commit()

        return True, "Your profile has been updated successfully!"

    # HANDLE EXCEPTION
    except sqlite3.IntegrityError:
        if connection is not None:
            # ROLL BACK DATABASE CHANGES
            connection.rollback()

        return False, "The profile contains invalid information."

    # HANDLE EXCEPTION
    except sqlite3.Error:
        if connection is not None:
            # ROLL BACK DATABASE CHANGES
            connection.rollback()

        return False, "Unable to update your profile. Please try again."

    finally:
        if connection is not None:
            # CLOSE DATABASE CONNECTION
            connection.close()