def calculate_average(numbers):
    if not numbers:
        raise ValueError("Список не должен быть пустым")
    return sum(numbers) / len(numbers)


def find_max(numbers):
    return max(numbers)


def count_positive(numbers):
    return sum(1 for number in numbers if number > 0)


def analyze_values(numbers):
    if not numbers:
        raise ValueError("Список не должен быть пустым")
    total = sum(numbers)
    minimum = min(numbers)
    maximum = max(numbers)
    average = total / len(numbers)
    return minimum, maximum, average
