import certifi
from pymongo import MongoClient

from app.core.config import settings


client = MongoClient(
    settings.mongodb_url,
    tls=True,
    tlsCAFile=certifi.where(),
)

db = client[settings.database_name]