"""
Results window for displaying round outcomes.
"""

import tkinter as tk
from typing import Callable
from game_engine import GameEngine


class ResultsWindow:
    """Window for displaying round results."""
    
    def __init__(self, parent, game_engine: GameEngine, choice1: str, choice2: str, 
                 power_activations1: list = None, power_activations2: list = None,
                 on_close: Callable[[], None] = None):
        """
        Initialize results window.
        
        Args:
            parent: Parent window
            game_engine: The game engine instance
            choice1: First player's choice
            choice2: Second player's choice
            power_activations1: List of power IDs activated by player 1
            power_activations2: List of power IDs activated by player 2
            on_close: Callback when window is closed
        """
        self.parent = parent
        self.game_engine = game_engine
        self.choice1 = choice1
        self.choice2 = choice2
        self.power_activations1 = power_activations1 or []
        self.power_activations2 = power_activations2 or []
        self.on_close = on_close
        
        self.window = tk.Toplevel(parent)
        self.window.title("Round Results")
        # Make window larger - use screen dimensions for better sizing
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        window_width = min(1000, int(screen_width * 0.7))
        window_height = min(800, int(screen_height * 0.8))
        x_position = (screen_width - window_width) // 2
        y_position = (screen_height - window_height) // 2
        self.window.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")
        self.window.transient(parent)
        self.window.grab_set()
        self.window.protocol("WM_DELETE_WINDOW", self._close)  # Allow closing via button only
        
        # Resolve choices to get outcomes
        if self.game_engine.current_players:
            p1, p2 = self.game_engine.current_players
            result = self.game_engine.resolve_choices(choice1, choice2, self.power_activations1, self.power_activations2)
            self.points = result.get("points", {})
            self.power_effects = result.get("power_effects", [])
        else:
            self.points = {}
            self.power_effects = []
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create and layout all widgets."""
        # Header
        header_frame = tk.Frame(self.window, bg="#9C27B0", height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="Round Results",
            font=("Arial", 24, "bold"),
            bg="#9C27B0",
            fg="white"
        )
        title_label.pack(pady=20)
        
        # Content frame
        content_frame = tk.Frame(self.window, pady=30)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20)
        
        if not self.game_engine.current_players:
            return
        
        p1, p2 = self.game_engine.current_players
        
        # Pot size
        pot_label = tk.Label(
            content_frame,
            text=f"Pot Size: {self.game_engine.current_pot} points",
            font=("Arial", 16, "bold"),
            pady=10
        )
        pot_label.pack()
        
        # Choices reveal
        choices_frame = tk.Frame(content_frame, pady=20)
        choices_frame.pack()
        
        # Player 1 choice
        p1_frame = tk.Frame(choices_frame)
        p1_frame.pack(pady=10)
        
        p1_name_label = tk.Label(
            p1_frame,
            text=f"{p1.name} chose:",
            font=("Arial", 14),
            pady=5
        )
        p1_name_label.pack()
        
        p1_choice_color = "#4CAF50" if self.choice1 == "share" else "#F44336"
        p1_choice_text = "SHARE" if self.choice1 == "share" else "STEAL"
        p1_choice_label = tk.Label(
            p1_frame,
            text=p1_choice_text,
            font=("Arial", 20, "bold"),
            fg="white",
            bg=p1_choice_color,
            padx=30,
            pady=10
        )
        p1_choice_label.pack()
        
        # Player 2 choice
        p2_frame = tk.Frame(choices_frame)
        p2_frame.pack(pady=10)
        
        p2_name_label = tk.Label(
            p2_frame,
            text=f"{p2.name} chose:",
            font=("Arial", 14),
            pady=5
        )
        p2_name_label.pack()
        
        p2_choice_color = "#4CAF50" if self.choice2 == "share" else "#F44336"
        p2_choice_text = "SHARE" if self.choice2 == "share" else "STEAL"
        p2_choice_label = tk.Label(
            p2_frame,
            text=p2_choice_text,
            font=("Arial", 20, "bold"),
            fg="white",
            bg=p2_choice_color,
            padx=30,
            pady=10
        )
        p2_choice_label.pack()
        
        # Outcome
        outcome_frame = tk.Frame(content_frame, pady=20)
        outcome_frame.pack()
        
        outcome_text = self._get_outcome_text()
        outcome_label = tk.Label(
            outcome_frame,
            text=outcome_text,
            font=("Arial", 16, "bold"),
            fg="blue",
            wraplength=500
        )
        outcome_label.pack()
        
        # Points awarded
        points_frame = tk.Frame(content_frame, pady=10)
        points_frame.pack()
        
        p1_points = self.points.get(p1.name, 0)
        p2_points = self.points.get(p2.name, 0)
        
        points_text = f"{p1.name}: +{p1_points} points\n{p2.name}: +{p2_points} points"
        points_label = tk.Label(
            points_frame,
            text=points_text,
            font=("Arial", 14),
            pady=10
        )
        points_label.pack()
        
        # Power effects
        if self.power_effects:
            power_effects_frame = tk.Frame(content_frame, pady=10, bg="#FFF9C4")
            power_effects_frame.pack(fill=tk.X, padx=20, pady=10)
            
            power_title = tk.Label(
                power_effects_frame,
                text="Power Effects:",
                font=("Arial", 12, "bold"),
                bg="#FFF9C4",
                pady=5
            )
            power_title.pack()
            
            for effect in self.power_effects:
                effect_label = tk.Label(
                    power_effects_frame,
                    text=f"• {effect}",
                    font=("Arial", 11),
                    bg="#FFF9C4",
                    wraplength=600,
                    justify=tk.LEFT
                )
                effect_label.pack(anchor=tk.W, padx=20, pady=2)
        
        # Close button
        close_button = tk.Button(
            self.window,
            text="Continue",
            command=self._close,
            font=("Arial", 14, "bold"),
            bg="#2196F3",
            fg="white",
            padx=30,
            pady=10,
            cursor="hand2"
        )
        close_button.pack(pady=20)
    
    def _get_outcome_text(self) -> str:
        """Get text description of the outcome."""
        if self.choice1 == "share" and self.choice2 == "share":
            return "Both players Shared! Pot split evenly."
        elif self.choice1 == "steal" and self.choice2 == "share":
            p1, _ = self.game_engine.current_players
            return f"{p1.name} Stole! Took the entire pot."
        elif self.choice1 == "share" and self.choice2 == "steal":
            _, p2 = self.game_engine.current_players
            return f"{p2.name} Stole! Took the entire pot."
        else:  # Both stole
            return "Both players Stole! Pot lost - no one gets points."
    
    def _close(self):
        """Close the results window."""
        self.window.destroy()
        self.on_close()

