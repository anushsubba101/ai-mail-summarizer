from app.services.google_auth_service import get_credentials_from_token
from app.services.gmail_service import get_messages, get_message
from app.services.email_parser import extract_email

from app.db.mongodb import db
from app.models.email import EmailModel
from app.models.oauth_token import OAuthTokenModel


def sync_emails(email: str, max_results: int = 10):

    # Find saved Google credentials
    token_data = db[
        OAuthTokenModel.collection_name
    ].find_one(
        {"email": email}
    )

    if not token_data:
        raise ValueError(
            "Google account is not connected"
        )

    # Rebuild Google credentials
    credentials = get_credentials_from_token(
        token_data
    )

    # Get Gmail message IDs
    messages = get_messages(
        credentials,
        max_results=max_results
    )

    saved_count = 0

    for message_info in messages:

        message_id = message_info["id"]

        # Get complete Gmail message
        message = get_message(
            credentials,
            message_id
        )

        # Parse Gmail message
        email_data = extract_email(
            message
        )

        # Create MongoDB document
        email_document = EmailModel.create_document(
            gmail_message_id=email_data["gmail_message_id"],
            thread_id=email_data["thread_id"],
            sender=email_data["sender"],
            recipient=email_data["recipient"],
            subject=email_data["subject"],
            date=email_data["date"],
            body=email_data["body"],
            snippet=email_data["snippet"],
        )

        # Prevent duplicate emails
        result = db[
            EmailModel.collection_name
        ].update_one(
            {
                "gmail_message_id": message_id
            },
            {
                "$set": email_document
            },
            upsert=True,
        )

        if result.upserted_id:
            saved_count += 1

    return {
        "fetched": len(messages),
        "saved": saved_count,
    }
