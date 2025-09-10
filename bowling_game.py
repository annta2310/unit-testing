"""
Bowling Game Implementation

A module for calculating ten-pin bowling game scores according to standard rules.

Classes:
    BowlingGame: Main class for tracking rolls and calculating scores
"""

class BowlingGame:
    """A class to represent a bowling game and calculate scores."""
    
    def __init__(self):
        """Initialize a new bowling game."""
        self.rolls = []
        self.current_roll = 0
    
    def roll(self, pins):
        """
        Record a roll in the game.
        
        Args:
            pins (int): Number of pins knocked down (0-10)
            
        Raises:
            ValueError: If pins is not between 0 and 10
        """
        if not isinstance(pins, int) or pins < 0 or pins > 10:
            raise ValueError("Pins must be an integer between 0 and 10")
        
        self.rolls.append(pins)
        self.current_roll += 1
    
    def score(self):
        """Calculate and return the total game score."""
        if len(self.rolls) == 0:
            return 0
            
        score = 0
        frame_index = 0
        
        # Calculate score for frames 1-9
        for frame in range(9):
            if frame_index >= len(self.rolls):
                break
                
            if self._is_strike(frame_index):
                score += 10 + self._strike_bonus(frame_index)
                frame_index += 1
            elif self._is_spare(frame_index):
                score += 10 + self._spare_bonus(frame_index)
                frame_index += 2
            else:
                score += self._frame_points(frame_index)
                frame_index += 2
        
        # Calculate score for 10th frame
        score += self._tenth_frame_score(frame_index)
        
        return score
    
    def _is_strike(self, frame_index):
        """Check if the roll at frame_index is a strike."""
        return (frame_index < len(self.rolls) and 
                self.rolls[frame_index] == 10)
    
    def _is_spare(self, frame_index):
        """Check if the rolls at frame_index form a spare."""
        return (frame_index + 1 < len(self.rolls) and 
                self.rolls[frame_index] + self.rolls[frame_index + 1] == 10)
    
    def _strike_bonus(self, frame_index):
        """Calculate bonus points for a strike."""
        if frame_index + 2 >= len(self.rolls):
            return 0
        return self.rolls[frame_index + 1] + self.rolls[frame_index + 2]
    
    def _spare_bonus(self, frame_index):
        """Calculate bonus points for a spare."""
        if frame_index + 2 >= len(self.rolls):
            return 0
        return self.rolls[frame_index + 2]
    
    def _frame_points(self, frame_index):
        """Calculate points for a regular frame."""
        if frame_index + 1 >= len(self.rolls):
            return self.rolls[frame_index] if frame_index < len(self.rolls) else 0
        return self.rolls[frame_index] + self.rolls[frame_index + 1]
    
    def _tenth_frame_score(self, frame_index):
        """Calculate score for the 10th frame."""
        if frame_index >= len(self.rolls):
            return 0
            
        tenth_frame_score = 0
        for i in range(frame_index, min(frame_index + 3, len(self.rolls))):
            tenth_frame_score += self.rolls[i]
            
        return tenth_frame_score
    
    def is_game_complete(self):
        """Check if the game is complete."""
        if len(self.rolls) == 0:
            return False

        frame_index = 0

        # Process frames 1-9
        for frame in range(9):
            if frame_index >= len(self.rolls):
                return False

            if self.rolls[frame_index] == 10:
                frame_index += 1
            else:
                if frame_index + 1 >= len(self.rolls):
                    return False
                frame_index += 2

        # Check 10th frame completion
        if frame_index >= len(self.rolls):
            return False

        if self.rolls[frame_index] == 10:
            return len(self.rolls) >= frame_index + 3
        elif (
            frame_index + 1 < len(self.rolls)
            and self.rolls[frame_index] + self.rolls[frame_index + 1] == 10
        ):
            return len(self.rolls) >= frame_index + 3
        else:
            return len(self.rolls) >= frame_index + 2