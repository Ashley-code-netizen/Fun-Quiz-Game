# 🎮 Quiz Game

An interactive Python command-line quiz game to test your knowledge across multiple categories!

## 📝 Description

This is a fun and engaging quiz game where you can:
- **Choose** from multiple quiz categories (Python, General Knowledge, Technology)
- **Answer** multiple-choice questions
- **Score** points for correct answers
- **Track** your performance with detailed statistics
- **Play again** with shuffled questions for variety

Perfect for learning Python game mechanics while having fun!

## 🎯 Purpose

This project was created to:
1. **Master Python OOP** - Using classes and objects to organize game logic
2. **Build Interactive Programs** - Creating engaging user experiences
3. **Practice Data Structures** - Working with dictionaries and lists
4. **Develop Game Mechanics** - Scoring, shuffling, random selection
5. **Learn Time Management** - Using the `time` module for pacing

## ✨ Features

✅ **Multiple Categories** - Python, General Knowledge, Technology  
✅ **Multiple Questions** - 5 questions per category  
✅ **Shuffled Questions** - Different order each game for variety  
✅ **Score Tracking** - 10 points per correct answer  
✅ **Performance Feedback** - Personalized messages based on score  
✅ **Detailed Results** - Percentage, score, and performance analysis  
✅ **Replay Feature** - Play again without restarting the program  
✅ **User-Friendly Interface** - Clear menus and interactive prompts  

## 🛠️ Technologies Used

- **Language:** Python 3
- **Libraries:**
  - `random` - Shuffle questions for variety
  - `time` - Add pacing between questions
- **Concepts:**
  - Object-Oriented Programming (OOP)
  - Classes and Methods
  - Lists and Dictionaries
  - Loops and Conditionals
  - String Formatting

## 🚀 How to Use

### Installation
1. Make sure you have Python 3 installed
2. Download `quiz_game.py`

### Running the Program

```bash
# Navigate to the folder
cd path/to/quiz_game

# Run the program
python quiz_game.py
```

### Example Gameplay

```
🎮 WELCOME TO THE QUIZ GAME! 🎮

📚 CHOOSE A CATEGORY:
1. Python (5 questions)
2. General Knowledge (5 questions)
3. Technology (5 questions)

Enter your choice (1-3): 1

🎯 Starting Python Quiz!
📝 5 questions

============================================================
Question 1/5
============================================================

❓ What is the correct way to create a list in Python?

   1. list = []
   2. list = {}
   3. list = ()
   4. list = <>

Your answer (1-4): 1
✅ CORRECT! +10 points

[... More questions ...]

🏆 QUIZ COMPLETE! HERE ARE YOUR RESULTS 🏆
📊 Category: Python
✅ Correct Answers: 4/5
🎯 Percentage: 80.0%
⭐ Total Score: 40 points
```

## 🏗️ Code Structure

### Main Components

**QuizGame Class**
- Manages game state and logic
- Handles scoring and results
- Controls game flow

**Key Methods:**
```python
display_welcome()       # Show welcome message
display_categories()    # Show category options
get_category_choice()   # Get user selection
ask_question()          # Ask single question
run_quiz()              # Run complete quiz
display_results()       # Show final results
play_again()            # Ask to replay
```

### Data Structure

Questions are stored in a dictionary:
```python
QUIZ_QUESTIONS = {
    "Category": [
        {
            "question": "Question text?",
            "options": ["A", "B", "C", "D"],
            "correct": 0  # Index of correct answer
        }
    ]
}
```

Easy to add more categories and questions!

## 📚 What I Learned

Building this project helped me understand:

1. **Object-Oriented Programming**
   - Creating classes to organize code
   - Using `self` for instance variables
   - Writing methods for different tasks

2. **Game Mechanics**
   - Scoring systems
   - User feedback
   - Game state management
   - Replay functionality

3. **Data Organization**
   - Structuring questions in dictionaries
   - Accessing nested data structures
   - Working with list indices

4. **User Experience**
   - Input validation
   - Error handling
   - Clear feedback messages
   - Engaging interface

5. **Python Features**
   - `random.sample()` for shuffling
   - `time.sleep()` for pacing
   - Formatting with f-strings
   - While loops for game flow

## 🎨 Code Quality

- ✅ **Object-Oriented** - Uses classes for clean organization
- ✅ **Well-Documented** - Clear comments and docstrings
- ✅ **Error Handling** - Validates all user input
- ✅ **User-Friendly** - Clear prompts and feedback
- ✅ **Maintainable** - Easy to add new categories/questions
- ✅ **DRY Principle** - No repeated code

## 🔄 How to Extend This Project

### Add More Questions
```python
QUIZ_QUESTIONS = {
    "Your Category": [
        {
            "question": "Your question?",
            "options": ["A", "B", "C", "D"],
            "correct": 0  # Change this to correct answer
        }
    ]
}
```

### Add Difficulty Levels
- Easy (40% correct to pass)
- Medium (60% correct to pass)
- Hard (80% correct to pass)

### Add Leaderboard
- Store high scores
- Track player names
- Display top 10 scores

### Create Web Version
- Convert to Flask web app
- Add database for persistence
- Create user accounts

## 🚀 Future Improvements

- [ ] Add difficulty levels (Easy, Medium, Hard)
- [ ] Implement leaderboard/high scores
- [ ] Add timer for each question
- [ ] Save player statistics to file
- [ ] Add hints feature
- [ ] Create web version with Flask
- [ ] Add more question categories
- [ ] Implement multiplayer functionality
- [ ] Add achievements/badges
- [ ] Create API for external questions

## 👨‍💻 Author

**Ashley** - Aspiring Software Developer from South Africa  
*Created as part of my Python learning journey*

## 💡 Key Takeaways

This project demonstrates:
- **Programming Logic** - Complex game mechanics
- **OOP Skills** - Using classes effectively
- **User Interaction** - Creating engaging programs
- **Data Management** - Organizing questions efficiently
- **Problem-Solving** - Handling edge cases

## 🎓 Learning Resources Used

- Python documentation on classes
- Object-Oriented Programming principles
- Game design fundamentals
- User experience best practices

---

## 🎮 Try It Now!

```bash
python quiz_game.py
```

Have fun and test your knowledge! 🚀

---

**Compare with Expense Tracker:**
- **Expense Tracker:** Data persistence with files (Backend focus)
- **Quiz Game:** Game mechanics and OOP (Logic & Structure focus)

Together, these projects show **diverse Python skills**! 💪
