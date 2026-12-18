"""Admin routes. Mounted at /api/admin."""

from fastapi import APIRouter

router = APIRouter()

# TODO: connect this endpoint to its controller and authentication/admin dependencies
# from psycopg import Connection
#
# from fastapi import Depends
#
# from app.controllers import admin_controller
# from app.config.database import get_db
# from app.controllers.auth_dependencies import require_admin
#
# @router.get("/users")
# def list_users(
#     current_admin: dict = Depends(require_admin),
#     db: Connection = Depends(get_db),
# ):
#     return admin_controller.list_users(db, current_admin)

