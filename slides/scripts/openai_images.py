"""OpenAI Images API for local builds. No network or key access on import.

Set OPENAI_API_KEY or store it once in the macOS login keychain:
    security add-generic-password -U -a "$USER" -s openai-images -w
"""

from __future__ import annotations

import base64
import getpass
import json
import os
import ssl
import subprocess
import sys
import time
import urllib.error
import urllib.request
from math import gcd, isqrt
from pathlib import Path

DEFAULT_MODEL = "gpt-image-2.5-flare"


class ImageAPIError(RuntimeError):
    """A safe error for build logs. Never include request or response bodies."""


def image_model() -> str:
    return os.getenv("OPENAI_IMAGE_MODEL") or DEFAULT_MODEL


def _api_key() -> str:
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key and sys.platform == "darwin":
        try:
            result = subprocess.run(
                [
                    "/usr/bin/security",
                    "find-generic-password",
                    "-s",
                    "openai-images",
                    "-a",
                    getpass.getuser(),
                    "-w",
                ],
                capture_output=True,
                text=True,
                timeout=15,
                check=True,
            )
            key = result.stdout.strip()
        except (OSError, subprocess.SubprocessError):
            pass
    if not key:
        raise ImageAPIError("Set OPENAI_API_KEY or add openai-images to the macOS keychain.")
    return key


def image_size(aspect: str, resolution: str) -> str:
    """Preserve the profile ratio on the API's 16-pixel grid."""
    try:
        w, h = map(int, aspect.split(":"))
        if min(w, h) <= 0 or max(w, h) > 3 * min(w, h):
            raise ValueError
        divisor = gcd(w, h)
        w, h = w // divisor, h // divisor
        edge = {"1K": 1024, "2K": 2048, "4K": 3840}[resolution.upper()]
        # Each unit of scale adds one 16px block per ratio unit.
        pixels = w * h * 16**2
        minimum = isqrt(655359 // pixels) + 1
        maximum = min(3840 // (16 * max(w, h)), isqrt(8294400 // pixels))
        if minimum > maximum:
            raise ValueError
        scale = min(maximum, max(minimum, round(edge / (16 * max(w, h)))))
        return f"{w * scale * 16}x{h * scale * 16}"
    except (AttributeError, ValueError, KeyError) as exc:
        raise ImageAPIError(f"Unsupported image size: {aspect} / {resolution}") from exc


def _reference(path: Path) -> dict[str, str]:
    data = path.read_bytes()
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        mime = "image/png"
    elif data.startswith(b"\xff\xd8\xff"):
        mime = "image/jpeg"
    elif data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        mime = "image/webp"
    else:
        raise ImageAPIError(f"Expected a PNG, JPEG or WebP reference: {path.name}")
    return {"image_url": f"data:{mime};base64,{base64.b64encode(data).decode('ascii')}"}


def generate_png(
    prompt: str,
    *,
    aspect: str = "16:9",
    resolution: str = "2K",
    references: tuple[Path, ...] = (),
    model: str | None = None,
    attempts: int = 1,
) -> bytes:
    """Generate an image, or use the edit endpoint for local reference images."""
    if not prompt.strip():
        raise ImageAPIError("Empty image prompt.")
    payload = {
        "model": model or image_model(),
        "prompt": prompt,
        "size": image_size(aspect, resolution),
        "output_format": "png",
    }
    endpoint = "generations"
    if references:
        endpoint = "edits"
        payload["images"] = [_reference(path) for path in references]
    req = urllib.request.Request(
        f"https://api.openai.com/v1/images/{endpoint}",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    req.add_unredirected_header("Authorization", f"Bearer {_api_key()}")
    try:
        import certifi
    except ImportError:
        context = ssl.create_default_context()
    else:
        context = ssl.create_default_context(cafile=certifi.where())
    for attempt in range(max(1, attempts)):
        try:
            with urllib.request.urlopen(req, timeout=300, context=context) as response:
                encoded = json.load(response)["data"][0]["b64_json"]
            image = base64.b64decode(encoded, validate=True)
            if not image.startswith(b"\x89PNG\r\n\x1a\n") or not image.endswith(b"IEND\xaeB`\x82"):
                raise ValueError
            return image
        except urllib.error.HTTPError as exc:
            exc.close()
            if exc.code in (429, 500, 502, 503, 504) and attempt + 1 < attempts:
                time.sleep(5 * (attempt + 1))
                continue
            raise ImageAPIError(f"OpenAI Images: HTTP {exc.code}") from None
        except OSError:
            raise ImageAPIError("OpenAI Images: connection failed.") from None
        except (ValueError, TypeError, IndexError, KeyError):
            raise ImageAPIError("OpenAI Images: invalid PNG response.") from None
    raise ImageAPIError("OpenAI Images: no response.")
