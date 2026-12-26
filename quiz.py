import random

print("=" * 40)
print("       PYTHON QUIZ APPLICATION")
print("=" * 40)

name = input("Please enter your name: ")

print(f"\nWelcome, {name}!")
input("Press Enter to start the quiz...")

print("Let's begin!")
print(f"Good luck, {name}!")

questions = [
    {
        "question": "Which language are we learning?",
        "options": ["Java", "Python", "C++", "JavaScript"],
        "answer": 2
    },
    {
        "question": "Which keyword is used to define a function?",
        "options": ["function", "def", "define", "fun"],
        "answer": 2
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["String", "Integer", "Boolean", "Float"],
        "answer": 3
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "/*", "#", "--"],
        "answer": 3
    },
    {
        "question": "Which function is used to display output?",
        "options": ["input()", "print()", "output()", "display()"],
        "answer": 2
    },
    {
        "question": "Which data structure stores key-value pairs?",
        "options": ["List", "Tuple", "Dictionary", "Set"],
        "answer": 3
    },
    {
        "question": "Which loop is used to iterate over a sequence?",
        "options": ["if", "for", "def", "class"],
        "answer": 2
    },
    {
        "question": "Which method adds an item to a list?",
        "options": ["add()", "insert()", "append()", "push()"],
        "answer": 3
    },
    {
        "question": "What is the output of 10 // 3?",
        "options": ["3.33", "3", "1", "0"],
        "answer": 2
    },
    {
        "question": "Which keyword is used to import a module?",
        "options": ["include", "using", "import", "module"],
        "answer": 3
    }
]

random.shuffle(questions)

score = 0
correct_answers = 0
incorrect_answers = 0
wrong_answers = []

for i, q in enumerate(questions, start=1):

    print("\n" + "-" * 40)
    print(f"Question {i}: {q['question']}")

    for j, option in enumerate(q["options"], start=1):
        print(f"{j}. {option}")

    while True:
        try:
            user_answer = int(input("Enter your answer (1-4): "))

            if 1 <= user_answer <= 4:
                break
            else:
                print("Please enter a number between 1 and 4.")

        except ValueError:
            print("Invalid input! Enter a number.")

    if user_answer == q["answer"]:
        print("Correct answer!")
        score += 1
        correct_answers += 1

    else:
        print("Incorrect!")
        incorrect_answers += 1

        wrong_answers.append({
            "question": q["question"],
            "your_answer": q["options"][user_answer - 1],
            "correct_answer": q["options"][q["answer"] - 1]
        })

percentage = (score / len(questions)) * 100

print("\n" + "=" * 40)
print("             QUIZ RESULTS")
print("=" * 40)

print(f"Name: {name}")
print(f"Total Questions: {len(questions)}")
print(f"Correct Answers: {correct_answers}")
print(f"Incorrect Answers: {incorrect_answers}")
print(f"Final Score: {score}/{len(questions)}")
print(f"Percentage: {percentage:.2f}%")

if percentage >= 80:
    print("Excellent performance!")
elif percentage >= 50:
    print("Good job! Keep practising!")
else:
    print("Keep learning and try again!")

if wrong_answers:
    print("\n" + "=" * 40)
    print("       INCORRECT ANSWERS REVIEW")
    print("=" * 40)

    for i, item in enumerate(wrong_answers, start=1):
        print(f"\n{i}. {item['question']}")
        print(f"Your Answer: {item['your_answer']}")
        print(f"Correct Answer: {item['correct_answer']}")

else:
    print("\nAmazing! You answered every question correctly!")

with open("quiz_scores.txt", "a") as file:
    file.write(f"{name} - {score}/{len(questions)} - {percentage:.2f}%\n")

print("\nYour score has been saved!")

while True:
    replay = input("\nWould you like to play again? (yes/no): ").lower()

    if replay == "yes":
        print("Please restart the application to play again.")
        break
    elif replay == "no":
        print(f"Thank you for playing, {name}!")
        break
    else:
        print("Please enter yes or no.")