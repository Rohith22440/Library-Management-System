"""SQLite schema for the library."""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS members(id INTEGER PRIMARY KEY, name TEXT, email TEXT UNIQUE, password_hash TEXT, role TEXT DEFAULT 'member');
CREATE TABLE IF NOT EXISTS books(id INTEGER PRIMARY KEY, title TEXT, author TEXT, isbn TEXT, copies INTEGER DEFAULT 1);
CREATE TABLE IF NOT EXISTS loans(id INTEGER PRIMARY KEY, member_id INTEGER, book_id INTEGER,
    issued_on TEXT, due_on TEXT, returned_on TEXT, fine REAL DEFAULT 0);
"""


def get_db(path):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(path):
    conn = get_db(path)
    conn.executescript(SCHEMA)
    conn.commit()
    conn.close()
