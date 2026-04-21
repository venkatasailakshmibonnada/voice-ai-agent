import sqlite3

conn = sqlite3.connect("memory.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sessions (
    user_id TEXT,
    message TEXT
)
""")

def save_memory(user_id, message):
    cursor.execute("INSERT INTO sessions VALUES (?, ?)", (user_id, message))
    conn.commit()

def get_memory(user_id):
    cursor.execute("SELECT message FROM sessions WHERE user_id=?", (user_id,))
    return cursor.fetchall()