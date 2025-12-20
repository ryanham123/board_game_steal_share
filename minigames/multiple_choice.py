"""
Multiple Choice Questions mini-game.
Players answer 5 multiple choice questions.
"""

import tkinter as tk
import html
import random
from typing import Tuple, List, Dict
from minigames.base import BaseMinigame

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False


class MultipleChoice(BaseMinigame):
    """Multiple choice questions mini-game."""
    
    # Fallback question bank - used if API is unavailable
    FALLBACK_QUESTIONS = [
        {
            "question": "What is the capital of France?",
            "options": ["London", "Berlin", "Paris", "Madrid"],
            "correct": 2  # 0-indexed
        },
        {
            "question": "What is 2 + 2?",
            "options": ["3", "4", "5", "6"],
            "correct": 1
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["Venus", "Mars", "Jupiter", "Saturn"],
            "correct": 1
        },
        {
            "question": "What is the largest ocean on Earth?",
            "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
            "correct": 3
        },
        {
            "question": "How many continents are there?",
            "options": ["5", "6", "7", "8"],
            "correct": 2
        }
    ]
    
    @staticmethod
    def _fetch_questions_from_api(num_questions: int = 5) -> List[Dict]:
        """
        Fetch questions from Open Trivia Database API.
        
        Args:
            num_questions: Number of questions to fetch
            
        Returns:
            List of question dictionaries, or empty list if fetch fails
        """
        if not REQUESTS_AVAILABLE:
            return []
        
        try:
            # Fetch questions from Open Trivia Database (free, no API key needed)
            url = f"https://opentdb.com/api.php?amount={num_questions}&type=multiple"
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get("response_code") != 0:
                # API returned an error code
                return []
            
            questions = []
            for item in data.get("results", []):
                # Decode HTML entities in question and answers
                question_text = html.unescape(item["question"])
                correct_answer = html.unescape(item["correct_answer"])
                incorrect_answers = [html.unescape(ans) for ans in item["incorrect_answers"]]
                
                # Combine all answers and shuffle
                all_answers = [correct_answer] + incorrect_answers
                random.shuffle(all_answers)
                
                # Find the index of the correct answer after shuffling
                correct_index = all_answers.index(correct_answer)
                
                questions.append({
                    "question": question_text,
                    "options": all_answers,
                    "correct": correct_index
                })
            
            return questions
        except Exception as e:
            # If API fails, return empty list (will use fallback)
            print(f"Failed to fetch questions from API: {e}")
            return []
    
    def __init__(self):
        """Initialize the Multiple Choice mini-game."""
        super().__init__()
        self.max_score = 100.0  # 20 points per question
        self.current_question = 0
        self.answers = []  # Store player answers
        self.correct_count = 0  # Track number of correct answers
        self.selected_answer = None
        self.widget = None
        self.question_label = None
        self.option_buttons = []
        self.status_label = None
        self.pot_label = None  # Display pot size
        self.stats_label = None  # Display questions answered and correct count
        self.next_button = None
        self.questions = []  # Will be loaded when game starts
    
    def get_name(self) -> str:
        """Get mini-game name."""
        return "Multiple Choice Quiz"
    
    def get_duration(self) -> int:
        """Get duration in seconds (estimated)."""
        return 120  # 2 minutes for 5 questions
    
    def get_max_score(self) -> float:
        """Get maximum score."""
        return 100.0
    
    def _calculate_pot(self) -> int:
        """
        Calculate pot size based on current performance.
        
        Formula: Base Pot (10) × (1 + Performance Multiplier × 2)
        Where Performance Multiplier = score / max_score
        """
        if self.max_score <= 0:
            return 10  # Minimum pot
        
        base_pot = 10
        performance_multiplier = min(self.score / self.max_score, 1.0)  # Cap at 1.0
        final_pot = int(base_pot * (1 + performance_multiplier * 2))
        
        # Ensure pot is at least 10 and at most 30
        final_pot = max(10, min(30, final_pot))
        return final_pot
    
    def create_widget(self, parent: tk.Widget) -> tk.Widget:
        """Create the mini-game widget."""
        try:
            if not parent.winfo_exists():
                raise ValueError("Parent widget does not exist")
        except tk.TclError as e:
            raise ValueError(f"Invalid parent widget: {e}")
        
        self.widget = tk.Frame(parent, bg="white")
        
        # Title
        title = tk.Label(
            self.widget,
            text="Multiple Choice Quiz",
            font=("Arial", 18, "bold"),
            bg="white",
            pady=10
        )
        title.pack()
        
        # Progress indicator
        self.progress_label = tk.Label(
            self.widget,
            text="Question 1 of 5",
            font=("Arial", 12),
            bg="white",
            pady=5
        )
        self.progress_label.pack()
        
        # Pot size display
        self.pot_label = tk.Label(
            self.widget,
            text="Pot Size: 10 points",
            font=("Arial", 13, "bold"),
            bg="white",
            fg="#FF6B35",
            pady=5
        )
        self.pot_label.pack()
        
        # Statistics display (questions answered and correct count)
        self.stats_label = tk.Label(
            self.widget,
            text="Questions Answered: 0 | Correct: 0",
            font=("Arial", 12),
            bg="white",
            pady=5
        )
        self.stats_label.pack()
        
        # Question frame
        question_frame = tk.Frame(self.widget, bg="white", pady=20)
        question_frame.pack(fill=tk.BOTH, expand=True, padx=20)
        
        self.question_label = tk.Label(
            question_frame,
            text="",
            font=("Arial", 14),
            bg="white",
            wraplength=500,
            justify=tk.CENTER,
            pady=10
        )
        self.question_label.pack()
        
        # Options frame
        self.options_frame = tk.Frame(question_frame, bg="white")
        self.options_frame.pack(pady=20)
        
        # Status label
        self.status_label = tk.Label(
            self.widget,
            text="Select your answer",
            font=("Arial", 12),
            bg="white",
            pady=10
        )
        self.status_label.pack()
        
        # Navigation buttons
        nav_frame = tk.Frame(self.widget, bg="white")
        nav_frame.pack(pady=10)
        
        self.next_button = tk.Button(
            nav_frame,
            text="Next Question",
            command=self._next_question,
            font=("Arial", 12),
            state=tk.DISABLED,
            padx=20,
            pady=5
        )
        self.next_button.pack()
        
        return self.widget
    
    def _select_answer(self, option_index: int):
        """Handle answer selection."""
        if self.completed:
            return
        
        # Clear previous selection
        for i, btn in enumerate(self.option_buttons):
            if i == option_index:
                btn.config(relief=tk.SUNKEN, bg="#4CAF50", fg="white")
            else:
                btn.config(relief=tk.RAISED, bg="SystemButtonFace", fg="black")
        
        self.selected_answer = option_index
        self.next_button.config(state=tk.NORMAL)
        self.status_label.config(text="Answer selected! Click 'Next Question' to continue.")
    
    def _next_question(self):
        """Move to next question or finish quiz."""
        if self.selected_answer is None:
            return
        
        # Store the answer
        self.answers.append(self.selected_answer)
        
        # Check if correct
        current_q = self.questions[self.current_question]
        is_correct = self.selected_answer == current_q["correct"]
        
        if is_correct:
            self.score += 20.0  # 20 points per correct answer
            self.correct_count += 1
            self.status_label.config(text="Correct! ✓", fg="green")
        else:
            self.status_label.config(
                text=f"Incorrect. The correct answer was: {current_q['options'][current_q['correct']]}",
                fg="red"
            )
        
        # Update displays
        pot_size = self._calculate_pot()
        self.pot_label.config(text=f"Pot Size: {pot_size} points")
        questions_answered = len(self.answers)
        self.stats_label.config(text=f"Questions Answered: {questions_answered} | Correct: {self.correct_count}")
        
        # Move to next question
        self.current_question += 1
        self.selected_answer = None
        
        if self.current_question >= len(self.questions):
            # Quiz complete
            self._finish_quiz()
        else:
            # Show next question after a brief delay
            self.widget.after(1500, self._display_question)
    
    def _display_question(self):
        """Display the current question."""
        if self.current_question >= len(self.questions):
            return
        
        # Update progress
        self.progress_label.config(text=f"Question {self.current_question + 1} of {len(self.questions)}")
        
        # Get current question
        current_q = self.questions[self.current_question]
        
        # Update question text
        self.question_label.config(text=current_q["question"])
        
        # Clear previous options
        for btn in self.option_buttons:
            btn.destroy()
        self.option_buttons = []
        
        # Create option buttons
        for i, option in enumerate(current_q["options"]):
            btn = tk.Button(
                self.options_frame,
                text=f"{chr(65 + i)}. {option}",  # A, B, C, D
                command=lambda idx=i: self._select_answer(idx),
                font=("Arial", 12),
                width=40,
                height=2,
                relief=tk.RAISED,
                anchor=tk.W,
                padx=10
            )
            btn.pack(pady=5, fill=tk.X)
            self.option_buttons.append(btn)
        
        # Reset status
        self.status_label.config(text="Select your answer", fg="black")
        self.next_button.config(state=tk.DISABLED)
        
        # Update pot and stats displays
        pot_size = self._calculate_pot()
        self.pot_label.config(text=f"Pot Size: {pot_size} points")
        questions_answered = len(self.answers)
        self.stats_label.config(text=f"Questions Answered: {questions_answered} | Correct: {self.correct_count}")
    
    def _finish_quiz(self):
        """Finish the quiz and mark as completed."""
        self.completed = True
        self.status_label.config(
            text=f"Quiz Complete! Final Score: {int(self.score)} / 100",
            fg="blue",
            font=("Arial", 14, "bold")
        )
        self.next_button.config(text="Quiz Complete", state=tk.DISABLED)
        
        # Disable all option buttons
        for btn in self.option_buttons:
            btn.config(state=tk.DISABLED)
    
    def start(self):
        """Start the mini-game."""
        self.score = 0.0
        self.completed = False
        self.current_question = 0
        self.answers = []
        self.correct_count = 0
        self.selected_answer = None
        
        # Fetch questions from API or use fallback
        api_questions = self._fetch_questions_from_api(5)
        if api_questions:
            self.questions = api_questions
        else:
            # Use fallback questions and shuffle them for variety
            self.questions = self.FALLBACK_QUESTIONS.copy()
            random.shuffle(self.questions)
        
        # Display first question
        if self.widget:
            self._display_question()
    
    def reset(self):
        """Reset the mini-game."""
        super().reset()
        self.current_question = 0
        self.answers = []
        self.correct_count = 0
        self.selected_answer = None
        
        # Fetch new questions from API or use fallback
        api_questions = self._fetch_questions_from_api(5)
        if api_questions:
            self.questions = api_questions
        else:
            # Use fallback questions and shuffle them for variety
            self.questions = self.FALLBACK_QUESTIONS.copy()
            random.shuffle(self.questions)
        
        if self.widget:
            self._display_question()
            self.pot_label.config(text="Pot Size: 10 points")
            self.stats_label.config(text="Questions Answered: 0 | Correct: 0")
            self.status_label.config(text="Select your answer", fg="black")

