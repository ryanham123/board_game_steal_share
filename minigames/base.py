"""
Base class for mini-games.
"""

from abc import ABC, abstractmethod
import tkinter as tk
from typing import Tuple


class BaseMinigame(ABC):
    """Abstract base class for all mini-games."""
    
    def __init__(self):
        """Initialize the mini-game."""
        self.score = 0.0
        self.max_score = 100.0
        self.completed = False
    
    @abstractmethod
    def get_name(self) -> str:
        """
        Get the name of the mini-game.
        
        Returns:
            Mini-game name
        """
        pass
    
    @abstractmethod
    def get_duration(self) -> int:
        """
        Get the expected duration in seconds.
        
        Returns:
            Duration in seconds
        """
        pass
    
    @abstractmethod
    def get_max_score(self) -> float:
        """
        Get the maximum possible score.
        
        Returns:
            Maximum score
        """
        pass
    
    @abstractmethod
    def create_widget(self, parent: tk.Widget) -> tk.Widget:
        """
        Create the mini-game widget to be displayed.
        
        Args:
            parent: Parent widget
        
        Returns:
            Tkinter widget containing the mini-game UI
        """
        pass
    
    @abstractmethod
    def start(self):
        """Start the mini-game."""
        pass
    
    def get_score(self) -> Tuple[float, float]:
        """
        Get current score and max score.
        
        Returns:
            Tuple of (current_score, max_score)
        """
        return (self.score, self.max_score)
    
    def is_completed(self) -> bool:
        """
        Check if mini-game is completed.
        
        Returns:
            True if completed, False otherwise
        """
        return self.completed
    
    def reset(self):
        """Reset the mini-game state."""
        self.score = 0.0
        self.completed = False


