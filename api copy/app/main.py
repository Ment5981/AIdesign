from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routers import assets, edit, export, generate, layer, projects, versions

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Design Copilot API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(projects.router, prefix="/projects", tags=["projects"])
app.include_router(versions.router, prefix="/versions", tags=["versions"])
app.include_router(assets.router, prefix="/assets", tags=["assets"])
app.include_router(generate.router, prefix="/generate", tags=["generate"])
app.include_router(layer.router, prefix="/layer", tags=["layer"])
app.include_router(edit.router, prefix="/edit", tags=["edit"])
app.include_router(export.router, prefix="/export", tags=["export"])


@app.get("/health")
def health():
    return {"ok": True}
