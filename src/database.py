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
        cursor.execute("""CREATE TABLE IF NOT EXISTS role_settings (
        id INTEGER PRIMARY KEY, server_id INTEGER NOT NULL, role_id INTEGER NOT NULL, role_type TEXT NOT NULL, UNIQUE (server_id, role_id, role_type))""")
        cursor.execute("""CREATE TABLE IF NOT EXISTS role_menu_settings (server_id INTEGER PRIMARY KEY, channel_id INTEGER NOT NULL, message_id INTEGER NOT NULL)""")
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


def set_role_menu(server_id: int, channel_id: int, message_id: int):
    connection = None
    cursor = None

    try:
        connection = sqlite3.connect(DB_PATH)
        cursor = connection.cursor()
        cursor.execute(
            """INSERT INTO role_menu_settings (server_id, channel_id, message_id) VALUES (?, ?, ?) ON CONFLICT (server_id) DO UPDATE SET channel_id = excluded.channel_id, message_id = excluded.message_id""", (server_id, channel_id, message_id))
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


def get_role_menu(server_id: int):
    connection = None
    cursor = None

    try:
        connection = sqlite3.connect(DB_PATH)
        cursor = connection.cursor()
        cursor.execute("""
            SELECT channel_id, message_id FROM role_menu_settings WHERE server_id = ?""", (server_id,))
        result = cursor.fetchone()
        if result is None:
            return None
        else:
            return result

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


def add_role(server_id, role_id, role_type):
    connection = None
    cursor = None

    try:
        connection = sqlite3.connect(DB_PATH)
        cursor = connection.cursor()
        cursor.execute("""INSERT INTO role_settings (server_id, role_id, role_type) VALUES (?, ?, ?)""", (server_id, role_id, role_type))
        connection.commit()
        return True

    except sqlite3.IntegrityError as error:
        print(error)
        connection.rollback()
        return False

    except sqlite3.Error as error:
        print(error)
        raise

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()


def delete_role(server_id, role_id, role_type):
    connection = None
    cursor = None

    try:
        connection = sqlite3.connect(DB_PATH)
        cursor = connection.cursor()
        cursor.execute("""DELETE FROM role_settings WHERE server_id = ? AND role_id = ? AND role_type = ?""", (server_id, role_id, role_type))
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


def get_roles(server_id, role_type):
    connection = None
    cursor = None

    try:
        connection = sqlite3.connect(DB_PATH)
        cursor = connection.cursor()
        cursor.execute("""SELECT role_id FROM role_settings WHERE server_id = ? AND role_type = ?""", (server_id, role_type))
        result = cursor.fetchall()
        return result

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()
