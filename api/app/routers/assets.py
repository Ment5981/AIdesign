from fastapi import APIRouter, Depends, File, Form, UploadFile
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Asset, AssetType

router = APIRouter()


@router.post("/upload")
async def upload_asset(project_id: str = Form(...), type: AssetType = Form(...), file: UploadFile = File(...), db: Session = Depends(get_db)):
    data = await file.read()
    local_path = f"/storage_local/{project_id}/{file.filename}"
    asset = Asset(project_id=project_id, type=type, url=local_path, meta={"filename": file.filename, "size": len(data)})
    db.add(asset)
    db.commit()
    db.refresh(asset)
    return {"id": asset.id, "url": asset.url}
