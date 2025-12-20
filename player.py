"""
Player class for Steal or Share game.
Tracks player state, scoring, and choice history.
"""

from typing import List, Optional, Dict
from powers import Power


class Player:
    """Represents a player in the game."""
    
    def __init__(self, name: str):
        """
        Initialize a new player.
        
        Args:
            name: Player's name/identifier
        """
        self.name = name
        self.score = 0
        self.choice_history = []  # List of tuples: (round_num, choice, opponent, outcome)
        self.participation_count = 0
        self.last_round_participated = -1
        self.powers: List[Power] = []  # List of permanent powers
        self.power_usage_history: Dict[str, int] = {}  # Track power usage (for once-per-game powers)
    
    def add_points(self, points: int) -> None:
        """
        Add points to player's score.
        
        Args:
            points: Points to add (can be 0)
        """
        self.score += points
    
    def record_choice(self, round_num: int, choice: str, opponent: 'Player', outcome: str) -> None:
        """
        Record a Steal/Share choice and its outcome.
        
        Args:
            round_num: Round number
            choice: "steal" or "share"
            opponent: The other player in the round
            outcome: Description of outcome (e.g., "both_shared", "stolen_from", etc.)
        """
        self.choice_history.append((round_num, choice, opponent.name, outcome))
    
    def get_share_rate(self) -> float:
        """
        Calculate the percentage of times this player chose Share.
        
        Returns:
            Share rate as a float between 0.0 and 1.0, or 0.0 if no choices made
        """
        if not self.choice_history:
            return 0.0
        
        share_count = sum(1 for _, choice, _, _ in self.choice_history if choice == "share")
        return share_count / len(self.choice_history)
    
    def get_steal_success_rate(self) -> float:
        """
        Calculate the percentage of successful Steals (when opponent Shared).
        
        Returns:
            Success rate as a float between 0.0 and 1.0, or 0.0 if no steals made
        """
        steals = [(choice, outcome) for _, choice, _, outcome in self.choice_history if choice == "steal"]
        if not steals:
            return 0.0
        
        successful_steals = sum(1 for _, outcome in steals if outcome == "stole_successfully")
        return successful_steals / len(steals)
    
    def add_power(self, power: Power) -> None:
        """
        Add a power to the player's collection.
        
        Args:
            power: Power instance to add
        """
        self.powers.append(power)
    
    def get_power(self, power_id: str) -> Optional[Power]:
        """
        Get a power by its ID.
        
        Args:
            power_id: ID of the power to retrieve
            
        Returns:
            Power instance if found, None otherwise
        """
        for power in self.powers:
            if power.id == power_id:
                return power
        return None
    
    def can_use_power(self, power_id: str, context: Optional[Dict] = None) -> bool:
        """
        Check if a power can be used.
        
        Args:
            power_id: ID of the power to check
            context: Optional context dictionary
            
        Returns:
            True if power exists and can be used, False otherwise
        """
        power = self.get_power(power_id)
        if not power:
            return False
        return power.can_use(context)
    
    def use_power(self, power_id: str) -> None:
        """
        Mark a power as used (for limited-use powers).
        
        Args:
            power_id: ID of the power to mark as used
        """
        if power_id not in self.power_usage_history:
            self.power_usage_history[power_id] = 0
        self.power_usage_history[power_id] += 1
    
    def __repr__(self) -> str:
        return f"Player(name={self.name}, score={self.score}, participation={self.participation_count}, powers={len(self.powers)})"


