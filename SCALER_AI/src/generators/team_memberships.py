import uuid
import random

def generate_team_memberships(teams, users, min_members=5, max_members=20):
    memberships = []
    for team_id, org_id, name, created_at in teams:
        n_members = random.randint(min_members, max_members)
        team_users = random.sample(users, min(n_members, len(users)))
        for user in team_users:
            membership_id = str(uuid.uuid4())
            user_id = user[0]  # first element = user_id
            role = random.choices(["Member", "Lead"], weights=[0.85, 0.15])[0]
            memberships.append((membership_id, team_id, user_id, role))
    return memberships
