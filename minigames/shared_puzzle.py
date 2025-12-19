"""
Shared Puzzle mini-game.
Players must communicate to solve a puzzle together.
"""

import tkinter as tk
import random
from typing import Tuple
from minigames.base import BaseMinigame


class SharedPuzzle(BaseMinigame):
    """Communication-based puzzle solving mini-game."""
    
    def __init__(self):
        """Initialize the Shared Puzzle mini-game."""
        super().__init__()
        self.max_score = 100.0
        self.puzzle_solved = False
        self.player1_info = ""
        self.player2_info = ""
        self.solution = ""
        self.player1_guess = ""
        self.player2_guess = ""
        self.time_limit = 45
        self.time_remaining = 45
        self.timer_id = None
        self.widget = None
    
    def get_name(self) -> str:
        """Get mini-game name."""
        return "Shared Puzzle"
    
    def get_duration(self) -> int:
        """Get duration in seconds."""
        return 45
    
    def get_max_score(self) -> float:
        """Get maximum score."""
        return 100.0
    
    def create_widget(self, parent: tk.Widget) -> tk.Widget:
        """Create the mini-game widget."""
        # Ensure parent widget is valid
        try:
            if not parent.winfo_exists():
                raise ValueError("Parent widget does not exist")
        except tk.TclError as e:
            raise ValueError(f"Invalid parent widget: {e}")
        
        self.widget = tk.Frame(parent, bg="white")
        
        # Title
        title = tk.Label(
            self.widget,
            text="Shared Puzzle",
            font=("Arial", 18, "bold"),
            bg="white",
            pady=10
        )
        title.pack()
        
        # Instructions
        instructions = tk.Label(
            self.widget,
            text="Work together to solve the puzzle!\nEach player has different information.",
            font=("Arial", 12),
            bg="white",
            pady=5
        )
        instructions.pack()
        
        # Timer
        self.timer_label = tk.Label(
            self.widget,
            text=f"Time: {self.time_remaining}s",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="red",
            pady=5
        )
        self.timer_label.pack()
        
        # Puzzle display frame
        puzzle_frame = tk.Frame(self.widget, bg="white", pady=20)
        puzzle_frame.pack()
        
        # Generate puzzle
        self._generate_puzzle()
        
        # Player 1 info (left side)
        p1_frame = tk.Frame(puzzle_frame, bg="#E3F2FD", relief=tk.RAISED, borderwidth=2, padx=10, pady=10)
        p1_frame.pack(side=tk.LEFT, padx=10, fill=tk.BOTH, expand=True)
        
        p1_label = tk.Label(
            p1_frame,
            text="Player 1 Information:",
            font=("Arial", 12, "bold"),
            bg="#E3F2FD"
        )
        p1_label.pack()
        
        self.p1_info_label = tk.Label(
            p1_frame,
            text=self.player1_info,
            font=("Arial", 11),
            bg="#E3F2FD",
            wraplength=200,
            justify=tk.LEFT
        )
        self.p1_info_label.pack(pady=5)
        
        self.p1_entry = tk.Entry(p1_frame, font=("Arial", 12), width=20)
        self.p1_entry.pack(pady=5)
        self.p1_entry.bind('<Return>', lambda e: self._check_solution())
        
        # Player 2 info (right side)
        p2_frame = tk.Frame(puzzle_frame, bg="#FFF3E0", relief=tk.RAISED, borderwidth=2, padx=10, pady=10)
        p2_frame.pack(side=tk.LEFT, padx=10, fill=tk.BOTH, expand=True)
        
        p2_label = tk.Label(
            p2_frame,
            text="Player 2 Information:",
            font=("Arial", 12, "bold"),
            bg="#FFF3E0"
        )
        p2_label.pack()
        
        self.p2_info_label = tk.Label(
            p2_frame,
            text=self.player2_info,
            font=("Arial", 11),
            bg="#FFF3E0",
            wraplength=200,
            justify=tk.LEFT
        )
        self.p2_info_label.pack(pady=5)
        
        self.p2_entry = tk.Entry(p2_frame, font=("Arial", 12), width=20)
        self.p2_entry.pack(pady=5)
        self.p2_entry.bind('<Return>', lambda e: self._check_solution())
        
        # Submit button
        submit_button = tk.Button(
            self.widget,
            text="Submit Solution",
            command=self._check_solution,
            font=("Arial", 12, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=20,
            pady=10,
            cursor="hand2"
        )
        submit_button.pack(pady=10)
        
        # Status
        self.status_label = tk.Label(
            self.widget,
            text="Enter your answers and submit!",
            font=("Arial", 12),
            bg="white",
            pady=5
        )
        self.status_label.pack()
        
        return self.widget
    
    def _generate_puzzle(self):
        """Generate a simple math puzzle."""
        # Simple addition puzzle
        a = random.randint(10, 50)
        b = random.randint(10, 50)
        self.solution = str(a + b)
        
        # Split information
        self.player1_info = f"First number: {a}\nSecond number ends in: {b % 10}"
        self.player2_info = f"First number ends in: {a % 10}\nSecond number: {b}"
    
    def _check_solution(self):
        """Check if the solution is correct."""
        self.player1_guess = self.p1_entry.get().strip()
        self.player2_guess = self.p2_entry.get().strip()
        
        # Both players need to enter the correct answer
        if self.player1_guess == self.solution and self.player2_guess == self.solution:
            self.score = 100.0
            self.puzzle_solved = True
            self.status_label.config(text="Correct! Puzzle solved!", fg="green")
            self.completed = True
            self._stop_timer()
        elif self.player1_guess == self.solution or self.player2_guess == self.solution:
            # Partial credit
            self.score = 50.0
            self.status_label.config(text="One player got it right! Both need to solve it.", fg="orange")
        else:
            self.status_label.config(text="Incorrect. Try again!", fg="red")
    
    def start(self):
        """Start the mini-game timer."""
        self.time_remaining = self.time_limit
        self._update_timer()
    
    def _update_timer(self):
        """Update the timer display."""
        if self.time_remaining > 0 and not self.completed and self.widget:
            try:
                self.timer_label.config(text=f"Time: {self.time_remaining}s")
                self.time_remaining -= 1
                root = self.widget.winfo_toplevel()
                if root.winfo_exists():
                    self.timer_id = root.after(1000, self._update_timer)
            except tk.TclError:
                # Widget was destroyed
                return
        elif not self.completed:
            # Time's up
            self.timer_label.config(text="Time's up!", fg="red")
            # Calculate partial score based on attempts
            if self.player1_guess or self.player2_guess:
                self.score = 25.0  # Partial credit for trying
            else:
                self.score = 0.0
            self.completed = True
    
    def _stop_timer(self):
        """Stop the timer."""
        if self.timer_id and self.widget:
            try:
                root = self.widget.winfo_toplevel()
                if root.winfo_exists():
                    root.after_cancel(self.timer_id)
            except tk.TclError:
                pass
            self.timer_id = None
    
    def reset(self):
        """Reset the mini-game."""
        super().reset()
        self.puzzle_solved = False
        self.player1_guess = ""
        self.player2_guess = ""
        self.time_remaining = self.time_limit
        self._stop_timer()
        if self.widget:
            self.p1_entry.delete(0, tk.END)
            self.p2_entry.delete(0, tk.END)
            self.status_label.config(text="Enter your answers and submit!", fg="black")

