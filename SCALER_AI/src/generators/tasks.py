import uuid
import random
from faker import Faker

fake = Faker()

def generate_tasks(projects, users, tasks_per_project=(5,12)):
    tasks = []

    user_ids = [u["id"] for u in users]

    for project in projects:
        for _ in range(random.randint(*tasks_per_project)):
            tasks.append({
                "id": str(uuid.uuid4()),
                "name": fake.bs().title(),
                "project_id": project["id"],
                "assignee_id": random.choice(user_ids),
                "status": random.choice(["todo", "in_progress", "done"])
            })
    return tasks
