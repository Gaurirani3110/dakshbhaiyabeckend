"""VIEW LAYER (output shape).

Controllers should return data through these functions.
Never include password_hash in a response.
"""


def present_user(user: dict) -> dict:
    # TODO (candidate):
    # Return a safe public view of one user row as a dict:
    #   {"id": ..., "name": ..., "email": ..., "role": ..., "created_at": ...}
    # Controllers wrap it as {"user": present_user(user)}.
    # Do not add password_hash or any extra fields.
    return {}


def present_user_list(users: list[dict]) -> dict:
    # TODO (candidate):
    # Return {"users": [present_user(user), ...]}
    return {"users": []}
