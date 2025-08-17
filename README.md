Command-Line Quiz Game in Python
A simple, interactive command-line quiz game built with Python. This project reads questions and answers from an external text file, presents them to the user, and tracks their score.

This was created as part of a 30-Day Coding Challenge to practice fundamental Python concepts, including file handling, user input, and basic application logic.

🚀 Features
Dynamic Question Loading: Questions and answers are loaded from questions.txt, making it easy to add, remove, or edit the quiz content without changing the code.

Interactive Gameplay: Asks questions one by one and provides immediate feedback on the user's answers.

Score Tracking: Keeps track of the user's score throughout the game.

Final Results: Displays the final score and the percentage of correctly answered questions at the end of the quiz.

🛠️ How to Run
To run this game on your local machine, follow these simple steps.

Prerequisites
Python 3.x installed on your system.

Steps
Clone the repository (or download the files):

git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git

Navigate to the project directory:

cd YOUR_REPOSITORY_NAME

Run the script from your terminal:

python quiz_game.py

The game will start, and you can begin answering questions!

✏️ How to Customize
You can easily create your own quiz by editing the questions.txt file.

Each question must be on a new line.

The format for each line must be: Question|Answer

Example:

What is the capital of Canada?|Ottawa
Which planet is closest to the sun?|Mercury

📂 File Structure
.
├── quiz_game.py      # The main Python script containing the game logic.
└── questions.txt     # The text file containing the quiz questions and answers.

💻 Tech Stack
Language: Python
