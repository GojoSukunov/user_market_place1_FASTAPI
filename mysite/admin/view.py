from mysite.db.models import UserProfile
from sqladmin import ModelView

class UserProfileView(ModelView,model=UserProfile):
    column_list=[UserProfile.id,UserProfile.first_name]