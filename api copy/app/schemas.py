from typing import Any, Literal

from pydantic import BaseModel, Field


class ProjectCreate(BaseModel):
    name: str
    user_id: str
    width: int = 1080
    height: int = 1080
    product_info: dict[str, Any] = Field(default_factory=dict)


class ProjectOut(BaseModel):
    id: str
    user_id: str
    name: str
    width: int
    height: int
    product_info: dict[str, Any]

    model_config = {"from_attributes": True}


class GenerateRequest(BaseModel):
    project_id: str
    count: int = 4


class LayerText(BaseModel):
    id: str
    type: Literal["text"] = "text"
    name: str
    text: str
    font: str = "Source Han Sans CN"
    size: int = 48
    color: str = "#111111"
    x: float
    y: float
    w: float
    h: float
    rotation: float = 0
    locked: bool = False


class LayerImage(BaseModel):
    id: str
    type: Literal["image", "bg"]
    name: str
    src: str
    x: float = 0
    y: float = 0
    w: float
    h: float
    rotation: float = 0
    locked: bool = False


class LayersJson(BaseModel):
    width: int
    height: int
    layers: list[dict[str, Any]]


class LocalEditRequest(BaseModel):
    version_id: str
    prompt: str
    mask_url: str


class ExportRequest(BaseModel):
    version_id: str
    format: Literal["png", "jpg", "psd"]
