from .view import UserProfileView
from fastapi import FastAPI
from sqladmin import Admin

from ..db.database import engine


def setup(app:FastAPI):
    admin=Admin(app,engine=engine)
    admin.add_view(UserProfileView)
