def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    if len(numbers) == 0:
        return 0.0
    return sum(numbers) / len(numbers)

if __name__ == "__main__":
    print(calculate_average([1, 2, 3, 4, 5]))