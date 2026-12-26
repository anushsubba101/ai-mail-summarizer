from datetime import datetime
from pydantic import BaseModel, Field

class EmailCreate(BaseModel):
    message_id: str
    sender: str
    subject: str
    body: str
    received_at: datetime

class Emailresponse(BaseModel):
    id: str
    message_id: str
    sender: str
    subject: str
    body: str
    received_at: datetime
    is_read: bool
    summary: str | None = None
    priority: str | None = None
    created_at: datetime