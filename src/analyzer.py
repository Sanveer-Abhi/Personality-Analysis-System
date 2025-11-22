from scoring import ScoringEngine
from models import User


class PersonalityAnalyzer:

    def __init__(self, questions):
        self.questions = questions

    def analyze(self, user: User):
        scores = ScoringEngine.score_user(user, self.questions)
        interpretation = ScoringEngine.interpret_scores(scores)
        return scores, interpretation
