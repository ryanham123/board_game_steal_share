"""
Synchronized Sequence mini-game.
Players must press buttons simultaneously.
"""

import tkinter as tk
import random
import time
from typing import Tuple
from minigames.base import BaseMinigame


class SynchronizedSequence(BaseMinigame):
    """Rhythm and coordination mini-game."""
    
    def __init__(self):
        """Initialize the Synchronized Sequence mini-game."""
        super().__init__()
        self.max_score = 45.0  # Maximum possible score
        self.sequences_completed = 0
        self.total_sequences = 5
        self.current_sequence = []
        self.player1_pressed = False
        self.player2_pressed = False
        self.sync_window = 0.2  # 200ms window for synchronization
        self.last_press_time = None
        self.time_limit = 60
        self.time_remaining = 60
        self.timer_id = None
        self.widget = None
        self.sequence_display = None
        self.current_sequence_index = 0
    
    def get_name(self) -> str:
        """Get mini-game name."""
        return "Synchronized Sequence"
    
    def get_duration(self) -> int:
        """Get duration in seconds."""
        return 60
    
    def get_max_score(self) -> float:
        """Get maximum score."""
        return 45.0
    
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
            text="Synchronized Sequence",
            font=("Arial", 18, "bold"),
            bg="white",
            pady=10
        )
        title.pack()
        
        # Instructions
        instructions = tk.Label(
            self.widget,
            text="Press your button when the sequence appears!\nBoth players must press together!",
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
        
        # Score display
        self.score_label = tk.Label(
            self.widget,
            text=f"Score: {self.sequences_completed}/{self.total_sequences}",
            font=("Arial", 14),
            bg="white",
            pady=5
        )
        self.score_label.pack()
        
        # Sequence display
        self.sequence_display = tk.Label(
            self.widget,
            text="",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="blue",
            pady=20,
            width=20,
            height=3
        )
        self.sequence_display.pack()
        
        # Button frame
        button_frame = tk.Frame(self.widget, pady=20)
        button_frame.pack()
        
        # Player 1 button
        self.p1_button = tk.Button(
            button_frame,
            text="Player 1\nPRESS!",
            command=lambda: self._button_pressed(1),
            font=("Arial", 16, "bold"),
            bg="#2196F3",
            fg="white",
            width=12,
            height=3,
            cursor="hand2"
        )
        self.p1_button.pack(side=tk.LEFT, padx=20)
        
        # Player 2 button
        self.p2_button = tk.Button(
            button_frame,
            text="Player 2\nPRESS!",
            command=lambda: self._button_pressed(2),
            font=("Arial", 16, "bold"),
            bg="#FF9800",
            fg="white",
            width=12,
            height=3,
            cursor="hand2"
        )
        self.p2_button.pack(side=tk.LEFT, padx=20)
        
        # Status
        self.status_label = tk.Label(
            self.widget,
            text="Get ready!",
            font=("Arial", 12),
            bg="white",
            pady=10
        )
        self.status_label.pack()
        
        return self.widget
    
    def _button_pressed(self, player: int):
        """Handle button press."""
        current_time = time.time()
        
        if player == 1:
            self.player1_pressed = True
            self.p1_button.config(state=tk.DISABLED)
        else:
            self.player2_pressed = True
            self.p2_button.config(state=tk.DISABLED)
        
        # Check if both pressed
        if self.player1_pressed and self.player2_pressed:
            # Check synchronization
            if self.last_press_time is None:
                self.last_press_time = current_time
                time_diff = 0
            else:
                time_diff = abs(current_time - self.last_press_time)
            
            if time_diff <= self.sync_window:
                # Good sync!
                self._sequence_completed(3)  # Perfect sync = 3 points
            elif time_diff <= self.sync_window * 1.5:
                # OK sync
                self._sequence_completed(2)  # Good sync = 2 points
            else:
                # Poor sync
                self._sequence_completed(1)  # Poor sync = 1 point
            
            # Reset for next sequence
            self._reset_buttons()
            self.last_press_time = None
        else:
            # Wait for other player
            self.last_press_time = current_time
            self.status_label.config(text=f"Waiting for Player {2 if player == 1 else 1}...", fg="orange")
    
    def _reset_buttons(self):
        """Reset button states."""
        self.player1_pressed = False
        self.player2_pressed = False
        self.p1_button.config(state=tk.NORMAL)
        self.p2_button.config(state=tk.NORMAL)
        self.status_label.config(text="Get ready for next sequence!", fg="green")
        
        # Show next sequence after a delay
        if self.sequences_completed < self.total_sequences and self.widget:
            try:
                root = self.widget.winfo_toplevel()
                if root.winfo_exists():
                    root.after(1000, self._show_next_sequence)
            except tk.TclError:
                pass
    
    def _show_next_sequence(self):
        """Show the next sequence."""
        colors = ["RED", "BLUE", "GREEN", "YELLOW"]
        sequence = random.choice(colors)
        self.sequence_display.config(text=sequence, fg=sequence.lower())
        self.status_label.config(text="Press NOW!", fg="red")
    
    def _sequence_completed(self, points: int):
        """Handle sequence completion."""
        self.sequences_completed += 1
        self.score += points
        self.score_label.config(text=f"Score: {self.sequences_completed}/{self.total_sequences} | Points: {int(self.score)}")
        
        if self.sequences_completed >= self.total_sequences:
            self.completed = True
            self.status_label.config(text="All sequences completed!", fg="green")
            self._stop_timer()
        else:
            self.status_label.config(text="Great sync! Next sequence...", fg="green")
    
    def start(self):
        """Start the mini-game."""
        self.time_remaining = self.time_limit
        self.sequences_completed = 0
        self.score = 0.0
        self.completed = False
        self._update_timer()
        if self.widget:
            try:
                root = self.widget.winfo_toplevel()
                if root.winfo_exists():
                    root.after(1000, self._show_next_sequence)
            except tk.TclError:
                pass
    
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
        self.sequences_completed = 0
        self.player1_pressed = False
        self.player2_pressed = False
        self.last_press_time = None
        self.time_remaining = self.time_limit
        self._stop_timer()
        if self.widget:
            self._reset_buttons()
            self.sequence_display.config(text="")
            self.status_label.config(text="Get ready!", fg="black")

