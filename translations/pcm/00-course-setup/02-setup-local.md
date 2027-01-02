# Setup for Your Own Computer 🖥️

**Use dis guide if you prefer make everything run for your own laptop.**   
You get two options: **(A) native Python + virtual-env** or **(B) VS Code Dev Container with Docker**.  
Choose the one wey look easier—both go take you through the same lessons.

**Local code and local inference no be the same thing.** The options wey dey below go install the course
tools for your computer; cloud examples still need their provider. For inference wey go run for your device, use the native environment and the
Foundry Local diagnostic [Foundry Local diagnostic](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces no fit reach your laptop's loopback address, and container own
`localhost` mean that container, no be the host machine.

## 1. Prerequisites

| Tool               | Version / Notes                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) na im we recommend; Python 3.12 na the minimum |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) for TypeScript samples for lessons 6-9 and 11 |
| **Git**            | Latest (e dey come with Xcode / Git for Windows / Linux package manager)                   |
| **VS Code**        | No be compulsory, but we recommend am <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Only* for Option B. Free to install: <https://docs.docker.com/desktop/>                |

> 💡 **Tip** – Check say the tools dey work for terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

For the TypeScript samples, check `node --version` before you install dependencies. For each sample folder, run `npm ci`, `npm run build`, and `npm start`. No remove the TypeScript 5 compiler wey come with am: the samples use `ts-node`, wey need compiler API wey TypeScript 7 no get.

Python 3.14 dey receive bug fixes and security fixes from the Python project. Python
3.12 and 3.13 still dey receive security fixes, but we no recommend dem as
the starting point for new environment. Check the [Python version status](https://devguide.python.org/versions/)
when you dey choose interpreter.

Start with the version we recommend, no be to assume say newer Python release
get packages for every lesson. In particular, the FAISS library wey Lesson 20 use
need build wey match your Python version and operating system.

## 2. Option A – Native Python (quickest)

### Step 1 Clone this repo

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Step 2 Create and activate virtual environment

First, run `python --version` to check which interpreter your terminal dey use.
If you dey upgrade environment wey you already get, create new one with the newer
Python installation instead of copying the old environment. Virtual environment
dey keep this course packages separate from other projects.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Your prompt suppose now start with (.venv)—that one mean say you dey inside the environment.

### Step 3 Install dependencies

```bash
python -m pip install -r requirements.txt
python -m pip check
```

If one lesson get its own `requirements.txt`, create separate virtual environment
for that lesson and install that file instead. This go keep the SDK versions together;
for example, Lesson 17 dey use Agent Framework stack wey get separate version pins.

Go straight to Section 3 on [API keys](#3-add-your-api-keys)

## 2. Option B – VS Code Dev Container (Docker)

We set up this repository and course with [development container](https://containers.dev?WT.mc_id=academic-105485-koreyst) wey get the Universal image .NET, Node.js, and Java tools, and choose Python 3.14.11. The configuration dey inside `.devcontainer/devcontainer.json`. When you open notebook, choose the **Python (GenAI course)** kernel.

>**Why choose this option?**
>Environment go be the same as Codespaces; dependencies no go drift.

### Step 0 Install the extra things

Docker Desktop – confirm say ```docker --version``` dey work.
VS Code Remote – Containers extension (ID: ms-vscode-remote.remote-containers).

### Step 1 Open the repo for VS Code

File ▸ Open Folder… → generative-ai-for-beginners

VS Code go detect .devcontainer/ and show prompt.

### Step 2 Reopen am inside container

Click “Reopen in Container”. The first build fit take some minutes while Python and the course packages dey install.
When terminal prompt show, you dey inside the container.

## 2. Option C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) na lightweight installer wey you fit use install [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, and some packages too.
Conda na package manager wey make am easy to set up and switch between different Python [**virtual environments**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) and packages. E dey useful too for installing packages wey no dey available through `pip`.

### Step 0 Install Miniconda

Follow the [MiniConda installation guide](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) to set am up.

```bash
conda --version
```

### Step 1 Create virtual environment

Use the `.devcontainer/environment.yml` file wey dey repository root.

### Step 2 Fill your environment file

The file go choose the latest Python 3.14 patch wey dey available for Conda `defaults`
channel. Conda packages fit come later than Python.org release; use Option A
if you need the exact Python 3.14.11 interpreter right away.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Step 3 Create your Conda environment

Run the commands wey dey below for your/terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Check the [Conda environments guide](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) if you get any problem.

## 2. Option D – Classic Jupyter / Jupyter Lab (for your browser)

> **Who this one na for?**  
> Anybody wey like the classic Jupyter interface or wan run notebooks without VS Code.  

### Step 1 Make sure say Jupyter don install

To start Jupyter for your computer, open your/terminal, go to the course folder, and run:

```bash
jupyter notebook
```

or

```bash
jupyterhub
```

This go start Jupyter instance, and the URL wey you go use access am go show inside the terminal window.

Once you open the URL, you suppose see the course outline and fit go to any `*.ipynb` file. For example, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Add Your API Keys

E important make your API keys safe and secure when you dey build any kind application. We recommend make you no store any API keys directly inside your code. If you commit those details to public repository, e fit cause security problems and even unwanted costs if bad actor use am.
Na so-so steps dey here to show you how to create `.env` file for Python and add your Microsoft Foundry Models credentials:

> **Note:** This section dey set up examples wey use keys for [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) examples. If your resource no allow API keys, no enable keys just for this course: use the [keyless Lesson 06 setup](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) or [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local no need cloud key, but the first model/runtime downloads need network connection, and nobody don confirm how long the preview support go last.

1. **Go to Your Project Directory**: Open your terminal or command prompt and go to the root folder of your project where you wan create the `.env` file.

   ```bash
   cd path/to/your/project
   ```

2. **Create the `.env` File**: Use the text editor wey you prefer to create new file wey dem name `.env`. If you dey use command line, you fit use `touch` (for Unix-based systems) or `echo` (for Windows):

   Unix-based systems:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edit the `.env` File**: Open the `.env` file with text editor (for example, VS Code, Notepad++, or any other editor). Add these lines to the file, and replace the placeholders with your real Microsoft Foundry project endpoint and API key:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Save the File**: Save the changes and close the text editor.

5. **Install `python-dotenv`**: If you never install am before, you go need to install the `python-dotenv` package to load environment variables from the `.env` file into your Python application. You fit install am with `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Load Environment Variables in Your Python Script**: For your Python script, use the `python-dotenv` package to load environment variables from the `.env` file:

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

Na dat one! You don successfully create `.env` file, add your Microsoft Foundry Models credentials, and load dem into your Python application.

🔐 No ever commit .env—it don already dey inside .gitignore.
Full instructions for each provider dey inside [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Wetin next?

| I wan…          | Go to…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Start Lesson 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Set up an LLM Provider | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Meet other learners | [Join our Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. How to fix problems

| Symptom                                   | Fix                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Add Python to PATH or open terminal again after installation            |
| `pip` no fit build wheels (Windows)       | `pip install --upgrade pip setuptools wheel` then try again.        |
| `ModuleNotFoundError: dotenv`             | Run `pip install -r requirements.txt` (environment no install).   |
| Docker build no work *No space remain*        | Docker Desktop ▸ *Settings* ▸ *Resources* → increase disk size. |
| VS Code dey keep asking to reopen         | You fit get both Options active; choose one (venv **or** container)|
| OpenAI 401 / 429 errors                   | Check `OPENAI_API_KEY` value / request rate limits.             |
| Conda no fit find the Python version wey you ask for    | Check the versions wey dey available for the selected channel, or use Option A for the Python.org release. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->