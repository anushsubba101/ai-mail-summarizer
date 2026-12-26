from datetime import datetime, timezone


class OAuthTokenModel:

    collection_name = "oauth_tokens"

    @staticmethod
    def create_document(
        email: str,
        token: str | None,
        refresh_token: str | None,
        token_uri: str,
        client_id: str,
        client_secret: str,
        scopes: list[str],
    ):
        now = datetime.now(timezone.utc)

        return {
            "email": email,
            "provider": "google",
            "token": token,
            "refresh_token": refresh_token,
            "token_uri": token_uri,
            "client_id": client_id,
            "client_secret": client_secret,
            "scopes": scopes,
            "created_at": now,
            "updated_at": now,
        }