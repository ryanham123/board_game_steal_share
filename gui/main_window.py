"""
Main game window with leaderboard and round management.
"""

import tkinter as tk
from tkinter import ttk
from typing import Callable, List, Tuple
from game_engine import GameEngine


class MainWindow:
    """Main game window displaying leaderboard and game state."""
    
    def __init__(self, game_engine: GameEngine, on_round_start: Callable[[], None]):
        """
        Initialize main window.
        
        Args:
            game_engine: The game engine instance
            on_round_start: Callback when ready to start a round
        """
        self.game_engine = game_engine
        self.on_round_start = on_round_start
        
        self.window = tk.Tk()
        self.window.title("Steal or Share - Scoreboard")
        # Get screen dimensions and set to half screen on left
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        window_width = screen_width // 2
        window_height = screen_height
        self.window.geometry(f"{window_width}x{window_height}+0+0")
        
        self._create_widgets()
        self._update_display()
    
    def _create_widgets(self):
        """Create and layout all widgets."""
        # Header frame
        header_frame = tk.Frame(self.window, bg="#2196F3", height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="Steal or Share",
            font=("Arial", 24, "bold"),
            bg="#2196F3",
            fg="white"
        )
        title_label.pack(pady=20)
        
        # Main content frame
        content_frame = tk.Frame(self.window)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Leaderboard section (main focus)
        leaderboard_label = tk.Label(
            content_frame,
            text="Leaderboard",
            font=("Arial", 20, "bold"),
            pady=15
        )
        leaderboard_label.pack()
        
        self.leaderboard_frame = tk.Frame(content_frame)
        self.leaderboard_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Game info section (compact)
        info_separator = tk.Frame(content_frame, height=2, bg="gray")
        info_separator.pack(fill=tk.X, pady=15)
        
        self.info_frame = tk.Frame(content_frame)
        self.info_frame.pack(fill=tk.X, pady=5)
        
        # Round info
        self.round_label = tk.Label(
            self.info_frame,
            text="",
            font=("Arial", 14, "bold"),
            pady=5
        )
        self.round_label.pack()
        
        # Current players info
        self.players_label = tk.Label(
            self.info_frame,
            text="",
            font=("Arial", 12),
            pady=3
        )
        self.players_label.pack()
        
        # Status label
        self.status_label = tk.Label(
            self.info_frame,
            text="",
            font=("Arial", 12),
            pady=5,
            fg="blue"
        )
        self.status_label.pack()
        
        # Control buttons frame
        button_frame = tk.Frame(self.window, pady=10)
        button_frame.pack()
        
        self.start_round_button = tk.Button(
            button_frame,
            text="Start Round",
            command=self._start_round,
            font=("Arial", 12, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=20,
            pady=10,
            cursor="hand2"
        )
        self.start_round_button.pack(side=tk.LEFT, padx=5)
        
        self.next_round_button = tk.Button(
            button_frame,
            text="Next Round",
            command=self._next_round,
            font=("Arial", 12, "bold"),
            bg="#FF9800",
            fg="white",
            padx=20,
            pady=10,
            cursor="hand2",
            state=tk.DISABLED
        )
        self.next_round_button.pack(side=tk.LEFT, padx=5)
    
    def _update_display(self):
        """Update leaderboard and game info display."""
        # Update leaderboard
        for widget in self.leaderboard_frame.winfo_children():
            widget.destroy()
        
        leaderboard = self.game_engine.get_leaderboard()
        
        for i, (name, score) in enumerate(leaderboard):
            rank_color = "#FFD700" if i == 0 else "#C0C0C0" if i == 1 else "#CD7F32" if i == 2 else "black"
            
            player_frame = tk.Frame(self.leaderboard_frame, relief=tk.RAISED, borderwidth=2, pady=5)
            player_frame.pack(fill=tk.X, padx=5, pady=2)
            
            rank_label = tk.Label(
                player_frame,
                text=f"#{i+1}",
                font=("Arial", 14, "bold"),
                fg=rank_color,
                width=4
            )
            rank_label.pack(side=tk.LEFT, padx=5)
            
            name_label = tk.Label(
                player_frame,
                text=name,
                font=("Arial", 14),
                width=20,
                anchor="w"
            )
            name_label.pack(side=tk.LEFT, padx=5)
            
            score_label = tk.Label(
                player_frame,
                text=f"{score} pts",
                font=("Arial", 14, "bold"),
                width=10,
                anchor="e"
            )
            score_label.pack(side=tk.LEFT, padx=5)
        
        # Update game info
        round_text = f"Round {self.game_engine.current_round + 1} of {self.game_engine.num_rounds}"
        self.round_label.config(text=round_text)
        
        if self.game_engine.current_players:
            p1, p2 = self.game_engine.current_players
            players_text = f"Current Players:\n{p1.name} vs {p2.name}"
            self.players_label.config(text=players_text)
        else:
            self.players_label.config(text="No players selected yet")
    
    def _start_round(self):
        """Handle start round button click."""
        if self.game_engine.is_game_over():
            self.status_label.config(text="Game Over!", fg="red")
            return
        
        if not self.game_engine.game_started:
            self.status_label.config(text="Game not started!", fg="red")
            return
        
        self.start_round_button.config(state=tk.DISABLED)
        self.status_label.config(text="Starting round...", fg="blue")
        self.on_round_start()
    
    def _next_round(self):
        """Handle next round button click."""
        if self.game_engine.next_round():
            self._update_display()
            self.start_round_button.config(state=tk.NORMAL)
            self.next_round_button.config(state=tk.DISABLED)
            self.status_label.config(text="Ready for next round", fg="green")
        else:
            # Game over
            self._show_game_over()
    
    def _show_game_over(self):
        """Display game over screen."""
        winners = self.game_engine.get_winner()
        if winners:
            if len(winners) == 1:
                winner_text = f"Winner: {winners[0].name} with {winners[0].score} points!"
            else:
                winner_names = ", ".join([w.name for w in winners])
                winner_text = f"Tie! Winners: {winner_names} with {winners[0].score} points!"
        else:
            winner_text = "Game Over!"
        
        self.status_label.config(text=winner_text, fg="red", font=("Arial", 16, "bold"))
        self.start_round_button.config(state=tk.DISABLED)
        self.next_round_button.config(state=tk.DISABLED)
    
    def update_status(self, message: str, color: str = "black"):
        """
        Update status message.
        
        Args:
            message: Status message text
            color: Text color
        """
        self.status_label.config(text=message, fg=color)
    
    def refresh(self):
        """Refresh the display."""
        self._update_display()
    
    def enable_next_round(self):
        """Enable the next round button."""
        self.next_round_button.config(state=tk.NORMAL)
    
    def run(self):
        """Start the main window main loop."""
        self.window.mainloop()

