import uuid
import random
from faker import Faker

fake = Faker()

def generate_tags(org_id, n_tags=100):
    tags = []
    for _ in range(n_tags):
        tag_id = str(uuid.uuid4())
        name = fake.word().capitalize()
        tags.append((tag_id, org_id, name))
    return tags

def assign_task_tags(tasks, tags, max_tags_per_task=3):
    task_tags = []
    for task in tasks:
        task_id = task[0]
        n_tags = random.randint(0, max_tags_per_task)
        assigned_tags = random.sample(tags, n_tags)
        for tag in assigned_tags:
            task_tag_id = str(uuid.uuid4())
            tag_id = tag[0]
            task_tags.append((task_tag_id, task_id, tag_id))
    return task_tags
