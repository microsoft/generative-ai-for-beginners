"""Check that notebooks load the .env file from lesson 00 before they read the settings in it."""

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SETTING = re.compile(r"os\.(?:getenv\(|environ\b).{0,6}[\"'](?:AZURE|OPENAI|COSMOS)_")


@pytest.mark.parametrize(
    "path", sorted(str(p.relative_to(ROOT)) for p in ROOT.glob("[0-2][0-9]-*/**/*.ipynb"))
)
def test_notebook_loads_env_file_before_reading_settings(path):
    cells = json.loads((ROOT / path).read_text(encoding="utf-8"))["cells"]
    code = "\n".join("".join(c["source"]) for c in cells if c["cell_type"] == "code")
    if first := SETTING.search(code):
        assert "load_dotenv()" in code[: first.start()]
