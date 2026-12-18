"""View layer: return safe user data only (never password_hash)."""


def present_user(user: dict) -> dict:
    return {
        "id": int(user["id"]),
        "name": user["name"],
        "email": user["email"],
        "role": user["role"],
        "created_at": user["created_at"].isoformat(),
    }


def present_user_list(users: list[dict]) -> dict:
    return {"users": [present_user(user) for user in users]}

