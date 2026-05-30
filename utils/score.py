import os

def load_highscore():
    if not os.path.exists("highscore.txt"):
        return 0

    with open("highscore.txt", "r") as f:
        data = f.read().strip()
        return int(data) if data else 0


def save_highscore(score):
    with open("highscore.txt", "w") as f:
        f.write(str(score))