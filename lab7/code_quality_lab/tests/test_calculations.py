import pytest

from calculations import analyze_values, calculate_average, count_positive, find_max


def test_average_positive_numbers():
    assert calculate_average([10, 20, 30]) == 20


def test_average_negative_and_positive():
    assert calculate_average([-10, 0, 10]) == 0


def test_average_single_value():
    assert calculate_average([5]) == 5


def test_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])


def test_find_max_positive_numbers():
    assert find_max([3, 7, 2]) == 7


def test_find_max_negative_numbers():
    assert find_max([-10, -5, -20]) == -5


def test_find_max_single_value():
    assert find_max([42]) == 42


def test_count_positive_mixed_numbers():
    assert count_positive([-1, 0, 1]) == 1


def test_count_positive_all_negative():
    assert count_positive([-3, -2, -1]) == 0


def test_count_positive_all_positive():
    assert count_positive([1, 2, 3]) == 3


def test_analyze_values_positive_numbers():
    assert analyze_values([10, 20, 30]) == (10, 30, 20)


def test_analyze_values_negative_numbers():
    assert analyze_values([-10, -5, -20]) == pytest.approx((-20, -5, -35 / 3))


def test_analyze_values_mixed_numbers():
    assert analyze_values([-5, 0, 5]) == (-5, 5, 0)


def test_analyze_values_single_value():
    assert analyze_values([7]) == (7, 7, 7)


def test_analyze_values_empty_list():
    with pytest.raises(ValueError):
        analyze_values([])
