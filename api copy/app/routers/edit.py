from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Version, VersionType
from app.schemas import LocalEditRequest
from app.services.providers.factory import get_image_provider

router = APIRouter()


@router.post("/local")
async def local_edit(payload: LocalEditRequest, db: Session = Depends(get_db)):
    source = db.query(Version).filter(Version.id == payload.version_id).one()
    provider = get_image_provider()
    new_image_url = await provider.edit(source.image_url, payload.mask_url, payload.prompt)
    layers_json = dict(source.layers_json or {})
    for layer in layers_json.get("layers", []):
        if layer.get("type") == "bg" and not layer.get("locked"):
            layer["src"] = new_image_url
    version = Version(
        project_id=source.project_id,
        parent_id=source.id,
        type=VersionType.edit,
        image_url=new_image_url,
        layers_json=layers_json,
        score={},
    )
    db.add(version)
    db.commit()
    db.refresh(version)
    return {"id": version.id, "image_url": version.image_url, "layers_json": version.layers_json}
