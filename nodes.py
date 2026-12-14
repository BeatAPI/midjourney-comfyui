"""ComfyUI custom nodes for Midjourney V9 & V8.2 via BeatAPI."""
from __future__ import annotations

import io
import json
import urllib.request
from typing import Any, Dict, List, Tuple

from .beatapi_client import (
    DEFAULT_MODEL,
    extract_media_urls,
    submit_and_poll,
    tensor_to_png_bytes,
    upload_png_bytes,
)

MODELS = ["mj-v9", "mj-v8.2"]
ASPECT_RATIOS = ["1:1", "16:9", "9:16", "3:2", "2:3", "4:3", "3:4", "21:9", "9:21", "5:4", "4:5", "2:1", "1:2"]
QUALITIES = ["standard", "hd", "4k"]
SPEEDS = ["relax", "fast"]


def _urls_to_comfy_batch(urls: List[str]) -> Any:
    import numpy as np
    from PIL import Image

    frames = []
    target_size = None
    for url in urls:
        with urllib.request.urlopen(url, timeout=60) as resp:
            raw = resp.read()
        img = Image.open(io.BytesIO(raw)).convert("RGB")
        if target_size is None:
            target_size = img.size
        elif img.size != target_size:
            img = img.resize(target_size)
        frames.append(np.asarray(img, dtype=np.float32) / 255.0)

    batch = np.stack(frames, axis=0)
    try:
        import torch
        return torch.from_numpy(batch)
    except ImportError:
        return batch


class BeatAPIMidjourneyGenerateNode:
    """Generate Midjourney V9 or V8.2 images via BeatAPI REST gateway."""

    CATEGORY = "BeatAPI/Midjourney"
    RETURN_TYPES = ("IMAGE", "STRING", "STRING", "STRING")
    RETURN_NAMES = ("images", "image_urls_json", "task_id", "follow_ups_json")
    FUNCTION = "generate"

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Any]:
        return {
            "required": {
                "prompt": ("STRING", {"multiline": True, "default": ""}),
                "model": (MODELS, {"default": DEFAULT_MODEL}),
                "aspect_ratio": (ASPECT_RATIOS, {"default": "16:9"}),
                "quality": (QUALITIES, {"default": "hd"}),
                "speed": (SPEEDS, {"default": "relax"}),
            },
            "optional": {
                "draft": ("BOOLEAN", {"default": False}),
                "api_key": ("STRING", {"default": "", "multiline": False}),
                "reference_image_1": ("IMAGE",),
                "reference_image_2": ("IMAGE",),
                "poll_timeout": ("INT", {"default": 480, "min": 30, "max": 900}),
            },
        }

    def generate(
        self,
        prompt: str,
        model: str,
        aspect_ratio: str,
        quality: str,
        speed: str = "relax",
        draft: bool = False,
        api_key: str = "",
        reference_image_1: Any = None,
        reference_image_2: Any = None,
        poll_timeout: int = 480,
    ) -> Tuple[Any, str, str, str]:
        payload: Dict[str, Any] = {"model": model, "action": "generate", "prompt": prompt, "aspect_ratio": aspect_ratio}
        if model == "mj-v9":
            payload["quality"] = quality
        else:
            payload["speed"] = speed
            payload["quality"] = "hd" if quality == "hd" else "standard"
            if draft:
                payload["draft"] = True

        ref_urls: List[str] = []
        for img in (reference_image_1, reference_image_2):
            if img is not None:
                ref_urls.append(upload_png_bytes(tensor_to_png_bytes(img), api_key))
        if ref_urls and not (model == "mj-v9" and quality == "4k"):
            payload["images"] = ref_urls[:1] if model == "mj-v9" else ref_urls

        task = submit_and_poll(payload, api_key=api_key, poll_timeout=poll_timeout)
        urls = extract_media_urls(task)
        follow_ups = (task.get("output") or {}).get("data", {}).get("follow_ups", [])
        return (_urls_to_comfy_batch(urls), json.dumps(urls), str(task["id"]), json.dumps(follow_ups))


class BeatAPIMidjourneyFollowUpNode:
    """Run variation, upscale, reroll, retexture, edit, or blend on Midjourney via BeatAPI."""

    CATEGORY = "BeatAPI/Midjourney"
    RETURN_TYPES = ("IMAGE", "STRING", "STRING")
    RETURN_NAMES = ("images", "image_urls_json", "task_id")
    FUNCTION = "run_action"

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Any]:
        return {
            "required": {
                "model": (MODELS, {"default": "mj-v8.2"}),
                "action": (["variation", "upscale", "reroll", "retexture", "edit", "blend"], {"default": "variation"}),
                "source_task_id": ("STRING", {"default": ""}),
                "index": ("INT", {"default": 1, "min": 1, "max": 4}),
            },
            "optional": {
                "prompt": ("STRING", {"multiline": True, "default": ""}),
                "speed": (SPEEDS, {"default": "relax"}),
                "quality": (["standard", "hd"], {"default": "hd"}),
                "api_key": ("STRING", {"default": "", "multiline": False}),
                "image_1": ("IMAGE",),
                "image_2": ("IMAGE",),
                "poll_timeout": ("INT", {"default": 480, "min": 30, "max": 900}),
            },
        }

    def run_action(
        self,
        model: str,
        action: str,
        source_task_id: str,
        index: int = 1,
        prompt: str = "",
        speed: str = "relax",
        quality: str = "hd",
        api_key: str = "",
        image_1: Any = None,
        image_2: Any = None,
        poll_timeout: int = 480,
    ) -> Tuple[Any, str, str]:
        payload: Dict[str, Any] = {"model": model, "action": action}
        if action in ("variation", "upscale", "reroll"):
            payload["source_task_id"] = source_task_id.strip()
        if action in ("variation", "upscale"):
            payload["index"] = int(index)
        if prompt.strip() and action not in ("upscale", "blend"):
            payload["prompt"] = prompt.strip()
        if model == "mj-v8.2":
            payload["speed"] = speed
            if action != "upscale":
                payload["quality"] = quality

        uploaded: List[str] = []
        for img in (image_1, image_2):
            if img is not None:
                uploaded.append(upload_png_bytes(tensor_to_png_bytes(img), api_key))
        if uploaded and action in ("retexture", "edit", "blend"):
            payload["images"] = uploaded

        task = submit_and_poll(payload, api_key=api_key, poll_timeout=poll_timeout)
        urls = extract_media_urls(task)
        return (_urls_to_comfy_batch(urls), json.dumps(urls), str(task["id"]))


class BeatAPIMidjourneyDescribeNode:
    """Turn a reference image into 4 Midjourney prompts ($0.02/call on mj-v8.2)."""

    CATEGORY = "BeatAPI/Midjourney"
    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("prompts_text", "task_id")
    FUNCTION = "describe"

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Any]:
        return {
            "required": {
                "image": ("IMAGE",),
            },
            "optional": {
                "api_key": ("STRING", {"default": "", "multiline": False}),
                "poll_timeout": ("INT", {"default": 180, "min": 30, "max": 600}),
            },
        }

    def describe(self, image: Any, api_key: str = "", poll_timeout: int = 180) -> Tuple[str, str]:
        img_url = upload_png_bytes(tensor_to_png_bytes(image), api_key)
        task = submit_and_poll(
            {"model": "mj-v8.2", "action": "describe", "images": [img_url]},
            api_key=api_key,
            poll_timeout=poll_timeout,
        )
        prompts = (task.get("output") or {}).get("data", {}).get("prompts", [])
        text = "\n\n".join(str(p) for p in prompts) if isinstance(prompts, list) else json.dumps(task.get("output"))
        return (text, str(task["id"]))
