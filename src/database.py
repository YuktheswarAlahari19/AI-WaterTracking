import sqlite3 
from datetime import datetime

DB_NAME = 'water_tracker.db'

def create_tables():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS water_intake
        (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT,
        intake_ml INTEGER,
        date TEXT
        )
        """
    )
    conn.commit()
    conn.close()

def log_intake(user_id, intake_ml):
    conn = sqlite3.connect(DB_NAME)
    cursor= conn.cursor()
    date_today = datetime.today().strftime('%Y-%m-%d')
    cursor.execute("INSERT INTO water_intake (user_id, intake_ml, date) VALUES (?,?,?)", (user_id, intake_ml, date_today))
    conn.commit()
    conn.close()


def get_intake_history(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor= conn.cursor()
    cursor.execute("SELECT intake_ml, date FROM water_intake WHERE user_id = ? ", (user_id,))
    records = cursor.fetchall()
    conn.commit()
    conn.close()

    return records

def delete_userid(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor= conn.cursor()
    cursor.execute("DELETE FROM water_intake WHERE user_id = ? ", (user_id,))
    conn.commit()
    conn.close()

def user_exsists(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor= conn.cursor()
    cursor.execute("SELECT 1 FROM water_intake where user_id = ? LIMIT 1", (user_id,))
    exists = cursor.fetchone() is not None
    conn.commit()
    conn.close()

    return exists

# def clear_histrory(user_id):
#     conn = sqlite3.connect(DB_NAME)
#     cursor= conn.cursor()
#     cursor.execute("DELETE intake_ml,date FROM water_intake WHERE user_id = ?", (user_id,))
#     exists = cursor.fetchone() is not None
#     conn.commit()
#     conn.close()
   

create_tables()