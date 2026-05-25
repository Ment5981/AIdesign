from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Project, Version, VersionType
from app.schemas import GenerateRequest
from app.services.prompt import build_poster_prompt
from app.services.providers.factory import get_image_provider

router = APIRouter()


@router.post("")
async def generate_drafts(payload: GenerateRequest, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == payload.project_id).one()
    prompt = build_poster_prompt(project.product_info, project.width, project.height)
    provider = get_image_provider()
    urls = await provider.generate(prompt, project.width, project.height, payload.count)

    versions = []
    for url in urls:
        version = Version(project_id=project.id, type=VersionType.draft, image_url=url, layers_json={}, score={})
        db.add(version)
        versions.append(version)
    db.commit()
    for version in versions:
        db.refresh(version)
    return {"prompt": prompt, "versions": [{"id": v.id, "image_url": v.image_url} for v in versions]}
