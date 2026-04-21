memory_store = {}

def save_memory(user_id, text):
    memory_store.setdefault(user_id, []).append(text)

def get_memory(user_id):
    return memory_store.get(user_id, [])