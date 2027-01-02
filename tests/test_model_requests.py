"""Offline SDK request checks; these do not establish hosted model availability."""

import base64
import io
import json
import os
import re
import runpy
import shutil
import sys
import textwrap
from email import policy
from email.parser import BytesParser
from pathlib import Path
from types import ModuleType, SimpleNamespace

import openai
import pytest
from PIL import Image

# Match the HTTP transport used by the installed SDK without adding a test dependency.
if hasattr(openai, "DefaultHttpx2Client"):
    import httpx2 as httpx
else:
    import httpx


ROOT = Path(__file__).resolve().parents[1]


def notebook_cell(path, index):
    notebook = json.loads((ROOT / path).read_text(encoding="utf-8"))
    return "".join(notebook["cells"][index]["source"])


@pytest.mark.parametrize(
    ("path", "index"),
    [
        ("04-prompt-engineering-fundamentals/python/githubmodels-assignment.ipynb", 4),
        ("06-text-generation-apps/python/githubmodels-assignment.ipynb", 3),
        ("06-text-generation-apps/python/githubmodels-assignment.ipynb", 7),
    ],
)
def test_temperature_exercise_preserves_sampling_contract(monkeypatch, path, index):
    requests = []

    def handle(request):
        body = json.loads(request.content)
        requests.append(body)
        assert request.url.path == "/openai/v1/chat/completions"
        assert body["model"] == "example-sampling-deployment"
        assert body["reasoning_effort"] == "none"
        assert body["max_completion_tokens"] == 1000
        assert "max_tokens" not in body
        return httpx.Response(
            200,
            json={
                "id": "chatcmpl-example",
                "object": "chat.completion",
                "created": 0,
                "model": body["model"],
                "choices": [
                    {
                        "index": 0,
                        "message": {"role": "assistant", "content": "Example answer"},
                        "finish_reason": "stop",
                    }
                ],
            },
        )

    monkeypatch.setenv("AZURE_INFERENCE_ENDPOINT", "https://example.invalid")
    monkeypatch.setenv("AZURE_INFERENCE_CREDENTIAL", "placeholder")
    monkeypatch.setenv("AZURE_INFERENCE_CHAT_MODEL", "example-sampling-deployment")
    monkeypatch.setattr("builtins.input", lambda _: "2")
    with openai.OpenAI(
        base_url="https://example.invalid/openai/v1/",
        api_key="placeholder",
        http_client=httpx.Client(transport=httpx.MockTransport(handle)),
    ) as client:
        monkeypatch.setattr(openai, "OpenAI", lambda **_: client)
        namespace = {}
        exec(compile(notebook_cell(path, index), path, "exec"), namespace)  # noqa: S102
        assert requests[0]["temperature"] == 1.0
        assert requests[0]["top_p"] == 1.0
        if "get_completion" in namespace:
            answer = namespace["get_completion"](
                "Example", client, namespace["model_name"], temperature=0.2
            )
            assert answer == "Example answer"
            assert requests[-1]["temperature"] == 0.2


@pytest.mark.parametrize("provider", ["oai", "aoai"])
def test_short_response_reserves_budget_for_visible_output(monkeypatch, provider):
    import dotenv

    def handle(request):
        body = json.loads(request.content)
        prefix = "/openai/v1" if provider == "aoai" else "/v1"
        assert request.url.path == f"{prefix}/responses"
        assert body["max_output_tokens"] == 1024
        assert body["reasoning"] == {"effort": "none"}
        assert body["store"] is False
        assert "max_tokens" not in body
        assert "temperature" not in body
        return httpx.Response(
            200,
            json={
                "id": "resp-example",
                "object": "response",
                "created_at": 0,
                "model": body["model"],
                "status": "completed",
                "output": [
                    {
                        "id": "msg-example",
                        "type": "message",
                        "role": "assistant",
                        "status": "completed",
                        "content": [
                            {
                                "type": "output_text",
                                "text": "Example answer",
                                "annotations": [],
                            }
                        ],
                    }
                ],
            },
        )

    monkeypatch.setattr(dotenv, "load_dotenv", lambda: False)
    monkeypatch.setenv("OPENAI_API_KEY", "placeholder")
    monkeypatch.setenv("AZURE_OPENAI_ENDPOINT", "https://example.invalid")
    monkeypatch.setenv("AZURE_OPENAI_API_KEY", "placeholder")
    monkeypatch.setenv("AZURE_OPENAI_DEPLOYMENT", "example-text-deployment")
    with openai.OpenAI(
        base_url=(
            "https://example.invalid/openai/v1/"
            if provider == "aoai"
            else "https://example.invalid/v1/"
        ),
        api_key="placeholder",
        http_client=httpx.Client(transport=httpx.MockTransport(handle)),
    ) as client:

        def create_client(**kwargs):
            if provider == "aoai":
                assert kwargs["base_url"] == "https://example.invalid/openai/v1/"
                assert kwargs["api_key"] == "placeholder"
            return client

        monkeypatch.setattr(openai, "OpenAI", create_client)
        path = f"04-prompt-engineering-fundamentals/python/{provider}-assignment.ipynb"
        namespace = {}
        exec(compile(notebook_cell(path, 5), path, "exec"), namespace)  # noqa: S102
        assert namespace["response"] == "Example answer"


def image_request_body(request):
    if request.headers["content-type"].startswith("application/json"):
        return json.loads(request.content)
    message = BytesParser(policy=policy.default).parsebytes(
        f"Content-Type: {request.headers['content-type']}\r\n\r\n".encode() + request.read()
    )
    return {
        part.get_param("name", header="content-disposition"): part.get_payload(decode=True)
        for part in message.iter_parts()
    }


@pytest.mark.parametrize(
    "filename",
    [
        "aoai-app.py",
        "aoai-solution.py",
        "oai-app.py",
        "aoai-assignment.ipynb",
        "oai-assignment.ipynb",
    ],
)
def test_image_samples_use_v1_png_contract(monkeypatch, tmp_path, filename):
    import dotenv

    image = io.BytesIO()
    Image.new("RGB", (16, 16), "white").save(image, format="PNG")
    png = image.getvalue()
    requests = []
    azure = filename.startswith("aoai")
    prefix = "/openai/v1" if azure else "/v1"
    model = "example-image-deployment" if azure else "gpt-image-2.5-flare-2026-09-08"

    def handle(request):
        requests.append(request.url.path)
        assert not request.url.query
        if request.url.path == f"{prefix}/images/generations":
            body = image_request_body(request)
            assert body["model"] == model
            assert body["n"] == 1
            assert body["size"] == "1024x1024"
            assert body["quality"] == "medium"
            assert body["output_format"] == "png"
        else:
            assert not azure
            assert request.url.path == f"{prefix}/images/edits"
            body = image_request_body(request)
            assert body["model"] == model.encode()
            assert body["image"] == png
            assert body["quality"] == b"medium"
            assert body["output_format"] == b"png"
        assert "response_format" not in body
        return httpx.Response(
            200,
            json={"created": 0, "data": [{"b64_json": base64.b64encode(png).decode()}]},
        )

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(dotenv, "load_dotenv", lambda: False)
    monkeypatch.setattr(Image.Image, "show", lambda _: None)
    monkeypatch.setenv("OPENAI_API_KEY", "placeholder")
    monkeypatch.delenv("OPENAI_IMAGE_MODEL", raising=False)
    monkeypatch.setenv("AZURE_OPENAI_ENDPOINT", "https://example.invalid/")
    monkeypatch.setenv("AZURE_OPENAI_API_KEY", "placeholder")
    monkeypatch.setenv("AZURE_OPENAI_DEPLOYMENT", "not-an-image-deployment")
    monkeypatch.setenv("AZURE_OPENAI_IMAGE_DEPLOYMENT", "example-image-deployment")
    with openai.OpenAI(
        base_url=f"https://example.invalid{prefix}/",
        api_key="placeholder",
        http_client=httpx.Client(transport=httpx.MockTransport(handle)),
        max_retries=0,
    ) as client:

        def create_client(**kwargs):
            if azure:
                assert kwargs["api_key"] == "placeholder"
                assert kwargs["base_url"] == "https://example.invalid/openai/v1/"
            assert "api_version" not in kwargs
            assert "azure_endpoint" not in kwargs
            return client

        monkeypatch.setattr(openai, "OpenAI", create_client)
        path = ROOT / "09-building-image-applications" / "python" / filename
        if path.suffix == ".ipynb":
            notebook = json.loads(path.read_text(encoding="utf-8"))
            example = next(
                textwrap.dedent(code)
                for cell in notebook["cells"]
                for code in re.findall(r"```python\n(.*?)```", "".join(cell["source"]), re.S)
                if "client.images.generate(" in code and "import os" in code
            )
            exec(compile(example, str(path), "exec"), {})  # noqa: S102
        else:
            runpy.run_path(str(path))

    expected_name = (
        "ch9-sol-generated-image.png" if filename == "aoai-solution.py" else "generated-image.png"
    )
    assert (tmp_path / "images" / expected_name).read_bytes() == png
    assert requests[0] == f"{prefix}/images/generations"
    assert len(requests) == (2 if filename == "oai-app.py" else 1)
    if filename == "oai-app.py":
        assert (tmp_path / "images" / "edited-image.png").read_bytes() == png


@pytest.mark.parametrize(
    "document", ["README.md", "python/aoai-assignment.ipynb", "python/oai-assignment.ipynb"]
)
def test_documented_image_edit_uploads_matching_mask(monkeypatch, tmp_path, document):
    lesson = ROOT / "09-building-image-applications"
    source_path = lesson / "images" / "sunlit_lounge.png"
    mask_path = lesson / "images" / "mask.png"
    with Image.open(source_path) as source, Image.open(mask_path) as mask:
        assert source.size == mask.size
        assert mask.mode == "RGBA"
        assert mask.getchannel("A").getextrema()[0] == 0
    assert mask_path.stat().st_size < 4 * 1024 * 1024
    (tmp_path / "images").mkdir()
    shutil.copyfile(source_path, tmp_path / "images" / source_path.name)
    shutil.copyfile(mask_path, tmp_path / "images" / mask_path.name)
    shutil.copyfile(source_path, tmp_path / "base_image.png")
    shutil.copyfile(mask_path, tmp_path / "mask.png")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("AZURE_OPENAI_IMAGE_DEPLOYMENT", "example-image-deployment")
    calls = []
    direct = document.endswith("python/oai-assignment.ipynb")
    prefix = "/v1" if direct else "/openai/v1"
    model = b"gpt-image-2.5-flare-2026-09-08" if direct else b"example-image-deployment"

    def handle(request):
        assert request.url.path == f"{prefix}/images/edits"
        body = image_request_body(request)
        assert body["model"] == model
        assert body["image"] == source_path.read_bytes()
        assert body["mask"] == mask_path.read_bytes()
        assert body["size"] == b"1024x1024"
        assert body["output_format"] == b"png"
        assert "response_format" not in body
        calls.append(request)
        return httpx.Response(
            200,
            json={
                "created": 0,
                "data": [{"b64_json": base64.b64encode(source_path.read_bytes()).decode()}],
            },
        )

    text = (lesson / document).read_text(encoding="utf-8")
    if document.endswith(".ipynb"):
        text = "\n".join("".join(cell["source"]) for cell in json.loads(text)["cells"])
    source = next(
        code
        for code in re.findall(r"```python\n(.*?)```", text, re.S)
        if "client.images.edit(" in code
    )
    with openai.OpenAI(
        base_url=f"https://example.invalid{prefix}/",
        api_key="placeholder",
        http_client=httpx.Client(transport=httpx.MockTransport(handle)),
        max_retries=0,
    ) as client:
        exec(  # noqa: S102
            compile(source, "image-edit-example", "exec"),
            {
                "client": client,
                "deployment": "example-image-deployment",
                "base64": base64,
                "os": os,
            },
        )
    assert len(calls) == 1
    result = tmp_path / ("images" if document == "README.md" else "") / "edited-image.png"
    assert result.read_bytes() == source_path.read_bytes()


def test_image_generation_failure_does_not_attempt_edit(monkeypatch, tmp_path, capsys):
    import dotenv

    calls = []

    def handle(request):
        calls.append(request.url.path)
        return httpx.Response(
            400,
            json={
                "error": {"message": "Example rejected request", "type": "invalid_request_error"}
            },
        )

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(dotenv, "load_dotenv", lambda: False)
    monkeypatch.setenv("OPENAI_API_KEY", "placeholder")
    with openai.OpenAI(
        base_url="https://example.invalid/v1/",
        api_key="placeholder",
        http_client=httpx.Client(transport=httpx.MockTransport(handle)),
        max_retries=0,
    ) as client:
        monkeypatch.setattr(openai, "OpenAI", lambda **_: client)
        runpy.run_path(str(ROOT / "09-building-image-applications" / "python" / "oai-app.py"))
    assert calls == ["/v1/images/generations"]
    assert not (tmp_path / "images").exists()
    assert "OpenAI API error" in capsys.readouterr().out


@pytest.mark.parametrize("auth_mode", ["key", "entra", "invalid"])
def test_foundry_recipe_authentication_and_deployment(monkeypatch, capsys, auth_mode):
    import dotenv

    monkeypatch.setattr(dotenv, "load_dotenv", lambda: False)
    monkeypatch.setenv("AZURE_INFERENCE_ENDPOINT", "https://example.invalid/")
    monkeypatch.setenv("AZURE_INFERENCE_AUTH", auth_mode)
    monkeypatch.setenv("AZURE_INFERENCE_CHAT_MODEL", "example-recipe-deployment")
    monkeypatch.setenv("AZURE_INFERENCE_CREDENTIAL", "example-key")
    identity = ModuleType("azure.identity")
    credential = object()
    identity.AzureCliCredential = lambda: credential

    def token_provider(actual_credential, scope):
        assert actual_credential is credential
        assert scope == "https://cognitiveservices.azure.com/.default"
        return lambda: "example-entra-token"

    identity.get_bearer_token_provider = token_provider
    monkeypatch.setitem(sys.modules, "azure.identity", identity)
    requests = []

    def handle(request):
        requests.append(request)
        body = json.loads(request.content)
        expected = "example-entra-token" if auth_mode == "entra" else "example-key"
        assert request.headers["authorization"] == f"Bearer {expected}"
        assert request.url.path == "/openai/v1/responses"
        assert body["model"] == "example-recipe-deployment"
        assert body["reasoning"] == {"effort": "none"}
        assert body["store"] is False
        return httpx.Response(
            200,
            json={
                "id": "resp-recipe",
                "object": "response",
                "created_at": 0,
                "model": body["model"],
                "status": "completed",
                "output": [
                    {
                        "id": "msg-recipe",
                        "type": "message",
                        "role": "assistant",
                        "status": "completed",
                        "content": [
                            {"type": "output_text", "text": "Example recipe", "annotations": []}
                        ],
                    }
                ],
            },
        )

    real_client = openai.OpenAI
    with httpx.Client(transport=httpx.MockTransport(handle)) as transport:
        monkeypatch.setattr(
            openai, "OpenAI", lambda **kwargs: real_client(**kwargs, http_client=transport)
        )
        path = ROOT / "06-text-generation-apps" / "python" / "githubmodels-app.py"
        if auth_mode == "invalid":
            with pytest.raises(ValueError, match="must be 'key' or 'entra'"):
                runpy.run_path(str(path))
            assert requests == []
        else:
            runpy.run_path(str(path))
            assert len(requests) == 1
            assert capsys.readouterr().out.strip() == "Example recipe"


@pytest.mark.parametrize("state", ["ready", "stopped", "uncached", "empty"])
def test_foundry_local_diagnostic_never_downloads_or_starts_server(monkeypatch, capsys, state):
    commands = []
    requests = []
    monkeypatch.setattr("shutil.which", lambda _: r"C:\Tools\foundry.exe")

    def command(args, **kwargs):
        commands.append(args)
        if args[1:3] == ["server", "status"]:
            return json.dumps(
                {
                    "running": state != "stopped",
                    "state": state,
                    "webUrls": ["http://127.0.0.1:54321"],
                }
                | ({"state": "ready"} if state != "stopped" else {})
            )
        assert args[1:4] == ["model", "info", "example-cached-alias"]
        return json.dumps({"model": {"id": "example-cpu:1", "cached": state != "uncached"}})

    def handle(request):
        requests.append(request)
        assert request.url.path == "/v1/chat/completions"
        body = json.loads(request.content)
        assert body["model"] == "example-cpu:1"
        assert body["max_tokens"] == 128
        assert "reasoning_effort" not in body
        return httpx.Response(
            200,
            json={
                "id": "chatcmpl-local",
                "object": "chat.completion",
                "created": 0,
                "model": body["model"],
                "choices": [
                    {
                        "index": 0,
                        "finish_reason": "stop",
                        "message": {
                            "role": "assistant",
                            "content": "" if state == "empty" else "Local text",
                        },
                    }
                ],
            },
        )

    monkeypatch.setattr("subprocess.check_output", command)
    with openai.OpenAI(
        api_key="local-placeholder",
        base_url="http://127.0.0.1:54321/v1/",
        http_client=httpx.Client(transport=httpx.MockTransport(handle)),
        max_retries=0,
    ) as client:

        def create_client(**kwargs):
            assert kwargs["base_url"] == "http://127.0.0.1:54321/v1/"
            assert kwargs["api_key"] == "local-placeholder"
            return client

        monkeypatch.setattr(openai, "OpenAI", create_client)
        main = runpy.run_path(str(ROOT / "19-slm" / "python" / "foundrylocal-chat.py"))["main"]
        if state == "ready":
            main("example-cached-alias")
            assert capsys.readouterr().out.strip() == "Local text"
        else:
            with pytest.raises(
                RuntimeError,
                match={
                    "stopped": "Start Foundry Local",
                    "uncached": "not cached",
                    "empty": "no text",
                }[state],
            ):
                main("example-cached-alias")
        assert len(requests) == (1 if state in {"ready", "empty"} else 0)
        assert len(commands) == (1 if state == "stopped" else 2)


SEARCH_SCRIPTS = ROOT / "08-building-search-applications" / "scripts"


def run_enrich_script(monkeypatch, tmp_path, script_name, statuses, output=None):
    """Run a lesson 08 enrich script against canned HTTP statuses, return the sends."""
    sends = []
    answers = iter(statuses)
    output = output or [
        {
            "type": "message",
            "id": "msg_1",
            "role": "assistant",
            "status": "completed",
            "content": [
                {"type": "output_text", "text": "generated summary", "annotations": []}
            ],
        }
    ]

    def reply(self, request, **kwargs):
        sends.append(request.url.path)
        status = next(answers, statuses[-1])
        if status == 200:
            body = {
                "id": "resp_1",
                "object": "response",
                "created_at": 0,
                "model": "test",
                "status": "completed",
                "parallel_tool_calls": False,
                "tool_choice": "auto",
                "tools": [],
                "output": output,
            }
        else:
            body = {"error": {"message": "test"}}
        return httpx.Response(status, request=request, json=body)

    monkeypatch.setenv("AZURE_OPENAI_API_KEY", "offline")
    monkeypatch.setenv("AZURE_OPENAI_ENDPOINT", "https://example.invalid")
    monkeypatch.setattr("dotenv.load_dotenv", lambda *args, **kwargs: False)
    monkeypatch.setattr(sys, "argv", [script_name, "-f", str(tmp_path)])
    monkeypatch.setattr(httpx.Client, "send", reply)
    monkeypatch.setattr("time.sleep", lambda seconds: None)
    return sends


def write_summary_input(tmp_path):
    output = tmp_path / "output"
    output.mkdir()
    row = {"videoId": "test", "start": "00:00:01", "text": "original transcript"}
    (output / "master_transcriptions.json").write_text(json.dumps([row]))
    return output


@pytest.mark.parametrize("status", [401, 403, 404])
def test_summary_script_stops_on_rejected_credentials(
    monkeypatch, tmp_path, caplog, status
):
    output = write_summary_input(tmp_path)
    script = SEARCH_SCRIPTS / "transcript_enrich_summaries.py"
    sends = run_enrich_script(monkeypatch, tmp_path, script.name, [status])

    with pytest.raises(SystemExit) as exit_info:
        runpy.run_path(str(script), run_name="__main__")

    assert exit_info.value.code != 0
    assert len(sends) == 1
    assert not (output / "master_enriched.json").exists()
    assert "AZURE_OPENAI_API_KEY" in caplog.text
    assert "AZURE_OPENAI_ENDPOINT" in caplog.text


def test_summary_script_keeps_input_text_after_bad_request(
    monkeypatch, tmp_path, caplog
):
    output = write_summary_input(tmp_path)
    script = SEARCH_SCRIPTS / "transcript_enrich_summaries.py"
    sends = run_enrich_script(monkeypatch, tmp_path, script.name, [400])

    runpy.run_path(str(script), run_name="__main__")

    saved = json.loads((output / "master_enriched.json").read_text())
    assert len(sends) == 1
    assert saved[0]["summary"] == "original transcript"
    assert "1 of 1 segments have no generated summary" in caplog.text


def test_summary_script_retries_transient_error(monkeypatch, tmp_path):
    output = write_summary_input(tmp_path)
    script = SEARCH_SCRIPTS / "transcript_enrich_summaries.py"
    sends = run_enrich_script(monkeypatch, tmp_path, script.name, [503, 200])

    runpy.run_path(str(script), run_name="__main__")

    saved = json.loads((output / "master_enriched.json").read_text())
    assert len(sends) == 2
    assert saved[0]["summary"] == "generated summary"


@pytest.mark.parametrize("status", [401, 403, 404])
def test_embeddings_script_stops_on_rejected_credentials(
    monkeypatch, tmp_path, caplog, status
):
    # the real tokenizer downloads its vocabulary, which these offline tests must not do
    fake_tiktoken = ModuleType("tiktoken")
    fake_tiktoken.get_encoding = lambda name: SimpleNamespace(
        encode=lambda text: text.split()
    )
    monkeypatch.setitem(sys.modules, "tiktoken", fake_tiktoken)
    output = tmp_path / "output"
    output.mkdir()
    row = {"videoId": "test", "start": "00:00:01", "title": "t", "text": "original transcript"}
    enriched = output / "master_enriched.json"
    enriched.write_text(json.dumps([row]))
    script = SEARCH_SCRIPTS / "transcript_enrich_embeddings.py"
    sends = run_enrich_script(monkeypatch, tmp_path, script.name, [status])

    with pytest.raises(SystemExit) as exit_info:
        runpy.run_path(str(script), run_name="__main__")

    assert exit_info.value.code != 0
    assert len(sends) == 1
    assert json.loads(enriched.read_text()) == [row]
    assert "AZURE_OPENAI_API_KEY" in caplog.text
    assert "AZURE_OPENAI_ENDPOINT" in caplog.text


@pytest.mark.parametrize("status", [401, 403, 404])
def test_speaker_script_stops_on_rejected_credentials(
    monkeypatch, tmp_path, caplog, status
):
    (tmp_path / "talk.json").write_text(json.dumps({"title": "t", "description": "d"}))
    (tmp_path / "talk.json.vtt").write_text(json.dumps([{"start": 0, "text": "hi"}]))
    script = SEARCH_SCRIPTS / "transcript_enrich_speaker.py"
    sends = run_enrich_script(monkeypatch, tmp_path, script.name, [status])

    with pytest.raises(SystemExit) as exit_info:
        runpy.run_path(str(script), run_name="__main__")

    assert exit_info.value.code != 0
    assert len(sends) == 1
    assert "AZURE_OPENAI_API_KEY" in caplog.text
    assert "AZURE_OPENAI_ENDPOINT" in caplog.text


def test_speaker_script_reports_partial_save_on_rejected_credentials(
    monkeypatch, tmp_path, caplog
):
    for name in ("one", "two"):
        (tmp_path / f"{name}.json").write_text(json.dumps({"title": "t", "description": "d"}))
        (tmp_path / f"{name}.json.vtt").write_text(json.dumps([{"start": 0, "text": "hi"}]))
    call = {
        "type": "function_call",
        "id": "fc_1",
        "call_id": "call_1",
        "name": "get_speaker_name",
        "arguments": json.dumps({"speakers": "Ada"}),
    }
    script = SEARCH_SCRIPTS / "transcript_enrich_speaker.py"
    sends = run_enrich_script(monkeypatch, tmp_path, script.name, [200, 401], [call])

    with pytest.raises(SystemExit) as exit_info:
        runpy.run_path(str(script), run_name="__main__")

    saved = [json.loads((tmp_path / f"{name}.json").read_text()) for name in ("one", "two")]
    assert exit_info.value.code != 0
    assert len(sends) == 2
    assert [row.get("speaker") for row in saved].count("Ada") == 1
    assert "1 of 2 files had their speakers saved" in caplog.text
