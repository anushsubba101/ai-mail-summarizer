import secrets

from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse

from app.services.google_auth_service import create_flow
from app.services.gmail_service import get_gmail_profile

from app.db.mongodb import db
from app.models.oauth_token import OAuthTokenModel


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.get("/login")
def login(request: Request):

    flow = create_flow()

    # Generate and store PKCE code verifier
    code_verifier = secrets.token_urlsafe(64)

    flow.code_verifier = code_verifier

    authorization_url, state = flow.authorization_url(
        access_type="offline",
        include_granted_scopes="true",
        prompt="consent",
    )

    # Store OAuth information in browser session
    request.session["state"] = state
    request.session["code_verifier"] = code_verifier

    return RedirectResponse(
        authorization_url
    )


@router.get("/callback")
def callback(
    request: Request,
    code: str,
    state: str
):

    # Check OAuth state
    stored_state = request.session.get("state")

    if not stored_state or state != stored_state:
        return {
            "error": "Invalid OAuth state"
        }

    # Retrieve PKCE verifier
    code_verifier = request.session.get("code_verifier")

    if not code_verifier:
        return {
            "error": "Missing code verifier in session"
        }

    flow = create_flow()

    # Restore PKCE verifier
    flow.code_verifier = code_verifier

    # Exchange authorization code for tokens
    flow.fetch_token(
        code=code
    )

    credentials = flow.credentials

    # Get Gmail account information
    profile = get_gmail_profile(credentials)

    gmail_email = profile["emailAddress"]

    # Create OAuth token document
    token_document = OAuthTokenModel.create_document(
        email=gmail_email,
        token=credentials.token,
        refresh_token=credentials.refresh_token,
        token_uri=credentials.token_uri,
        client_id=credentials.client_id,
        client_secret=credentials.client_secret,
        scopes=credentials.scopes,
    )

    # Save/update OAuth credentials
    db[OAuthTokenModel.collection_name].update_one(
        {"email": gmail_email},
        {"$set": token_document},
        upsert=True,
    )

    # Clean up OAuth session data
    request.session.pop("state", None)
    request.session.pop("code_verifier", None)

    return {
        "message": "Google OAuth successful",
        "email": gmail_email,
    }