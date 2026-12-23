from mysite.db.models import UserProfile,RefreshToken
from mysite.db.schema import RegisterSchema,LoginSchema
from fastapi import HTTPException,Depends,status,APIRouter
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from pwdlib import PasswordHash
from datetime import datetime,UTC,timedelta
from mysite.config import SECRET_KEY,ACCESS_EXPIRE_TIME,REFRESH_EXPIRE_TOKEN,ALGORITHM
from jose import jwt

authorization_router=APIRouter(prefix='/authorization',tags=['Authorization'])
password_hash=PasswordHash.recommended()
async def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
def get_password(password):
    return password_hash.hash(password)
def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)
def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(UTC) + expires_delta
    else:
        expire = datetime.now(UTC) + timedelta(minutes=int(ACCESS_EXPIRE_TIME))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
def create_refresh_token(data:dict):
    return create_access_token(data=data,expires_delta=timedelta(days=int(REFRESH_EXPIRE_TOKEN)))
@authorization_router.post('/register',response_model=dict)
async def register(data:RegisterSchema,db:Session=Depends(get_db)):
    user_db=db.query(UserProfile).filter(UserProfile.email==data.email).first()
    if user_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail='The user is already authorized')
    hash_password=get_password(data.password)
    user=UserProfile(
        first_name=data.first_name,
        last_name=data.last_name,
        email=data.email,
        password=hash_password

    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return {'status':'successfully registration'}
@authorization_router.post('/login',response_model=dict)
async def login(user_data:LoginSchema,db:Session=Depends(get_db)):
    user_db=db.query(UserProfile).filter(UserProfile.email==user_data.email).first()
    if not user_db:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail='you have to register')
    elif not user_db.password:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail='not password like that in the db')
    elif not verify_password(user_data.password, user_db.password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail='Wrong password')

    access_token=create_access_token({'sub':user_db.email})
    refresh_token=create_refresh_token({'sub':user_db.email})
    token=RefreshToken(token=refresh_token,user_id=user_db.id)
    db.add(token)
    db.commit()
    db.refresh(token)
    return {
        'access':access_token,
        "refresh_token":refresh_token,
        'type':'bearer'
    }

@authorization_router.post('/logout',response_model=dict)
async def logout(refresh_token:str,db:Session=Depends(get_db)):
    refresh_db=db.query(RefreshToken).filter(RefreshToken.token==refresh_token).first()
    db.delete(refresh_db)
    db.commit()
    return {'status':'success deleted'}
@authorization_router.post('/access_generate',response_model=dict)
async def generate_access(refresh_token:str,db:Session=Depends(get_db)):
    refresh_db=db.query(RefreshToken).filter(RefreshToken.token==refresh_token).first()
    access_token=create_access_token({'sub':refresh_db.user_id})
    return {
        'access_token':access_token,
        'type':'bearer'
    }