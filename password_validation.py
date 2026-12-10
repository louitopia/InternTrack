import re

# PASSWORD REQUIREMENTS
PASSWORD_RULES = (
    "8–20 characters",
    "At least one uppercase letter (A-Z)",
    "At least one lowercase letter (a-z)",
    "At least one number (0-9)",
    "At least one special character (!@#$%^&*)",
    "No spaces or unsupported characters"
)


# CHECK PASSWORD REQUIREMENTS
def password_checks(password):
    return (
        8 <= len(password) <= 20,
        bool(re.search(r"[A-Z]", password)),
        bool(re.search(r"[a-z]", password)),
        bool(re.search(r"[0-9]", password)),
        bool(re.search(r"[!@#$%^&*]", password)),
        bool(re.fullmatch(r"[A-Za-z0-9!@#$%^&*]+", password))
    )


# VALIDATE PASSWORD
def validate_password(password):
    return all(password_checks(password))


# DISPLAY UNMET REQUIREMENTS
def password_error(password):
    missing = [
        rule
        for rule, valid in zip(
            PASSWORD_RULES,
            password_checks(password)
        )
        if not valid
    ]

    return (
        "Please meet the following password requirements:\n\n"
        + "\n".join(missing)
    )