from pydantic import BaseModel

class registration_request(BaseModel):
    username: str
    email: str
    password: str

class registration_response(BaseModel):
    message: str
    user_id: int

class login_request(BaseModel):
    username: str
    password: str

class login_response(BaseModel):
    message: str
    user_id: int
