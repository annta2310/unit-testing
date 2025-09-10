
"""
Unit Tests for BowlingGame Implementation

Test cases for the BowlingGame class.
"""

import unittest
from bowling_game import BowlingGame

class TestBowlingGame(unittest.TestCase):
    """Test suite for BowlingGame class"""
    
    def setUp(self):
        """Set up a new game before each test"""
        self.game = BowlingGame()
    
    def test_gutter_game(self):
        """Test a game with all zeros"""
        self._roll_many(20, 0)
        self.assertEqual(self.game.score(), 0)
    
    def test_all_ones(self):
        """Test a game with all ones"""
        self._roll_many(20, 1)
        self.assertEqual(self.game.score(), 20)
    
    def test_one_spare(self):
        """Test a game with one spare"""
        self.game.roll(5)
        self.game.roll(5)
        self.game.roll(3)
        self._roll_many(17, 0)
        self.assertEqual(self.game.score(), 16)
    
    def test_one_strike(self):
        """Test a game with one strike"""
        self.game.roll(10)
        self.game.roll(3)
        self.game.roll(4)
        self._roll_many(16, 0)
        self.assertEqual(self.game.score(), 24)
    
    def test_perfect_game(self):
        """Test a perfect game (all strikes)"""
        self._roll_many(12, 10)
        self.assertEqual(self.game.score(), 300)
    
    def test_all_spares(self):
        """Test a game with all spares"""
        self._roll_many(21, 5)
        self.assertEqual(self.game.score(), 150)
    
    def test_sample_game(self):
        """Test the sample game from requirements"""
        rolls = [10, 3, 6, 5, 5, 8, 1, 10, 10, 10, 9, 0, 7, 3, 10, 10, 8]
        for pins in rolls:
            self.game.roll(pins)
        self.assertEqual(self.game.score(), 190)
    
    def test_invalid_roll_negative(self):
        """Test that negative roll raises ValueError"""
        with self.assertRaises(ValueError):
            self.game.roll(-1)
    
    def test_invalid_roll_too_high(self):
        """Test that roll > 10 raises ValueError"""
        with self.assertRaises(ValueError):
            self.game.roll(11)
    
    def test_invalid_roll_string(self):
        """Test that non-integer roll raises ValueError"""
        with self.assertRaises(ValueError):
            self.game.roll("5")
    
    def test_tenth_frame_strike(self):
        """Test 10th frame with a strike"""
        self._roll_many(18, 0)
        self.game.roll(10)
        self.game.roll(5)
        self.game.roll(3)
        self.assertEqual(self.game.score(), 18)
    
    def test_tenth_frame_spare(self):
        """Test 10th frame with a spare"""
        self._roll_many(18, 0)
        self.game.roll(4)
        self.game.roll(6)
        self.game.roll(7)
        self.assertEqual(self.game.score(), 17)
    
    def test_tenth_frame_no_bonus(self):
        """Test 10th frame with no strike or spare"""
        self._roll_many(18, 0)
        self.game.roll(4)
        self.game.roll(3)
        self.assertEqual(self.game.score(), 7)
    
    def test_is_game_complete(self):
        """Test game completion detection"""
        self.assertFalse(self.game.is_game_complete())
        
        # Perfect game should be complete
        self._roll_many(12, 10)
        self.assertTrue(self.game.is_game_complete())
        
        # Reset and test incomplete game
        self.game = BowlingGame()
        self._roll_many(10, 0)
        self.assertFalse(self.game.is_game_complete())
    
    def _roll_many(self, n, pins):
        """Helper method to roll the same number of pins multiple times"""
        for _ in range(n):
            self.game.roll(pins)

if __name__ == '__main__':
    unittest.main()