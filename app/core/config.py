from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "AI Mail Summarizer"
    
    mongodb_url: str
    database_name: str = "ai_mail_summarizer"

    google_client_id: str
    google_client_secret: str
    google_redirect_uri: str

    session_secret: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

settings = Settings()