FILE_PATH = "data/chat.txt"

def save_message(message):
    with open(FILE_PATH, "a") as f:
        f.write(message + "\n")

def load_messages():
    try:
        with open(FILE_PATH, "r") as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []