from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import String,Integer,ForeignKey,DateTime,Enum as en
from mysite.db.database import Base
from  enum import Enum
from datetime import datetime


class STATUS(str,Enum):
    CLIENT='client'
    OWNER='owner'

class UserProfile(Base):
    __tablename__ = 'user_profile'

    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    first_name:Mapped[str]=mapped_column(String)
    last_name:Mapped[str]=mapped_column(String)
    username:Mapped[str|None]=mapped_column(String,unique=True)
    email:Mapped[str]=mapped_column(String,unique=True)
    age:Mapped[int|None]=mapped_column(Integer)
    phone_number:Mapped[int|None]=mapped_column(Integer)
    status:Mapped[STATUS]=mapped_column(en(STATUS),default=STATUS.CLIENT)
    avatar:Mapped[str|None]=mapped_column(String)
    created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.now)
    password:Mapped[str]=mapped_column(String)

    token:Mapped['RefreshToken']=relationship('RefreshToken',back_populates='token_user',cascade='all, delete-orphan')

    def __repr__(self):
        return self.first_name

class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    user_id:Mapped[int]=mapped_column(ForeignKey('user_profile.id'))
    token:Mapped[str]=mapped_column(String)
    created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)

    token_user:Mapped[UserProfile]=relationship('UserProfile',back_populates='token')
