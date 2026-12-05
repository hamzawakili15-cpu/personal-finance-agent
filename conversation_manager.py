
import sqlite3
import uuid


DB_NAME = "chat_memory.sqlite"


# 1. Connect to the database
def get_connection():
    return sqlite3.connect(DB_NAME)


# 2. Create the conversations table
def create_conversations_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


# 3. Create a new conversation
def create_conversation():

    conversation_id = str(uuid.uuid4())

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO conversations (id, title)
        VALUES (?, ?)
        """,
        (conversation_id, "New conversation")
    )

    connection.commit()
    connection.close()

    return conversation_id


# 4. Get all conversations
def get_all_conversations():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, title, created_at, updated_at
        FROM conversations
        ORDER BY updated_at DESC
    """)

    conversations = cursor.fetchall()

    connection.close()

    return conversations


# 5. Get one conversation
def get_conversation(conversation_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id, title, created_at, updated_at
        FROM conversations
        WHERE id = ?
        """,
        (conversation_id,)
    )

    conversation = cursor.fetchone()

    connection.close()

    return conversation


# 6. Update conversation title and activity
def update_conversation(conversation_id, title=None):

    connection = get_connection()
    cursor = connection.cursor()

    if title:
        cursor.execute(
            """
            UPDATE conversations
            SET title = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (title[:50], conversation_id)
        )
    else:
        cursor.execute(
            """
            UPDATE conversations
            SET updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (conversation_id,)
        )

    connection.commit()
    connection.close()


# Create the table when this module is imported
create_conversations_table()
