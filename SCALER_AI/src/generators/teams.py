import uuid
import random
from faker import Faker

fake = Faker()

def generate_teams(org_id, n_teams=10):
    team_names = ["Engineering", "Marketing", "Operations", "Sales", "Product"]
    teams = []

    for _ in range(n_teams):
        teams.append({
            "id": str(uuid.uuid4()),
            "name": random.choice(team_names) + f" Team {random.randint(1,100)}",
            "organization_id": org_id
        })
    return teams
