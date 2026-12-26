from datetime import datetime, timezone


class EmailModel:

    collection_name = "emails"

    @staticmethod
    def create_document(
        gmail_message_id: str,
        thread_id: str,
        sender: str | None,
        recipient: str | None,
        subject: str | None,
        date: str | None,
        body: str,
        snippet: str | None,
    ):
        return {
            "gmail_message_id": gmail_message_id,
            "thread_id": thread_id,
            "sender": sender,
            "recipient": recipient,
            "subject": subject,
            "date": date,
            "body": body,
            "snippet": snippet,
            "summary": None,
            "is_summarized": False,
            "created_at": datetime.now(timezone.utc),
            "updated_at": datetime.now(timezone.utc),
        }