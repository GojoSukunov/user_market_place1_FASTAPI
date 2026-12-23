from fastapi import FastAPI
from mysite.db.models import UserProfile
from mysite.api import auth
from mysite.api import user_profile
from mysite.admin.setup import setup



user_service_router=FastAPI(title='Market Place 1')
setup(user_service_router)
user_service_router.include_router(user_profile.user_profile_router)
user_service_router.include_router(auth.authorization_router)