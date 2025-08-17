# quiz_game.py

def load_questions(filename="questions.txt"):
    """
    Loads questions and answers from a text file.
    Each line in the file should be in the format: "Question|Answer"
    """
    questions = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                # Skip empty lines
                if not line.strip():
                    continue
                parts = line.strip().split('|')
                if len(parts) == 2:
                    question, answer = parts
                    questions.append({"question": question.strip(), "answer": answer.strip()})
                else:
                    print(f"Warning: Skipping malformed line: {line.strip()}")
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        print("Please create a 'questions.txt' file in the same directory.")
        return None
    return questions

def run_quiz(questions):
    """
    Runs the quiz, asking questions and tracking the score.
    """
    if not questions:
        return

    score = 0
    total_questions = len(questions)

    print("--- Welcome to the Quiz Game! ---")
    print(f"You will be asked {total_questions} questions. Let's begin.\n")

    for i, q in enumerate(questions):
        # Display the question number and the question itself
        user_answer = input(f"Q{i+1}: {q['question']} ")

        # Check if the user's answer is correct (case-insensitive)
        if user_answer.lower() == q['answer'].lower():
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer was: {q['answer']}\n")

    print("--- Quiz Over! ---")
    print(f"Your final score is: {score}/{total_questions}")
    percentage = (score / total_questions) * 100 if total_questions > 0 else 0
    print(f"You got {percentage:.2f}% of the questions right.")

def main():
    """
    Main function to run the quiz game.
    """
    # The name of the file containing the questions
    questions_file = "questions.txt"
    
    # Load the questions from the file
    questions = load_questions(questions_file)
    
    # If questions were loaded successfully, run the quiz
    if questions:
        run_quiz(questions)

if __name__ == "__main__":
    main()
