from googleapiclient.discovery import build


def get_gmail_service(credentials):
    return build(
        "gmail",
        "v1",
        credentials=credentials
    )


def get_messages(credentials, max_results=10):
    service = get_gmail_service(credentials)

    response = (
        service.users()
        .messages()
        .list(
            userId="me",
            maxResults=max_results
        )
        .execute()
    )

    return response.get("messages", [])

def get_message(credentials, message_id):
    service = get_gmail_service(credentials)

    message = (
        service.users()
        .messages()
        .get(
            userId="me",
            id=message_id,
            format="full"
        )
        .execute()
    )

    return message

def get_gmail_profile(credentials):
    service = get_gmail_service(credentials)

    profile = (
        service.users()
        .getProfile(
            userId="me"
        )
        .execute()
    )

    return profile