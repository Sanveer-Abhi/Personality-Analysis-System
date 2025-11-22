from data_loader import load_questions
from models import User
from analyzer import PersonalityAnalyzer
from visualizer import Visualizer


def run():
    print("\n===== Personality Analysis System =====\n")

    name = input("Enter your name: ")
    age = int(input("Enter your age: "))

    print("\nAnswer each question from 1 to 5")
    print("1 = Strongly Disagree, 5 = Strongly Agree\n")

    questions = load_questions()
    responses = {}

    for q in questions:
        while True:
            try:
                ans = int(input(f"{q.id}. {q.text} (1-5): "))
                if 1 <= ans <= 5:
                    responses[q.id] = ans
                    break
                else:
                    print("Invalid — enter a number between 1-5.")
            except:
                print("Enter numbers only!")

    user = User(name=name, age=age, responses=responses)

    analyzer = PersonalityAnalyzer(questions)
    scores, interpretation = analyzer.analyze(user)

    print("\n===== Final Scores =====")
    for trait, info in interpretation.items():
        print(f"{trait}: {info['score']} ({info['level']})")

    Visualizer.bar_chart(scores, username=name)


if __name__ == "__main__":
    run()
 