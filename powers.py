"""
Power system for Steal or Share game.
Defines all available powers and their effects.
"""

from abc import ABC, abstractmethod
from typing import Dict, Optional, Any, List
import random


class Power(ABC):
    """Base class for all powers."""
    
    def __init__(self, power_id: str, name: str, description: str, tier: int):
        """
        Initialize a power.
        
        Args:
            power_id: Unique identifier for the power
            name: Display name
            description: Power description
            tier: Power tier (1-4)
        """
        self.id = power_id
        self.name = name
        self.description = description
        self.tier = tier
        self.used_this_round = False
        self.used_this_game = False
    
    def can_use(self, context: Optional[Dict[str, Any]] = None) -> bool:
        """
        Check if this power can be used.
        
        Args:
            context: Optional context dictionary with game state
            
        Returns:
            True if power can be used, False otherwise
        """
        # Override in subclasses for specific conditions
        return True
    
    @abstractmethod
    def activate(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Activate the power's effect.
        
        Args:
            context: Dictionary with game state including:
                - player: Player using the power
                - opponent: Opponent player
                - choice: Player's choice ("steal" or "share")
                - opponent_choice: Opponent's choice
                - pot: Current pot size
                - points: Current point distribution dict
                - round_num: Current round number
                
        Returns:
            Modified context dictionary with power effects applied
        """
        pass
    
    def __repr__(self) -> str:
        return f"Power(id={self.id}, name={self.name}, tier={self.tier})"


# Tier 1: Core Strategic Powers

class PotProtectorPower(Power):
    """If you Share and opponent Steals, you get 25% of pot instead of 0."""
    
    def __init__(self):
        super().__init__(
            "pot_protector",
            "Pot Protector",
            "If you Share and opponent Steals, you get 25% of pot instead of 0",
            1
        )
    
    def activate(self, context: Dict[str, Any]) -> Dict[str, Any]:
        player = context.get("player")
        opponent = context.get("opponent")
        choice = context.get("choice")
        opponent_choice = context.get("opponent_choice")
        pot = context.get("pot", 0)
        points = context.get("points", {})
        
        if choice == "share" and opponent_choice == "steal":
            # Player shared but was stolen from - give them 25% instead of 0
            protected_points = max(1, pot // 4)  # At least 1 point
            points[player.name] = protected_points
            context["power_effects"].append(f"{player.name}'s Pot Protector activated! Got {protected_points} points instead of 0.")
        
        return context


class MindReaderPower(Power):
    """See opponent's choice 3 seconds before reveal (once per round)."""
    
    def __init__(self):
        super().__init__(
            "mind_reader",
            "Mind Reader",
            "See opponent's choice 3 seconds before reveal (once per round)",
            1
        )
        self.used_this_round = False
    
    def can_use(self, context: Optional[Dict[str, Any]] = None) -> bool:
        return not self.used_this_round
    
    def activate(self, context: Dict[str, Any]) -> Dict[str, Any]:
        # This power is handled in the UI, not here
        # It just marks that it can be used
        self.used_this_round = True
        context["mind_reader_active"] = True
        return context


class PointMultiplierPower(Power):
    """Earn 1.5x points from all successful outcomes (rounds up)."""
    
    def __init__(self):
        super().__init__(
            "point_multiplier",
            "Point Multiplier",
            "Earn 1.5x points from all successful outcomes (rounds up)",
            1
        )
    
    def activate(self, context: Dict[str, Any]) -> Dict[str, Any]:
        player = context.get("player")
        points = context.get("points", {})
        
        if player.name in points and points[player.name] > 0:
            original_points = points[player.name]
            multiplied_points = int((original_points * 1.5) + 0.5)  # Round up
            points[player.name] = multiplied_points
            bonus = multiplied_points - original_points
            context["power_effects"].append(f"{player.name}'s Point Multiplier: +{bonus} bonus points!")
        
        return context


class ShieldPower(Power):
    """First time opponent tries to Steal from you, it fails (they get 0, you get 50%)."""
    
    def __init__(self):
        super().__init__(
            "shield",
            "Shield",
            "First time opponent tries to Steal from you, it fails (they get 0, you get 50%)",
            1
        )
        self.used_this_game = False
    
    def can_use(self, context: Optional[Dict[str, Any]] = None) -> bool:
        return not self.used_this_game
    
    def activate(self, context: Dict[str, Any]) -> Dict[str, Any]:
        player = context.get("player")
        opponent = context.get("opponent")
        choice = context.get("choice")
        opponent_choice = context.get("opponent_choice")
        pot = context.get("pot", 0)
        points = context.get("points", {})
        
        if choice == "share" and opponent_choice == "steal" and not self.used_this_game:
            # Shield activates - opponent's steal fails
            points[player.name] = pot // 2
            points[opponent.name] = 0
            self.used_this_game = True
            context["power_effects"].append(f"{player.name}'s Shield activated! {opponent.name}'s steal was blocked!")
            context["outcome_override"] = "shield_blocked"
        
        return context


# Tier 2: Information & Defense

class ReputationScannerPower(Power):
    """See opponent's Share rate and last 3 choices before deciding."""
    
    def __init__(self):
        super().__init__(
            "reputation_scanner",
            "Reputation Scanner",
            "See opponent's Share rate and last 3 choices before deciding",
            2
        )
    
    def activate(self, context: Dict[str, Any]) -> Dict[str, Any]:
        # This power is handled in the UI to show information
        context["reputation_scanner_active"] = True
        return context


class ConsolationPrizePower(Power):
    """When you Share and opponent Steals, earn 5 bonus points."""
    
    def __init__(self):
        super().__init__(
            "consolation_prize",
            "Consolation Prize",
            "When you Share and opponent Steals, earn 5 bonus points",
            2
        )
    
    def activate(self, context: Dict[str, Any]) -> Dict[str, Any]:
        player = context.get("player")
        choice = context.get("choice")
        opponent_choice = context.get("opponent_choice")
        points = context.get("points", {})
        
        if choice == "share" and opponent_choice == "steal":
            bonus = 5
            points[player.name] = points.get(player.name, 0) + bonus
            context["power_effects"].append(f"{player.name}'s Consolation Prize: +{bonus} bonus points!")
        
        return context


class SafeSharePower(Power):
    """Your Share choice cannot be stolen from (if opponent Steals, you still get 50%)."""
    
    def __init__(self):
        super().__init__(
            "safe_share",
            "Safe Share",
            "Your Share choice cannot be stolen from (if opponent Steals, you still get 50%)",
            2
        )
    
    def activate(self, context: Dict[str, Any]) -> Dict[str, Any]:
        player = context.get("player")
        opponent = context.get("opponent")
        choice = context.get("choice")
        opponent_choice = context.get("opponent_choice")
        pot = context.get("pot", 0)
        points = context.get("points", {})
        
        if choice == "share" and opponent_choice == "steal":
            # Safe Share activates - player gets 50% despite opponent stealing
            points[player.name] = pot // 2
            points[opponent.name] = pot // 2  # Opponent also gets 50% (steal fails)
            context["power_effects"].append(f"{player.name}'s Safe Share activated! Got 50% despite {opponent.name}'s steal!")
            context["outcome_override"] = "safe_share"
        
        return context


# Tier 3: Strategic Cooperation

class AllianceBuilderPower(Power):
    """If you Share with the same player 2 rounds in a row, both get +5 bonus points."""
    
    def __init__(self):
        super().__init__(
            "alliance_builder",
            "Alliance Builder",
            "If you Share with the same player 2 rounds in a row, both get +5 bonus points",
            3
        )
    
    def activate(self, context: Dict[str, Any]) -> Dict[str, Any]:
        player = context.get("player")
        opponent = context.get("opponent")
        choice = context.get("choice")
        opponent_choice = context.get("opponent_choice")
        points = context.get("points", {})
        round_num = context.get("round_num", 0)
        
        # Check if both shared this round
        if choice == "share" and opponent_choice == "share":
            # Check if they shared last round too
            last_round = round_num - 1
            player_shared_last = False
            opponent_shared_last = False
            
            for rnd, ch, opp_name, _ in player.choice_history:
                if rnd == last_round and ch == "share" and opp_name == opponent.name:
                    player_shared_last = True
                    break
            
            for rnd, ch, opp_name, _ in opponent.choice_history:
                if rnd == last_round and ch == "share" and opp_name == player.name:
                    opponent_shared_last = True
                    break
            
            if player_shared_last and opponent_shared_last:
                # Both shared 2 rounds in a row - bonus!
                points[player.name] = points.get(player.name, 0) + 5
                points[opponent.name] = points.get(opponent.name, 0) + 5
                context["power_effects"].append(f"Alliance Builder: {player.name} and {opponent.name} both get +5 bonus points!")
        
        return context


class RevengeModePower(Power):
    """If opponent Stole from you last round, you get +10 points if you successfully Steal from them."""
    
    def __init__(self):
        super().__init__(
            "revenge_mode",
            "Revenge Mode",
            "If opponent Stole from you last round, you get +10 points if you successfully Steal from them",
            3
        )
    
    def activate(self, context: Dict[str, Any]) -> Dict[str, Any]:
        player = context.get("player")
        opponent = context.get("opponent")
        choice = context.get("choice")
        opponent_choice = context.get("opponent_choice")
        points = context.get("points", {})
        round_num = context.get("round_num", 0)
        
        # Check if opponent stole from player last round
        last_round = round_num - 1
        was_stolen_from = False
        
        for rnd, ch, opp_name, outcome in player.choice_history:
            if rnd == last_round and opp_name == opponent.name and outcome == "was_stolen_from":
                was_stolen_from = True
                break
        
        # Check if player successfully stole this round
        if was_stolen_from and choice == "steal" and opponent_choice == "share":
            bonus = 10
            points[player.name] = points.get(player.name, 0) + bonus
            context["power_effects"].append(f"{player.name}'s Revenge Mode: +{bonus} bonus points for successful revenge!")
        
        return context


class PotDoublerPower(Power):
    """When you Share, the pot is doubled before splitting (you get 100% of original pot, opponent gets 50%)."""
    
    def __init__(self):
        super().__init__(
            "pot_doubler",
            "Pot Doubler",
            "When you Share, the pot is doubled before splitting (you get 100% of original pot, opponent gets 50%)",
            3
        )
    
    def activate(self, context: Dict[str, Any]) -> Dict[str, Any]:
        player = context.get("player")
        opponent = context.get("opponent")
        choice = context.get("choice")
        opponent_choice = context.get("opponent_choice")
        pot = context.get("pot", 0)
        points = context.get("points", {})
        
        if choice == "share":
            if opponent_choice == "share":
                # Both shared - each gets 100% of original pot (pot effectively doubled and split)
                points[player.name] = pot
                points[opponent.name] = pot
                context["power_effects"].append(f"{player.name}'s Pot Doubler: Both shared! Each gets {pot} points (doubled pot).")
            else:
                # Only player shared - player gets 100% of original, opponent gets 50% of original
                points[player.name] = pot
                if opponent.name in points:
                    points[opponent.name] = pot // 2
                context["power_effects"].append(f"{player.name}'s Pot Doubler: {player.name} gets {pot} points, {opponent.name} gets {pot // 2} points.")
        
        return context


# Tier 4: Meta-Game Powers

class PowerTheftPower(Power):
    """Steal one of opponent's powers for one round (random selection, once per game)."""
    
    def __init__(self):
        super().__init__(
            "power_theft",
            "Power Theft",
            "Steal one of opponent's powers for one round (random selection, once per game)",
            4
        )
        self.used_this_game = False
        self.stolen_power = None
    
    def can_use(self, context: Optional[Dict[str, Any]] = None) -> bool:
        return not self.used_this_game
    
    def activate(self, context: Dict[str, Any]) -> Dict[str, Any]:
        player = context.get("player")
        opponent = context.get("opponent")
        
        if not self.used_this_game and opponent.powers:
            # Steal a random power from opponent
            self.stolen_power = random.choice(opponent.powers)
            self.used_this_game = True
            context["power_effects"].append(f"{player.name}'s Power Theft: Stole {self.stolen_power.name} from {opponent.name}!")
            context["stolen_power"] = self.stolen_power
            context["power_theft_active"] = True
        
        return context


class WildcardPower(Power):
    """Once per game, you can force both players to Share (regardless of choices)."""
    
    def __init__(self):
        super().__init__(
            "wildcard",
            "Wildcard",
            "Once per game, you can force both players to Share (regardless of choices)",
            4
        )
        self.used_this_game = False
    
    def can_use(self, context: Optional[Dict[str, Any]] = None) -> bool:
        return not self.used_this_game
    
    def activate(self, context: Dict[str, Any]) -> Dict[str, Any]:
        player = context.get("player")
        
        if not self.used_this_game:
            self.used_this_game = True
            context["power_effects"].append(f"{player.name}'s Wildcard: Forced both players to Share!")
            context["choice_override"] = {"player": "share", "opponent": "share"}
        
        return context


class PowerRegistry:
    """Registry for all available powers."""
    
    _powers: List[Power] = []
    _initialized = False
    
    @classmethod
    def _initialize(cls):
        """Initialize the power registry with all powers."""
        if cls._initialized:
            return
        
        cls._powers = [
            # Tier 1
            PotProtectorPower(),
            MindReaderPower(),
            PointMultiplierPower(),
            ShieldPower(),
            # Tier 2
            ReputationScannerPower(),
            ConsolationPrizePower(),
            SafeSharePower(),
            # Tier 3
            AllianceBuilderPower(),
            RevengeModePower(),
            PotDoublerPower(),
            # Tier 4
            PowerTheftPower(),
            WildcardPower(),
        ]
        
        cls._initialized = True
    
    @classmethod
    def get_all_powers(cls) -> List[Power]:
        """Get all available powers."""
        cls._initialize()
        return cls._powers.copy()
    
    @classmethod
    def get_power_by_id(cls, power_id: str) -> Optional[Power]:
        """Get a power by its ID."""
        cls._initialize()
        for power in cls._powers:
            if power.id == power_id:
                # Return a new instance to avoid state sharing
                return cls._create_power_instance(power_id)
        return None
    
    @classmethod
    def _create_power_instance(cls, power_id: str) -> Optional[Power]:
        """Create a new instance of a power by ID."""
        power_classes = {
            "pot_protector": PotProtectorPower,
            "mind_reader": MindReaderPower,
            "point_multiplier": PointMultiplierPower,
            "shield": ShieldPower,
            "reputation_scanner": ReputationScannerPower,
            "consolation_prize": ConsolationPrizePower,
            "safe_share": SafeSharePower,
            "alliance_builder": AllianceBuilderPower,
            "revenge_mode": RevengeModePower,
            "pot_doubler": PotDoublerPower,
            "power_theft": PowerTheftPower,
            "wildcard": WildcardPower,
        }
        
        power_class = power_classes.get(power_id)
        if power_class:
            return power_class()
        return None
    
    @classmethod
    def get_random_powers(cls, count: int = 2, exclude: Optional[List[str]] = None) -> List[Power]:
        """
        Get random powers for selection.
        
        Args:
            count: Number of powers to return
            exclude: List of power IDs to exclude
            
        Returns:
            List of random Power instances
        """
        cls._initialize()
        exclude = exclude or []
        
        available = [p for p in cls._powers if p.id not in exclude]
        
        if len(available) < count:
            # Not enough powers available, return what we have
            selected = available
        else:
            selected = random.sample(available, count)
        
        # Return new instances
        return [cls._create_power_instance(p.id) for p in selected if p]
    
    @classmethod
    def reset_round_powers(cls, players: List):
        """Reset round-specific power states for all players."""
        for player in players:
            for power in player.powers:
                if hasattr(power, 'used_this_round'):
                    power.used_this_round = False
                # Reset mind reader for new round
                if power.id == "mind_reader":
                    power.used_this_round = False

