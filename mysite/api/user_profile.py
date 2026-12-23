from mysite.db.models import UserProfile
from fastapi import APIRouter,HTTPException,Depends,status
from mysite.db.database import SessionLocal
from mysite.db.schema import UserProfileSchema
from sqlalchemy.orm import Session



user_profile_router=APIRouter(prefix='/user_profile',tags=['User Profile'])


async def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@user_profile_router.post('/create',response_model=UserProfileSchema)
async def create(data:UserProfileSchema,db:Session=Depends(get_db)):
    user_db=UserProfile(**data.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db
@user_profile_router.get('/get',response_model=UserProfileSchema)
async def get(db:Session=Depends(get_db)):
    user_db=db.query().all()
    return user_db
@user_profile_router.put('/update/{user.id}',response_model=UserProfileSchema)
async def update(user_id:int,data:UserProfileSchema,db:Session=Depends(get_db)):
    user_db=db.query(UserProfile).filter(UserProfile.id==user_id).first()
    if not user_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='user not found')
    for key,value in data.dict().items():
        setattr(user_db,key,value)
    db.commit()
    db.refresh(user_db)
    return user_db
@user_profile_router.delete('/delete/{user.id}',response_model=dict)
async def delete(user_id:int,db:Session=Depends(get_db)):
    user_db=db.query(UserProfile).filter(UserProfile.id==user_id).first()
    if not user_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='user is not found')
    db.delete(user_db)
    db.commit()
    return {'status':'success deleted'}



