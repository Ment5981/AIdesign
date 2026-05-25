from app.config import settings
from app.services.providers.base import ImageProvider
from app.services.providers.wanx import WanxProvider


def get_image_provider() -> ImageProvider:
    if settings.image_provider == "wanx":
        return WanxProvider()
    return WanxProvider()
