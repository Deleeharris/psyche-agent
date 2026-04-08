import sqlite3

def load_static_context():
    with open('SOUL.md', 'r') as f: soul = f.read()
    with open('IDENTITY.md', 'r') as f: identity = f.read()
    with open('USER.md', 'r') as f: user = f.read()
    return f"{identity}\n\n{soul}\n\n{user}"

def save_message(agent_id, channel_id, user_id, message):
    conn = sqlite3.connect('psyche.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO conversations (agent_id, channel_id, user_id, message) 
        VALUES (?, ?, ?, ?)
    ''', (agent_id, str(channel_id), str(user_id), message))
    conn.commit()
    conn.close()

def get_recent_history(agent_id, channel_id, limit=8):
    conn = sqlite3.connect('psyche.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT user_id, message FROM conversations 
        WHERE agent_id = ? AND channel_id = ? 
        ORDER BY timestamp DESC LIMIT ?
    ''', (agent_id, str(channel_id), limit))
    rows = cursor.fetchall()
    conn.close()
    
    history = []
    for r in reversed(rows):
        role = "assistant" if r[0] == agent_id else "user" 
        history.append({"role": role, "content": r[1]})
    return history