def validate_donor(name, age):
    return bool(name.strip()) and isinstance(age, int) and age > 0