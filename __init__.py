"""ComfyUI custom nodes for Midjourney V9 & V8.2 via BeatAPI."""
from .nodes import (
    BeatAPIMidjourneyDescribeNode,
    BeatAPIMidjourneyFollowUpNode,
    BeatAPIMidjourneyGenerateNode,
)

NODE_CLASS_MAPPINGS = {
    "BeatAPIMidjourneyGenerate": BeatAPIMidjourneyGenerateNode,
    "BeatAPIMidjourneyFollowUp": BeatAPIMidjourneyFollowUpNode,
    "BeatAPIMidjourneyDescribe": BeatAPIMidjourneyDescribeNode,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "BeatAPIMidjourneyGenerate": "Midjourney Generate (BeatAPI V9/V8.2)",
    "BeatAPIMidjourneyFollowUp": "Midjourney Follow-Up / Vary / Upscale (BeatAPI)",
    "BeatAPIMidjourneyDescribe": "Midjourney Describe Image (BeatAPI)",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
