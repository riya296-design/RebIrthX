def validate_donor(name, age):
    return (
        isinstance(name, str)
        and bool(name.strip())
        and isinstance(age, int)
        and age > 0
    )