import pandas as pd
from models import Question


def load_questions(path="data/questions.csv") -> list:
    df = pd.read_csv(path)
    # print(df)

    questions = []
    for _, row in df.iterrows():
        q = Question(
            id=int(row["id"]),
            text=row["question"],
            trait=row["trait"],
            weight=float(row["weight"]),
            reverse=bool(row["reverse"])
        )
        questions.append(q)

    if len(questions) == 0:
        raise ValueError("No questions loaded. CSV is empty!")

    # print(questions[0].id).
    return questions

# Question1 =Question(1, "I enjoy social gatherings.", "Extraversion", 1.0, False)
# print(Question1.text)  # Output: I enjoy social gatherings.
# load_questions()