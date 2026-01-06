import sqlite3
import os

def create_db(db_path):
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE organizations (
        org_id INTEGER PRIMARY KEY,
        name TEXT,
        domain TEXT,
        created_at TEXT
    );
    """)

    c.execute("""
    CREATE TABLE users (
        id INTEGER PRIMARY KEY,
        name TEXT,
        email TEXT UNIQUE,
        role TEXT,
        organization_id INTEGER,
        FOREIGN KEY (organization_id) REFERENCES organizations(org_id)
    );
    """)

    c.execute("""
    CREATE TABLE teams (
        id TEXT PRIMARY KEY,
        name TEXT,
        organization_id INTEGER,
        FOREIGN KEY (organization_id) REFERENCES organizations(org_id)
    );
    """)

    c.execute("""
    CREATE TABLE projects (
        id TEXT PRIMARY KEY,
        name TEXT,
        team_id TEXT,
        FOREIGN KEY (team_id) REFERENCES teams(id)
    );
    """)

    c.execute("""
    CREATE TABLE tasks (
        id TEXT PRIMARY KEY,
        name TEXT,
        project_id TEXT,
        assignee_id INTEGER,
        status TEXT,
        FOREIGN KEY (project_id) REFERENCES projects(id),
        FOREIGN KEY (assignee_id) REFERENCES users(id)
    );
    """)

    conn.commit()
    conn.close()


def insert_many(db_path, query, rows):
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    cur = conn.cursor()
    cur.executemany(query, rows)
    conn.commit()
    conn.close()
