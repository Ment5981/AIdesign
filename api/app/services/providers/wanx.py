import asyncio

import httpx

from app.config import settings
from app.services.providers.base import ImageProvider


class WanxProvider(ImageProvider):
    def __init__(self):
        self.api_key = settings.dashscope_api_key
        self.base_url = "https://dashscope.aliyuncs.com/api/v1/services/aigc"

    async def generate(self, prompt: str, width: int, height: int, count: int = 4) -> list[str]:
        if not self.api_key:
            return [f"https://placehold.co/{width}x{height}/111827/ffffff.png?text=AI+Draft+{i+1}" for i in range(count)]

        payload = {
            "model": settings.wanx_model,
            "input": {"prompt": prompt},
            "parameters": {"size": f"{width}*{height}", "n": count},
        }
        async with httpx.AsyncClient(timeout=120) as client:
            resp = await client.post(
                f"{self.base_url}/text2image/image-synthesis",
                headers={"Authorization": f"Bearer {self.api_key}", "X-DashScope-Async": "enable"},
                json=payload,
            )
            resp.raise_for_status()
            data = resp.json()
            task_id = data.get("output", {}).get("task_id")
            return await self._poll_results(client, task_id, count)

    async def edit(self, image_url: str, mask_url: str, prompt: str) -> str:
        if not self.api_key:
            return image_url

        payload = {
            "model": settings.wanx_edit_model,
            "input": {"image_url": image_url, "mask_url": mask_url, "prompt": prompt},
        }
        async with httpx.AsyncClient(timeout=120) as client:
            resp = await client.post(
                f"{self.base_url}/image2image/image-synthesis",
                headers={"Authorization": f"Bearer {self.api_key}", "X-DashScope-Async": "enable"},
                json=payload,
            )
            resp.raise_for_status()
            data = resp.json()
            task_id = data.get("output", {}).get("task_id")
            urls = await self._poll_results(client, task_id, 1)
            return urls[0] if urls else image_url

    async def _poll_results(self, client: httpx.AsyncClient, task_id: str, count: int) -> list[str]:
        if not task_id:
            return []
        task_url = f"https://dashscope.aliyuncs.com/api/v1/tasks/{task_id}"
        headers = {"Authorization": f"Bearer {self.api_key}"}
        for _ in range(60):
            await asyncio.sleep(2)
            resp = await client.get(task_url, headers=headers)
            resp.raise_for_status()
            data = resp.json()
            status = data.get("output", {}).get("task_status")
            if status == "SUCCEEDED":
                results = data.get("output", {}).get("results", []) or []
                return [item.get("url", "") for item in results[:count] if item.get("url")]
            if status in {"FAILED", "UNKNOWN"}:
                return []
        return []
