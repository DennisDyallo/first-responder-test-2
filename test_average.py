from average import calculate_average

def test_average_basic():
    assert calculate_average([1, 2, 3]) == 2.0

def test_average_single():
    assert calculate_average([5]) == 5.0

def test_average_empty():
    assert calculate_average([]) == 0.0
