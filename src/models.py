
from typing import Dict, List

class Question:
    def __init__(self, id: int, text: str, trait: str, weight: float, reverse: bool):
        self.id = id
        self.text = text
        self.trait = trait
        self.weight = weight
        self.reverse = reverse


class User:
    def __init__(self, name: str, age: int, responses: Dict[int, int]):
        self.name = name
        self.age = age
        self.responses = responses  # {question_id: response}


question1 = Question(1, "I enjoy social gatherings.", "Extraversion", 1.0, False)

# print(question1.id)  # Output: I enjoy social gatherings.