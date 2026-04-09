from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import numpy as np
import requests
from PIL import Image
from scipy.signal import convolve2d

ORIGIN = "https://www.slavcorpora.ru"
API_BASE = f"{ORIGIN}/api"
SAMPLE_ID = "5580cc1e-8549-40ec-be57-9d0b2525cd35"  # manuscripts
LIMIT = 3
MAX_IMAGE_SIDE = 900
THRESHOLD = 80  # empirical threshold for binary edge map

OUTPUT_ROOT = Path("lab4_output")
INPUT_DIR = OUTPUT_ROOT / "input_png"
OUTPUT_DIR = OUTPUT_ROOT / "outputs"


@dataclass
class SampleImage:
    index: int
    page_id: str
    filename: str


def fetch_sample_images(sample_id: str, limit: int) -> list[SampleImage]:
    response = requests.get(f"{API_BASE}/samples/{sample_id}", timeout=20)
    response.raise_for_status()
    data = response.json()

    pages = data.get("pages", [])
    if not pages:
        raise RuntimeError("Sample has no static pages. Pick another sample.")

    images: list[SampleImage] = []
    for idx, page in enumerate(pages[:limit], start=1):
        images.append(
            SampleImage(
                index=idx,
                page_id=page["id"],
                filename=page["filename"],
            )
        )
    return images


def download_image(filename: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    url = f"{ORIGIN}/images/{filename}"
    with requests.get(url, stream=True, timeout=30) as response:
        response.raise_for_status()
        destination.write_bytes(response.content)


def resize_image(image: Image.Image, max_side: int) -> Image.Image:
    if max(image.size) <= max_side:
        return image
    image = image.copy()
    image.thumbnail((max_side, max_side))
    return image


def rgb_to_gray(rgb: np.ndarray) -> np.ndarray:
    r = rgb[:, :, 0].astype(np.float32)
    g = rgb[:, :, 1].astype(np.float32)
    b = rgb[:, :, 2].astype(np.float32)
    return 0.299 * r + 0.587 * g + 0.114 * b


def normalize_to_uint8(matrix: np.ndarray) -> np.ndarray:
    min_val = float(matrix.min())
    max_val = float(matrix.max())
    if max_val - min_val < 1e-6:
        return np.zeros_like(matrix, dtype=np.uint8)
    normalized = (matrix - min_val) / (max_val - min_val)
    return (normalized * 255).astype(np.uint8)


def save_image(array: np.ndarray, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(array).save(path)


def apply_kayyali(gray: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    kernel_x = np.array(
        [
            [6, 0, -6],
            [0, 0, 0],
            [-6, 0, 6],
        ],
        dtype=np.float32,
    )
    kernel_y = np.array(
        [
            [-6, 0, 6],
            [0, 0, 0],
            [6, 0, -6],
        ],
        dtype=np.float32,
    )

    gx = convolve2d(gray, kernel_x, mode="same", boundary="symm")
    gy = convolve2d(gray, kernel_y, mode="same", boundary="symm")
    g = np.hypot(gx, gy)
    return gx, gy, g


def process_image(image_path: Path, output_dir: Path) -> None:
    image = Image.open(image_path).convert("RGB")
    image = resize_image(image, MAX_IMAGE_SIDE)

    rgb = np.array(image)
    gray = rgb_to_gray(rgb)
    gx, gy, g = apply_kayyali(gray)

    gray_u8 = normalize_to_uint8(gray)
    gx_u8 = normalize_to_uint8(gx)
    gy_u8 = normalize_to_uint8(gy)
    g_u8 = normalize_to_uint8(g)
    binary = (g_u8 >= THRESHOLD).astype(np.uint8) * 255

    save_image(gray_u8, output_dir / "gray.png")
    save_image(gx_u8, output_dir / "gx.png")
    save_image(gy_u8, output_dir / "gy.png")
    save_image(g_u8, output_dir / "g.png")
    save_image(binary, output_dir / "g_binary.png")


def main() -> None:
    images = fetch_sample_images(SAMPLE_ID, LIMIT)

    for item in images:
        input_path = INPUT_DIR / f"img_{item.index:02d}.jpg"
        if not input_path.exists():
            download_image(item.filename, input_path)

        output_path = OUTPUT_DIR / f"img_{item.index:02d}"
        output_path.mkdir(parents=True, exist_ok=True)
        process_image(input_path, output_path)

        # Save resized input for README previews
        preview = Image.open(input_path).convert("RGB")
        preview = resize_image(preview, MAX_IMAGE_SIDE)
        preview.save(output_path / "input.png")


if __name__ == "__main__":
    main()
