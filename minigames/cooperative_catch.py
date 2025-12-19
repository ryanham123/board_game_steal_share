"""
Cooperative Catch mini-game.
Players must catch objects in their baskets.
"""

import tkinter as tk
import random
from typing import Tuple
from minigames.base import BaseMinigame


class CooperativeCatch(BaseMinigame):
    """Reflex and coordination mini-game."""
    
    def __init__(self):
        """Initialize the Cooperative Catch mini-game."""
        super().__init__()
        self.max_score = 30.0  # Maximum possible score
        self.caught_regular = 0
        self.caught_special = 0
        self.missed = 0
        self.time_limit = 45
        self.time_remaining = 45
        self.timer_id = None
        self.widget = None
        self.canvas = None
        self.falling_objects = []
        self.object_id_counter = 0
        self.animation_id = None
        self.p1_basket_pos = 100
        self.p2_basket_pos = 400
        self.special_objects = []
    
    def get_name(self) -> str:
        """Get mini-game name."""
        return "Cooperative Catch"
    
    def get_duration(self) -> int:
        """Get duration in seconds."""
        return 45
    
    def get_max_score(self) -> float:
        """Get maximum score."""
        return 30.0
    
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
            text="Cooperative Catch",
            font=("Arial", 18, "bold"),
            bg="white",
            pady=10
        )
        title.pack()
        
        # Instructions
        instructions = tk.Label(
            self.widget,
            text="Catch objects in your basket!\nSpecial objects (★) need both players!",
            font=("Arial", 12),
            bg="white",
            pady=5
        )
        instructions.pack()
        
        # Timer and score
        info_frame = tk.Frame(self.widget, bg="white")
        info_frame.pack()
        
        self.timer_label = tk.Label(
            info_frame,
            text=f"Time: {self.time_remaining}s",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="red",
            padx=10
        )
        self.timer_label.pack(side=tk.LEFT)
        
        self.score_label = tk.Label(
            info_frame,
            text="Score: 0",
            font=("Arial", 14),
            bg="white",
            padx=10
        )
        self.score_label.pack(side=tk.LEFT)
        
        # Canvas for game
        self.canvas = tk.Canvas(
            self.widget,
            width=500,
            height=300,
            bg="#E0F2F1",
            highlightthickness=2,
            highlightbackground="black"
        )
        self.canvas.pack(pady=10)
        
        # Draw baskets
        self._draw_baskets()
        
        # Control buttons
        control_frame = tk.Frame(self.widget, bg="white")
        control_frame.pack(pady=10)
        
        p1_label = tk.Label(
            control_frame,
            text="Player 1:",
            font=("Arial", 12, "bold"),
            bg="white"
        )
        p1_label.pack(side=tk.LEFT, padx=5)
        
        p1_left_btn = tk.Button(
            control_frame,
            text="←",
            command=lambda: self._move_basket(1, -20),
            font=("Arial", 16),
            width=3
        )
        p1_left_btn.pack(side=tk.LEFT, padx=2)
        
        p1_right_btn = tk.Button(
            control_frame,
            text="→",
            command=lambda: self._move_basket(1, 20),
            font=("Arial", 16),
            width=3
        )
        p1_right_btn.pack(side=tk.LEFT, padx=2)
        
        p2_label = tk.Label(
            control_frame,
            text="Player 2:",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=10
        )
        p2_label.pack(side=tk.LEFT, padx=5)
        
        p2_left_btn = tk.Button(
            control_frame,
            text="←",
            command=lambda: self._move_basket(2, -20),
            font=("Arial", 16),
            width=3
        )
        p2_left_btn.pack(side=tk.LEFT, padx=2)
        
        p2_right_btn = tk.Button(
            control_frame,
            text="→",
            command=lambda: self._move_basket(2, 20),
            font=("Arial", 16),
            width=3
        )
        p2_right_btn.pack(side=tk.LEFT, padx=2)
        
        # Status
        self.status_label = tk.Label(
            self.widget,
            text="Use arrow buttons to move your basket!",
            font=("Arial", 12),
            bg="white",
            pady=5
        )
        self.status_label.pack()
        
        return self.widget
    
    def _draw_baskets(self):
        """Draw player baskets on canvas."""
        # Player 1 basket (left)
        self.canvas.create_rectangle(
            self.p1_basket_pos - 30, 280,
            self.p1_basket_pos + 30, 300,
            fill="#2196F3",
            outline="black",
            width=2,
            tags="p1_basket"
        )
        
        # Player 2 basket (right)
        self.canvas.create_rectangle(
            self.p2_basket_pos - 30, 280,
            self.p2_basket_pos + 30, 300,
            fill="#FF9800",
            outline="black",
            width=2,
            tags="p2_basket"
        )
    
    def _move_basket(self, player: int, delta: int):
        """Move a player's basket."""
        if player == 1:
            self.p1_basket_pos = max(30, min(470, self.p1_basket_pos + delta))
        else:
            self.p2_basket_pos = max(30, min(470, self.p2_basket_pos + delta))
        
        self.canvas.delete("p1_basket", "p2_basket")
        self._draw_baskets()
        self._check_catches()
    
    def _spawn_object(self):
        """Spawn a new falling object."""
        if not self.widget or self.completed:
            return
        
        x = random.randint(50, 450)
        is_special = random.random() < 0.3  # 30% chance for special object
        
        obj_id = self.canvas.create_oval(
            x - 10, 10,
            x + 10, 30,
            fill="#F44336" if is_special else "#4CAF50",
            outline="black",
            width=2,
            tags=f"object_{self.object_id_counter}"
        )
        
        if is_special:
            # Add star symbol
            self.canvas.create_text(
                x, 20,
                text="★",
                font=("Arial", 12),
                fill="yellow",
                tags=f"object_{self.object_id_counter}"
            )
            self.special_objects.append(self.object_id_counter)
        
        self.falling_objects.append({
            'id': self.object_id_counter,
            'x': x,
            'y': 20,
            'speed': random.uniform(2, 4),
            'special': is_special
        })
        
        self.object_id_counter += 1
        
        # Schedule next spawn
        if not self.completed and self.widget:
            try:
                delay = random.randint(800, 2000)
                root = self.widget.winfo_toplevel()
                if root.winfo_exists():
                    root.after(delay, self._spawn_object)
            except tk.TclError:
                pass
    
    def _update_objects(self):
        """Update falling objects."""
        if self.completed:
            return
        
        objects_to_remove = []
        
        for obj in self.falling_objects:
            obj['y'] += obj['speed']
            
            # Update canvas position
            self.canvas.coords(
                f"object_{obj['id']}",
                obj['x'] - 10, obj['y'] - 10,
                obj['x'] + 10, obj['y'] + 10
            )
            
            # Check if caught or missed
            if obj['y'] > 300:
                # Missed
                objects_to_remove.append(obj)
                self.missed += 1
            elif obj['y'] > 280:
                # Check if in basket
                if self._check_catch(obj):
                    objects_to_remove.append(obj)
                    if obj['special']:
                        self.caught_special += 1
                        self.score += 5
                    else:
                        self.caught_regular += 1
                        self.score += 1
                    self.score_label.config(text=f"Score: {int(self.score)}")
        
        # Remove caught/missed objects
        for obj in objects_to_remove:
            self.canvas.delete(f"object_{obj['id']}")
            if obj['id'] in self.special_objects:
                self.special_objects.remove(obj['id'])
            self.falling_objects.remove(obj)
        
        # Continue animation
        if not self.completed and self.widget:
            try:
                root = self.widget.winfo_toplevel()
                if root.winfo_exists():
                    self.animation_id = root.after(50, self._update_objects)
            except tk.TclError:
                # Widget was destroyed
                return
    
    def _check_catch(self, obj: dict) -> bool:
        """Check if object is caught in a basket."""
        # Check player 1 basket
        if abs(obj['x'] - self.p1_basket_pos) < 30 and obj['y'] > 280:
            if obj['special']:
                # Special objects need both baskets
                return abs(obj['x'] - self.p2_basket_pos) < 30
            return True
        
        # Check player 2 basket
        if abs(obj['x'] - self.p2_basket_pos) < 30 and obj['y'] > 280:
            if obj['special']:
                # Special objects need both baskets
                return abs(obj['x'] - self.p1_basket_pos) < 30
            return True
        
        return False
    
    def _check_catches(self):
        """Check for catches (called when baskets move)."""
        for obj in self.falling_objects:
            if obj['y'] > 280 and self._check_catch(obj):
                # Caught!
                if obj['special']:
                    self.caught_special += 1
                    self.score += 5
                else:
                    self.caught_regular += 1
                    self.score += 1
                
                self.canvas.delete(f"object_{obj['id']}")
                if obj['id'] in self.special_objects:
                    self.special_objects.remove(obj['id'])
                self.falling_objects.remove(obj)
                self.score_label.config(text=f"Score: {int(self.score)}")
    
    def start(self):
        """Start the mini-game."""
        self.time_remaining = self.time_limit
        self.caught_regular = 0
        self.caught_special = 0
        self.missed = 0
        self.score = 0.0
        self.completed = False
        self.falling_objects = []
        self.special_objects = []
        self.object_id_counter = 0
        
        # Clear canvas
        self.canvas.delete("all")
        self._draw_baskets()
        
        self._update_timer()
        if self.widget:
            try:
                root = self.widget.winfo_toplevel()
                if root.winfo_exists():
                    root.after(1000, self._spawn_object)
                    self._update_objects()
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
            if self.animation_id:
                self.widget.after_cancel(self.animation_id)
    
    def _stop_timer(self):
        """Stop the timer."""
        if self.widget:
            try:
                root = self.widget.winfo_toplevel()
                if root.winfo_exists():
                    if self.timer_id:
                        root.after_cancel(self.timer_id)
                        self.timer_id = None
                    if self.animation_id:
                        root.after_cancel(self.animation_id)
                        self.animation_id = None
            except tk.TclError:
                pass
    
    def reset(self):
        """Reset the mini-game."""
        super().reset()
        self.caught_regular = 0
        self.caught_special = 0
        self.missed = 0
        self.time_remaining = self.time_limit
        self.falling_objects = []
        self.special_objects = []
        self._stop_timer()
        if self.widget and self.canvas:
            self.canvas.delete("all")
            self._draw_baskets()
            self.score_label.config(text="Score: 0")
            self.status_label.config(text="Use arrow buttons to move your basket!", fg="black")

