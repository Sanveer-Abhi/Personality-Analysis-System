import numpy as np
from models import Question, User


class ScoringEngine:

    @staticmethod
    def score_user(user: User, questions: list):
        trait_scores = {}

        for q in questions:
            if q.id not in user.responses:
                continue  # Skip unanswered questions

            value = user.responses[q.id]
            # print(value)
            if q.reverse:
                value = 6 - value  # Reverse scoring

            score = value * q.weight

            trait_scores.setdefault(q.trait, []).append(score)

        final_scores = {}
        for trait, values in trait_scores.items():
            arr = np.array(values, dtype=float)
            mean_value = arr.mean()

            normalized = ((mean_value - 1) / 4) * 100
            final_scores[trait] = round(normalized, 2)

        return final_scores

    @staticmethod
    def interpret_scores(scores: dict):
        result = {}

        for trait, score in scores.items():
            if score < 35:
                level = "Low"
            elif score < 70:
                level = "Medium"
            else:
                level = "High"

            result[trait] = {
                "score": score,
                "level": level
            }

        return result


