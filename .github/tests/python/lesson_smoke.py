"""Check lesson-local packages and offline sample behavior in an isolated environment."""

import argparse
import importlib
import io
import re
import runpy
from pathlib import Path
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
            from youtube_transcript_api import YouTubeTranscriptApi

            assert callable(YouTubeTranscriptApi.get_transcript)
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
