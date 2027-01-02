"""Check lesson-local packages and offline sample behavior in an isolated environment."""

import argparse
import importlib
import io
import json
import os
import re
import runpy
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
MODULES = {
    "05-advanced-prompts/python": ["flask", "flask_wtf", "markupsafe", "wtforms"],
    "06-text-generation-apps/python": ["openai", "dotenv", "azure.identity"],
    "08-building-search-applications/python": [
        "openai",
        "ipykernel",
        "pandas",
        "plotly.express",
        "matplotlib",
        "scipy",
        "sklearn",
    ],
    "08-building-search-applications/scripts": [
        "openai",
        "dotenv",
        "pandas",
        "plotly.express",
        "matplotlib",
        "scipy",
        "sklearn",
        "tiktoken",
        "googleapiclient.discovery",
        "youtube_transcript_api",
        "rich",
        "tenacity",
    ],
    "09-building-image-applications": ["openai", "dotenv", "PIL.Image", "requests"],
    "17-ai-agents/python": [
        "agent_framework",
        "agent_framework.foundry",
        "agent_framework.orchestrations",
        "azure.ai.projects",
        "azure.identity",
        "openai",
        "dotenv",
    ],
}


def check_transcript_download(script):
    from youtube_transcript_api import (
        FetchedTranscript,
        FetchedTranscriptSnippet,
        YouTubeTranscriptApi,
    )

    transcript = FetchedTranscript(
        snippets=[FetchedTranscriptSnippet(text="Hello\nlearner", start=0.0, duration=1.5)],
        video_id="video",
        language="English",
        language_code="en",
        is_generated=False,
    )
    with (
        TemporaryDirectory() as folder,
        patch("googleapiclient.discovery.build") as build,
        patch.object(YouTubeTranscriptApi, "fetch", return_value=transcript),
        patch.dict(os.environ, {"GOOGLE_DEVELOPER_API_KEY": "offline"}),
        patch.object(sys, "argv", [str(script), "-f", folder, "-p", "playlist"]),
    ):
        # An empty playlist loads the script without starting any download.
        request = build.return_value.playlistItems.return_value.list.return_value
        request.execute.return_value = {"items": []}
        namespace = runpy.run_path(str(script))
        assert namespace["get_transcript"]({"snippet": {"resourceId": {"videoId": "video"}}}, 1)
        saved = json.loads(Path(folder, "video.json.vtt").read_text(encoding="utf-8"))
    assert saved == [{"text": "Hello learner", "start": 0.0, "duration": 1.5}]


def check(lesson):
    for module in MODULES[lesson]:
        importlib.import_module(module)

    if lesson.startswith("05-"):
        namespace = runpy.run_path(str(ROOT / lesson / "aoai-solution.py"))
        with namespace["app"].test_client() as client:
            response = client.get("/")
            assert response.status_code == 200
            token = re.search(r'name="csrf_token"[^>]*value="([^"]+)"', response.text)
            assert token is not None
            response = client.post(
                "/",
                data={
                    "csrf_token": token.group(1),
                    "name": "Learner",
                    "email": "learner@example.com",
                },
            )
            assert response.status_code == 200
            assert "Hello, Learner" in response.text
    elif lesson.startswith("08-"):
        import numpy as np
        import pandas as pd
        import plotly.express as px
        from sklearn.neighbors import NearestNeighbors

        frame = pd.DataFrame({"x": [1, 2, 3], "y": [3, 2, 1]})
        assert px.scatter(frame, x="x", y="y").to_json()
        distances, indices = NearestNeighbors(n_neighbors=1).fit(np.eye(2)).kneighbors([[1, 0]])
        assert indices.tolist() == [[0]]
        assert distances.tolist() == [[0.0]]
        if lesson.endswith("scripts"):
            check_transcript_download(ROOT / lesson / "transcript_download.py")
    elif lesson.startswith("09-"):
        from PIL import Image

        with io.BytesIO() as data:
            Image.new("RGBA", (2, 2), (255, 0, 0, 255)).save(data, format="PNG")
            data.seek(0)
            with Image.open(data) as image:
                assert image.size == (2, 2)
                assert image.mode == "RGBA"
    elif lesson.startswith("17-"):
        for path in sorted((ROOT / lesson).glob("*.py")):
            runpy.run_path(str(path))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lesson", choices=MODULES)
    lesson = parser.parse_args().lesson
    with (
        patch("socket.socket.connect", side_effect=AssertionError("Unexpected network access")),
        patch("socket.getaddrinfo", side_effect=AssertionError("Unexpected network access")),
    ):
        check(lesson)
    print(f"PASS: {lesson} dependencies and offline smoke checks")


if __name__ == "__main__":
    main()
