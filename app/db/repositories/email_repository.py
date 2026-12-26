from bson import ObjectId
from app.db.mongodb import db


class EmailRepository:

    def __init__(self):
        self.collection = db["emails"]

    def create(self, email: dict):
        result = self.collection.insert_one(email)

        return self.collection.find_one({
            "_id": result.inserted_id
        })

    def get_by_id(self, email_id):
        return self.collection.find_one({
            "_id": email_id
        })

    def get_all(self):
        return list(
            self.collection.find().sort(
                "received_at",
                -1
            )
        )