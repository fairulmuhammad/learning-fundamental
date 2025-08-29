from math_utils import is_prime


def test_is_prime_true():
    assert is_prime(2)
    assert is_prime(3)
    assert is_prime(13)


def test_is_prime_false():
    assert not is_prime(0)
    assert not is_prime(1)
    assert not is_prime(100)
