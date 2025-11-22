import matplotlib.pyplot as plt


class Visualizer:

    @staticmethod
    def bar_chart(scores: dict, username="User"):
        traits = list(scores.keys())
        values = list(scores.values())

        plt.figure(figsize=(9, 5))
        plt.bar(traits, values)
        plt.xlabel("Personality Traits")
        plt.ylabel("Score (0-100)")
        plt.title(f"Personality Analysis for {username}")

        for i, v in enumerate(values):
            plt.text(i, v + 2, str(v), ha='center', fontsize=10)

        plt.ylim(0, 110)
        plt.show()
