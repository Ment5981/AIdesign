from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Project, Version, VersionType
from app.services.layering import build_initial_layers

router = APIRouter()


@router.post("/{version_id}")
def create_layers(version_id: str, db: Session = Depends(get_db)):
    source = db.query(Version).filter(Version.id == version_id).one()
    project = db.query(Project).filter(Project.id == source.project_id).one()
    layers_json = build_initial_layers(source.image_url, project.width, project.height, project.product_info)
    version = Version(
        project_id=project.id,
        parent_id=source.id,
        type=VersionType.edit,
        image_url=source.image_url,
        layers_json=layers_json,
        score={},
    )
    db.add(version)
    db.commit()
    db.refresh(version)
    return {"id": version.id, "layers_json": version.layers_json}
