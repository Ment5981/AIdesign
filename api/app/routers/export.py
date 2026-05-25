from pathlib import Path

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Version
from app.schemas import ExportRequest
from app.services.psd_export import export_layered_psd, render_flat_image

router = APIRouter()


@router.post("")
def export_version(payload: ExportRequest, db: Session = Depends(get_db)):
    version = db.query(Version).filter(Version.id == payload.version_id).one()
    out_dir = Path("storage_local/exports")
    out_dir.mkdir(parents=True, exist_ok=True)
    output_path = out_dir / f"{version.id}.{payload.format}"

    if payload.format == "psd":
        result = export_layered_psd(version.layers_json, str(output_path))
    else:
        result = render_flat_image(version.layers_json, str(output_path))

    return {"url": f"/{result}", "format": payload.format}
