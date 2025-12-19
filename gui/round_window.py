"""
Round window for displaying mini-game and pot information.
"""

import tkinter as tk
from typing import Callable, Tuple
from game_engine import GameEngine


class RoundWindow:
    """Window for displaying round information and mini-game."""
    
    def __init__(self, parent, game_engine: GameEngine, on_minigame_complete: Callable[[float, float], None]):
        """
        Initialize round window.
        
        Args:
            parent: Parent window
            game_engine: The game engine instance
            on_minigame_complete: Callback with (score, max_score) when mini-game completes
        """
        self.parent = parent
        self.game_engine = game_engine
        self.on_minigame_complete = on_minigame_complete
        
        self.window = tk.Toplevel(parent)
        self.window.title("Round in Progress - Game")
        # Get screen dimensions and set to half screen on right
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        window_width = screen_width // 2
        window_height = screen_height
        x_position = screen_width // 2  # Position on right half
        self.window.geometry(f"{window_width}x{window_height}+{x_position}+0")
        self.window.transient(parent)
        self.window.grab_set()
        self.window.protocol("WM_DELETE_WINDOW", self._on_close)
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create and layout all widgets."""
        # Header (compact)
        header_frame = tk.Frame(self.window, bg="#2196F3", height=50)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        if self.game_engine.current_players:
            p1, p2 = self.game_engine.current_players
            title_text = f"Round {self.game_engine.current_round + 1}: {p1.name} & {p2.name}"
        else:
            title_text = f"Round {self.game_engine.current_round + 1}"
        
        title_label = tk.Label(
            header_frame,
            text=title_text,
            font=("Arial", 16, "bold"),
            bg="#2196F3",
            fg="white"
        )
        title_label.pack(pady=10)
        
        # Content frame
        content_frame = tk.Frame(self.window)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        # Mini-game area (main focus - takes most space)
        minigame_frame = tk.Frame(content_frame, relief=tk.SUNKEN, borderwidth=2, bg="white")
        minigame_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.minigame_container = minigame_frame
        
        # Info bar at bottom (compact)
        info_bar = tk.Frame(content_frame, bg="#F5F5F5", height=60)
        info_bar.pack(fill=tk.X, pady=5)
        info_bar.pack_propagate(False)
        
        # Pot display
        pot_frame = tk.Frame(info_bar)
        pot_frame.pack(side=tk.LEFT, padx=15, pady=10)
        
        pot_label = tk.Label(
            pot_frame,
            text="Pot:",
            font=("Arial", 12),
            bg="#F5F5F5"
        )
        pot_label.pack(side=tk.LEFT, padx=5)
        
        self.pot_value_label = tk.Label(
            pot_frame,
            text="Calculating...",
            font=("Arial", 14, "bold"),
            fg="green",
            bg="#F5F5F5"
        )
        self.pot_value_label.pack(side=tk.LEFT, padx=5)
        
        # Status
        self.status_label = tk.Label(
            info_bar,
            text="Mini-game in progress...",
            font=("Arial", 12),
            bg="#F5F5F5",
            padx=15
        )
        self.status_label.pack(side=tk.LEFT, padx=15)
    
    def set_minigame_widget(self, widget):
        """
        Set the mini-game widget to display.
        
        Args:
            widget: Tkinter widget to display in mini-game area
        """
        try:
            # Ensure container exists and is valid
            if not hasattr(self, 'minigame_container'):
                return
            if not self.minigame_container.winfo_exists():
                return
            
            # Verify widget exists and is valid
            if not widget:
                return
            try:
                if not widget.winfo_exists():
                    return
            except tk.TclError:
                # Widget is invalid
                return
            
            # Verify widget's parent is the container
            try:
                widget_parent = widget.master
                if widget_parent != self.minigame_container:
                    # Widget's parent doesn't match container
                    print(f"Warning: Widget parent mismatch. Expected container, got {widget_parent}")
                    return
            except (tk.TclError, AttributeError) as e:
                # Widget is invalid or has no master
                print(f"Warning: Cannot verify widget parent: {e}")
                return
            
            # Get list of existing children to clear (excluding our new widget)
            existing_children = []
            try:
                for w in self.minigame_container.winfo_children():
                    if w != widget:
                        existing_children.append(w)
            except tk.TclError:
                pass
            
            # Clear existing widgets (but not our new widget)
            for w in existing_children:
                try:
                    w.destroy()
                except tk.TclError:
                    pass
            
            # Verify widget is still valid after clearing
            try:
                if not widget.winfo_exists():
                    print("Warning: Widget became invalid after clearing container")
                    return
            except tk.TclError:
                print("Warning: Widget is invalid")
                return
            
            # Check if widget is already packed/gridded/placed and unpack if needed
            try:
                # Try to get pack info - if it raises an error, widget isn't packed
                widget.pack_info()
                # Widget is already packed, unpack it first
                widget.pack_forget()
            except tk.TclError:
                # Widget is not packed, which is fine - try grid/place too
                try:
                    widget.grid_info()
                    widget.grid_forget()
                except tk.TclError:
                    try:
                        widget.place_info()
                        widget.place_forget()
                    except tk.TclError:
                        pass  # Widget is not managed by any geometry manager
            
            # Pack the new widget
            widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        except tk.TclError as e:
            # Widget hierarchy issue - log but don't crash
            print(f"Warning: Could not set minigame widget: {e}")
            import traceback
            traceback.print_exc()
    
    def update_pot(self, pot_size: int):
        """
        Update pot size display.
        
        Args:
            pot_size: Current pot size
        """
        self.pot_value_label.config(text=f"{pot_size} points")
    
    def update_status(self, message: str):
        """
        Update status message.
        
        Args:
            message: Status message text
        """
        self.status_label.config(text=message)
    
    def _on_close(self):
        """Handle window close event."""
        # Prevent closing during active round
        pass
    
    def close(self):
        """Close the round window."""
        try:
            if self.window.winfo_exists():
                # Release grab before destroying
                try:
                    self.window.grab_release()
                except tk.TclError:
                    pass
                
                # Destroy the window
                self.window.destroy()
        except tk.TclError as e:
            # Window may already be destroyed or in an invalid state
            # This is okay - just log and continue
            print(f"Warning: Error closing round window: {e}")
        except Exception as e:
            # Any other error - log but don't crash
            print(f"Warning: Unexpected error closing round window: {e}")

