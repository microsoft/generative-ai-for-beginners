# Local Setup 🖥️

**Use dis guide if you prefer to run everything for your own laptop.**   
You get two ways: **(A) native Python + virtual-env** or **(B) VS Code Dev Container with Docker**.  
Choose whichever wey e go easier—both go show you same lesson dem.

## 1.  Prerequisites

| Tool               | Version / Notes                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (make you collect am from <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) for di TypeScript samples for lessons 6-9 and 11 |
| **Git**            | Latest (e dey come with Xcode / Git for Windows / Linux package manager)                   |
| **VS Code**        | No mandatory but e good make you get <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Na* only for Option B. Free install: <https://docs.docker.com/desktop/>                |

> 💡 **Tip** – Verify tools inside one terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

For the TypeScript samples, make sure `node --version` before you install dependencies. For each sample directory, run `npm ci`, `npm run build`, and `npm start`. Keep the TypeScript 5 compiler wey dey inside: the samples dey use `ts-node`, wey need compiler API wey TypeScript 7 no get.

## 2.  Option A – Native Python (fastest)

### Step 1  Clone this repo

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Step 2 Create & activate virtual environment

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Your prompt suppose don start with (.venv)—dat mean say you dey inside the env.

### Step 3 Install dependencies

```bash
pip install -r requirements.txt
```

Skip go Section 3 wey talk about [API keys](#3-add-your-api-keys)

## 2. Option B – VS Code Dev Container (Docker)

We set up dis repository and course with one [development container](https://containers.dev?WT.mc_id=academic-105485-koreyst) wey get Universal runtime wey fit support Python3, .NET, Node.js plus Java development. Di related configuration dey inside `devcontainer.json` file wey dey for `.devcontainer/` folder wey dey for di root of this repo.

>**Why choose dis?**
>Environment go just be like Codespaces; e no go get any dependency wahala.

### Step 0 Install the extras

Docker Desktop – confirm ```docker --version``` dey work.
VS Code Remote – Containers extension (ID: ms-vscode-remote.remote-containers).

### Step 1 Open the repo for VS Code

File ▸ Open Folder…  → generative-ai-for-beginners

VS Code go see .devcontainer/ and go show you prompt.

### Step 2 Reopen inside container

Click “Reopen in Container”. Docker go build the image (≈ 3 min first time).
When terminal prompt show, na inside container you dey.

## 2.  Option C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) na lightweight installer wey you go use install [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, plus some packages.
Conda na package manager wey e easy to set up and change between different Python [**virtual environments**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) and packages. E still dey useful for installing packages wey no dey available for `pip`.

### Step 0  Install Miniconda

Follow di [MiniConda installation guide](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) make you set am up.

```bash
conda --version
```

### Step 1 Create virtual environment

Create new environment file (*environment.yml*). If you dey follow for Codespaces, create am inside `.devcontainer` directory, dat one na `.devcontainer/environment.yml`.

### Step 2  Add correct things inside your environment file

Add di following snippet for your  `environment.yml`

```yml
name: <environment-name>
channels:
 - defaults
 - microsoft
dependencies:
- python=<python-version>
- openai
- python-dotenv
- pip
- pip:
    - azure-ai-ml

```

### Step 3 Create your Conda environment

Run these commands for your command line/terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Check [Conda environments guide](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) if you get any problem.

## 2  Option D – Classic Jupyter / Jupyter Lab (for your browser)

> **Who dis one dey for?**  
> Anybody wey like the classic Jupyter screen or want run notebooks without VS Code.  

### Step 1  Make sure say you get Jupyter install

To start Jupyter for your own local machine, go terminal/command line, waka enter the course directory, then run:

```bash
jupyter notebook
```

or

```bash
jupyterhub
```

This one go start one Jupyter instance, di URL to enter go show for the command line window.

When you enter that URL, you go see the course plan and you fit waka go any `*.ipynb` file. For example, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Add Your API Keys

To keep your API keys safe and secure na important thing for any app wey you dey build. We no recommend make you store API keys for inside your code. If you commit those keys reach public repo, e fit cause security palava or make you pay money for bad person wey use am.
Dis na step-by-step guide how you fit create `.env` file for Python and add your Microsoft Foundry Models credentials:

> **Note:** Dis guide dey use [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) need Python 3.11+ and e use Microsoft Entra ID authentication instead of model API keys; follow the lesson-local setup for am. You want work full offline? Check [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Waka enter Your Project Directory**: Open your terminal or command prompt and waka go your project's root directory where you go create di `.env` file.

   ```bash
   cd path/to/your/project
   ```

2. **Create the `.env` File**: Use your favourite text editor to create new file wey name be `.env`. If you dey use command line, you fit use `touch` (for Unix-based systems) or `echo` (for Windows):

   For Unix-based systems:

   ```bash
   touch .env
   ```

   For Windows:

   ```cmd
   echo . > .env
   ```

3. **Edit the `.env` File**: Open the `.env` file with text editor (like VS Code, Notepad++, or any editor). Add these lines inside the file, change the placeholders wit your actual Microsoft Foundry project endpoint and API key:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Save the File**: Save your changes then close the text editor.

5. **Install `python-dotenv`**: If you never do am before, you go need to install `python-dotenv` package to load environment variables from `.env` file inside your Python app. You fit install am using `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Load Environment Variables Inside Your Python Script**: For your Python script, use `python-dotenv` package to load environment variables from the `.env` file:

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

Na so e be! You don create `.env` file well, put your Microsoft Foundry Models credentials, and load dem inside your Python app.

🔐 No ever commit .env—e don dey inside .gitignore already.
Full provider instructions dey [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Wetin next?

| I want to…          | Go to…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Start Lesson 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Setup LLM Provider   | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Meet other learners | [Join our Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Troubleshooting

| Symptom                                   | How to fix                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Add Python to PATH or open terminal again after install            |
| `pip` no fit build wheels (Windows)       | `pip install --upgrade pip setuptools wheel` then try again.        |
| `ModuleNotFoundError: dotenv`             | Run `pip install -r requirements.txt` (env never install well).   |
| Docker build fail *No space left*        | Docker Desktop ▸ *Settings* ▸ *Resources* → make disk space bigger. |
| VS Code dey always ask to reopen         | You fit get Options two active; pick only one (venv **or** container)|
| OpenAI 401 / 429 errors                   | Check `OPENAI_API_KEY` value / request rate limits.             |
| Errors with Conda                        | Install Microsoft AI libraries with `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->