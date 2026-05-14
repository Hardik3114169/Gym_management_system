def validate_phone(phone):

    if len(phone) != 10:
        return False

    if not phone.isdigit():
        return False

    return True