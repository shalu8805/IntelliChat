import sqlite3
from datetime import datetime

DB_NAME = "intell ichat.db".replace(" ", "")


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():

    conn = get_connection()
    cursor = conn.cursor()

    # Chats Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            created_at TEXT,
            updated_at TEXT
        )
    """)

    # Messages Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chat_id INTEGER,
            role TEXT,
            content TEXT,
            created_at TEXT,
            FOREIGN KEY(chat_id) REFERENCES chats(id)
        )
    """)

    # Smart Memory Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            memory TEXT NOT NULL,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()

def create_chat(title):

    conn = get_connection()
    cursor = conn.cursor()

    now = datetime.now().strftime("%d-%m-%Y %H:%M")

    cursor.execute("""
        INSERT INTO chats (title, created_at, updated_at)
        VALUES (?, ?, ?)
    """, (title, now, now))

    chat_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return chat_id


def save_message(chat_id, role, content):

    conn = get_connection()
    cursor = conn.cursor()

    now = datetime.now().strftime("%d-%m-%Y %H:%M")

    cursor.execute("""
        INSERT INTO messages (chat_id, role, content, created_at)
        VALUES (?, ?, ?, ?)
    """, (chat_id, role, content, now))

    cursor.execute("""
        UPDATE chats
        SET updated_at = ?
        WHERE id = ?
    """, (now, chat_id))

    conn.commit()
    conn.close()


def get_all_chats():

    conn = get_connection()
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM chats
        ORDER BY id DESC
    """)

    chats = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return chats


def get_chat_messages(chat_id):

    conn = get_connection()
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT role, content
        FROM messages
        WHERE chat_id = ?
        ORDER BY id ASC
    """, (chat_id,))

    messages = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return messages


def delete_chat(chat_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM messages WHERE chat_id = ?",
        (chat_id,)
    )

    cursor.execute(
        "DELETE FROM chats WHERE id = ?",
        (chat_id,)
    )

    conn.commit()
    conn.close()

    # SMART MEMORY FUNCTIONS

def save_memory(memory):

    conn = get_connection()
    cursor = conn.cursor()

    now = datetime.now().strftime("%d-%m-%Y %H:%M")

    cursor.execute("""
        INSERT INTO user_memory (memory, created_at)
        VALUES (?, ?)
    """, (memory, now))

    conn.commit()
    conn.close()


def get_memories():

    conn = get_connection()
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM user_memory
        ORDER BY id DESC
    """)

    memories = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return memories


def delete_memory(memory_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM user_memory
        WHERE id = ?
    """, (memory_id,))

    conn.commit()
    conn.close()