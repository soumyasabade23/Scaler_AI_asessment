import uuid
import random
from faker import Faker

fake = Faker()

def generate_comments(tasks, users, max_comments_per_task=5):
    comments = []

    user_ids = [u["id"] for u in users]

    for task in tasks:
        for _ in range(random.randint(0, max_comments_per_task)):
            comments.append({
                "id": str(uuid.uuid4()),
                "task_id": task["id"],
                "user_id": random.choice(user_ids),
                "content": fake.sentence()
            })
    return comments
