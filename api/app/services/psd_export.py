from io import BytesIO
from pathlib import Path

import httpx
from PIL import Image, ImageDraw, ImageFont
from psd_tools import PSDImage
from psd_tools.api.layers import PixelLayer

_FONT_CANDIDATES = ("msyh.ttc", "simhei.ttf", "arial.ttf")


def _load_font(size: int) -> ImageFont.ImageFont:
    for name in _FONT_CANDIDATES:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def _load_background(src: str, width: int, height: int) -> Image.Image:
    if not src:
        return Image.new("RGBA", (width, height), (255, 255, 255, 255))
    try:
        if src.startswith("http"):
            resp = httpx.get(src, timeout=30)
            resp.raise_for_status()
            img = Image.open(BytesIO(resp.content))
        else:
            img = Image.open(src)
        return img.convert("RGBA").resize((width, height))
    except Exception:
        return Image.new("RGBA", (width, height), (240, 240, 240, 255))


def _render_text_layer(layer: dict, canvas_size: tuple[int, int]) -> Image.Image:
    img = Image.new("RGBA", canvas_size, (0, 0, 0, 0))
    font = _load_font(int(layer.get("size", 48)))
    draw = ImageDraw.Draw(img)
    draw.text(
        (float(layer.get("x", 0)), float(layer.get("y", 0))),
        layer.get("text", ""),
        fill=layer.get("color", "#111111"),
        font=font,
    )
    return img


def render_flat_image(layers_json: dict, output_path: str) -> str:
    width = int(layers_json["width"])
    height = int(layers_json["height"])
    canvas = Image.new("RGBA", (width, height), (255, 255, 255, 255))

    for layer in layers_json.get("layers", []):
        layer_type = layer.get("type")
        if layer_type in {"bg", "image"}:
            bg = _load_background(layer.get("src", ""), int(layer.get("w", width)), int(layer.get("h", height)))
            canvas.alpha_composite(bg, (int(layer.get("x", 0)), int(layer.get("y", 0))))
        elif layer_type == "text":
            canvas.alpha_composite(_render_text_layer(layer, (width, height)))

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    ext = Path(output_path).suffix.lower().lstrip(".")
    if ext in {"jpg", "jpeg"}:
        canvas.convert("RGB").save(output_path, format="JPEG", quality=92)
    else:
        canvas.save(output_path, format="PNG")
    return output_path


def export_layered_psd(layers_json: dict, output_path: str) -> str:
    width = int(layers_json["width"])
    height = int(layers_json["height"])
    psd = PSDImage.new(mode="RGBA", size=(width, height), color=(255, 255, 255, 0))

    type_fallback = {"bg": "Background", "image": "Image", "text": "Text"}
    counters: dict[str, int] = {}
    for layer in layers_json.get("layers", []):
        layer_type = layer.get("type")
        raw_name = str(layer.get("name", ""))
        try:
            raw_name.encode("mac_roman")
            name = raw_name or type_fallback.get(layer_type, "Layer")
        except UnicodeEncodeError:
            base = type_fallback.get(layer_type, "Layer")
            counters[base] = counters.get(base, 0) + 1
            name = f"{base} {counters[base]}"
        if layer_type in {"bg", "image"}:
            img = _load_background(layer.get("src", ""), int(layer.get("w", width)), int(layer.get("h", height)))
            pixel = PixelLayer.frompil(img, psd, name, top=int(layer.get("y", 0)), left=int(layer.get("x", 0)))
        elif layer_type == "text":
            img = _render_text_layer(layer, (width, height))
            pixel = PixelLayer.frompil(img, psd, name, top=0, left=0)
        else:
            continue
        psd.append(pixel)

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    psd.save(output_path)
    return output_path
