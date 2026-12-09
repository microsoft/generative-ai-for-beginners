# ಸ್ಥಳೀಯ ಸೆಟಪ್ 🖥️

**ಎಲ್ಲವನ್ನೂ ನಿಮ್ಮ ಸ್ವಂತ ಲ್ಯಾಪ್‌ಟಾಪ್‌ನಲ್ಲಿ ಚಲಾಯಿಸಲು ಬಯಸಿದರೆ ಈ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಬಳಸಿ.**   
ನಿಮಗೆ ಎರಡು ಮಾರ್ಗಗಳಿವೆ: **(A) ನೇಟಿವ್ Python + virtual-env** ಅಥವಾ **(B) Docker ಜೊತೆಗೆ VS Code Dev Container**.  
ನಿಮಗೆ ಸುಲಭವೆನಿಸುವುದನ್ನು ಆಯ್ಕೆಮಾಡಿ—ಎರಡೂ ಒಂದೇ ಪಾಠಗಳಿಗೆ ಕರೆದೊಯ್ಯುತ್ತವೆ.

## 1. ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

| ಪರಿಕರ               | ಆವೃತ್ತಿ / ಟಿಪ್ಪಣಿಗಳು                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (ಇಲ್ಲಿಂದ ಪಡೆಯಿರಿ: <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) 6-9 ಮತ್ತು 11ನೇ ಪಾಠಗಳಲ್ಲಿನ TypeScript ಮಾದರಿಗಳಿಗೆ |
| **Git**            | ಇತ್ತೀಚಿನದು (Xcode ಜೊತೆಗೆ ಬರುತ್ತದೆ / Git for Windows / Linux ಪ್ಯಾಕೇಜ್ ಮ್ಯಾನೇಜರ್)                   |
| **VS Code**        | ಐಚ್ಛಿಕ, ಆದರೆ ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ <https://code.visualstudio.com>                             |
| **Docker Desktop** | *ಕೇವಲ* ಆಯ್ಕೆ B ಗಾಗಿ. ಉಚಿತ ಸ್ಥಾಪನೆ: <https://docs.docker.com/desktop/>                |

> 💡 **ಸಲಹೆ** – ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಪರಿಕರಗಳನ್ನು ಪರಿಶೀಲಿಸಿ:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript ಮಾದರಿಗಳಿಗಾಗಿ, ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸುವ ಮೊದಲು `node --version` ಪರಿಶೀಲಿಸಿ. ಪ್ರತಿ ಮಾದರಿ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ, `npm ci`, `npm run build`ಮತ್ತು `npm start`ಚಲಾಯಿಸಿ. ಸೇರಿಸಲಾಗಿರುವ TypeScript 5 ಕಂಪೈಲರ್ ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ: ಮಾದರಿಗಳು `ts-node`ಬಳಸುತ್ತವೆ; ಇದಕ್ಕೆ TypeScript 7 ಒದಗಿಸದ ಕಂಪೈಲರ್ API ಅಗತ್ಯವಿದೆ.

## 2. ಆಯ್ಕೆ A – ನೇಟಿವ್ Python (ಅತ್ಯಂತ ವೇಗವಾದದ್ದು)

### ಹಂತ 1 ಈ ರೆಪೊವನ್ನು ಕ್ಲೋನ್ ಮಾಡಿ

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ಹಂತ 2 ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ರಚಿಸಿ ಮತ್ತು ಸಕ್ರಿಯಗೊಳಿಸಿ

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ ಪ್ರಾಂಪ್ಟ್ ಈಗ ಇದರೊಂದಿಗೆ ಪ್ರಾರಂಭವಾಗಬೇಕು: (.venv)—ಇದರರ್ಥ ನೀವು ಪರಿಸರದೊಳಗಿದ್ದೀರಿ.

### ಹಂತ 3 ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ

```bash
pip install -r requirements.txt
```

ವಿಭಾಗ 3ಕ್ಕೆ ಮುಂದುವರಿಯಿರಿ: [API ಕೀಗಳು](#3-add-your-api-keys)

## 2. ಆಯ್ಕೆ B – VS Code Dev Container (Docker)

ನಾವು ಈ ರೆಪೊಸಿಟರಿ ಮತ್ತು ಕೋರ್ಸ್ ಅನ್ನು [ಡೆವಲಪ್‌ಮೆಂಟ್ ಕಂಟೇನರ್](https://containers.dev?WT.mc_id=academic-105485-koreyst) ಬಳಸಿ ಸೆಟಪ್ ಮಾಡಿದ್ದೇವೆ. ಇದು Python3, .NET, Node.js ಮತ್ತು Java ಅಭಿವೃದ್ಧಿಯನ್ನು ಬೆಂಬಲಿಸಬಲ್ಲ Universal runtime ಹೊಂದಿದೆ. ಸಂಬಂಧಿತ ಕಾನ್ಫಿಗರೇಶನ್ ಅನ್ನು `devcontainer.json` ಫೈಲ್‌ನಲ್ಲಿ ನಿರ್ಧರಿಸಲಾಗಿದೆ; ಅದು ಈ ರೆಪೊಸಿಟರಿಯ ಮೂಲದಲ್ಲಿರುವ `.devcontainer/` ಫೋಲ್ಡರ್‌ನಲ್ಲಿದೆ.

>**ಇದನ್ನು ಏಕೆ ಆಯ್ಕೆ ಮಾಡಬೇಕು?**
>Codespaces‌ನಂತೆಯೇ ಒಂದೇ ಪರಿಸರ; ಅವಲಂಬನೆಗಳಲ್ಲಿ ವ್ಯತ್ಯಾಸವಿಲ್ಲ.

### ಹಂತ 0 ಹೆಚ್ಚುವರಿ ಪರಿಕರಗಳನ್ನು ಸ್ಥಾಪಿಸಿ

Docker Desktop – ```docker --version``` ಕೆಲಸ ಮಾಡುತ್ತದೆ ಎಂದು ಖಚಿತಪಡಿಸಿ.
VS Code Remote – Containers ವಿಸ್ತರಣೆ (ID: ms-vscode-remote.remote-containers).

### ಹಂತ 1 VS Code‌ನಲ್ಲಿ ರೆಪೊ ತೆರೆಯಿರಿ

File ▸ Open Folder… → generative-ai-for-beginners

VS Code .devcontainer ಅನ್ನು ಪತ್ತೆಹಚ್ಚುತ್ತದೆ/ ಮತ್ತು ಪ್ರಾಂಪ್ಟ್ ತೋರಿಸುತ್ತದೆ.

### ಹಂತ 2 ಕಂಟೇನರ್‌ನಲ್ಲಿ ಮತ್ತೆ ತೆರೆಯಿರಿ

“Reopen in Container” ಕ್ಲಿಕ್ ಮಾಡಿ. Docker ಇಮೇಜ್ ಅನ್ನು ನಿರ್ಮಿಸುತ್ತದೆ (ಮೊದಲ ಬಾರಿ ≈ 3 ನಿಮಿಷಗಳು).
ಟರ್ಮಿನಲ್ ಪ್ರಾಂಪ್ಟ್ ಕಾಣಿಸಿಕೊಂಡಾಗ, ನೀವು ಕಂಟೇನರ್‌ನೊಳಗಿದ್ದೀರಿ.

## 2. ಆಯ್ಕೆ C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ಇದನ್ನು ಸ್ಥಾಪಿಸಲು ಬಳಸುವ ಹಗುರವಾದ ಇನ್‌ಸ್ಟಾಲರ್: [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ಮತ್ತು ಕೆಲವು ಪ್ಯಾಕೇಜ್‌ಗಳು.
Conda ಒಂದು ಪ್ಯಾಕೇಜ್ ಮ್ಯಾನೇಜರ್ ಆಗಿದ್ದು, ವಿವಿಧ Python [**ವರ್ಚುವಲ್ ಪರಿಸರಗಳು**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ಮತ್ತು ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಸೆಟಪ್ ಮಾಡಲು ಹಾಗೂ ಅವುಗಳ ನಡುವೆ ಬದಲಾಯಿಸಲು ಸುಲಭಗೊಳಿಸುತ್ತದೆ. ಇದರ ಮೂಲಕ ಲಭ್ಯವಿಲ್ಲದ ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಸ್ಥಾಪಿಸಲೂ ಇದು ಉಪಯುಕ್ತವಾಗಿದೆ: `pip`.

### ಹಂತ 0 Miniconda ಸ್ಥಾಪಿಸಿ

ಇದನ್ನು ಸೆಟಪ್ ಮಾಡಲು [MiniConda ಸ್ಥಾಪನಾ ಮಾರ್ಗದರ್ಶಿಯನ್ನು](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ಅನುಸರಿಸಿ.

```bash
conda --version
```

### ಹಂತ 1 ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ರಚಿಸಿ

ಹೊಸ ಪರಿಸರ ಫೈಲ್ ಅನ್ನು ರಚಿಸಿ (*environment.yml*). ನೀವು Codespaces ಬಳಸಿ ಅನುಸರಿಸುತ್ತಿದ್ದರೆ, ಇದನ್ನು ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ರಚಿಸಿ: `.devcontainer` ಅಂದರೆ `.devcontainer/environment.yml`.

### ಹಂತ 2 ನಿಮ್ಮ ಪರಿಸರ ಫೈಲ್‌ನಲ್ಲಿ ವಿಷಯ ಸೇರಿಸಿ

ನಿಮ್ಮ ಫೈಲ್‌ಗೆ ಈ ಸ್ನಿಪೆಟ್ ಸೇರಿಸಿ:  `environment.yml`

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

### ಹಂತ 3 ನಿಮ್ಮ Conda ಪರಿಸರವನ್ನು ರಚಿಸಿ

ಕೆಳಗಿನ ಆಜ್ಞೆಗಳನ್ನು ನಿಮ್ಮ ಕಮಾಂಡ್ ಲೈನ್/ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಚಲಾಯಿಸಿ

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

ನಿಮಗೆ ಯಾವುದೇ ಸಮಸ್ಯೆ ಎದುರಾದರೆ [Conda ಪರಿಸರಗಳ ಮಾರ್ಗದರ್ಶಿಯನ್ನು](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ನೋಡಿ.

## 2 ಆಯ್ಕೆ D – ಕ್ಲಾಸಿಕ್ Jupyter / Jupyter Lab (ನಿಮ್ಮ ಬ್ರೌಸರ್‌ನಲ್ಲಿ)

> **ಇದು ಯಾರಿಗಾಗಿ?**  
> ಕ್ಲಾಸಿಕ್ Jupyter ಇಂಟರ್‌ಫೇಸ್ ಇಷ್ಟಪಡುವ ಅಥವಾ VS Code ಇಲ್ಲದೆ ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ಚಲಾಯಿಸಲು ಬಯಸುವ ಯಾರಿಗಾದರೂ.  

### ಹಂತ 1 Jupyter ಸ್ಥಾಪಿತವಾಗಿದೆ ಎಂದು ಖಚಿತಪಡಿಸಿ

Jupyter ಅನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಪ್ರಾರಂಭಿಸಲು, ಟರ್ಮಿನಲ್/ಕಮಾಂಡ್ ಲೈನ್‌ಗೆ ಹೋಗಿ, ಕೋರ್ಸ್ ಡೈರೆಕ್ಟರಿಗೆ ನ್ಯಾವಿಗೇಟ್ ಮಾಡಿ ಮತ್ತು ಚಲಾಯಿಸಿ:

```bash
jupyter notebook
```

ಅಥವಾ

```bash
jupyterhub
```

ಇದು Jupyter ಇನ್‌ಸ್ಟಾನ್ಸ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ ಮತ್ತು ಅದನ್ನು ಪ್ರವೇಶಿಸುವ URL ಕಮಾಂಡ್ ಲೈನ್ ವಿಂಡೋದಲ್ಲಿ ಕಾಣಿಸುತ್ತದೆ.

URL ಪ್ರವೇಶಿಸಿದ ನಂತರ, ನೀವು ಕೋರ್ಸ್‌ನ ರೂಪರೇಖೆಯನ್ನು ನೋಡಬಹುದು ಮತ್ತು ಯಾವುದೇ `*.ipynb` ಫೈಲ್‌ಗೆ ನ್ಯಾವಿಗೇಟ್ ಮಾಡಬಹುದು. ಉದಾಹರಣೆಗೆ, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. ನಿಮ್ಮ API ಕೀಗಳನ್ನು ಸೇರಿಸಿ

ಯಾವುದೇ ರೀತಿಯ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸುವಾಗ ನಿಮ್ಮ API ಕೀಗಳನ್ನು ಸುರಕ್ಷಿತವಾಗಿಡುವುದು ಮುಖ್ಯ. ಯಾವುದೇ API ಕೀಗಳನ್ನು ನೇರವಾಗಿ ನಿಮ್ಮ ಕೋಡ್‌ನಲ್ಲಿ ಸಂಗ್ರಹಿಸದಂತೆ ನಾವು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ. ಆ ವಿವರಗಳನ್ನು ಸಾರ್ವಜನಿಕ ರೆಪೊಸಿಟರಿಗೆ ಕಮಿಟ್ ಮಾಡುವುದರಿಂದ ಭದ್ರತಾ ಸಮಸ್ಯೆಗಳು ಉಂಟಾಗಬಹುದು ಮತ್ತು ದುರುದ್ದೇಶದ ವ್ಯಕ್ತಿ ಅವುಗಳನ್ನು ಬಳಸಿದರೆ ಅನಗತ್ಯ ವೆಚ್ಚಗಳೂ ಉಂಟಾಗಬಹುದು.
Python ಗಾಗಿ `.env` ಫೈಲ್ ರಚಿಸಿ, ನಿಮ್ಮ Microsoft Foundry Models ರುಜುವಾತುಗಳನ್ನು ಸೇರಿಸಲು ಹಂತ ಹಂತದ ಮಾರ್ಗದರ್ಶಿ ಇಲ್ಲಿದೆ:

> **ಟಿಪ್ಪಣಿ:** ಈ ಮಾರ್ಗದರ್ಶಿ ಇದನ್ನು ಬಳಸುತ್ತದೆ: [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [ಪಾಠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ಕ್ಕೆ Python 3.11+ ಅಗತ್ಯವಿದೆ ಮತ್ತು ಅದು ಮಾಡೆಲ್ API ಕೀಗಳ ಬದಲಿಗೆ Microsoft Entra ID ದೃಢೀಕರಣವನ್ನು ಬಳಸುತ್ತದೆ; ಆ ಪಾಠದ ಸ್ಥಳೀಯ ಸೆಟಪ್ ಅನ್ನು ಅನುಸರಿಸಿ. ಸಂಪೂರ್ಣ ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಕೆಲಸ ಮಾಡಲು ಬಯಸುವಿರಾ? ನೋಡಿ: [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ ಡೈರೆಕ್ಟರಿಗೆ ನ್ಯಾವಿಗೇಟ್ ಮಾಡಿ**: ನಿಮ್ಮ ಟರ್ಮಿನಲ್ ಅಥವಾ ಕಮಾಂಡ್ ಪ್ರಾಂಪ್ಟ್ ತೆರೆಯಿರಿ ಮತ್ತು ನೀವು ಫೈಲ್ ರಚಿಸಲು ಬಯಸುವ ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್‌ನ ಮೂಲ ಡೈರೆಕ್ಟರಿಗೆ ನ್ಯಾವಿಗೇಟ್ ಮಾಡಿ: `.env` ಫೈಲ್.

   ```bash
   cd path/to/your/project
   ```

2. **ರಚಿಸಿ: `.env` ಫೈಲ್**: ನಿಮ್ಮ ಆದ್ಯತೆಯ ಟೆಕ್ಸ್ಟ್ ಎಡಿಟರ್ ಬಳಸಿ ಈ ಹೆಸರಿನ ಹೊಸ ಫೈಲ್ ರಚಿಸಿ: `.env`. ನೀವು ಕಮಾಂಡ್ ಲೈನ್ ಬಳಸುತ್ತಿದ್ದರೆ, ಇದನ್ನು ಬಳಸಬಹುದು: `touch` (Unix ಆಧಾರಿತ ಸಿಸ್ಟಮ್‌ಗಳಲ್ಲಿ) ಅಥವಾ `echo` (Windows‌ನಲ್ಲಿ):

   Unix ಆಧಾರಿತ ಸಿಸ್ಟಮ್‌ಗಳು:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ಸಂಪಾದಿಸಿ: `.env` ಫೈಲ್**: ತೆರೆಯಿರಿ: `.env` ಫೈಲ್ ಅನ್ನು ಟೆಕ್ಸ್ಟ್ ಎಡಿಟರ್‌ನಲ್ಲಿ (ಉದಾ., VS Code, Notepad++ ಅಥವಾ ಯಾವುದೇ ಇತರ ಎಡಿಟರ್). ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳ ಬದಲಿಗೆ ನಿಮ್ಮ ನಿಜವಾದ Microsoft Foundry ಪ್ರಾಜೆಕ್ಟ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು API ಕೀಯನ್ನು ಸೇರಿಸಿ, ಈ ಸಾಲುಗಳನ್ನು ಫೈಲ್‌ಗೆ ಸೇರಿಸಿ:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ಫೈಲ್ ಉಳಿಸಿ**: ಬದಲಾವಣೆಗಳನ್ನು ಉಳಿಸಿ ಮತ್ತು ಟೆಕ್ಸ್ಟ್ ಎಡಿಟರ್ ಮುಚ್ಚಿ.

5. **ಸ್ಥಾಪಿಸಿ: `python-dotenv`**: ನೀವು ಈಗಾಗಲೇ ಸ್ಥಾಪಿಸದಿದ್ದರೆ, ಪರಿಸರ ಚರಗಳನ್ನು ಫೈಲ್‌ನಿಂದ ನಿಮ್ಮ Python ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಲೋಡ್ ಮಾಡಲು ಈ ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಸ್ಥಾಪಿಸಬೇಕಾಗುತ್ತದೆ: `python-dotenv` ಪ್ಯಾಕೇಜ್, ಈ ಫೈಲ್‌ನಿಂದ: `.env` ಫೈಲ್. ಇದನ್ನು ಬಳಸಿಕೊಂಡು ಸ್ಥಾಪಿಸಬಹುದು: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **ನಿಮ್ಮ Python ಸ್ಕ್ರಿಪ್ಟ್‌ನಲ್ಲಿ ಪರಿಸರ ಚರಗಳನ್ನು ಲೋಡ್ ಮಾಡಿ**: ನಿಮ್ಮ Python ಸ್ಕ್ರಿಪ್ಟ್‌ನಲ್ಲಿ, ಪರಿಸರ ಚರಗಳನ್ನು ಲೋಡ್ ಮಾಡಲು ಬಳಸಿ: `python-dotenv` ಪ್ಯಾಕೇಜ್, ಈ ಫೈಲ್‌ನಿಂದ: `.env` ಫೈಲ್:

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

ಇಷ್ಟೇ! ನೀವು ಯಶಸ್ವಿಯಾಗಿ ರಚಿಸಿರುವುದು: `.env` ಫೈಲ್; ಅದಕ್ಕೆ ನಿಮ್ಮ Microsoft Foundry Models ರುಜುವಾತುಗಳನ್ನು ಸೇರಿಸಿ, ಅವುಗಳನ್ನು ನಿಮ್ಮ Python ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಲೋಡ್ ಮಾಡಿದ್ದೀರಿ.

🔐 .env ಅನ್ನು ಎಂದಿಗೂ ಕಮಿಟ್ ಮಾಡಬೇಡಿ—ಅದು ಈಗಾಗಲೇ .gitignore‌ನಲ್ಲಿದೆ.
ಒದಗಿಸುವವರ ಸಂಪೂರ್ಣ ಸೂಚನೆಗಳು ಇಲ್ಲಿವೆ: [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. ಮುಂದೆ ಏನು?

| ನಾನು ಬಯಸುವುದು…          | ಇಲ್ಲಿಗೆ ಹೋಗಿ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ಪಾಠ 1 ಪ್ರಾರಂಭಿಸಿ      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM ಒದಗಿಸುವವರನ್ನು ಸೆಟಪ್ ಮಾಡಿ | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| ಇತರ ಕಲಿಯುವವರನ್ನು ಭೇಟಿ ಮಾಡಿ | [ನಮ್ಮ Discord ಸೇರಿ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. ಸಮಸ್ಯೆ ನಿವಾರಣೆ

| ಲಕ್ಷಣ                                   | ಪರಿಹಾರ                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python ಅನ್ನು PATH‌ಗೆ ಸೇರಿಸಿ ಅಥವಾ ಸ್ಥಾಪನೆಯ ನಂತರ ಟರ್ಮಿನಲ್ ಮತ್ತೆ ತೆರೆಯಿರಿ            |
| `pip` ವೀಲ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು ಸಾಧ್ಯವಿಲ್ಲ (Windows)       | `pip install --upgrade pip setuptools wheel` ನಂತರ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.        |
| `ModuleNotFoundError: dotenv`             | ಚಲಾಯಿಸಿ: `pip install -r requirements.txt` (ಪರಿಸರವನ್ನು ಸ್ಥಾಪಿಸಲಾಗಿಲ್ಲ).   |
| Docker ಬಿಲ್ಡ್ ವಿಫಲವಾಗುತ್ತದೆ *ಸ್ಥಳ ಉಳಿದಿಲ್ಲ*        | Docker Desktop ▸ *Settings* ▸ *Resources* → ಡಿಸ್ಕ್ ಗಾತ್ರ ಹೆಚ್ಚಿಸಿ. |
| ಮತ್ತೆ ತೆರೆಯಲು VS Code ಪದೇ ಪದೇ ಪ್ರಾಂಪ್ಟ್ ಮಾಡುತ್ತದೆ         | ಎರಡೂ ಆಯ್ಕೆಗಳು ಸಕ್ರಿಯವಾಗಿರಬಹುದು; ಒಂದನ್ನು ಆಯ್ಕೆಮಾಡಿ (venv **ಅಥವಾ** ಕಂಟೇನರ್)|
| OpenAI 401 / 429 ದೋಷಗಳು                   | ಪರಿಶೀಲಿಸಿ: `OPENAI_API_KEY` ಮೌಲ್ಯ / ವಿನಂತಿಯ ದರ ಮಿತಿಗಳು.             |
| Conda ಬಳಸುವಾಗ ದೋಷಗಳು                        | Microsoft AI ಲೈಬ್ರರಿಗಳನ್ನು ಇದನ್ನು ಬಳಸಿ ಸ್ಥಾಪಿಸಿ: `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->