import random
def get_numbers_ticket(min, max, quantity):
    """
    Генерує відсортований список унікальних випадкових чисел у заданому діапазоні.
    """
    if (
        type(min) is int 
        and type(max) is int 
        and type(quantity) is int 
        and min >= 1 
        and max <= 1000 
        and quantity >= 1 
        and min <= max
        and quantity <= (max - min + 1)
    ):
        random_numbers = random.sample(range(min, max + 1), quantity)
        random_numbers.sort()
        return random_numbers
    else:
        return [] 