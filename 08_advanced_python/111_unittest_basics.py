# Topic: Unit Testing with Unittest

import unittest
class TestMath(unittest.TestCase):
    def test_add(self):
        self.assertEqual(2 + 3, 5)

if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestMath)
    unittest.TextTestRunner(verbosity=0).run(suite)

# Logic:
# unittest.TestCase organizes automated assertions to verify code behavior.
