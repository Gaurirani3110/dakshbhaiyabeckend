"""View layer: return safe user data only (never password_hash)."""


def present_user(user: dict) -> dict:
    # TODO: return {"id": ..., "name": ..., "email": ..., "role": ..., "created_at": ...}
    return {}


def present_user_list(users: list[dict]) -> dict:
    # TODO: return {"users": [present_user(user) for user in users]}
    return {"users": []}

