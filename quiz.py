questions=[{"question":"what is the capital of India?",
           "answer":"new delhi"},
          {"question":"which language is used for web development?",
           "answer":"javascript"},
          {"question":"what does CPU stand for?",
           "answer":"central processing unit"},
          {"question":"which plant is known as the red plant?",
           "answer":"mars"}]

def run_quiz(questions):
    score = 0
    for q in questions:
        print(q["question"])
        user_answer = input("your answer:").lower().strip()
        if user_answer == q["answer"]:
            print("correct answer!")
            score += 1
        else:
            print(f"wrong answer! The correct answer is:{q['answer']}")
            print()
    return score

def get_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 50:
        return "C"
    else:
        return "F"

print("========== TRIVIA QUIZ GAME ==========")
print()
score = run_quiz(questions)
total = len(questions)
percentage = score / total * 100
grade = get_grade(percentage)


if grade == "A":
    message = "Excellent work!"
elif grade == "B":
    message = "good effort!"
elif grade == "C":
    message = "you can do better. keep practicing!"
else:
    message = "dont give up! try again."


print ("========= QUTZ RESULT =========")
print(f"you scored {score} out of {total} ({percentage : .1f}%) - grade:{grade}")
print (message)
