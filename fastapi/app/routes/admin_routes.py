"""ROUTES LAYER (admin).

The router is already mounted at /api/admin in app/main.py.

TODO (candidate): Connect the admin route below.
Uncomment the Example block (remove the leading "# " from each line), or write
the same route in your own style. Keep the path and HTTP method exactly as
shown, because the tests call them.
"""

from fastapi import APIRouter

router = APIRouter()

# Example (uncomment this block):
# from pymongo.collection import Collection
#
# from fastapi import Depends
#
# from app.controllers import admin_controller
# from app.database import get_db
# from app.middleware.auth_dependencies import require_admin
#
# @router.get("/users")
# def list_users(
#     current_admin: dict = Depends(require_admin),
#     db: Collection = Depends(get_db),
# ):
#     return admin_controller.list_users(db, current_admin)
