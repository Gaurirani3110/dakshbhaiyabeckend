"""Auth routes. Mounted at /api/auth."""

from fastapi import APIRouter

router = APIRouter()

# TODO: connect these endpoints to their controller and database/auth dependencies
# from psycopg import Connection
#
# from fastapi import Depends, status
#
# from app.controllers import auth_controller
# from app.config.database import get_db
# from app.controllers.auth_dependencies import get_current_user
# from app.fixed.schemas import LoginRequest, RegisterRequest
#
# @router.post("/register", status_code=status.HTTP_201_CREATED)
# def register(payload: RegisterRequest, db: Connection = Depends(get_db)):
#     return auth_controller.register(payload, db)
#
# @router.post("/login")
# def login(payload: LoginRequest, db: Connection = Depends(get_db)):
#     return auth_controller.login(payload, db)
#
# @router.get("/me")
# def me(current_user: dict = Depends(get_current_user)):
#     return auth_controller.me(current_user)

