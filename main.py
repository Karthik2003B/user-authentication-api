from api.routes import routes
from database.db_manager import DB_Manager
from repositories.repo import REPO
from services.user_services import User_Services
from logger import Logger
from config import Config
from fastapi import FastAPI

app=FastAPI()

logger=Logger("app.log")
config=Config()
db_manager=DB_Manager(config.DATABASE_NAME)
db_manager.connect()
repo=REPO(db_manager)
services=User_Services(repo,logger)

app.include_router(routes(services))

