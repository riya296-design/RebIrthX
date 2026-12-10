def validate_donor(name, age):
    if not name or not name.strip():
        return False

    if not isinstance(age, int) or age <= 0:
        return False

    return True