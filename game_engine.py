"""
Game Engine for Steal or Share.
Manages game state, rounds, player selection, and scoring.
"""

import random
from typing import List, Tuple, Optional, Dict
from player import Player


class GameEngine:
    """Manages the core game logic and state."""
    
    # Steal/Share choice constants
    CHOICE_STEAL = "steal"
    CHOICE_SHARE = "share"
    
    # Outcome constants
    OUTCOME_BOTH_SHARED = "both_shared"
    OUTCOME_BOTH_STOLE = "both_stole"
    OUTCOME_STOLE_SUCCESSFULLY = "stole_successfully"
    OUTCOME_WAS_STOLEN_FROM = "was_stolen_from"
    
    @staticmethod
    def calculate_rounds_for_equal_participation(num_players: int, participations_per_player: int = 2) -> int:
        """
        Calculate the number of rounds needed to ensure each player plays the same number of times.
        
        With fair selection, this guarantees everyone will have equal participation.
        
        Args:
            num_players: Number of players in the game
            participations_per_player: Desired number of times each player should play (default: 2)
        
        Returns:
            Number of rounds needed
        """
        # Total participations needed: num_players * participations_per_player
        # With 2 players per round: rounds = (num_players * participations_per_player) / 2
        total_participations = num_players * participations_per_player
        rounds = total_participations // 2
        
        # Ensure we have at least 1 round
        return max(1, rounds)
    
    def __init__(self):
        """Initialize the game engine."""
        self.players: List[Player] = []
        self.num_rounds: int = 0
        self.current_round: int = 0
        self.round_history: List[Dict] = []
        self.current_players: Optional[Tuple[Player, Player]] = None
        self.current_pot: int = 0
        self.last_non_participants: List[Player] = []
        self.game_started: bool = False
    
    def start_game(self, player_names: List[str], num_rounds: int) -> None:
        """
        Initialize and start a new game.
        
        Args:
            player_names: List of player names (3-6 players)
            num_rounds: Total number of rounds to play
        """
        if len(player_names) < 3 or len(player_names) > 6:
            raise ValueError("Game requires 3-6 players")
        
        if num_rounds < 1:
            raise ValueError("Game must have at least 1 round")
        
        self.players = [Player(name) for name in player_names]
        self.num_rounds = num_rounds
        self.current_round = 0
        self.round_history = []
        self.current_players = None
        self.current_pot = 0
        self.last_non_participants = []
        self.game_started = True
    
    def select_players(self) -> Tuple[Player, Player]:
        """
        Select two players for the current round using the fair selection algorithm.
        Guarantees that players with the lowest participation count are selected,
        ensuring everyone ends up with roughly the same number of questions.
        
        Returns:
            Tuple of (player1, player2) selected for the round
        """
        if not self.game_started:
            raise RuntimeError("Game has not been started")
        
        # Find the minimum participation count among all players
        min_participation = min(p.participation_count for p in self.players)
        
        # Get all players with the minimum participation count
        # These are guaranteed to be selected to maintain fairness
        players_with_min_participation = [
            p for p in self.players 
            if p.participation_count == min_participation
        ]
        
        # If we have 2+ players with minimum participation, select from them
        if len(players_with_min_participation) >= 2:
            selected = random.sample(players_with_min_participation, 2)
            self.current_players = (selected[0], selected[1])
        else:
            # We have exactly 1 player with minimum participation
            # Guarantee that player is selected
            guaranteed = players_with_min_participation[0]
            
            # For the second player, prioritize others with minimum participation
            # If none exist, select from players with min_participation + 1
            remaining = [p for p in self.players if p != guaranteed]
            
            # Find players with participation count equal to min_participation or min_participation + 1
            candidates = [
                p for p in remaining 
                if p.participation_count <= min_participation + 1
            ]
            
            # If no candidates found (shouldn't happen), fall back to all remaining players
            if not candidates:
                candidates = remaining
            
            second = random.choice(candidates)
            self.current_players = (guaranteed, second)
        
        # Update participation tracking
        for player in self.current_players:
            player.participation_count += 1
            player.last_round_participated = self.current_round
        
        return self.current_players
    
    def calculate_pot(self, performance_score: float, max_score: float) -> int:
        """
        Calculate pot size based on mini-game performance.
        
        Formula: Base Pot (10) × (1 + Performance Multiplier × 2)
        Where Performance Multiplier = performance_score / max_score
        
        Args:
            performance_score: Actual score achieved in mini-game
            max_score: Maximum possible score in mini-game
        
        Returns:
            Pot size as integer
        """
        if max_score <= 0:
            return 10  # Minimum pot
        
        base_pot = 10
        performance_multiplier = min(performance_score / max_score, 1.0)  # Cap at 1.0
        final_pot = int(base_pot * (1 + performance_multiplier * 2))
        
        # Ensure pot is at least 10 and at most 30
        final_pot = max(10, min(30, final_pot))
        
        self.current_pot = final_pot
        return final_pot
    
    def resolve_choices(self, player1_choice: str, player2_choice: str) -> Dict[str, int]:
        """
        Resolve Steal/Share choices and determine point distribution.
        
        Args:
            player1_choice: Choice of first player ("steal" or "share")
            player2_choice: Choice of second player ("steal" or "share")
        
        Returns:
            Dictionary with point distribution: {"player1": points1, "player2": points2}
        """
        if not self.current_players:
            raise RuntimeError("No players selected for current round")
        
        player1, player2 = self.current_players
        pot = self.current_pot
        
        # Determine outcomes
        if player1_choice == self.CHOICE_SHARE and player2_choice == self.CHOICE_SHARE:
            # Both Share: split evenly
            points1 = pot // 2
            points2 = pot - points1  # Handle odd numbers
            outcome1 = self.OUTCOME_BOTH_SHARED
            outcome2 = self.OUTCOME_BOTH_SHARED
        
        elif player1_choice == self.CHOICE_STEAL and player2_choice == self.CHOICE_SHARE:
            # Player1 Steals, Player2 Shares
            points1 = pot
            points2 = 0
            outcome1 = self.OUTCOME_STOLE_SUCCESSFULLY
            outcome2 = self.OUTCOME_WAS_STOLEN_FROM
        
        elif player1_choice == self.CHOICE_SHARE and player2_choice == self.CHOICE_STEAL:
            # Player1 Shares, Player2 Steals
            points1 = 0
            points2 = pot
            outcome1 = self.OUTCOME_WAS_STOLEN_FROM
            outcome2 = self.OUTCOME_STOLE_SUCCESSFULLY
        
        else:  # Both Steal
            # Both Steal: both get 0
            points1 = 0
            points2 = 0
            outcome1 = self.OUTCOME_BOTH_STOLE
            outcome2 = self.OUTCOME_BOTH_STOLE
        
        # Award points
        player1.add_points(points1)
        player2.add_points(points2)
        
        # Record choices
        player1.record_choice(self.current_round, player1_choice, player2, outcome1)
        player2.record_choice(self.current_round, player2_choice, player1, outcome2)
        
        # Record round in history
        round_data = {
            "round": self.current_round,
            "players": (player1.name, player2.name),
            "pot": pot,
            "choices": (player1_choice, player2_choice),
            "points": (points1, points2),
            "outcomes": (outcome1, outcome2)
        }
        self.round_history.append(round_data)
        
        return {
            player1.name: points1,
            player2.name: points2
        }
    
    def next_round(self) -> bool:
        """
        Advance to the next round.
        
        Returns:
            True if there are more rounds, False if game is over
        """
        self.current_round += 1
        self.current_pot = 0
        return self.current_round < self.num_rounds
    
    def is_game_over(self) -> bool:
        """
        Check if the game has ended.
        
        Returns:
            True if game is over, False otherwise
        """
        return self.current_round >= self.num_rounds
    
    def get_leaderboard(self) -> List[Tuple[str, int]]:
        """
        Get current leaderboard sorted by score.
        
        Returns:
            List of (player_name, score) tuples, sorted by score (descending)
        """
        return sorted([(p.name, p.score) for p in self.players], key=lambda x: x[1], reverse=True)
    
    def get_winner(self) -> Optional[List[Player]]:
        """
        Get the winner(s) of the game. Returns list in case of ties.
        
        Returns:
            List of winning players, or None if game not over
        """
        if not self.is_game_over():
            return None
        
        leaderboard = self.get_leaderboard()
        if not leaderboard:
            return None
        
        top_score = leaderboard[0][1]
        winners = [p for p in self.players if p.score == top_score]
        return winners
    
    def get_spectators(self) -> List[Player]:
        """
        Get list of players who are not participating in current round.
        
        Returns:
            List of spectator players
        """
        if not self.current_players:
            return self.players.copy() if self.players else []
        
        return [p for p in self.players if p not in self.current_players]

