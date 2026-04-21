sessions = {}

def get_session(user_id):
    return sessions.get(user_id, "")

def save_session(user_id, text):
    sessions[user_id] = text