"""
Player class for Steal or Share game.
Tracks player state, scoring, and choice history.
"""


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
    
    def __repr__(self) -> str:
        return f"Player(name={self.name}, score={self.score}, participation={self.participation_count})"


