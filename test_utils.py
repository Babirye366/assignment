# test_utils.py
import unittest
from unittest.mock import patch
from datetime import datetime
import utils

class TestUtils(unittest.TestCase):
    
    def setUp(self):
        # Mock datetime for deterministic testing
        self.mock_date = datetime(2024, 1, 1, 0, 0, 0)
    
    # 1. EXACT EQUALITY TESTS (toBe, toEqual, toStrictEqual equivalents)
    def test_sum_exact_equality_pass(self):
        """Tests assertEqual (like Jest's toBe)"""
        self.assertEqual(utils.sum_numbers(2, 2), 4)  
    
    def test_sum_exact_equality_fail(self):
        """Tests assertEqual failure"""
        with self.assertRaises(AssertionError):
            self.assertEqual(utils.sum_numbers(2, 2), 5)  
    
    @patch('utils.datetime')
    def test_create_user_dict_equality_pass(self, mock_datetime):
        """Tests assertDictEqual (like Jest's toEqual)"""
        mock_datetime.now.return_value = self.mock_date
        result = utils.create_user("Alice", 30)
        expected = {
            "name": "Alice",
            "age": 30,
            "created_at": self.mock_date
        }
        self.assertDictEqual(result, expected) 
    
    @patch('utils.datetime')
    def test_create_user_dict_equality_fail(self, mock_datetime):
        """Tests assertDictEqual failure"""
        mock_datetime.now.return_value = self.mock_date
        result = utils.create_user("Alice", 30)
        wrong_expected = {
            "name": "Bob",
            "age": 30,
            "created_at": self.mock_date
        }
        with self.assertRaises(AssertionError):
            self.assertDictEqual(result, wrong_expected)  
    
    def test_identity_equality_pass(self):
        """Tests assertIs (like Jest's toBe for identity)"""
        a = [1, 2, 3]
        b = a
        self.assertIs(a, b)  
    
    def test_identity_equality_fail(self):
        """Tests assertIs failure"""
        a = [1, 2, 3]
        b = [1, 2, 3]  # Different objects with same content
        with self.assertRaises(AssertionError):
            self.assertIs(a, b)  
    
    def test_list_equality_pass(self):
        """Tests assertListEqual"""
        users = [{"name": "Alice", "age": 25}]
        adults = utils.filter_adults(users)
        self.assertListEqual(adults, users)  
    
    # 2. NEGATION TESTS (like Jest's .not)
    def test_not_equal_pass(self):
        """Tests assertNotEqual (like Jest's .not.toBe)"""
        self.assertNotEqual(utils.sum_numbers(1, 1), 3)  
    
    def test_not_equal_fail(self):
        """Tests assertNotEqual failure"""
        with self.assertRaises(AssertionError):
            self.assertNotEqual(utils.sum_numbers(1, 1), 2)  
    
    def test_not_identity_pass(self):
        """Tests assertIsNot"""
        self.assertIsNot(None, 0)  # PASS - different objects
    
    def test_not_in_pass(self):
        """Tests assertNotIn (like Jest's .not.toContain)"""
        self.assertNotIn("z", "apple")  
    
    def test_not_in_fail(self):
        """Tests assertNotIn failure"""
        with self.assertRaises(AssertionError):
            self.assertNotIn("a", "apple")  # FAIL - 'a' is in 'apple'
    
    # 3. TRUTHINESS TESTS
    def test_is_none_pass(self):
        """Tests assertIsNone (like Jest's toBeNull)"""
        self.assertIsNone(None)  
    
    def test_is_none_fail(self):
        """Tests assertIsNone failure"""
        with self.assertRaises(AssertionError):
            self.assertIsNone("not null")  
    
    def test_is_not_none_pass(self):
        """Tests assertIsNotNone (like Jest's toBeDefined)"""
        user = utils.create_user("Alice", 25)
        self.assertIsNotNone(user)  
    
    def test_is_not_none_fail(self):
        """Tests assertIsNotNone failure"""
        with self.assertRaises(AssertionError):
            self.assertIsNotNone(None)  
    
    def test_true_pass(self):
        """Tests assertTrue (like Jest's toBeTruthy)"""
        self.assertTrue(utils.find_in_list([1, 2, 3], 2))  
    
    def test_true_fail(self):
        """Tests assertTrue failure"""
        with self.assertRaises(AssertionError):
            self.assertTrue(utils.find_in_list([1, 2, 3], 4))  
    
    def test_false_pass(self):
        """Tests assertFalse (like Jest's toBeFalsy)"""
        self.assertFalse(utils.find_in_list([1, 2, 3], 4))  
    
    def test_false_fail(self):
        """Tests assertFalse failure"""
        with self.assertRaises(AssertionError):
            self.assertFalse(utils.find_in_list([1, 2, 3], 2))  
    
    # 4. NUMBER MATCHERS
    def test_greater_than_pass(self):
        """Tests assertGreater (like Jest's toBeGreaterThan)"""
        self.assertGreater(utils.sum_numbers(2, 3), 4)  
    
    def test_greater_than_fail(self):
        """Tests assertGreater failure"""
        with self.assertRaises(AssertionError):
            self.assertGreater(utils.sum_numbers(2, 3), 6)  
    
    def test_greater_equal_pass(self):
        """Tests assertGreaterEqual"""
        self.assertGreaterEqual(utils.sum_numbers(2, 3), 5)  
    
    def test_less_than_pass(self):
        """Tests assertLess"""
        self.assertLess(utils.sum_numbers(1, 1), 3)  
    
    def test_less_equal_pass(self):
        """Tests assertLessEqual (like Jest's toBeLessThanOrEqual)"""
        self.assertLessEqual(utils.approximate_division(10, 2), 5)  
    
    def test_less_equal_fail(self):
        """Tests assertLessEqual failure"""
        with self.assertRaises(AssertionError):
            self.assertLessEqual(utils.approximate_division(10, 2), 4)  
    
    def test_almost_equal_pass(self):
        """Tests assertAlmostEqual (like Jest's toBeCloseTo)"""
        result = utils.approximate_division(0.3, 0.1)
        self.assertAlmostEqual(result, 3.0, places=5)  
    
    def test_almost_equal_fail(self):
        """Tests assertAlmostEqual failure"""
        result = utils.approximate_division(0.3, 0.1)
        with self.assertRaises(AssertionError):
            self.assertAlmostEqual(result, 4.0, places=5)  
    
    # 5. STRING MATCHERS
    @patch('utils.datetime')
    def test_regex_match_pass(self, mock_datetime):
        """Tests assertRegex (like Jest's toMatch)"""
        mock_datetime.now.return_value = self.mock_date
        user = utils.create_user("Alice", 25)
        self.assertRegex(user["name"], r"^A")  
    
    @patch('utils.datetime')
    def test_regex_match_fail(self, mock_datetime):
        """Tests assertRegex failure"""
        mock_datetime.now.return_value = self.mock_date
        user = utils.create_user("Alice", 25)
        with self.assertRaises(AssertionError):
            self.assertRegex(user["name"], r"^B")  
    
    @patch('utils.datetime')
    def test_regex_not_match_pass(self, mock_datetime):
        """Tests assertNotRegex (like Jest's .not.toMatch)"""
        mock_datetime.now.return_value = self.mock_date
        user = utils.create_user("Alice", 25)
        self.assertNotRegex(user["name"], r"Bob")  
    
    @patch('utils.datetime')
    def test_regex_not_match_fail(self, mock_datetime):
        """Tests assertNotRegex failure"""
        mock_datetime.now.return_value = self.mock_date
        user = utils.create_user("Alice", 25)
        with self.assertRaises(AssertionError):
            self.assertNotRegex(user["name"], r"Alice")  
    
    # 6. ARRAYS/ITERABLES MATCHERS
    def test_in_list_pass(self):
        """Tests assertIn (like Jest's toContain)"""
        users = [
            {"name": "Alice", "age": 25},
            {"name": "Bob", "age": 17},
            {"name": "Charlie", "age": 30}
        ]
        adults = utils.filter_adults(users)
        self.assertIn(users[0], adults)  
    
    def test_in_list_fail(self):
        """Tests assertIn failure"""
        users = [
            {"name": "Alice", "age": 25},
            {"name": "Bob", "age": 17},
            {"name": "Charlie", "age": 30}
        ]
        adults = utils.filter_adults(users)
        with self.assertRaises(AssertionError):
            self.assertIn(users[1], adults)  
    
    def test_in_set_pass(self):
        """Tests assertIn with Set"""
        number_set = {1, 2, 3, 4, 5}
        self.assertIn(3, number_set)  
    
    def test_not_in_list_pass(self):
        """Tests assertNotIn"""
        numbers = [1, 2, 3]
        self.assertNotIn(4, numbers)  
    
    def test_in_string_pass(self):
        """Tests assertIn with string"""
        self.assertIn("Alice", "Hello Alice")  
    
    # 7. EXCEPTION MATCHERS
    def test_raises_pass(self):
        """Tests assertRaises (like Jest's toThrow)"""
        with self.assertRaises(ValueError):
            utils.parse_json("")  
    
    def test_raises_with_none_pass(self):
        """Tests assertRaises with None input"""
        with self.assertRaises(ValueError):
            utils.parse_json(None)  
    
    def test_raises_with_invalid_json_pass(self):
        """Tests assertRaises with invalid JSON"""
        with self.assertRaises(ValueError):
            utils.parse_json("invalid json")  
    
    def test_raises_regex_pass(self):
        """Tests assertRaisesRegex (like Jest's toThrow with message)"""
        with self.assertRaisesRegex(ValueError, "No JSON string provided"):
            utils.parse_json("")  
    
    def test_raises_regex_fail(self):
        """Tests assertRaisesRegex failure"""
        with self.assertRaises(AssertionError):
            with self.assertRaisesRegex(ValueError, "Wrong message"):
                utils.parse_json("")  
    
    def test_no_exception_should_fail_raises(self):
        """Tests that assertRaises fails when no exception is raised"""
        with self.assertRaises(AssertionError):
            with self.assertRaises(ValueError):
                utils.parse_json('{"valid": "json"}')  
    
    def test_division_by_zero_raises(self):
        """Tests assertRaises with ZeroDivisionError"""
        with self.assertRaises(ZeroDivisionError):
            utils.approximate_division(10, 0)  


if __name__ == '__main__':
    unittest.main()