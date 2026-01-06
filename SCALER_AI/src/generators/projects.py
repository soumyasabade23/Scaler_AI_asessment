import uuid
import random
from faker import Faker

fake = Faker()

def generate_projects(teams, projects_per_team=(3,6)):
    projects = []

    for team in teams:
        for _ in range(random.randint(*projects_per_team)):
            projects.append({
                "id": str(uuid.uuid4()),
                "name": fake.catch_phrase(),
                "team_id": team["id"]
            })
    return projects
