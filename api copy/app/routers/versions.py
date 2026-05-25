from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Version

router = APIRouter()


@router.get("/{version_id}")
def get_version(version_id: str, db: Session = Depends(get_db)):
    version = db.query(Version).filter(Version.id == version_id).one()
    return {
        "id": version.id,
        "project_id": version.project_id,
        "parent_id": version.parent_id,
        "type": version.type,
        "image_url": version.image_url,
        "layers_json": version.layers_json,
        "score": version.score,
        "created_at": version.created_at,
    }
