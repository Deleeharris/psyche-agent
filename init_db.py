import sqlite3

def init_db():
    conn = sqlite3.connect('psyche.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            agent_id TEXT NOT NULL,
            channel_id TEXT NOT NULL,
            user_id TEXT NOT NULL,
            message TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_agent ON conversations(agent_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_channel ON conversations(channel_id)')
    conn.commit()
    conn.close()
    print("Multi-agent memory initialized!")

if __name__ == "__main__":
    init_db()