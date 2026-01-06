import sqlite3
from src.utils.db_utils import create_db, insert_many

from src.generators.users import generate_users
from src.generators.teams import generate_teams
from src.generators.projects import generate_projects
from src.generators.tasks import generate_tasks

DB_PATH = "output/asana_simulation.sqlite"

def main():
    # RESET DB
    create_db(DB_PATH)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")

    # ORGANIZATION
    org_id = 1
    conn.execute(
        "INSERT INTO organizations VALUES (?, ?, ?, ?)",
        (org_id, "Acme Corp", "acme.com", "2025-01-01")
    )
    conn.commit()

    # USERS
    users = generate_users(100)
    insert_many(
        DB_PATH,
        "INSERT INTO users VALUES (?, ?, ?, ?, ?)",
        [(u["id"], u["name"], u["email"], u["role"], org_id) for u in users]
    )

    # TEAMS
    teams = generate_teams(org_id, 10)
    insert_many(
        DB_PATH,
        "INSERT INTO teams VALUES (?, ?, ?)",
        [(t["id"], t["name"], t["organization_id"]) for t in teams]
    )

    # PROJECTS
    projects = generate_projects(teams)
    insert_many(
        DB_PATH,
        "INSERT INTO projects VALUES (?, ?, ?)",
        [(p["id"], p["name"], p["team_id"]) for p in projects]
    )

    # TASKS
    tasks = generate_tasks(projects, users)
    insert_many(
        DB_PATH,
        "INSERT INTO tasks VALUES (?, ?, ?, ?, ?)",
        [(t["id"], t["name"], t["project_id"], t["assignee_id"], t["status"]) for t in tasks]
    )

    conn.close()
    print("✅ Database generation complete!")

if __name__ == "__main__":
    main()
