import unittest
from beatapi_client import BeatAPIError, extract_media_urls, resolve_api_key, resolve_base_url


class TestBeatAPIMidjourneyComfyUI(unittest.TestCase):
    def test_extract_media_urls(self) -> None:
        task = {
            "id": "task_123",
            "status": "succeeded",
            "output": {"media": [{"url": "https://cdn.beatapi.io/1.png"}, {"url": "https://cdn.beatapi.io/2.png"}]},
        }
        self.assertEqual(
            extract_media_urls(task),
            ["https://cdn.beatapi.io/1.png", "https://cdn.beatapi.io/2.png"],
        )

    def test_resolve_helpers(self) -> None:
        self.assertEqual(resolve_base_url("https://api.beatapi.io/"), "https://api.beatapi.io")
        self.assertEqual(resolve_api_key("sk-demo"), "sk-demo")
        with self.assertRaises(BeatAPIError):
            extract_media_urls({"id": "task_empty", "output": {}})


if __name__ == "__main__":
    unittest.main()
