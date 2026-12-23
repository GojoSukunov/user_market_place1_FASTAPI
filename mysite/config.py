from dotenv import load_dotenv
import os

load_dotenv()
SECRET_KEY=os.getenv('SECRET_KEY')


ACCESS_EXPIRE_TIME=os.getenv('ACCESS_EXPIRE_TIME')
REFRESH_EXPIRE_TOKEN=os.getenv('REFRESH_EXPIRE_TOKEN')
ALGORITHM = os.getenv('ALGORITHM')