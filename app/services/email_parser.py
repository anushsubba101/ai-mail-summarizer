import base64


def get_header(headers, name):
    for header in headers:
        if header["name"].lower() == name.lower():
            return header["value"]

    return None


def decode_body(data):
    if not data:
        return ""

    decoded = base64.urlsafe_b64decode(data + "===")
    return decoded.decode("utf-8", errors="ignore")


def extract_email(message):
    payload = message.get("payload", {})

    headers = payload.get("headers", [])

    subject = get_header(headers, "Subject")
    sender = get_header(headers, "From")
    recipient = get_header(headers, "To")
    date = get_header(headers, "Date")

    body = ""

    # Simple email
    if payload.get("body", {}).get("data"):
        body = decode_body(
            payload["body"]["data"]
        )

    # Multipart email
    parts = payload.get("parts", [])

    for part in parts:
        if part.get("mimeType") == "text/plain":

            data = part.get("body", {}).get("data")

            if data:
                body = decode_body(data)
                break

    return {
        "gmail_message_id": message.get("id"),
        "thread_id": message.get("threadId"),
        "sender": sender,
        "recipient": recipient,
        "subject": subject,
        "date": date,
        "body": body,
        "snippet": message.get("snippet"),
    }