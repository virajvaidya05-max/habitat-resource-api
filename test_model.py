import unittest
from model import calculate

class ModelTests(unittest.TestCase):
    def test_projection(self):
        result = calculate({'inventory_kg': 100, 'daily_use_kg': 10, 'recovery_fraction': 0.8, 'days': 30})
        self.assertEqual(result['remaining_kg'], 40)

    def test_invalid_recovery(self):
        with self.assertRaises(ValueError):
            calculate({'inventory_kg': 100, 'daily_use_kg': 10, 'recovery_fraction': 2, 'days': 30})

if __name__ == '__main__':
    unittest.main()
