"""Pydantic models for request bodies (the input shape of the API)."""

from pydantic import BaseModel


class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str
    # Optional in the body so tests can send it. The controller must ignore it
    # and always create a normal "user".
    role: str | None = None


class LoginRequest(BaseModel):
    email: str
    password: str
