from fastapi import APIRouter
import app.schemas.auth

router = APIRouter(prefix="/auth")

@router.post("/auth/register")
def register_user(data: app.schemas.auth.registration_request) -> app.schemas.auth.registration_response:
    print(data.username)
    print(data.email)
    print(data.password)

    return {
        "Message":"User successfully created",
        "user_id": 1
    }

@router.post("/auth/login")
def login_user(data: app.schemas.auth.login_request) -> app.schemas.auth.login_response:
    print(data.username)
    print(data.password)

    return {
        "Message":"Login successful",
        "user_id":1
    }
