"""ROUTES LAYER (auth).

The router is already mounted at /api/auth in app/main.py.

TODO (candidate): Connect the routes below.
Uncomment the Example block (remove the leading "# " from each line), or write
the same routes in your own style. Keep the paths and HTTP methods exactly as
shown, because the tests call them.
"""

from fastapi import APIRouter

router = APIRouter()

# Example (uncomment this block):
# from pymongo.collection import Collection
#
# from fastapi import Depends, status
#
# from app.controllers import auth_controller
# from app.database import get_db
# from app.middleware.auth_dependencies import get_current_user
# from app.models.user import LoginRequest, RegisterRequest
#
# @router.post("/register", status_code=status.HTTP_201_CREATED)
# def register(payload: RegisterRequest, db: Collection = Depends(get_db)):
#     return auth_controller.register(payload, db)
#
# @router.post("/login")
# def login(payload: LoginRequest, db: Collection = Depends(get_db)):
#     return auth_controller.login(payload, db)
#
# @router.get("/me")
# def me(current_user: dict = Depends(get_current_user)):
#     return auth_controller.me(current_user)
