from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    env: str = "dev"
    database_url: str = "sqlite:///./storage_local/aidesign.db"
    redis_url: str = "redis://localhost:6379/0"

    image_provider: str = "wanx"
    dashscope_api_key: str = ""
    wanx_model: str = "wanx-v2"
    wanx_edit_model: str = "wanx2.1-imageedit"

    supabase_url: str = ""
    supabase_service_key: str = ""
    storage_backend: str = "supabase"
    storage_bucket: str = "ai-design"


settings = Settings()
