"""
Main entry point for Steal or Share game.
"""

import tkinter as tk
from game_engine import GameEngine
from gui.setup_window import SetupWindow
from gui.main_window import MainWindow
from gui.round_window import RoundWindow
from gui.decision_window import DecisionWindow
from gui.results_window import ResultsWindow
from gui.power_selection_window import PowerSelectionWindow
from minigames import MultipleChoice


class GameController:
    """Controls the game flow and coordinates between components."""
    
    def __init__(self):
        """Initialize the game controller."""
        self.game_engine = GameEngine()
        self.main_window = None
        self.round_window = None
        self.current_minigame = None
        self.active_timers = []  # Track active timer IDs
    
    def start(self):
        """Start the game by showing setup window."""
        setup = SetupWindow(self._on_game_start)
        setup.run()
    
    def _on_game_start(self, player_names: list, num_rounds: int):
        """Handle game start from setup window."""
        self.game_engine.start_game(player_names, num_rounds)
        
        # Create main window
        self.main_window = MainWindow(self.game_engine, self._start_round)
        self.main_window.refresh()
        self.main_window.run()
    
    def _start_round(self):
        """Start a new round."""
        try:
            # Cancel any existing timers from previous round
            self._cancel_all_timers()
            
            # Select players
            self.game_engine.select_players()
            self.main_window.refresh()
            
            # Use multiple choice mini-game
            self.current_minigame = MultipleChoice()
            
            # Create round window
            self.round_window = RoundWindow(
                self.main_window.window,
                self.game_engine,
                self._on_minigame_complete
            )
            
            # Ensure window is displayed and ready
            self.round_window.window.lift()
            self.round_window.window.focus_force()
            self.round_window.window.update_idletasks()
            self.round_window.window.update()
            
            # Wait a bit longer to ensure widget hierarchy is fully established
            timer_id = self.round_window.window.after(200, self._create_and_start_minigame)
            self.active_timers.append(timer_id)
        except Exception as e:
            self.main_window.update_status(f"Error starting round: {str(e)}", "red")
            import traceback
            traceback.print_exc()
    
    def _create_and_start_minigame(self):
        """Create the minigame widget and start it."""
        try:
            if not self.round_window or not self.round_window.window.winfo_exists():
                return
            
            # Verify the container exists and is valid
            if not hasattr(self.round_window, 'minigame_container'):
                self.main_window.update_status("Error: minigame container not found", "red")
                return
            
            container = self.round_window.minigame_container
            try:
                if not container.winfo_exists():
                    self.main_window.update_status("Error: minigame container is invalid", "red")
                    return
            except tk.TclError:
                self.main_window.update_status("Error: minigame container is invalid", "red")
                return
            
            # Create and start mini-game
            minigame_widget = self.current_minigame.create_widget(container)
            self.round_window.set_minigame_widget(minigame_widget)
            
            # Update again to ensure widget is displayed
            self.round_window.window.update_idletasks()
            
            # Start mini-game
            if self.current_minigame:
                self.current_minigame.start()
            
            # Monitor mini-game completion
            timer_id = self.round_window.window.after(500, self._monitor_minigame)
            self.active_timers.append(timer_id)
        except Exception as e:
            self.main_window.update_status(f"Error creating minigame: {str(e)}", "red")
            import traceback
            traceback.print_exc()
    
    def _monitor_minigame(self):
        """Monitor mini-game completion."""
        try:
            if not self.round_window or not self.round_window.window.winfo_exists():
                return
            
            if self.current_minigame and self.current_minigame.is_completed():
                # Mini-game completed
                score, max_score = self.current_minigame.get_score()
                # Update the display
                pot = self.game_engine.calculate_pot(score, max_score)
                self.round_window.update_pot(pot)
                self.round_window.update_status(f"Mini-game complete! Pot: {pot} points")
                # Show decision after delay
                if self.round_window and self.round_window.window.winfo_exists():
                    timer_id = self.round_window.window.after(2000, self._show_decision)
                    self.active_timers.append(timer_id)
            else:
                # Check again in 500ms
                if self.round_window and self.round_window.window.winfo_exists():
                    timer_id = self.round_window.window.after(500, self._monitor_minigame)
                    self.active_timers.append(timer_id)
        except Exception as e:
            # Handle errors gracefully
            if self.round_window and self.round_window.window.winfo_exists():
                self.round_window.update_status(f"Error: {str(e)}", "red")
            import traceback
            traceback.print_exc()
    
    def _on_minigame_complete(self, score: float, max_score: float):
        """Handle mini-game completion (callback from round window)."""
        # This is called by the round window when mini-game completes
        # The actual handling is done in _monitor_minigame
        pass
    
    def _show_decision(self):
        """Show power selection, then decision window."""
        try:
            # Cancel all active timers before closing
            self._cancel_all_timers()
            
            # Stop minigame timers if any
            if self.current_minigame:
                try:
                    # Try to stop any timers in the minigame
                    if hasattr(self.current_minigame, '_stop_timer'):
                        self.current_minigame._stop_timer()
                except Exception:
                    pass
            
            if self.round_window:
                self.round_window.close()
            
            # Show power selection for both players first
            if not self.game_engine.current_players:
                return
            
            p1, p2 = self.game_engine.current_players
            self._power_selections_complete = 0
            self._total_players = 2
            self._p1 = p1
            self._p2 = p2
            
            # Show power selection for player 1 first
            self._show_power_selection_for_player(p1, self._on_player1_power_selected)
        except Exception as e:
            self.main_window.update_status(f"Error showing power selection: {str(e)}", "red")
            import traceback
            traceback.print_exc()
    
    def _show_power_selection_for_player(self, player, on_complete):
        """Show power selection window for a player."""
        power_window = PowerSelectionWindow(
            self.main_window.window,
            self.game_engine,
            player,
            on_complete
        )
    
    def _on_player1_power_selected(self, power):
        """Handle player 1 power selection."""
        # Now show power selection for player 2
        self._show_power_selection_for_player(self._p2, self._on_player2_power_selected)
    
    def _on_player2_power_selected(self, power):
        """Handle player 2 power selection."""
        # Both players have selected, show decision window
        self._show_decision_window()
    
    def _show_decision_window(self):
        """Show the decision window after power selections are complete."""
        try:
            decision_window = DecisionWindow(
                self.main_window.window,
                self.game_engine,
                self._on_decision_complete
            )
        except Exception as e:
            self.main_window.update_status(f"Error showing decision: {str(e)}", "red")
            import traceback
            traceback.print_exc()
    
    def _on_decision_complete(self, choice1: str, choice2: str, 
                              power_activations1: list = None, power_activations2: list = None):
        """Handle decision completion."""
        try:
            # Show results
            results_window = ResultsWindow(
                self.main_window.window,
                self.game_engine,
                choice1,
                choice2,
                power_activations1 or [],
                power_activations2 or [],
                self._on_results_close
            )
        except Exception as e:
            self.main_window.update_status(f"Error showing results: {str(e)}", "red")
            import traceback
            traceback.print_exc()
    
    def _cancel_all_timers(self):
        """Cancel all active timers."""
        if not self.round_window:
            self.active_timers.clear()
            return
        
        # Try to cancel timers if window exists
        timers_to_cancel = list(self.active_timers)  # Copy the list
        self.active_timers.clear()  # Clear immediately to prevent re-adding
        
        try:
            if self.round_window.window.winfo_exists():
                for timer_id in timers_to_cancel:
                    try:
                        self.round_window.window.after_cancel(timer_id)
                    except (tk.TclError, ValueError, AttributeError):
                        # Timer may have already been cancelled, is invalid, or window is being destroyed
                        pass
        except (tk.TclError, AttributeError):
            # Window may have been destroyed or is invalid
            pass
    
    def _on_results_close(self):
        """Handle results window close."""
        # Refresh main window
        self.main_window.refresh()
        
        # Check if game is over
        if self.game_engine.is_game_over():
            self.main_window._show_game_over()
        else:
            # Enable next round button
            self.main_window.enable_next_round()
            self.main_window.update_status("Round complete! Click 'Next Round' to continue.", "green")


def main():
    """Main entry point."""
    controller = GameController()
    controller.start()


if __name__ == "__main__":
    main()

