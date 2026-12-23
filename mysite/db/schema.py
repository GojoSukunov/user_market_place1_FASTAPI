from pydantic import BaseModel
from datetime import datetime
from .models import STATUS

class UserProfileSchema(BaseModel):
    first_name:str
    last_name:str
    username:str|None
    email:str
    age:int|None
    phone_number:int|None
    status:STATUS
    avatar:str|None
    created_at:datetime

class RefreshTokenSchema(BaseModel):
    user_id:int
    token:str
    created_at:datetime
class RegisterSchema(BaseModel):
    first_name:str
    last_name:str
    email:str
    password:str
class LoginSchema(BaseModel):
    email:str
    password:str


