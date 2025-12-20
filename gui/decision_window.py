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
        self.power_activations: dict = {}  # Store power activations by player name
        self.timer_seconds = 30  # 30 seconds per player
        self.timer_id = None
        self.current_player_index = 0  # Track which player is currently choosing
        self.player_order = []  # Random order of players
        self.countdown_seconds = 10  # 10 second countdown before each player
        self.countdown_timer_id = None  # Timer for countdown
        self.mind_reader_revealed = {}  # Track mind reader reveals by player name
        
        # Determine player order - prioritize players with MindReaderPower to go second
        if self.game_engine.current_players:
            players = list(self.game_engine.current_players)
            # Check if any player has MindReaderPower
            mind_reader_players = [p for p in players if any(power.id == "mind_reader" for power in p.powers)]
            other_players = [p for p in players if p not in mind_reader_players]
            
            if mind_reader_players and other_players:
                # If there's a player with MindReaderPower and one without, 
                # ensure the MindReaderPower player goes second
                random.shuffle(other_players)
                random.shuffle(mind_reader_players)
                self.player_order = [other_players[0], mind_reader_players[0]]
            elif len(mind_reader_players) == 2:
                # Both players have MindReaderPower - random order
                random.shuffle(mind_reader_players)
                self.player_order = mind_reader_players
            else:
                # No MindReaderPower players or only one player - random order
                random.shuffle(players)
                self.player_order = players
        
        self._create_widgets()
        # Show warning and countdown before first player
        self._show_warning_before_player()
    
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
        
        # Powers display frame
        self.powers_frame = tk.Frame(content_frame)
        self.powers_frame.pack(pady=10)
        
        # Warning/countdown label (will be shown before each player)
        self.warning_label = tk.Label(
            content_frame,
            text="",
            font=("Arial", 16, "bold"),
            pady=20,
            fg="orange",
            wraplength=500
        )
        self.warning_label.pack()
    
    def _show_warning_before_player(self):
        """Show warning and countdown before showing player's decision."""
        if self.current_player_index >= len(self.player_order):
            # All players have chosen
            return
        
        current_player = self.player_order[self.current_player_index]
        
        # Hide buttons and clear them
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()
        
        # Hide powers frame to prevent showing previous player's powers
        for widget in self.powers_frame.winfo_children():
            widget.destroy()
        
        # Hide instructions initially
        self.instructions_label.config(text="", fg="black")
        
        # Clear status label to hide previous player's choice
        self.status_label.config(text="", fg="black")
        
        # Show warning message (without revealing previous player's choice)
        if self.current_player_index == 0:
            warning_text = f"⚠️ WARNING: {current_player.name} will be FIRST to answer!\n\nGet ready... Decision time starts in:"
        else:
            warning_text = f"⚠️ WARNING: {current_player.name} will be NEXT to answer!\n\nGet ready... Decision time starts in:"
        
        self.warning_label.config(text=warning_text, fg="orange")
        
        # Reset countdown
        self.countdown_seconds = 10
        self._start_countdown()
    
    def _start_countdown(self):
        """Start countdown timer before showing player decision."""
        if self.countdown_seconds > 0:
            current_player = None
            if self.current_player_index < len(self.player_order):
                current_player = self.player_order[self.current_player_index]
            
            if current_player:
                # Don't show what previous player chose - just show who's next
                if self.current_player_index == 0:
                    countdown_text = f"⚠️ WARNING: {current_player.name} will be FIRST to answer!\n\nGet ready... Decision time starts in: {self.countdown_seconds}"
                else:
                    countdown_text = f"⚠️ WARNING: {current_player.name} will be NEXT to answer!\n\nGet ready... Decision time starts in: {self.countdown_seconds}"
                self.warning_label.config(text=countdown_text, fg="orange")
                self.countdown_seconds -= 1
                self.countdown_timer_id = self.window.after(1000, self._start_countdown)
            else:
                self._stop_countdown()
        else:
            # Countdown finished, show player decision
            self._stop_countdown()
            self.warning_label.config(text="")
            # Clear status label again to ensure no previous choice info is shown
            self.status_label.config(text="", fg="black")
            self._show_current_player_decision()
    
    def _stop_countdown(self):
        """Stop the countdown timer."""
        if self.countdown_timer_id:
            self.window.after_cancel(self.countdown_timer_id)
            self.countdown_timer_id = None
    
    def _show_current_player_decision(self):
        """Show decision interface for the current player."""
        # Clear previous buttons and powers
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()
        for widget in self.powers_frame.winfo_children():
            widget.destroy()
        
        if self.current_player_index >= len(self.player_order):
            # All players have chosen
            return
        
        current_player = self.player_order[self.current_player_index]
        opponent = [p for p in self.player_order if p != current_player][0] if len(self.player_order) > 1 else None
        
        # Reset timer to 30 seconds for this player
        self.timer_seconds = 30
        self._stop_timer()  # Stop any existing timer
        self._start_timer()  # Start new timer for this player
        
        # Initialize power activations for this player
        if current_player.name not in self.power_activations:
            self.power_activations[current_player.name] = []
        
        # Show player's powers
        if current_player.powers:
            powers_label = tk.Label(
                self.powers_frame,
                text=f"{current_player.name}'s Powers:",
                font=("Arial", 12, "bold"),
                pady=5
            )
            powers_label.pack()
            
            powers_list_frame = tk.Frame(self.powers_frame)
            powers_list_frame.pack(pady=5)
            
            for power in current_player.powers:
                power_frame = tk.Frame(powers_list_frame, relief=tk.RIDGE, borderwidth=1, bg="#F5F5F5")
                power_frame.pack(side=tk.LEFT, padx=5, pady=5)
                
                power_name_label = tk.Label(
                    power_frame,
                    text=power.name,
                    font=("Arial", 10, "bold"),
                    bg="#F5F5F5"
                )
                power_name_label.pack()
                
                # Add activation buttons for certain powers
                if power.id == "mind_reader":
                    can_use = power.can_use() and current_player.name not in self.mind_reader_revealed
                    activate_btn = tk.Button(
                        power_frame,
                        text="Use" if can_use else "Used",
                        command=lambda p=power: self._activate_power(current_player.name, p.id, opponent) if can_use else None,
                        font=("Arial", 9),
                        bg="#9C27B0" if can_use else "#CCCCCC",
                        fg="white",
                        padx=10,
                        pady=2,
                        state=tk.NORMAL if can_use else tk.DISABLED
                    )
                    activate_btn.pack(pady=2)
                elif power.id == "reputation_scanner":
                    can_use = power.can_use()
                    activate_btn = tk.Button(
                        power_frame,
                        text="Use" if can_use else "Used",
                        command=lambda p=power: self._activate_power(current_player.name, p.id, opponent) if can_use else None,
                        font=("Arial", 9),
                        bg="#2196F3" if can_use else "#CCCCCC",
                        fg="white",
                        padx=10,
                        pady=2,
                        state=tk.NORMAL if can_use else tk.DISABLED
                    )
                    activate_btn.pack(pady=2)
        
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
    
    def _activate_power(self, player_name: str, power_id: str, opponent):
        """Activate a power for the current player."""
        if player_name not in self.power_activations:
            self.power_activations[player_name] = []
        
        if power_id not in self.power_activations[player_name]:
            self.power_activations[player_name].append(power_id)
        
        # Handle specific power effects in UI
        if power_id == "mind_reader":
            # Show opponent's choice early (if available)
            if opponent and opponent.name in self.choices:
                opponent_choice = self.choices[opponent.name]
                choice_text = "SHARE" if opponent_choice == "share" else "STEAL"
                self.status_label.config(
                    text=f"Mind Reader: {opponent.name} chose {choice_text}!",
                    fg="purple",
                    font=("Arial", 14, "bold")
                )
                self.mind_reader_revealed[player_name] = True
            else:
                # Check if player went first (no opponent choice available yet)
                if self.current_player_index == 0:
                    # Player went first, so mind reader failed
                    self.status_label.config(
                        text=f"❌ Mind Reader failed! {opponent.name if opponent else 'Opponent'} hasn't answered yet.",
                        fg="red",
                        font=("Arial", 12, "bold")
                    )
                    # Don't mark as used since it failed - allow them to use it later if possible
                    if power_id in self.power_activations[player_name]:
                        self.power_activations[player_name].remove(power_id)
                else:
                    # Player went second but opponent hasn't chosen yet (shouldn't happen normally)
                    self.status_label.config(
                        text=f"Mind Reader activated! You'll see {opponent.name if opponent else 'opponent'}'s choice 3 seconds before reveal.",
                        fg="purple",
                        font=("Arial", 12)
                    )
        elif power_id == "reputation_scanner":
            if opponent:
                share_rate = opponent.get_share_rate() * 100
                last_choices = [ch for _, ch, _, _ in opponent.choice_history[-3:]]
                choices_text = ", ".join([ch.upper() for ch in last_choices]) if last_choices else "None"
                self.status_label.config(
                    text=f"Reputation Scanner: {opponent.name} has {share_rate:.0f}% Share rate. Last 3: {choices_text}",
                    fg="blue",
                    font=("Arial", 12)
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
            # Show warning and countdown before next player's decision
            self.window.after(1500, self._show_warning_before_player)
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
                        # Show warning and countdown before next player's decision
                        self.window.after(1500, self._show_warning_before_player)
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
                        self.window.after(500, self._show_warning_before_player)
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
    
    def _stop_all_timers(self):
        """Stop all timers (countdown and decision timer)."""
        self._stop_countdown()
        self._stop_timer()
    
    def _complete(self):
        """Complete the decision phase."""
        if not self.game_engine.current_players:
            return
        
        # Stop all timers before completing
        self._stop_all_timers()
        
        p1, p2 = self.game_engine.current_players
        choice1 = self.choices.get(p1.name, "share")
        choice2 = self.choices.get(p2.name, "share")
        power_activations1 = self.power_activations.get(p1.name, [])
        power_activations2 = self.power_activations.get(p2.name, [])
        
        self.window.destroy()
        self.on_decision_complete(choice1, choice2, power_activations1, power_activations2)

