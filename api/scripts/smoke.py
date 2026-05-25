"""End-to-end smoke test using TestClient + placeholder provider (no API key)."""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    assert client.get("/health").json() == {"ok": True}

    project = client.post(
        "/projects",
        json={
            "name": "Smoke Test",
            "user_id": "demo",
            "width": 1080,
            "height": 1080,
            "product_info": {
                "title": "夏日新品",
                "selling_points": "清爽 透气 速干",
                "cta": "立即抢购",
            },
        },
    ).json()
    print("project:", project["id"])

    gen = client.post("/generate", json={"project_id": project["id"], "count": 4}).json()
    assert len(gen["versions"]) == 4
    draft = gen["versions"][0]
    print("draft:", draft["id"], draft["image_url"])

    layered = client.post(f"/layer/{draft['id']}").json()
    print("layered:", layered["id"], len(layered["layers_json"]["layers"]), "layers")

    fetched = client.get(f"/versions/{layered['id']}").json()
    assert fetched["layers_json"]["width"] == 1080

    for fmt in ("png", "jpg", "psd"):
        out = client.post("/export", json={"version_id": layered["id"], "format": fmt}).json()
        print(f"export {fmt}:", out["url"])

    print("OK")


if __name__ == "__main__":
    main()
