RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
RESET = "\033[0m"

def check_score(score):
    # Checks if score is a integar
    try:
        score = int(score)
    except ValueError:
        print("Score must be integar!")
        return False

    return True

def check_string(text):
    # Checks if name and subject is a string
    try:
        new_text = str(text)
    except ValueError:
        print("Text must be string!")
        return False

    return True