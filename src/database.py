import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "sora.db"

def init_db():
    cursor = None
    connection = None
    try:
        connection = sqlite3.connect(DB_PATH)
        cursor = connection.cursor()
        cursor.execute("""CREATE TABLE IF NOT EXISTS server_settings (
    server_id INTEGER PRIMARY KEY, welcome_channel_id INTEGER)""")
        connection.commit()

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()

def set_welcome_channel(server_id, welcome_channel_id):
    connection = None
    cursor = None

    try:
        connection = sqlite3.connect(DB_PATH)
        cursor = connection.cursor()
        cursor.execute(
            """INSERT INTO server_settings (server_id, welcome_channel_id) VALUES (?, ?) ON CONFLICT (server_id) DO UPDATE SET welcome_channel_id = excluded.welcome_channel_id;""", (server_id, welcome_channel_id))
        connection.commit()

    except sqlite3.Error as error:
        print(error)
        if connection is not None:
            connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()

def get_welcome_channel(server_id):
    connection = None
    cursor = None

    try:
        connection = sqlite3.connect(DB_PATH)
        cursor = connection.cursor()
        cursor.execute(
            """SELECT welcome_channel_id FROM server_settings WHERE server_id = ?;""", (server_id,))
        result = cursor.fetchone()
        if result is None:
            return None
        else:
            return result[0]

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()

def delete_welcome_channel(server_id):
    connection = None
    cursor = None

    try:
        connection = sqlite3.connect(DB_PATH)
        cursor = connection.cursor()
        cursor.execute("""DELETE FROM server_settings WHERE server_id = ?""", (server_id,))
        connection.commit()
        return cursor.rowcount > 0

    except sqlite3.Error as error:
        print(error)
        raise

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()