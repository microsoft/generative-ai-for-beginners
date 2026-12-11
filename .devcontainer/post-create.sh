#!/bin/bash

set -euo pipefail

python -m pip install -r tests/requirements.txt ruff black mypy ipykernel
python -m pip check
python -m ipykernel install --user --name genai-course --display-name "Python (GenAI course)"
