import json, pathlib

USERS_DIR = pathlib.Path("users")
USERS_DIR.mkdir(exist_ok=True)

# - Loads the list of users.
def load_all_users():
    users = []
    for each in USERS_DIR.glob("*.json"):
        user_data = json.loads(each.read_text())
        users.append(user_data)
    return users

# - Writes a new user json
def save_user(user:dict):
    path = USERS_DIR / f"{user['name']}.json"
    path.write_text(json.dumps(user, indent=2))

# - Fetches a named user or writes a new one if one doesn't exist. 
def getmk_user(name:str) -> dict:
    path = USERS_DIR / f"{name}.json"
    if path.exists():
        return json.loads(path.read_text())
    # - Not found, makes new.
    user = {
        "name": name,
        "learned_topics": [],
        "total_cost": 0.0,
        "total_potatoes": 0
    }
    save_user(user)
    return user
