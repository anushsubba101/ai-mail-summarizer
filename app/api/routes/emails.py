# from fastapi import APIRouter

# from app.schemas.email import EmailCreate
# from app.services.email_service import EmailService


# router = APIRouter(
#     prefix="/emails",
#     tags=["Emails"]
# )

# email_service = EmailService()


# @router.post("/")
# def create_email(email: EmailCreate):

#     document = email_service.create_email(email)

#     return {
#         "id": str(document["_id"]),
#         "message": "Email stored successfully"
#     }


# @router.get("/")
# def get_emails():

#     emails = email_service.get_all_emails()

#     return [
#         {
#             "id": str(email["_id"]),
#             "message_id": email["message_id"],
#             "sender": email["sender"],
#             "subject": email["subject"],
#             "received_at": email["received_at"],
#             "is_read": email["is_read"],
#             "summary": email["summary"],
#             "priority": email["priority"],
#         }
#         for email in emails
#     ]


# @router.get("/{email_id}")
# def get_email(email_id: str):

#     email = email_service.get_email(email_id)

#     return {
#         "id": str(email["_id"]),
#         "message_id": email["message_id"],
#         "sender": email["sender"],
#         "subject": email["subject"],
#         "body": email["body"],
#         "received_at": email["received_at"],
#         "is_read": email["is_read"],
#         "summary": email["summary"],
#         "priority": email["priority"],
#     }

from fastapi import APIRouter

from app.services.email_sync_service import sync_emails


router = APIRouter(
    prefix="/emails",
    tags=["Emails"]
)


@router.post("/sync")
def sync_gmail_emails():

    result = sync_emails(
        email="anushsubba101@gmail.com",
        max_results=10,
    )

    return result