# Quick start

This repository is a 21-lesson learning curriculum. The lessons are mostly independent, so you only need to configure an AI provider when you reach a code example that calls a model. Reading lessons and running examples that do not make API calls do not require a key.

## Requirements

- Git
- Python 3.10 or newer (the repository pins Python 3.12.10)
- An internet connection to install Python packages
- An API key and, where required, an endpoint/model deployment for the provider used by your lesson

## Setup

Clone your fork (or this repository), then run the setup script from its root:

**macOS / Linux**

```bash
git clone https://github.com/universitydaanesh/generative-ai-for-beginners.git
cd generative-ai-for-beginners
bash scripts/setup.sh
```

**Windows PowerShell**

```powershell
git clone https://github.com/universitydaanesh/generative-ai-for-beginners.git
cd generative-ai-for-beginners
.\scripts\setup.ps1
```

The script creates an isolated `.venv`, installs the packages from `requirements.txt`, checks dependency consistency, and creates `.env` from `.env.copy` only if `.env` does not already exist. It does not install Node.js lesson dependencies; install those from the individual lesson's directory when needed.

## Configure a provider

Edit `.env` and fill in only the values needed for your chosen provider and lesson. `.env` is ignored by Git; **never commit API keys**. The template includes OpenAI, Azure OpenAI / Microsoft Foundry, Microsoft Foundry Models, and Hugging Face variables. Follow the lesson's provider instructions in [`00-course-setup/03-providers.md`](00-course-setup/03-providers.md). Keep your provider credentials private and do not paste them into source files or notebooks.

## Activate and run

Activate the virtual environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

Then select a lesson and follow its README. For example, from the repository root:

```bash
cd 06-text-generation-apps/python
python aoai-app.py
```

Use the provider-specific sample that matches the credentials and model deployment you configured. API examples may incur provider charges. To launch Jupyter after setup, use `python -m jupyter notebook` if Jupyter is installed in your environment, or follow the lesson's notebook-specific instructions.

## Troubleshooting

- **Python version error:** install Python 3.10+ and rerun the setup script.
- **PowerShell blocks activation:** use `.\.venv\Scripts\python.exe` directly, or adjust the execution policy for your user according to your organization's guidance.
- **Missing or invalid credentials:** check the provider-specific variables in `.env`, then restart the terminal/kernel.
- **Import/dependency errors:** activate `.venv` and rerun `python -m pip install -r requirements.txt`.
- **TypeScript example:** install Node.js, then run `npm install` in that lesson's TypeScript app directory; follow its README for build/run commands.

For the full course setup and support resources, see [`00-course-setup/README.md`](00-course-setup/README.md) and [`00-course-setup/02-setup-local.md`](00-course-setup/02-setup-local.md).
