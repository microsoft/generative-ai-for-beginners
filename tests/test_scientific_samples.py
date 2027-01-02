"""Exercise notebook calculations with real libraries, without provider requests."""

import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import matplotlib
import numpy as np
import pandas as pd
import pytest

matplotlib.use("Agg")
from matplotlib import pyplot as plt

ROOT = Path(__file__).resolve().parents[1]


class Embeddings:
    def __init__(self):
        self.fixed = None

    def create(self, *, input, model):
        assert model
        texts = [input] if isinstance(input, str) else input
        return SimpleNamespace(
            data=[
                SimpleNamespace(
                    embedding=(
                        self.fixed
                        if self.fixed is not None
                        else (
                            np.frombuffer(hashlib.sha256(text.encode()).digest(), dtype=np.uint8)
                            + 1.0
                        ).tolist()
                    )
                )
                for text in texts
            ]
        )


def client():
    return SimpleNamespace(
        embeddings=Embeddings(),
        responses=SimpleNamespace(
            create=lambda **kwargs: SimpleNamespace(output_text="Synthetic teaching answer.")
        ),
        chat=SimpleNamespace(
            completions=SimpleNamespace(
                create=lambda **kwargs: SimpleNamespace(
                    choices=[
                        SimpleNamespace(
                            message=SimpleNamespace(content="Synthetic teaching answer.")
                        )
                    ]
                )
            )
        ),
    )


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    def blocked(*args, **kwargs):
        raise AssertionError("Scientific regression tests must not access the network")

    monkeypatch.setattr("socket.socket.connect", blocked)
    monkeypatch.setattr("socket.getaddrinfo", blocked)


def run_cells(relative, indices, namespace):
    notebook = json.loads((ROOT / relative).read_text(encoding="utf-8"))
    for index in indices:
        cell = notebook["cells"][index]
        assert cell["cell_type"] == "code"
        source = "".join(cell["source"])
        exec(compile(source, f"{relative}:cell-{index}", "exec"), namespace)  # noqa: S102


@pytest.mark.parametrize(
    ("relative", "indices"),
    [
        ("07-building-chat-applications/python/aoai-assignment.ipynb", [32, 34, 36, 37]),
        ("08-building-search-applications/python/aoai-assignment.ipynb", [3, 5]),
        ("08-building-search-applications/python/oai-assignment.ipynb", [3, 5]),
    ],
)
def test_embedding_assignments(relative, indices):
    namespace = {"np": np, "client": client(), "model": "synthetic-embedding"}
    run_cells(relative, indices, namespace)
    assert np.isclose(namespace["cosine_similarity"]([1, 0], [1, 0]), 1.0)
    assert namespace["cosine_similarity"]([1, 0], [0, 1]) == 0
    if relative.startswith("07-"):
        assert namespace["cnn_df"].shape == (3, 2)
        assert isinstance(namespace["cnn_df"].articles.iloc[0], str)


@pytest.mark.parametrize("provider", ["aoai", "oai"])
def test_search_ranking_and_missing_data(provider, tmp_path, capsys):
    sdk = client()
    namespace = {
        "np": np,
        "pd": pd,
        "client": sdk,
        "model": "synthetic-embedding",
        "SIMILARITIES_RESULTS_THRESHOLD": 0.35,
    }
    run_cells(
        f"08-building-search-applications/python/{provider}-solution.ipynb",
        [3, 5, 7],
        namespace,
    )
    dataset = namespace["load_dataset"](
        ROOT / "08-building-search-applications" / "embedding_index_3m.json"
    )
    before = dataset.copy(deep=True)
    sdk.embeddings.fixed = dataset.iloc[0]["ada_v2"]
    videos = namespace["get_videos"]("synthetic query", dataset, 5)
    pd.testing.assert_frame_equal(dataset, before)
    assert len(videos) == 5
    assert videos["similarity"].is_monotonic_decreasing
    assert np.isclose(videos.iloc[0]["similarity"], 1.0)
    assert np.isfinite(videos["similarity"]).all()
    namespace["display_results"](videos, "synthetic query")
    assert capsys.readouterr().out.count("https://youtu.be/") == 5

    fixture = [
        {
            "videoId": "first",
            "seconds": 1,
            "title": "First",
            "summary": None,
            "speaker": None,
            "text": "remove",
            "ada_v2": [1.0, 0.0, 0.0],
        },
        {
            "videoId": "second",
            "seconds": 2,
            "title": "Second",
            "summary": "Example",
            "speaker": "Example",
            "text": None,
            "ada_v2": [0.8, 0.2, 0.0],
        },
        {
            "videoId": "third",
            "seconds": 3,
            "title": "Third",
            "summary": "",
            "speaker": "",
            "text": "",
            "ada_v2": [0.0, 1.0, 0.0],
        },
    ]
    path = tmp_path / "index.json"
    path.write_text(json.dumps(fixture), encoding="utf-8")
    clean = namespace["load_dataset"](path)
    assert "text" not in clean.columns
    assert clean.loc[0, "summary"] == clean.loc[0, "speaker"] == ""
    sdk.embeddings.fixed = [1.0, 0.0, 0.0]
    assert namespace["get_videos"]("query", clean, 5)["videoId"].tolist() == ["first", "second"]
    assert namespace["get_videos"]("query", clean.iloc[0:0], 5).empty
    assert json.loads(clean.to_json(orient="records"))[0]["ada_v2"] == [1, 0, 0]


def test_rag_chunking_neighbors_and_precision(monkeypatch):
    namespace = {
        "np": np,
        "pd": pd,
        "client": client(),
        "embeddings_deployment": "synthetic-embedding",
        "chat_deployment": "synthetic-response",
    }
    monkeypatch.chdir(ROOT / "15-rag-and-vector-databases")
    run_cells(
        "15-rag-and-vector-databases/notebook-rag-vector-databases.ipynb",
        [7, 8, 9, 12, 13, 14, 17, 18, 21, 24],
        namespace,
    )
    frame = namespace["flattened_df"]
    assert len(namespace["df"]) == 3
    split_text = namespace["split_text"]
    assert split_text("the cat is resting now", 6, 3) == ["the", "cat is", "resting", "now"]
    assert len(frame) >= 5
    assert all(len(value) == 5 for value in frame["indices"])
    assert all(np.isfinite(value).all() for value in frame["distances"])
    assert 0 <= namespace["mean_average_precision"] <= 1
    assert namespace["chatbot"]("what is a perceptron?")


def test_faiss_index_and_query(monkeypatch):
    namespace = {}
    sdk = client()
    embedding_models = []
    create_embeddings = sdk.embeddings.create

    def record_embeddings(**kwargs):
        embedding_models.append(kwargs["model"])
        return create_embeddings(**kwargs)

    sdk.embeddings.create = record_embeddings
    essay = "".join(f"Synthetic paragraph {i} describes topic {i}. " * 20 for i in range(12))
    monkeypatch.setenv("AZURE_INFERENCE_ENDPOINT", "https://example.invalid")
    monkeypatch.setenv("AZURE_INFERENCE_CREDENTIAL", "synthetic-test-placeholder")
    monkeypatch.setenv("AZURE_INFERENCE_EMBEDDINGS_MODEL", "example-embedding-deployment")
    monkeypatch.setattr("openai.OpenAI", lambda **kwargs: sdk)
    monkeypatch.setattr("requests.get", lambda *args, **kwargs: SimpleNamespace(text=essay))
    run_cells("20-mistral/python/githubmodels-assignment.ipynb", [6], namespace)
    assert namespace["index"].ntotal == len(namespace["chunks"])
    assert namespace["I"].shape == (1, 2)
    assert np.all(namespace["I"] >= 0)
    assert np.isfinite(namespace["D"]).all()
    assert embedding_models == ["example-embedding-deployment"] * 2
    assert namespace["text_embeddings"].dtype == np.float32
    original_index = namespace["index"]
    sdk.embeddings.fixed = [1.0] + [0.0] * 15
    run_cells("20-mistral/python/githubmodels-assignment.ipynb", [6], namespace)
    assert namespace["index"] is not original_index
    assert namespace["index"].d == 16
    assert namespace["index"].ntotal == len(namespace["chunks"])
    assert embedding_models == ["example-embedding-deployment"] * 4


def test_pandas_matplotlib_rendering(tmp_path):
    figure, axes = plt.subplots(1, 2, figsize=(6.4, 4.8), dpi=100)
    try:
        frame = pd.DataFrame({"x": [1, 2, 3], "y": [2, 4, 3]})
        frame.plot(x="x", y="y", ax=axes[0], legend=True)
        axes[1].bar(["first", "second", "third"], np.array([3, 2, 1]))
        figure.tight_layout()
        image = tmp_path / "plot.png"
        figure.savefig(image)
        pixels = plt.imread(image)
        assert pixels.shape == (480, 640, 4)
        assert np.std(pixels[:, :, :3]) > 0.05
        assert axes[0].lines[0].get_ydata().tolist() == [2, 4, 3]
        assert [patch.get_height() for patch in axes[1].patches] == [3, 2, 1]
    finally:
        plt.close(figure)
