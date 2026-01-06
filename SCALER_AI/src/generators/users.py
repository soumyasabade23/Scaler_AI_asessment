from faker import Faker

fake = Faker()

def generate_users(n_users=10):
    users = []
    for i in range(n_users):
        users.append({
            "id": i + 1,
            "name": fake.name(),
            "email": fake.unique.email(),
            "role": "member"
        })
    return users
