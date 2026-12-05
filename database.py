import sqlite3


def get_connection():
    connection = sqlite3.connect("finance.db")
    return connection


def create_database():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          amount REAL NOT NULL,
          category TEXT NOT NULL,
          description TEXT,
          created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)"""
    )

    connection.commit()
    connection.close()

create_database()
 