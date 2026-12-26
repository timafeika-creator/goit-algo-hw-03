import re

def normalize_phone(phone_number):
    """
    Нормалізує телефонний номер до міжнаролного формату України.
    """
    phone_number = re.sub(r"(?!^)\+|[^\d+]", "", phone_number)
    if phone_number.startswith("+380"):
        return phone_number
    elif phone_number.startswith("380"):
        return f"+380{phone_number[3:]}"
    elif phone_number.startswith("0"):
        return f"+380{phone_number[1:]}"
    else:
        return f"+380{phone_number}"