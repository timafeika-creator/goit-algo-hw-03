from datetime import datetime, date

def get_days_from_today(date_string: str) -> int:
    """
    Обчислює кількість днів між заданою датою та сьогоднішньою датою.

    Args:
        date_string (str): Дата у форматі "YYYY-MM-DD".

    Returns:
        int: Кількість днів у вигляді цілого числа.
    """
    today = date.today()
    try:
        given_date = datetime.strptime(date_string, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError(
            "Неправильний формат дати. Будь ласка, використовуйте YYYY-MM-DD."
        )
    delta = given_date - today
    return delta.days 