"""
QUIZ GAME APPLICATION
An interactive Python quiz game to test knowledge on various topics
Created by: Ashley
Purpose: Learn Python while building a fun, interactive game
"""

import random
import time

# Quiz questions database - Easy to add more questions!
QUIZ_QUESTIONS = {
    "Python": [
        {
            "question": "What is the correct way to create a list in Python?",
            "options": ["list = []", "list = {}", "list = ()", "list = <>"],
            "correct": 0
        },
        {
            "question": "Which keyword is used to create a function in Python?",
            "options": ["function", "def", "define", "func"],
            "correct": 1
        },
        {
            "question": "What does 'len()' function do?",
            "options": ["Returns length of object", "Checks if item exists", "Deletes items", "Converts to list"],
            "correct": 0
        },
        {
            "question": "How do you add an item to a list?",
            "options": ["add()", "push()", "append()", "insert_item()"],
            "correct": 2
        },
        {
            "question": "What symbol is used for comments in Python?",
            "options": ["//", "/*", "#", "--"],
            "correct": 2
        }
    ],
    "General Knowledge": [
        {
            "question": "What is the capital of France?",
            "options": ["London", "Berlin", "Paris", "Madrid"],
            "correct": 2
        },
        {
            "question": "Which planet is closest to the Sun?",
            "options": ["Venus", "Mercury", "Earth", "Mars"],
            "correct": 1
        },
        {
            "question": "What is the largest ocean on Earth?",
            "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
            "correct": 3
        },
        {
            "question": "In what year did the Titanic sink?",
            "options": ["1912", "1915", "1920", "1905"],
            "correct": 0
        },
        {
            "question": "What is the smallest country in the world?",
            "options": ["Monaco", "Vatican City", "Luxembourg", "Malta"],
            "correct": 1
        }
    ],
    "Technology": [
        {
            "question": "What does 'HTML' stand for?",
            "options": ["Hyper Text Markup Language", "High Tech Modern Language", "Home Tool Markup Language", "Hyperlinks and Text Markup Language"],
            "correct": 0
        },
        {
            "question": "What does 'CSS' stand for?",
            "options": ["Computer Style Sheets", "Cascading Style Sheets", "Creative Style Sheets", "Coded Style Sheets"],
            "correct": 1
        },
        {
            "question": "Which company created JavaScript?",
            "options": ["Microsoft", "Apple", "Netscape", "Google"],
            "correct": 2
        },
        {
            "question": "What is the main purpose of a database?",
            "options": ["Store data", "Run programs", "Display websites", "Create graphics"],
            "correct": 0
        },
        {
            "question": "What year was the first iPhone released?",
            "options": ["2005", "2007", "2009", "2010"],
            "correct": 1
        }
    ]
}

class QuizGame:
    """
    A class to manage the quiz game.
    Handles questions, scoring, and game flow.
    """
    
    def __init__(self):
        """Initialize the game with default values."""
        self.score = 0
        self.total_questions = 0
        self.correct_answers = 0
        self.current_category = None
        self.start_time = None
    
    def display_welcome(self):
        """Display welcome message and instructions."""
        print("\n" + "="*60)
        print("🎮 WELCOME TO THE QUIZ GAME! 🎮")
        print("="*60)
        print("\n📋 Rules:")
        print("  • Choose a category to test your knowledge")
        print("  • Answer multiple-choice questions")
        print("  • Each correct answer = 10 points")
        print("  • Try to get the highest score!")
        print("\n" + "="*60 + "\n")
    
    def display_categories(self):
        """Display available quiz categories."""
        print("📚 CHOOSE A CATEGORY:\n")
        categories = list(QUIZ_QUESTIONS.keys())
        for i, category in enumerate(categories, 1):
            num_questions = len(QUIZ_QUESTIONS[category])
            print(f"{i}. {category} ({num_questions} questions)")
        
        return categories
    
    def get_category_choice(self, categories):
        """
        Get user's category choice.
        Returns the selected category.
        """
        while True:
            try:
                choice = int(input(f"\nEnter your choice (1-{len(categories)}): "))
                if 1 <= choice <= len(categories):
                    return categories[choice - 1]
                else:
                    print(f"❌ Please enter a number between 1 and {len(categories)}")
            except ValueError:
                print("❌ Invalid input! Please enter a number.")
    
    def ask_question(self, question_data, question_number, total):
        """
        Ask a single question and get the answer.
        Returns True if correct, False if wrong.
        """
        print(f"\n{'='*60}")
        print(f"Question {question_number}/{total}")
        print(f"{'='*60}")
        print(f"\n❓ {question_data['question']}\n")
        
        # Display options
        for i, option in enumerate(question_data['options'], 1):
            print(f"   {i}. {option}")
        
        # Get user answer
        while True:
            try:
                answer = int(input("\nYour answer (1-4): "))
                if 1 <= answer <= 4:
                    answer_index = answer - 1
                    break
                else:
                    print("❌ Please enter a number between 1 and 4")
            except ValueError:
                print("❌ Invalid input! Please enter a number.")
        
        # Check if correct
        if answer_index == question_data['correct']:
            print("✅ CORRECT! +10 points")
            return True
        else:
            correct_option = question_data['options'][question_data['correct']]
            print(f"❌ WRONG! The correct answer was: {correct_option}")
            return False
    
    def run_quiz(self, category):
        """
        Run the complete quiz for selected category.
        """
        self.current_category = category
        questions = QUIZ_QUESTIONS[category]
        self.total_questions = len(questions)
        self.correct_answers = 0
        self.score = 0
        
        # Shuffle questions for variety
        shuffled_questions = random.sample(questions, len(questions))
        
        print(f"\n\n🎯 Starting {category} Quiz!")
        print(f"📝 {self.total_questions} questions\n")
        time.sleep(1)  # Brief pause for effect
        
        # Ask each question
        for i, question in enumerate(shuffled_questions, 1):
            if self.ask_question(question, i, self.total_questions):
                self.correct_answers += 1
                self.score += 10
            
            # Brief pause between questions
            time.sleep(0.5)
    
    def display_results(self):
        """Display quiz results and statistics."""
        percentage = (self.correct_answers / self.total_questions * 100) if self.total_questions > 0 else 0
        
        print("\n\n" + "="*60)
        print("🏆 QUIZ COMPLETE! HERE ARE YOUR RESULTS 🏆")
        print("="*60)
        print(f"\n📊 Category: {self.current_category}")
        print(f"✅ Correct Answers: {self.correct_answers}/{self.total_questions}")
        print(f"🎯 Percentage: {percentage:.1f}%")
        print(f"⭐ Total Score: {self.score} points")
        
        # Display performance feedback
        print("\n📈 Performance:")
        if percentage == 100:
            print("🌟 PERFECT SCORE! You're a quiz master!")
        elif percentage >= 80:
            print("🎉 Excellent! Great job!")
        elif percentage >= 60:
            print("👍 Good effort! Keep practicing!")
        else:
            print("💪 Keep learning! You'll improve!")
        
        print("\n" + "="*60 + "\n")
    
    def play_again(self):
        """Ask user if they want to play again."""
        while True:
            choice = input("Would you like to play again? (yes/no): ").strip().lower()
            if choice in ["yes", "y"]:
                return True
            elif choice in ["no", "n"]:
                return False
            else:
                print("❌ Please enter 'yes' or 'no'")
    
    def display_goodbye(self):
        """Display goodbye message."""
        print("\n" + "="*60)
        print("👋 Thanks for playing the Quiz Game!")
        print("🚀 Keep learning and come back soon!")
        print("="*60 + "\n")

def main():
    """
    Main program function.
    Controls the game flow.
    """
    game = QuizGame()
    game.display_welcome()
    
    while True:
        # Get category choice
        categories = game.display_categories()
        selected_category = game.get_category_choice(categories)
        
        # Run the quiz
        game.run_quiz(selected_category)
        
        # Show results
        game.display_results()
        
        # Ask to play again
        if not game.play_again():
            game.display_goodbye()
            break

# Run the program
if __name__ == "__main__":
    main()
