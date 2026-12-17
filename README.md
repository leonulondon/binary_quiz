# Binary Quiz

## User Documentation
1. Run 'python quiz.py'.
2. Choose 1 to play or 2 to quit.
3. Type each number in binary (e.g. 5 is 101) and press Enter.

There are 5 questions. A correct answer scores 100 points, minus 5 every second, with a minimum of 10. Wrong answers score 0.

## Technical Documentation
Runs on Python 3.14.2.
Runs with 'python quiz.py'. No installs needed.

- 'questions.py' creates questions, times answers, and scores answers.
- 'quiz.py' runs the menu, the rounds, and keeps track of the total score.

### Design Decisions
The code is split into two modules so the game and the questions can be changed separately. Each function has one specific job. Questions are generated randomly, so no question bank is needed. The timer compares 'time.time()' before and after 'input()'. It measures the answer time but does not cut the player off.
