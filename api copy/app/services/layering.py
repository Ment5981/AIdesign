import uuid


def build_initial_layers(image_url: str, width: int, height: int, product_info: dict) -> dict:
    title = product_info.get("title", "主标题")
    subtitle = product_info.get("selling_points", "商品卖点")
    cta = product_info.get("cta", "立即购买")
    return {
        "width": width,
        "height": height,
        "layers": [
            {
                "id": str(uuid.uuid4()),
                "type": "bg",
                "name": "背景层",
                "src": image_url,
                "x": 0,
                "y": 0,
                "w": width,
                "h": height,
                "rotation": 0,
                "locked": False,
            },
            {
                "id": str(uuid.uuid4()),
                "type": "text",
                "name": "主标题",
                "text": title,
                "font": "Source Han Sans CN",
                "size": 72,
                "color": "#111111",
                "x": width * 0.08,
                "y": height * 0.08,
                "w": width * 0.84,
                "h": 100,
                "rotation": 0,
                "locked": False,
            },
            {
                "id": str(uuid.uuid4()),
                "type": "text",
                "name": "卖点",
                "text": subtitle,
                "font": "Source Han Sans CN",
                "size": 40,
                "color": "#333333",
                "x": width * 0.08,
                "y": height * 0.2,
                "w": width * 0.84,
                "h": 80,
                "rotation": 0,
                "locked": False,
            },
            {
                "id": str(uuid.uuid4()),
                "type": "text",
                "name": "CTA",
                "text": cta,
                "font": "Source Han Sans CN",
                "size": 44,
                "color": "#ffffff",
                "x": width * 0.08,
                "y": height * 0.82,
                "w": 260,
                "h": 80,
                "rotation": 0,
                "locked": False,
            },
        ],
    }
