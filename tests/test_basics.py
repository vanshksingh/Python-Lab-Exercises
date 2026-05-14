import unittest
from basics.control_flow import fizzbuzz
from basics.number_utils import is_prime, fibonacci
from basics.string_utils import is_palindrome


class TestBasics(unittest.TestCase):
    def test_fizzbuzz(self):
        self.assertEqual(fizzbuzz(5), ['1', '2', 'Fizz', '4', 'Buzz'])

    def test_prime_and_fib(self):
        self.assertTrue(is_prime(13))
        self.assertFalse(is_prime(1))
        self.assertEqual(fibonacci(6), [0, 1, 1, 2, 3, 5])

    def test_palindrome(self):
        self.assertTrue(is_palindrome('Race car'))
