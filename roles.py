roles = {
    "admin": ["export", "replay", "reset"],
    "analyst": ["export"],
    "guest": []
}

def has_access(role, feature):
    return feature in roles.get(role, [])