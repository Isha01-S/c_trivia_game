# 📘 C Trivia Game

A simple Python-based trivia game that asks questions about the C programming language. The game randomly picks questions, applies a 10-second timer for each question, checks the user’s answers, and keeps track of the score.


## 🚀 Features
- Large question bank (C programming trivia)  
- Randomly selects a subset of questions for each game  
- 10-second timer per question using the `signal` module  
- Tracks score and shows results at the end  
- Case-insensitive answer checking  


## 🛠️ Components
- **List of Questions** – Stored in a dictionary (`questions`) with *question as key* and *answer as value*  
- **Answers** – Automatically mapped to each question in the dictionary  
- **Random Selection** – Uses `random.sample()` to pick a subset of questions  
- **Question Prompt** – Uses `input()` to collect the user’s response  
- **Answer Checking** – Compares user’s input with the correct answer  
- **Timer** – `signal.alarm(10)` gives the user 10 seconds to answer  
- **Score Tracker** – Increases score for every correct answer  
- **Result Display** – Shows the user’s final score out of total questions  

```
 📂 File Structure
c_trivia_game/
│
├── trivia_game.py # Main game script
└── README.md # Project documentation
```

## ▶️ How to Run
1. Make sure you have **Python 3** installed  
2. Save the script as `trivia_game.py`  
3. Open a terminal and run:  
   ```bash
   python3 trivia_game.py
Answer each question within 10 seconds

⚠️ Notes
The timer uses the signal module → works on Linux/macOS

On Windows, signal.alarm() is not supported → use an alternative like threading.Timer

Answers are case-insensitive

🏆 Example Gameplay
```
1. Who is the father of C language?
Your answer (10 sec): ritchie
Correct!

2. Size of char (bytes)?
Your answer (10 sec): 1
Correct!

3. Function to allocate memory?
Your answer (10 sec): malloc
Correct!

4. Keyword to exit loop?
Your answer (10 sec): break
Correct!

5. Operator to access value from pointer?
Your answer (10 sec): &
Wrong!
The correct answer is: *
```
Final Score: 4/5 🎉