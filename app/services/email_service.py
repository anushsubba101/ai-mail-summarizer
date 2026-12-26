from datetime import datetime, timezone

from bson import ObjectId
from fastapi import HTTPException

from app.db.repositories.email_repository import EmailRepository
from app.schemas.email import EmailCreate


class EmailService:

    def __init__(self):
        self.repository = EmailRepository()

    def create_email(self, email: EmailCreate):

        email_document = {
            "message_id": email.message_id,
            "sender": email.sender,
            "subject": email.subject,
            "body": email.body,
            "received_at": email.received_at,
            "is_read": False,
            "summary": None,
            "priority": None,
            "created_at": datetime.now(timezone.utc),
        }

        return self.repository.create(email_document)

    def get_all_emails(self):
        return self.repository.get_all()

    def get_email(self, email_id: str):

        try:
            object_id = ObjectId(email_id)
        except Exception:
            raise HTTPException(
                status_code=400,
                detail="Invalid email ID"
            )

        email = self.repository.get_by_id(object_id)

        if email is None:
            raise HTTPException(
                status_code=404,
                detail="Email not found"
            )

        return email