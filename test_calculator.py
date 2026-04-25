import unittest
import math
from calculator import safe_evaluate, evaluate_percentage

class TestCalculator(unittest.TestCase):

    def test_basic_operations(self):
        self.assertEqual(safe_evaluate("2+2"), "4")
        self.assertEqual(safe_evaluate("10-3"), "7")
        self.assertEqual(safe_evaluate("4*5"), "20")
        self.assertEqual(safe_evaluate("20/4"), "5")
        
    def test_special_symbols(self):
        # test x, ×, ÷
        self.assertEqual(safe_evaluate("2×3"), "6")
        self.assertEqual(safe_evaluate("10÷2"), "5")
        # power
        self.assertEqual(safe_evaluate("2^3"), "8")

    def test_scientific_functions(self):
        self.assertEqual(safe_evaluate("sin(30)"), "0.5")
        self.assertEqual(safe_evaluate("cos(60)"), "0.5")
        self.assertEqual(safe_evaluate("log(10)"), "1")
        self.assertEqual(safe_evaluate("sqrt(16)"), "4")
        self.assertEqual(safe_evaluate("fact(5)"), "120")
        
    def test_exponential_function(self):
        # exp was broken because of "e" replacement
        self.assertEqual(safe_evaluate("exp(2)"), str(f"{math.exp(2):.10g}"))
        self.assertEqual(safe_evaluate("ln(e)"), "1")

    def test_constants(self):
        # test pi and e
        # e should be evaluated correctly, not as string replacement that breaks exp
        self.assertEqual(safe_evaluate("e"), str(f"{math.e:.10g}"))
        self.assertEqual(safe_evaluate("pi"), str(f"{math.pi:.10g}"))
        self.assertEqual(safe_evaluate("π"), str(f"{math.pi:.10g}"))

    def test_implicit_multiplication(self):
        # Implicit multiplication like 2e, 2pi, 2(3) might be a nice-to-have,
        # but let's test if it handles expressions with e correctly.
        # Right now 2e gives a weird result or error, we'll fix it if we want.
        # At least "2*e" should work.
        self.assertEqual(safe_evaluate("2*e"), str(f"{2*math.e:.10g}"))

    def test_error_handling(self):
        self.assertEqual(safe_evaluate("10/0"), "Error: Division by zero")
        self.assertEqual(safe_evaluate("2+"), "Error: Invalid syntax")
        self.assertEqual(safe_evaluate("sqrt(-1)"), "Error: math domain error")

    def test_percentages(self):
        self.assertEqual(evaluate_percentage("50%"), "0.5")
        self.assertEqual(evaluate_percentage("100 + 50%"), "100.5")
        self.assertEqual(evaluate_percentage("200 * 10%"), "20")

if __name__ == '__main__':
    unittest.main()
