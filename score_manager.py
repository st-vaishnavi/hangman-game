import json
import os

FILE_NAME = "scores.json"


def load_stats():

    if not os.path.exists(FILE_NAME):

        return {
            "wins": 0,
            "losses": 0,
            "current_streak": 0,
            "longest_streak": 0,
            "games_played": 0,
            "correct_guesses": 0,
            "wrong_guesses": 0
        }

    with open(FILE_NAME, "r") as file:

        return json.load(file)


def save_stats(stats):

    with open(FILE_NAME, "w") as file:

        json.dump(stats, file, indent=4)