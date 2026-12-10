import sqlite3
import re

from datetime import date
from database import get_connection


# UPDATE APPLICATION RECORD
def update_application(
    application_id,
    student_id,
    application_date,
    contact_number,
    arrangement,
    technical_skills,
    notes
):
    if arrangement not in (
        "On-site",
        "Hybrid",
        "Remote"
    ):
        return False, "Invalid work arrangement."

    # HANDLE POSSIBLE ERRORS
    try:
        selected_date = date.fromisoformat(
            application_date
        )

        if selected_date > date.today():
            return False, (
                "Application date cannot be in the future."
            )

    # HANDLE EXCEPTION
    except (ValueError, TypeError):
        return False, "Invalid application date."

    contact_number = contact_number.strip()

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
            return False, "Invalid contact number."

    connection = None

    # HANDLE POSSIBLE ERRORS
    try:
        # CONNECT TO DATABASE
        connection = get_connection()

        # EXECUTE DATABASE QUERY
        cursor = connection.execute("""
            UPDATE applications
            SET
                application_date = ?,
                contact_number = ?,
                arrangement = ?,
                technical_skills = ?,
                notes = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            AND student_id = ?
        """, (
            application_date,
            contact_number,
            arrangement,
            technical_skills.strip(),
            notes.strip(),
            application_id,
            student_id
        ))

        if cursor.rowcount == 0:
            # ROLL BACK DATABASE CHANGES
            connection.rollback()

            return False, (
                "Application could not be found "
                "under your student account."
            )

        # SAVE DATABASE CHANGES
        connection.commit()

        return True, "Application updated successfully!"

    # HANDLE EXCEPTION
    except sqlite3.IntegrityError:
        if connection is not None:
            # ROLL BACK DATABASE CHANGES
            connection.rollback()

        return False, (
            "The application contains invalid information."
        )

    # HANDLE EXCEPTION
    except sqlite3.Error:
        if connection is not None:
            # ROLL BACK DATABASE CHANGES
            connection.rollback()

        return False, (
            "Unable to update the application. Please try again."
        )

    finally:
        if connection is not None:
            # CLOSE DATABASE CONNECTION
            connection.close()


# DELETE APPLICATION RECORD
def delete_application(application_id, student_id):
    connection = None

    # HANDLE POSSIBLE ERRORS
    try:
        # CONNECT TO DATABASE
        connection = get_connection()

        # EXECUTE DATABASE QUERY
        cursor = connection.execute("""
            DELETE FROM applications
            WHERE id = ?
            AND student_id = ?
        """, (
            application_id,
            student_id
        ))

        if cursor.rowcount == 0:
            # ROLL BACK DATABASE CHANGES
            connection.rollback()

            return False, (
                "Application could not be found "
                "under your student account."
            )

        # SAVE DATABASE CHANGES
        connection.commit()

        return True, "Application deleted successfully!"

    # HANDLE EXCEPTION
    except sqlite3.IntegrityError:
        if connection is not None:
            # ROLL BACK DATABASE CHANGES
            connection.rollback()

        return False, (
            "This application has related records "
            "that prevent it from being deleted."
        )

    # HANDLE EXCEPTION
    except sqlite3.Error:
        if connection is not None:
            # ROLL BACK DATABASE CHANGES
            connection.rollback()

        return False, (
            "Unable to delete the application. Please try again."
        )

    finally:
        if connection is not None:
            # CLOSE DATABASE CONNECTION
            connection.close()