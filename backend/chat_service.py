messages = []

def add_message(user, message):
    msg = f"{user}: {message}"
    messages.append(msg)
    return msg

def get_messages():
    return messages