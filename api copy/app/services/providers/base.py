from abc import ABC, abstractmethod


class ImageProvider(ABC):
    @abstractmethod
    async def generate(self, prompt: str, width: int, height: int, count: int = 4) -> list[str]:
        raise NotImplementedError

    @abstractmethod
    async def edit(self, image_url: str, mask_url: str, prompt: str) -> str:
        raise NotImplementedError
