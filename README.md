<p align="center">
  <a href="https://beatapi.io/midjourney-api?utm_source=github&utm_medium=referral&utm_campaign=midjourney-comfyui">
    <img src="https://cdn.beatapi.io/blog/midjourney-api-pricing/cover-1200x630.webp" alt="Midjourney ComfyUI Custom Nodes by BeatAPI" width="100%" />
  </a>
</p>

[**Try Midjourney V9**](https://beatapi.io/midjourney-api?variant=mj-v9&utm_source=github&utm_medium=referral&utm_campaign=midjourney-comfyui) · [Prompt gallery](https://beatapi.io/midjourney-v9-prompts?utm_source=github&utm_medium=referral&utm_campaign=midjourney-comfyui) · [API docs](https://beatapi.io/docs/api-reference/image-api/mj-v9?utm_source=github&utm_medium=referral&utm_campaign=midjourney-comfyui)

[YouTube · V9 演示](https://www.youtube.com/watch?v=4RQqiC8I4Ng) · [Spotify · EP11](https://open.spotify.com/episode/2V1xLy5Jz8kV6KP7djeA9J)\
[日本語](https://www.youtube.com/watch?v=pgZFgEG4P0w) · [한국어](https://www.youtube.com/watch?v=CP7FsIsz2vA) · [Русский](https://www.youtube.com/watch?v=k_BJpT3mQMA)

# Midjourney V9 & V8.2 API ComfyUI Custom Nodes — by BeatAPI

[![CI](https://github.com/BeatAPI/midjourney-comfyui/actions/workflows/ci.yml/badge.svg)](https://github.com/BeatAPI/midjourney-comfyui/actions/workflows/ci.yml)
[![Powered by BeatAPI](https://img.shields.io/badge/Powered%20by-BeatAPI-1258ff?style=flat-square)](https://beatapi.io/midjourney-api)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

**[Midjourney API Overview](https://beatapi.io/midjourney-api?utm_source=github&utm_medium=referral&utm_campaign=midjourney-comfyui) · [GitBook Guide](https://wmhub.gitbook.io/beatapi/model-guides/midjourney-v9-api-pricing-thinking-mode-and-4k-guide) · [GitHub Gallery (107 V9 Cases)](https://github.com/BeatAPI/awesome-midjourney-v9-prompts) · [SDK & Starter Kit](https://github.com/BeatAPI/midjourney-api) · [MCP Server](https://github.com/BeatAPI/midjourney-mcp) · [n8n Node](https://github.com/BeatAPI/n8n-nodes-midjourney)**

**Midjourney V9 API** & **Midjourney V8.2 API** ComfyUI custom nodes for calling **`mj-v9`** and **`mj-v8.2`** via BeatAPI's REST API — no Discord bots, cookies, or local GPU VRAM required.

- **107 Verified Midjourney V9 Prompts & Outputs:** Browse live examples at [beatapi.io/midjourney-v9-prompts](https://beatapi.io/midjourney-v9-prompts?utm_source=github&utm_medium=referral&utm_campaign=midjourney-comfyui) or inspect the open GitHub catalog at [BeatAPI/awesome-midjourney-v9-prompts](https://github.com/BeatAPI/awesome-midjourney-v9-prompts).

V9 generation on BeatAPI costs **$0.085 per call for four Standard or HD images** or **$0.10 for one 4K image**. For thinking mode, append `--thinking` to `prompt` at Standard or HD only. Omit it for 4K.

## Included Nodes

- **`Midjourney Generate (BeatAPI V9/V8.2)`** — Generates 4-image batches (or single ~6K 4K renders on `mj-v9`, or 24-image Draft explorations on `mj-v8.2`) and outputs a ComfyUI `IMAGE` batch tensor, `image_urls_json`, `task_id`, and `follow_ups_json`.
- **`Midjourney Follow-Up / Vary / Upscale (BeatAPI)`** — Runs `variation`, `upscale` ($0.02), `reroll`, `retexture`, `edit`, and `blend` directly from a previous `task_id` or ComfyUI `IMAGE` input.
- **`Midjourney Describe Image (BeatAPI)`** — Uploads a ComfyUI `IMAGE` to `/v1/files` and returns 4 reverse-engineered Midjourney prompts ($0.02/call).

## Live `mj-v9` Pricing (Pay-As-You-Go)

- `model: "mj-v9"`, `quality: "standard"` — **$0.085/call** (4 images ~1K)
- `model: "mj-v9"`, `quality: "hd"` — **$0.085/call** (4 images ~2K)
- `model: "mj-v9"`, `quality: "4k"` — **$0.10/call** (1 single image ~6K long side; `generate` only)
- Companion `mj-v8.2`: Relax Standard/HD **$0.055/call** · Fast **$0.08/call** · Fast HD **$0.11/call** · Upscale/Describe **$0.02/call**
- No Discord bots or cookies; failed or moderated tasks are **100% automatically refunded**.

## Installation

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/BeatAPI/midjourney-comfyui.git
export BEATAPI_API_KEY="sk-your-beatapi-key"
```

Restart ComfyUI and search for **BeatAPI/Midjourney** in the node menu.

[Model Overview](https://beatapi.io/midjourney-api?utm_source=github&utm_medium=referral&utm_campaign=midjourney-comfyui) · [V9 Prompt Gallery](https://beatapi.io/midjourney-v9-prompts?utm_source=github&utm_medium=referral&utm_campaign=midjourney-comfyui) · [Official API Reference](https://beatapi.io/docs/api-reference/image-api/mj-v9?utm_source=github&utm_medium=referral&utm_campaign=midjourney-comfyui) · [GitBook Guide](https://wmhub.gitbook.io/beatapi/model-guides/midjourney-v9-api-pricing-thinking-mode-and-4k-guide) · [GitHub Gallery (107 V9 Cases)](https://github.com/BeatAPI/awesome-midjourney-v9-prompts) · [Get API Key](https://beatapi.io/dashboard/apikeys?utm_source=github&utm_medium=referral&utm_campaign=midjourney-comfyui) · [Pricing Guide](https://beatapi.io/blog/midjourney-api-pricing?utm_source=github&utm_medium=referral&utm_campaign=midjourney-comfyui)
