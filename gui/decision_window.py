"""
Decision window for Steal/Share choices.
"""

import tkinter as tk
import random
from typing import Callable, Optional, Tuple
from game_engine import GameEngine


class DecisionWindow:
    """Window for players to make Steal/Share decisions."""
    
    def __init__(self, parent, game_engine: GameEngine, on_decision_complete: Callable[[str, str], None]):
        """
        Initialize decision window.
        
        Args:
            parent: Parent window
            game_engine: The game engine instance
            on_decision_complete: Callback with (choice1, choice2) when both decisions are made
        """
        self.parent = parent
        self.game_engine = game_engine
        self.on_decision_complete = on_decision_complete
        
        self.window = tk.Toplevel(parent)
        self.window.title("Steal or Share?")
        # Get screen dimensions and set to half screen on right
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        window_width = screen_width // 2
        window_height = screen_height
        x_position = screen_width // 2  # Position on right half
        self.window.geometry(f"{window_width}x{window_height}+{x_position}+0")
        self.window.transient(parent)
        self.window.grab_set()
        self.window.protocol("WM_DELETE_WINDOW", lambda: None)  # Prevent closing during decision
        
        self.choices: dict = {}  # Store choices by player name
        self.timer_seconds = 30  # 30 seconds per player
        self.timer_id = None
        self.current_player_index = 0  # Track which player is currently choosing
        self.player_order = []  # Random order of players
        
        # Randomly determine player order
        if self.game_engine.current_players:
            self.player_order = list(self.game_engine.current_players)
            random.shuffle(self.player_order)
        
        self._create_widgets()
        # Timer will be started when first player's decision is shown
    
    def _create_widgets(self):
        """Create and layout all widgets."""
        # Header
        header_frame = tk.Frame(self.window, bg="#FF5722", height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="Steal or Share?",
            font=("Arial", 20, "bold"),
            bg="#FF5722",
            fg="white"
        )
        title_label.pack(pady=15)
        
        # Main content area
        content_frame = tk.Frame(self.window)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        # Pot display
        pot_frame = tk.Frame(content_frame)
        pot_frame.pack(pady=20)
        
        pot_label = tk.Label(
            pot_frame,
            text=f"Pot Size: {self.game_engine.current_pot} points",
            font=("Arial", 18, "bold"),
            fg="green"
        )
        pot_label.pack()
        
        # Timer
        self.timer_label = tk.Label(
            content_frame,
            text=f"Time remaining: {self.timer_seconds} seconds",
            font=("Arial", 14),
            fg="red",
            pady=10
        )
        self.timer_label.pack()
        
        # Instructions (will be updated based on current player)
        self.instructions_label = tk.Label(
            content_frame,
            text="",
            font=("Arial", 14),
            pady=20,
            wraplength=400
        )
        self.instructions_label.pack()
        
        # Decision buttons frame (will be updated for each player)
        self.buttons_frame = tk.Frame(content_frame)
        self.buttons_frame.pack(pady=30)
        
        # Status
        self.status_label = tk.Label(
            content_frame,
            text="",
            font=("Arial", 12),
            pady=10
        )
        self.status_label.pack()
        
        # Show first player's decision
        self._show_current_player_decision()
    
    def _show_current_player_decision(self):
        """Show decision interface for the current player."""
        # Clear previous buttons
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()
        
        if self.current_player_index >= len(self.player_order):
            # All players have chosen
            return
        
        current_player = self.player_order[self.current_player_index]
        
        # Reset timer to 30 seconds for this player
        self.timer_seconds = 30
        self._stop_timer()  # Stop any existing timer
        self._start_timer()  # Start new timer for this player
        
        # Update instructions
        self.instructions_label.config(
            text=f"{current_player.name}, it's your turn to decide:\nWill you STEAL or SHARE?",
            fg="black"
        )
        
        # Player label
        player_label = tk.Label(
            self.buttons_frame,
            text=f"{current_player.name}:",
            font=("Arial", 18, "bold"),
            pady=10
        )
        player_label.pack()
        
        # Button frame
        button_frame = tk.Frame(self.buttons_frame)
        button_frame.pack(pady=20)
        
        # Share button
        share_btn = tk.Button(
            button_frame,
            text="SHARE",
            command=lambda: self._make_choice(current_player.name, "share"),
            font=("Arial", 20, "bold"),
            bg="#4CAF50",
            fg="white",
            width=15,
            height=3,
            cursor="hand2"
        )
        share_btn.pack(side=tk.LEFT, padx=15)
        
        # Steal button
        steal_btn = tk.Button(
            button_frame,
            text="STEAL",
            command=lambda: self._make_choice(current_player.name, "steal"),
            font=("Arial", 20, "bold"),
            bg="#F44336",
            fg="white",
            width=15,
            height=3,
            cursor="hand2"
        )
        steal_btn.pack(side=tk.LEFT, padx=15)
        
        # Update status
        self.status_label.config(
            text=f"Waiting for {current_player.name} to choose...",
            fg="blue"
        )
    
    def _make_choice(self, player_name: str, choice: str):
        """
        Record a player's choice.
        
        Args:
            player_name: Name of the player making the choice
            choice: "steal" or "share"
        """
        self.choices[player_name] = choice
        self._stop_timer()  # Stop timer when choice is made
        
        # Show confirmation
        choice_text = "SHARED" if choice == "share" else "STOLE"
        self.status_label.config(
            text=f"{player_name} chose to {choice_text}!",
            fg="green",
            font=("Arial", 14, "bold")
        )
        
        # Move to next player
        self.current_player_index += 1
        
        if self.current_player_index < len(self.player_order):
            # Show next player's decision after a brief delay
            self.window.after(1500, self._show_current_player_decision)
        else:
            # All players have chosen
            self.status_label.config(
                text="Both choices received! Revealing...",
                fg="green",
                font=("Arial", 14, "bold")
            )
            self._stop_timer()
            # Small delay before revealing
            self.window.after(1000, self._complete)
    
    def _start_timer(self):
        """Start the countdown timer for the current player."""
        if self.timer_seconds > 0:
            current_player = None
            if self.current_player_index < len(self.player_order):
                current_player = self.player_order[self.current_player_index]
            
            if current_player and current_player.name not in self.choices:
                # Only show timer if current player hasn't chosen yet
                self.timer_label.config(text=f"Time remaining: {self.timer_seconds} seconds")
                self.timer_seconds -= 1
                self.timer_id = self.window.after(1000, self._start_timer)
            else:
                # Player already chose, stop timer
                self._stop_timer()
        else:
            # Time's up for current player - make default choice
            self._stop_timer()
            if not self.game_engine.current_players:
                return
            
            if self.current_player_index < len(self.player_order):
                current_player = self.player_order[self.current_player_index]
                if current_player.name not in self.choices:
                    # Default to share for this player
                    self.choices[current_player.name] = "share"
                    self.status_label.config(
                        text=f"Time's up! {current_player.name} defaulted to Share.",
                        fg="red",
                        font=("Arial", 14, "bold")
                    )
                    
                    # Move to next player
                    self.current_player_index += 1
                    
                    if self.current_player_index < len(self.player_order):
                        # Show next player's decision after a brief delay
                        self.window.after(1500, self._show_current_player_decision)
                    else:
                        # All players have chosen (or timed out)
                        self.status_label.config(
                            text="All decisions made! Revealing...",
                            fg="green",
                            font=("Arial", 14, "bold")
                        )
                        self.window.after(1000, self._complete)
                else:
                    # Player already chose, move to next
                    self.current_player_index += 1
                    if self.current_player_index < len(self.player_order):
                        self.window.after(500, self._show_current_player_decision)
                    else:
                        self.window.after(1000, self._complete)
            else:
                # All players processed
                self.window.after(1000, self._complete)
    
    def _stop_timer(self):
        """Stop the countdown timer."""
        if self.timer_id:
            self.window.after_cancel(self.timer_id)
            self.timer_id = None
    
    def _complete(self):
        """Complete the decision phase."""
        if not self.game_engine.current_players:
            return
        
        p1, p2 = self.game_engine.current_players
        choice1 = self.choices.get(p1.name, "share")
        choice2 = self.choices.get(p2.name, "share")
        
        self.window.destroy()
        self.on_decision_complete(choice1, choice2)

