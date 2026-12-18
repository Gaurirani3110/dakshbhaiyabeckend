"""MongoDB connection, users collection, index, and admin seed user.

Local defaults are MONGODB_URI=mongodb://localhost:27017 and
MONGODB_DB=ujjwalit_auth (see .env.example). PostgreSQL is only a commented
config example for later practice; this starter does not need a second DB.

Tests set a different MONGODB_DB name per process, so they never touch the
local app database.
"""

from datetime import datetime, timezone

from pymongo import ASCENDING, MongoClient

from app.config import settings
from app.utils.security import hash_password

client = MongoClient(settings.database_url)
db = client[settings.database_name]
users_collection = db["users"]

# One account per email address.
users_collection.create_index([("email", ASCENDING)], unique=True)


def get_db():
    """FastAPI dependency: the shared MongoDB users collection."""
    return users_collection


def init_db() -> None:
    if users_collection.find_one({"email": settings.admin_email}) is not None:
        return

    last = users_collection.find().sort("id", -1).limit(1)
    last_user = next(last, None)
    users_collection.insert_one(
        {
            "id": int(last_user["id"]) + 1 if last_user else 1,
            "name": settings.admin_name,
            "email": settings.admin_email,
            "password_hash": hash_password(settings.admin_password),
            "role": "admin",
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
    )


init_db()
