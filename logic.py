import sqlite3

class DB_Manager:
    def __init__(self, database):
        self.database = database
        
    def create_tables(self):
        conn = sqlite3.connect(self.database)
        with conn:
            conn.execute('''CREATE TABLE IF NOT EXISTS passwords(
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            user_id INTEGER,
                            social_media TEXT,
                            password TEXT)''')
            conn.commit()

    def add_password(self, user_id, social_media, password):
        conn = sqlite3.connect(self.database)
        with conn:
            conn.execute('INSERT INTO passwords (user_id, social_media, password) VALUES (?, ?, ?)', 
                         (user_id, social_media, password))
            conn.commit()

    def get_passwords(self, user_id):
        conn = sqlite3.connect(self.database)
        with conn:
            return conn.execute('SELECT social_media, password FROM passwords WHERE user_id = ?', (user_id,)).fetchall()