questions = [
    {
        "question": "What is Python?",
        "clue": "It is a high-level programming language.",
        "answer": "Python is a high-level, interpreted programming language."
    },

    {
        "question": "What is Machine Learning?",
        "clue": "Systems learn from data without explicit programming.",
        "answer": "Machine Learning is a branch of AI where systems learn patterns from data."
    },

    {
        "question": "What is OOP?",
        "clue": "It uses objects and classes.",
        "answer": "Object-Oriented Programming is a programming paradigm based on classes and objects."
    },

    {
        "question": "What is AI?",
        "clue": "Machines mimic human intelligence.",
        "answer": "Artificial Intelligence is the simulation of human intelligence by machines."
    }
]

score = 0

print("===== AI Interview Preparation Assistant =====")

for q in questions:

    print("\nQuestion:")
    print(q["question"])

    know = input("Do you know the answer? (yes/no): ").lower()

    if know == "yes":

        user_answer = input("Enter your answer: ")

        print("Good! Keep practicing.")
        score += 1

    else:

        print("\n1. Show Clue")
        print("2. Show Answer")

        choice = input("Enter choice: ")

        if choice == "1":
            print("\nClue:")
            print(q["clue"])

            see = input("\nWant full answer? (yes/no): ")

            if see.lower() == "yes":
                print("\nAnswer:")
                print(q["answer"])

        elif choice == "2":
            print("\nAnswer:")
            print(q["answer"])

print("\n===== Interview Completed =====")
print("Score:", score, "/", len(questions))

if score >= 3:
    print("Performance: Excellent")
elif score >= 2:
    print("Performance: Good")
else:
    print("Performance: Needs Improvement")