"""MongoDB connection, users collection, index, and admin seed user.

Local defaults are MONGODB_URI=mongodb://localhost:27017 and
MONGODB_DB=ujjwalit_auth (see .env.example). PostgreSQL is only a commented
config example for later practice; this starter does not need a second DB.

Tests set a different MONGODB_DB name per process, so they never touch the
local app database.
"""

from datetime import datetime, timezone

from pymongo import ASCENDING, MongoClient
from pymongo.errors import DuplicateKeyError

from app.config.config import settings
from app.fixed.security import hash_password

client = MongoClient(settings.database_url)
db = client[settings.database_name]
users_collection = db["users"]


def ensure_unique_email_index() -> None:
    """One account per email. Keep the first document if old data has duplicates."""
    try:
        users_collection.create_index([("email", ASCENDING)], unique=True)
    except DuplicateKeyError:
        groups = users_collection.aggregate(
            [
                {"$sort": {"id": 1}},
                {"$group": {"_id": "$email", "ids": {"$push": "$_id"}}},
                {"$match": {"ids.1": {"$exists": True}}},
            ]
        )
        for group in groups:
            users_collection.delete_many({"_id": {"$in": group["ids"][1:]}})
        users_collection.create_index([("email", ASCENDING)], unique=True)


ensure_unique_email_index()


def get_db():
    """FastAPI dependency: the shared MongoDB users collection."""
    return users_collection


def init_db() -> None:
    # Upsert avoids a duplicate admin when two servers start at the same time.
    last_user = next(users_collection.find().sort("id", -1).limit(1), None)
    try:
        users_collection.update_one(
            {"email": settings.admin_email},
            {
                "$setOnInsert": {
                    "id": int(last_user["id"]) + 1 if last_user else 1,
                    "name": settings.admin_name,
                    "email": settings.admin_email,
                    "password_hash": hash_password(settings.admin_password),
                    "role": "admin",
                    "created_at": datetime.now(timezone.utc).isoformat(),
                }
            },
            upsert=True,
        )
    except DuplicateKeyError:
        # Another process seeded the same admin first. That is fine.
        pass


init_db()
