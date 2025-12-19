"""
Setup window for game configuration.
Allows players to enter names and select number of rounds.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable, List
from game_engine import GameEngine


class SetupWindow:
    """Window for pre-game setup."""
    
    def __init__(self, on_start: Callable[[List[str], int], None]):
        """
        Initialize setup window.
        
        Args:
            on_start: Callback function called with (player_names, num_rounds) when game starts
        """
        self.on_start = on_start
        self.window = tk.Tk()
        self.window.title("Steal or Share - Game Setup")
        self.window.geometry("500x600")
        self.window.resizable(False, False)
        
        # Ensure window appears on top (especially for macOS)
        self.window.lift()
        self.window.attributes('-topmost', True)
        self.window.after_idle(self.window.attributes, '-topmost', False)
        
        # Player name entries
        self.player_entries: List[tk.Entry] = []
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create and layout all widgets."""
        # Title
        title_label = tk.Label(
            self.window,
            text="Steal or Share",
            font=("Arial", 24, "bold"),
            pady=20
        )
        title_label.pack()
        
        # Instructions
        instructions = tk.Label(
            self.window,
            text="Enter player names (3-6 players required)",
            font=("Arial", 12),
            pady=10
        )
        instructions.pack()
        
        # Player name entry frame
        player_frame = tk.Frame(self.window, pady=10)
        player_frame.pack()
        
        for i in range(6):
            row_frame = tk.Frame(player_frame)
            row_frame.pack(pady=5)
            
            label = tk.Label(row_frame, text=f"Player {i+1}:", width=10, anchor="w")
            label.pack(side=tk.LEFT, padx=5)
            
            entry = tk.Entry(row_frame, width=25, font=("Arial", 11))
            entry.pack(side=tk.LEFT, padx=5)
            entry.bind('<KeyRelease>', self._update_rounds_display)
            self.player_entries.append(entry)
        
        # Round selection (calculated automatically)
        rounds_frame = tk.Frame(self.window, pady=20)
        rounds_frame.pack()
        
        rounds_label = tk.Label(
            rounds_frame,
            text="Number of Rounds:",
            font=("Arial", 12)
        )
        rounds_label.pack()
        
        self.rounds_display = tk.Label(
            rounds_frame,
            text="(Will be calculated based on number of players)",
            font=("Arial", 11),
            fg="gray"
        )
        self.rounds_display.pack(pady=5)
        
        # Info label explaining the calculation
        info_label = tk.Label(
            rounds_frame,
            text="Rounds are calculated to ensure everyone plays equally",
            font=("Arial", 9),
            fg="blue"
        )
        info_label.pack(pady=2)
        
        # Track calculated rounds
        self.calculated_rounds = 0
        
        # Start button
        start_button = tk.Button(
            self.window,
            text="Start Game",
            command=self._start_game,
            font=("Arial", 14, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=20,
            pady=10,
            cursor="hand2"
        )
        start_button.pack(pady=20)
    
    def _start_game(self):
        """Validate inputs and start the game."""
        player_names = []
        for entry in self.player_entries:
            name = entry.get().strip()
            if name:
                player_names.append(name)
        
        if len(player_names) < 3:
            messagebox.showerror(
                "Invalid Setup",
                "Please enter at least 3 player names."
            )
            return
        
        if len(player_names) > 6:
            messagebox.showerror(
                "Invalid Setup",
                "Maximum 6 players allowed."
            )
            return
        
        # Check for duplicate names
        if len(player_names) != len(set(player_names)):
            messagebox.showerror(
                "Invalid Setup",
                "Player names must be unique."
            )
            return
        
        # Calculate rounds based on number of players to ensure equal participation
        # Each player will play 6 times
        num_rounds = GameEngine.calculate_rounds_for_equal_participation(len(player_names), participations_per_player=6)
        
        # Close window and start game
        self.window.destroy()
        self.on_start(player_names, num_rounds)
    
    def _update_rounds_display(self, event=None):
        """Update the rounds display based on current number of players."""
        player_count = sum(1 for entry in self.player_entries if entry.get().strip())
        
        if player_count >= 3 and player_count <= 6:
            # Each player will play 6 times
            num_rounds = GameEngine.calculate_rounds_for_equal_participation(player_count, participations_per_player=6)
            self.calculated_rounds = num_rounds
            self.rounds_display.config(
                text=f"{num_rounds} rounds",
                fg="black"
            )
        else:
            self.rounds_display.config(
                text="(Enter 3-6 players to calculate)",
                fg="gray"
            )
            self.calculated_rounds = 0
    
    def run(self):
        """Start the setup window main loop."""
        self.window.mainloop()

