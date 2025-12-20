"""
Power selection window for Steal or Share game.
Allows players to choose between two randomly selected powers.
"""

import tkinter as tk
from typing import Callable, Optional
from game_engine import GameEngine
from player import Player
from powers import Power


class PowerSelectionWindow:
    """Window for players to select a power."""
    
    def __init__(self, parent, game_engine: GameEngine, player: Player, 
                 on_power_selected: Callable[[Power], None]):
        """
        Initialize power selection window.
        
        Args:
            parent: Parent window
            game_engine: The game engine instance
            player: Player selecting a power
            on_power_selected: Callback with selected power when choice is made
        """
        self.parent = parent
        self.game_engine = game_engine
        self.player = player
        self.on_power_selected = on_power_selected
        
        self.window = tk.Toplevel(parent)
        self.window.title(f"Power Selection - {player.name}")
        # Get screen dimensions and set to half screen on right
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        window_width = screen_width // 2
        window_height = screen_height
        x_position = screen_width // 2  # Position on right half
        self.window.geometry(f"{window_width}x{window_height}+{x_position}+0")
        self.window.transient(parent)
        self.window.grab_set()
        self.window.protocol("WM_DELETE_WINDOW", lambda: None)  # Prevent closing
        
        self.timer_seconds = 15  # 15 seconds to choose
        self.timer_id = None
        self.selected_power = None
        self.countdown_seconds = 10  # 10 second countdown before power selection
        self.countdown_timer_id = None
        self.showing_warning = True
        
        # Get two random powers for selection
        exclude_power_ids = [p.id for p in player.powers]
        self.available_powers = game_engine.get_random_powers(count=2, exclude=exclude_power_ids)
        
        # If we got fewer than 2 powers, duplicate one (shouldn't happen with 12 powers)
        while len(self.available_powers) < 2:
            additional = game_engine.get_random_powers(count=1, exclude=exclude_power_ids + [p.id for p in self.available_powers])
            if additional:
                self.available_powers.extend(additional)
            else:
                break
        
        self._create_widgets()
        # Show warning and countdown before power selection
        self._show_warning_before_selection()
    
    def _create_widgets(self):
        """Create and layout all widgets."""
        # Header
        header_frame = tk.Frame(self.window, bg="#673AB7", height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text=f"Choose Your Power, {self.player.name}!",
            font=("Arial", 20, "bold"),
            bg="#673AB7",
            fg="white"
        )
        title_label.pack(pady=20)
        
        # Main content area
        content_frame = tk.Frame(self.window)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        # Instructions
        self.instructions_label = tk.Label(
            content_frame,
            text="",
            font=("Arial", 14),
            wraplength=500,
            pady=20
        )
        self.instructions_label.pack()
        
        # Warning/countdown label (will be shown before power selection)
        self.warning_label = tk.Label(
            content_frame,
            text="",
            font=("Arial", 16, "bold"),
            pady=20,
            fg="orange",
            wraplength=500
        )
        self.warning_label.pack()
        
        # Timer
        self.timer_label = tk.Label(
            content_frame,
            text=f"Time remaining: {self.timer_seconds} seconds",
            font=("Arial", 16, "bold"),
            fg="red",
            pady=10
        )
        self.timer_label.pack()
        
        # Powers frame
        self.powers_frame = tk.Frame(content_frame)
        self.powers_frame.pack(fill=tk.BOTH, expand=True, pady=20)
        
        # Powers will be shown after countdown
    
    def _create_power_widget(self, parent, power: Power, index: int) -> tk.Frame:
        """Create a widget for displaying and selecting a power."""
        frame = tk.Frame(parent, relief=tk.RAISED, borderwidth=3, bg="#E1BEE7")
        frame.pack_propagate(False)
        
        # Tier badge
        tier_colors = {1: "#4CAF50", 2: "#2196F3", 3: "#FF9800", 4: "#F44336"}
        tier_color = tier_colors.get(power.tier, "#9E9E9E")
        
        tier_frame = tk.Frame(frame, bg=tier_color, height=40)
        tier_frame.pack(fill=tk.X)
        tier_frame.pack_propagate(False)
        
        tier_label = tk.Label(
            tier_frame,
            text=f"Tier {power.tier}",
            font=("Arial", 12, "bold"),
            bg=tier_color,
            fg="white"
        )
        tier_label.pack(pady=10)
        
        # Power name
        name_label = tk.Label(
            frame,
            text=power.name,
            font=("Arial", 18, "bold"),
            bg="#E1BEE7",
            pady=15
        )
        name_label.pack()
        
        # Power description
        desc_label = tk.Label(
            frame,
            text=power.description,
            font=("Arial", 12),
            bg="#E1BEE7",
            wraplength=200,
            justify=tk.CENTER,
            pady=10,
            padx=15
        )
        desc_label.pack()
        
        # Select button
        select_btn = tk.Button(
            frame,
            text="SELECT THIS POWER",
            command=lambda: self._select_power(power),
            font=("Arial", 14, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=20,
            pady=15,
            cursor="hand2"
        )
        select_btn.pack(pady=20)
        
        return frame
    
    def _show_warning_before_selection(self):
        """Show warning and countdown before showing power selection."""
        # Hide power selection initially
        for widget in self.powers_frame.winfo_children():
            widget.destroy()
        
        self.instructions_label.config(text="", fg="black")
        
        # Show warning message
        warning_text = f"⚠️ WARNING: {self.player.name} will select a power!\n\nGet ready... Selection time starts in:"
        self.warning_label.config(text=warning_text, fg="orange")
        
        # Reset countdown
        self.countdown_seconds = 10
        self._start_countdown()
    
    def _start_countdown(self):
        """Start countdown timer before showing power selection."""
        if self.countdown_seconds > 0 and self.showing_warning:
            countdown_text = f"⚠️ WARNING: {self.player.name} will select a power!\n\nGet ready... Selection time starts in: {self.countdown_seconds}"
            self.warning_label.config(text=countdown_text, fg="orange")
            self.countdown_seconds -= 1
            self.countdown_timer_id = self.window.after(1000, self._start_countdown)
        else:
            # Countdown finished, show power selection
            self._stop_countdown()
            self.showing_warning = False
            self.warning_label.config(text="")
            self._show_power_selection()
            self._start_timer()
    
    def _stop_countdown(self):
        """Stop the countdown timer."""
        if self.countdown_timer_id:
            self.window.after_cancel(self.countdown_timer_id)
            self.countdown_timer_id = None
    
    def _show_power_selection(self):
        """Show the power selection interface."""
        # Update instructions
        self.instructions_label.config(
            text="Select one of the two powers below. This power will be permanent for the rest of the game!",
            fg="black"
        )
        
        # Power 1
        if len(self.available_powers) > 0:
            power1_frame = self._create_power_widget(self.powers_frame, self.available_powers[0], 0)
            power1_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=15)
        
        # Power 2
        if len(self.available_powers) > 1:
            power2_frame = self._create_power_widget(self.powers_frame, self.available_powers[1], 1)
            power2_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=15)
        elif len(self.available_powers) == 1:
            # Only one power available, auto-select it
            self.window.after(1000, lambda: self._select_power(self.available_powers[0]))
    
    def _select_power(self, power: Power):
        """Handle power selection."""
        if self.selected_power:
            return  # Already selected
        
        self.selected_power = power
        self._stop_timer()
        
        # Show confirmation
        self.timer_label.config(
            text=f"Selected: {power.name}!",
            fg="green",
            font=("Arial", 16, "bold")
        )
        
        # Close after short delay
        self.window.after(1000, self._complete)
    
    def _start_timer(self):
        """Start the countdown timer."""
        if self.timer_seconds > 0 and not self.selected_power and not self.showing_warning:
            self.timer_label.config(text=f"Time remaining: {self.timer_seconds} seconds")
            self.timer_seconds -= 1
            self.timer_id = self.window.after(1000, self._start_timer)
        elif not self.selected_power and not self.showing_warning:
            # Time's up - select first power by default
            if self.available_powers:
                self._select_power(self.available_powers[0])
    
    def _stop_timer(self):
        """Stop the countdown timer."""
        if self.timer_id:
            self.window.after_cancel(self.timer_id)
            self.timer_id = None
    
    def _complete(self):
        """Complete the power selection."""
        if self.selected_power:
            self.player.add_power(self.selected_power)
            self.window.destroy()
            self.on_power_selected(self.selected_power)

