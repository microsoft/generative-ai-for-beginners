# ಸ್ಥಳೀಯ ಸೆಟಪ್ 🖥️

**ಎಲ್ಲವನ್ನೂ ನಿಮ್ಮದೇ ಲ್ಯಾಪ್‌ಟಾಪ್‌ನಲ್ಲಿ ಚಲಾಯಿಸಲು ಬಯಸಿದರೆ ಈ ಮಾರ್ಗದರ್ಶಿ ಬಳಸಿ.**   
ನಿಮಗೆ ಎರಡು ಆಯ್ಕೆಗಳಿವೆ: **(A) ಸ್ಥಳೀಯ Python + ವರ್ಚುವಲ್-ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್** ಅಥವಾ **(B) Docker ಜೊತೆಗೆ VS Code Dev Container**.  
ನಿಮಗೆ ಸುಲಭವೆನಿಸುವುದನ್ನು ಆಯ್ಕೆಮಾಡಿ—ಎರಡೂ ಒಂದೇ ಪಾಠಗಳಿಗೆ ಕರೆದೊಯ್ಯುತ್ತವೆ.

## 1. ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

| ಉಪಕರಣ               | ಆವೃತ್ತಿ / ಟಿಪ್ಪಣಿಗಳು                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ; ಕನಿಷ್ಠ Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) ಪಾಠಗಳು 6–9 ಮತ್ತು 11ರಲ್ಲಿನ TypeScript ಮಾದರಿಗಳಿಗಾಗಿ |
| **Git**            | ಇತ್ತೀಚಿನದು (Xcode ಜೊತೆಗೆ ಬರುತ್ತದೆ / Windows ಗಾಗಿ Git / Linux ಪ್ಯಾಕೇಜ್ ಮ್ಯಾನೇಜರ್)                   |
| **VS Code**        | ಐಚ್ಛಿಕ, ಆದರೆ ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ <https://code.visualstudio.com>                             |
| **Docker Desktop** | *ಮಾತ್ರ* ಆಯ್ಕೆ B ಗಾಗಿ. ಉಚಿತವಾಗಿ ಸ್ಥಾಪಿಸಿ: <https://docs.docker.com/desktop/>                |

> 💡 **ಸಲಹೆ** – ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಉಪಕರಣಗಳನ್ನು ಪರಿಶೀಲಿಸಿ:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript ಮಾದರಿಗಳಿಗಾಗಿ, ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸುವ ಮೊದಲು `node --version` ಪರಿಶೀಲಿಸಿ. ಪ್ರತಿ ಮಾದರಿ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ, ಇದನ್ನು ಚಲಾಯಿಸಿ `npm ci`, `npm run build`, ಮತ್ತು `npm start`. ಜೊತೆಯಲ್ಲಿರುವ TypeScript 5 ಕಂಪೈಲರ್ ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ: ಮಾದರಿಗಳು `ts-node`ಅನ್ನು ಬಳಸುತ್ತವೆ; TypeScript 7 ಒದಗಿಸದ ಕಂಪೈಲರ್ API ಇದಕ್ಕೆ ಅಗತ್ಯವಿದೆ.

Python ಯೋಜನೆಯಿಂದ Python 3.14ಗೆ ದೋಷ ಪರಿಹಾರಗಳು ಮತ್ತು ಭದ್ರತಾ ಪರಿಹಾರಗಳು ಲಭ್ಯವಾಗುತ್ತವೆ. Python
3.12 ಮತ್ತು 3.13ಗೆ ಭದ್ರತಾ ಪರಿಹಾರಗಳ ಬೆಂಬಲ ಮುಂದುವರಿದಿದೆ, ಆದರೆ ಹೊಸ ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್‌ಗೆ ಅವು ಶಿಫಾರಸು ಮಾಡಲಾದ
ಆರಂಭಿಕ ಆಯ್ಕೆಯಲ್ಲ. ಆಯ್ಕೆಮಾಡುವಾಗ [Python ಆವೃತ್ತಿಯ ಸ್ಥಿತಿ](https://devguide.python.org/versions/)
ಇಂಟರ್ಪ್ರಿಟರ್ ಪರಿಶೀಲಿಸಿ.

ಹೊಸ Python ಆವೃತ್ತಿಯಲ್ಲೇ ಪ್ರತಿ ಪಾಠಕ್ಕೂ ಪ್ಯಾಕೇಜ್‌ಗಳು ದೊರೆಯುತ್ತವೆ ಎಂದು ಭಾವಿಸದೆ, ಶಿಫಾರಸು ಮಾಡಲಾದ ಆವೃತ್ತಿಯಿಂದ ಪ್ರಾರಂಭಿಸಿ
ವಿಶೇಷವಾಗಿ, ಪಾಠ 20ರಲ್ಲಿ ಬಳಸುವ FAISS ಲೈಬ್ರರಿಗೆ ನಿಮ್ಮ Python ಆವೃತ್ತಿ ಮತ್ತು ಆಪರೇಟಿಂಗ್ ಸಿಸ್ಟಮ್‌ಗೆ ಹೊಂದುವ ಬಿಲ್ಡ್
ಅಗತ್ಯವಿದೆ.

## 2. ಆಯ್ಕೆ A – ಸ್ಥಳೀಯ Python (ಅತ್ಯಂತ ತ್ವರಿತ)

### ಹಂತ 1 ಈ ರೆಪೊ ಕ್ಲೋನ್ ಮಾಡಿ

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ಹಂತ 2 ವರ್ಚುವಲ್ ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್ ರಚಿಸಿ ಮತ್ತು ಸಕ್ರಿಯಗೊಳಿಸಿ

ಮೊದಲು, ಇದನ್ನು ಚಲಾಯಿಸಿ `python --version` ನಿಮ್ಮ ಟರ್ಮಿನಲ್ ಯಾವ ಇಂಟರ್ಪ್ರಿಟರ್ ಬಳಸುತ್ತಿದೆ ಎಂದು ಪರಿಶೀಲಿಸಲು.
ಈಗಿರುವ ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್ ಅನ್ನು ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡುತ್ತಿದ್ದರೆ, ಹಳೆಯ ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್ ಅನ್ನು ನಕಲಿಸುವ ಬದಲು ಹೊಸ
Python ಸ್ಥಾಪನೆಯೊಂದಿಗೆ ಹೊಸದನ್ನು ರಚಿಸಿ. ವರ್ಚುವಲ್ ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್
ಈ ಕೋರ್ಸ್‌ನ ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಇತರ ಯೋಜನೆಗಳಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿರಿಸುತ್ತದೆ.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ ಪ್ರಾಂಪ್ಟ್ ಈಗ ಇದರಿಂದ ಆರಂಭವಾಗಬೇಕು (.venv)—ಅಂದರೆ ನೀವು ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್ ಒಳಗಿದ್ದೀರಿ.

### ಹಂತ 3 ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ

```bash
python -m pip install -r requirements.txt
python -m pip check
```

ಪಾಠಕ್ಕೆ ತನ್ನದೇ ಆದ `requirements.txt`ಇದ್ದರೆ, ಆ ಪಾಠಕ್ಕಾಗಿ ಪ್ರತ್ಯೇಕ ವರ್ಚುವಲ್ ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್ ರಚಿಸಿ
ಮತ್ತು ಆ ಫೈಲ್ ಬದಲು ಅದನ್ನು ಸ್ಥಾಪಿಸಿ. ಹೀಗೆ ಮಾಡಿದರೆ ಅದರ SDK ಆವೃತ್ತಿಗಳು ಒಟ್ಟಿಗೆ ಹೊಂದಿಕೆಯಾಗಿರುತ್ತವೆ;
ಉದಾಹರಣೆಗೆ, ಪಾಠ 17 ಪ್ರತ್ಯೇಕವಾಗಿ ಪಿನ್ ಮಾಡಲಾದ Agent Framework ಸ್ಟ್ಯಾಕ್ ಅನ್ನು ಬಳಸುತ್ತದೆ.

ವಿಭಾಗ 3ಕ್ಕೆ ಹೋಗಿ [API ಕೀಗಳು](#3-add-your-api-keys)

## 2. ಆಯ್ಕೆ B – VS Code Dev Container (Docker)

ನಾವು ಈ ರೆಪೊಸಿಟರಿ ಮತ್ತು ಕೋರ್ಸ್ ಅನ್ನು [ಡೆವಲಪ್‌ಮೆಂಟ್ ಕಂಟೇನರ್](https://containers.dev?WT.mc_id=academic-105485-koreyst) ಒಳಗೆ ಸೆಟಪ್ ಮಾಡಿದ್ದೇವೆ. ಇದು Universal ಇಮೇಜ್‌ನ .NET, Node.js ಮತ್ತು Java ಉಪಕರಣಗಳನ್ನು ಉಳಿಸಿಕೊಂಡು Python 3.14.11 ಅನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ. ಕಾನ್ಫಿಗರೇಶನ್ ಇಲ್ಲಿದೆ `.devcontainer/devcontainer.json`. ನೋಟ್‌ಬುಕ್ ತೆರೆಯುವಾಗ, ಇದನ್ನು ಆಯ್ಕೆಮಾಡಿ **Python (GenAI course)** ಕರ್ನಲ್.

>**ಇದನ್ನು ಏಕೆ ಆಯ್ಕೆಮಾಡಬೇಕು?**
>Codespaces‌ನಂತೆಯೇ ಇರುವ ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್; ಅವಲಂಬನೆಗಳಲ್ಲಿ ವ್ಯತ್ಯಾಸವಾಗುವುದಿಲ್ಲ.

### ಹಂತ 0 ಹೆಚ್ಚುವರಿ ಸಾಧನಗಳನ್ನು ಸ್ಥಾಪಿಸಿ

Docker Desktop – ಇದು ```docker --version``` ಕೆಲಸ ಮಾಡುತ್ತದೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿ.
VS Code Remote – Containers ವಿಸ್ತರಣೆ (ID: ms-vscode-remote.remote-containers).

### ಹಂತ 1 ರೆಪೊವನ್ನು VS Codeನಲ್ಲಿ ತೆರೆಯಿರಿ

File ▸ Open Folder… → generative-ai-for-beginners

VS Code .devcontainer ಅನ್ನು ಗುರುತಿಸಿ/ ಪ್ರಾಂಪ್ಟ್ ತೋರಿಸುತ್ತದೆ.

### ಹಂತ 2 ಕಂಟೇನರ್‌ನಲ್ಲಿ ಮರುತೆರೆಯಿರಿ

“Reopen in Container” ಕ್ಲಿಕ್ ಮಾಡಿ. Python ಮತ್ತು ಕೋರ್ಸ್ ಪ್ಯಾಕೇಜ್‌ಗಳು ಸ್ಥಾಪನೆಯಾಗುವಾಗ ಮೊದಲ ಬಿಲ್ಡ್‌ಗೆ ಕೆಲವು ನಿಮಿಷಗಳು ಬೇಕಾಗಬಹುದು.
ಟರ್ಮಿನಲ್ ಪ್ರಾಂಪ್ಟ್ ಕಾಣಿಸಿಕೊಂಡಾಗ, ನೀವು ಕಂಟೇನರ್‌ನೊಳಗಿರುತ್ತೀರಿ.

## 2. ಆಯ್ಕೆ C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ಸ್ಥಾಪಿಸಲು ಬಳಸುವ ಹಗುರವಾದ ಇನ್‌ಸ್ಟಾಲರ್ ಆಗಿದೆ [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ಮತ್ತು ಕೆಲವು ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು.
Conda ಒಂದು ಪ್ಯಾಕೇಜ್ ಮ್ಯಾನೇಜರ್ ಆಗಿದ್ದು, ವಿಭಿನ್ನ Python ವರ್ಚುವಲ್ [**ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್‌ಗಳು**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ಮತ್ತು ಪ್ಯಾಕೇಜ್‌ಗಳ ನಡುವೆ ಸೆಟಪ್ ಮಾಡಿ ಬದಲಾಯಿಸುವುದನ್ನು ಸುಲಭಗೊಳಿಸುತ್ತದೆ. ಇದರ ಮೂಲಕ ಲಭ್ಯವಿಲ್ಲದ ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಸ್ಥಾಪಿಸಲು ಸಹ ಇದು ಉಪಯುಕ್ತವಾಗಿದೆ `pip`.

### ಹಂತ 0 Miniconda ಸ್ಥಾಪಿಸಿ

ಇದನ್ನು ಅನುಸರಿಸಿ [MiniConda ಸ್ಥಾಪನಾ ಮಾರ್ಗದರ್ಶಿ](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ಅದನ್ನು ಸೆಟಪ್ ಮಾಡಲು.

```bash
conda --version
```

### ಹಂತ 1 ವರ್ಚುವಲ್ ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್ ರಚಿಸಿ

ಒದಗಿಸಿರುವ `.devcontainer/environment.yml` ಫೈಲ್ ಅನ್ನು ರೆಪೊಸಿಟರಿಯ ರೂಟ್‌ನಿಂದ ಬಳಸಿ.

### ಹಂತ 2 ನಿಮ್ಮ ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್ ಫೈಲ್ ಅನ್ನು ಭರ್ತಿ ಮಾಡಿ

ಈ ಫೈಲ್ Condaಯ `defaults`
ಚಾನಲ್‌ನಲ್ಲಿ ಲಭ್ಯವಿರುವ ಇತ್ತೀಚಿನ Python 3.14 ಪ್ಯಾಚ್ ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ. Conda ಪ್ಯಾಕೇಜ್‌ಗಳು Python.org ಬಿಡುಗಡೆಗಿಂತ ತಡವಾಗಿ ಲಭ್ಯವಾಗಬಹುದು; ತಕ್ಷಣವೇ Python 3.14.11 ಇಂಟರ್ಪ್ರಿಟರ್ ಬೇಕಿದ್ದರೆ ಆಯ್ಕೆ A ಬಳಸಿ.
ತಕ್ಷಣವೇ ಬೇಕಿದ್ದರೆ.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### ಹಂತ 3 ನಿಮ್ಮ Conda ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್ ರಚಿಸಿ

ಕೆಳಗಿನ ಆಜ್ಞೆಗಳನ್ನು ನಿಮ್ಮ/ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಚಲಾಯಿಸಿ

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

ಯಾವುದೇ ಸಮಸ್ಯೆ ಎದುರಾದರೆ, ಇದನ್ನು ನೋಡಿ [Conda ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್‌ಗಳ ಮಾರ್ಗದರ್ಶಿ](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2 ಆಯ್ಕೆ D – ಕ್ಲಾಸಿಕ್ Jupyter / Jupyter Lab (ನಿಮ್ಮ ಬ್ರೌಸರ್‌ನಲ್ಲಿ)

> **ಇದು ಯಾರಿಗಾಗಿ?**  
> ಕ್ಲಾಸಿಕ್ Jupyter ಇಂಟರ್‌ಫೇಸ್ ಇಷ್ಟಪಡುವ ಅಥವಾ VS Code ಇಲ್ಲದೆ ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ಚಲಾಯಿಸಲು ಬಯಸುವ ಯಾರಿಗಾದರೂ.  

### ಹಂತ 1 Jupyter ಸ್ಥಾಪನೆಯಾಗಿದೆಯೇ ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ

Jupyter ಅನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಪ್ರಾರಂಭಿಸಲು, ಟರ್ಮಿನಲ್‌ಗೆ ಹೋಗಿ/ಆಜ್ಞಾ ಸಾಲಿನಲ್ಲಿ ಕೋರ್ಸ್ ಡೈರೆಕ್ಟರಿಗೆ ಹೋಗಿ, ಈ ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸಿ:

```bash
jupyter notebook
```

ಅಥವಾ

```bash
jupyterhub
```

ಇದು Jupyter ಇನ್‌ಸ್ಟನ್ಸ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ ಮತ್ತು ಅದನ್ನು ಪ್ರವೇಶಿಸುವ URL ಆಜ್ಞಾ ಸಾಲಿನ ವಿಂಡೋದಲ್ಲಿ ತೋರಿಸಲಾಗುತ್ತದೆ.

URL ಅನ್ನು ಪ್ರವೇಶಿಸಿದ ನಂತರ, ನೀವು ಕೋರ್ಸ್‌ನ ವಿಷಯಸೂಚಿಯನ್ನು ನೋಡಬಹುದು ಮತ್ತು ಯಾವುದೇ `*.ipynb` ಫೈಲ್‌ಗೆ ಹೋಗಬಹುದು. ಉದಾಹರಣೆಗೆ, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. ನಿಮ್ಮ API ಕೀಗಳನ್ನು ಸೇರಿಸಿ

ಯಾವುದೇ ರೀತಿಯ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸುವಾಗ ನಿಮ್ಮ API ಕೀಗಳನ್ನು ಸುರಕ್ಷಿತವಾಗಿಡುವುದು ಮುಖ್ಯ. ಯಾವುದೇ API ಕೀಗಳನ್ನು ನೇರವಾಗಿ ನಿಮ್ಮ ಕೋಡ್‌ನಲ್ಲಿ ಸಂಗ್ರಹಿಸದಂತೆ ನಾವು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ. ಆ ವಿವರಗಳನ್ನು ಸಾರ್ವಜನಿಕ ರೆಪೊಸಿಟರಿಗೆ ಕಮಿಟ್ ಮಾಡಿದರೆ, ಭದ್ರತಾ ಸಮಸ್ಯೆಗಳು ಉಂಟಾಗಬಹುದು ಅಥವಾ ದುರುದ್ದೇಶಿ ವ್ಯಕ್ತಿ ಬಳಸಿದರೆ ಅನಿರೀಕ್ಷಿತ ವೆಚ್ಚಗಳೂ ಬರಬಹುದು.
ಇದನ್ನು ಹೇಗೆ ರಚಿಸಬೇಕು ಎಂಬ ಹಂತ-ಹಂತದ ಮಾರ್ಗದರ್ಶಿ ಇಲ್ಲಿದೆ `.env` Python ಗಾಗಿ ಫೈಲ್ ಮತ್ತು ನಿಮ್ಮ Microsoft Foundry Models ರುಜುವಾತುಗಳನ್ನು ಸೇರಿಸಿ:

> **ಗಮನಿಸಿ:** ಈ ಮಾರ್ಗದರ್ಶಿ ಇದನ್ನು ಬಳಸುತ್ತದೆ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [ಪಾಠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ಅದೇ ಕನಿಷ್ಠ Python ಆವೃತ್ತಿ ಮತ್ತು ಮಾದರಿ API ಕೀಗಳ ಬದಲಿಗೆ Microsoft Entra ID ದೃಢೀಕರಣವನ್ನು ಬಳಸುತ್ತದೆ; ಆ ಪಾಠದ ಸ್ಥಳೀಯ ಸೆಟಪ್ ಅನ್ನು ಅನುಸರಿಸಿ. ಸಂಪೂರ್ಣವಾಗಿ ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಕೆಲಸ ಮಾಡಲು ಬಯಸುವಿರಾ? ನೋಡಿ [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ ಡೈರೆಕ್ಟರಿಗೆ ಹೋಗಿ**: ನಿಮ್ಮ ಟರ್ಮಿನಲ್ ಅಥವಾ ಆಜ್ಞಾ ಪ್ರಾಂಪ್ಟ್ ತೆರೆಯಿರಿ ಮತ್ತು ಫೈಲ್ ರಚಿಸಲು ಬಯಸುವ ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್‌ನ ರೂಟ್ ಡೈರೆಕ್ಟರಿಗೆ ಹೋಗಿ `.env` ಫೈಲ್.

   ```bash
   cd path/to/your/project
   ```

2. **ರಚಿಸಿ `.env` ಫೈಲ್**: ನಿಮಗೆ ಇಷ್ಟವಾದ ಪಠ್ಯ ಸಂಪಾದಕ ಬಳಸಿ, ಈ ಹೆಸರಿನ ಹೊಸ ಫೈಲ್ ರಚಿಸಿ `.env`. ಆಜ್ಞಾ ಸಾಲು ಬಳಸುತ್ತಿದ್ದರೆ, ನೀವು ಇದನ್ನು ಬಳಸಬಹುದು `touch` (Unix-ಆಧಾರಿತ ಸಿಸ್ಟಮ್‌ಗಳಲ್ಲಿ) ಅಥವಾ `echo` (Windows‌ನಲ್ಲಿ):

   Unix-ಆಧಾರಿತ ಸಿಸ್ಟಮ್‌ಗಳು:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ಸಂಪಾದಿಸಿ `.env` ಫೈಲ್**: ತೆರೆಯಿರಿ `.env` ಫೈಲ್ ಅನ್ನು ಪಠ್ಯ ಸಂಪಾದಕದಲ್ಲಿ (ಉದಾ., VS Code, Notepad++ ಅಥವಾ ಬೇರೆ ಯಾವುದೇ ಸಂಪಾದಕ). ಫೈಲ್‌ಗೆ ಕೆಳಗಿನ ಸಾಲುಗಳನ್ನು ಸೇರಿಸಿ; ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳ ಬದಲಿಗೆ ನಿಮ್ಮ ನಿಜವಾದ Microsoft Foundry ಪ್ರಾಜೆಕ್ಟ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು API ಕೀ ಬಳಸಿ:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ಫೈಲ್ ಉಳಿಸಿ**: ಬದಲಾವಣೆಗಳನ್ನು ಉಳಿಸಿ ಮತ್ತು ಪಠ್ಯ ಸಂಪಾದಕವನ್ನು ಮುಚ್ಚಿ.

5. **ಸ್ಥಾಪಿಸಿ `python-dotenv`**: ಈಗಾಗಲೇ ಸ್ಥಾಪಿಸದಿದ್ದರೆ, ಇದನ್ನು ಸ್ಥಾಪಿಸಬೇಕಾಗುತ್ತದೆ `python-dotenv` ಫೈಲ್‌ನಿಂದ ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ನಿಮ್ಮ Python ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಲೋಡ್ ಮಾಡಲು ಪ್ಯಾಕೇಜ್. ಇದನ್ನು ಹೀಗೆ ಸ್ಥಾಪಿಸಬಹುದು `.env` ಬಳಸಿ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **ನಿಮ್ಮ Python ಸ್ಕ್ರಿಪ್ಟ್‌ನಲ್ಲಿ ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಲೋಡ್ ಮಾಡಿ**: ನಿಮ್ಮ Python ಸ್ಕ್ರಿಪ್ಟ್‌ನಲ್ಲಿ, ಇದನ್ನು ಬಳಸಿ `python-dotenv` ಫೈಲ್‌ನಿಂದ ಎನ್‌ವಿರಾನ್‌ಮೆಂಟ್ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಲೋಡ್ ಮಾಡಲು ಪ್ಯಾಕೇಜ್: `.env` ಫೈಲ್:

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

ಅಷ್ಟೇ! ನೀವು ಯಶಸ್ವಿಯಾಗಿ ರಚಿಸಿದ್ದೀರಿ `.env` ಫೈಲ್, ನಿಮ್ಮ Microsoft Foundry Models ರುಜುವಾತುಗಳನ್ನು ಸೇರಿಸಿ, ಅವುಗಳನ್ನು ನಿಮ್ಮ Python ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಲೋಡ್ ಮಾಡಿದ್ದೀರಿ.

🔐 .env ಅನ್ನು ಎಂದಿಗೂ ಕಮಿಟ್ ಮಾಡಬೇಡಿ—ಅದು ಈಗಾಗಲೇ .gitignoreನಲ್ಲಿದೆ.
ಎಲ್ಲಾ ಪ್ರೊವೈಡರ್‌ಗಳ ಸೂಚನೆಗಳು ಇಲ್ಲಿವೆ [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. ಮುಂದೇನು?

| ನನಗೆ ಬೇಕಿರುವುದು…          | ಇಲ್ಲಿಗೆ ಹೋಗಿ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ಪಾಠ 1 ಪ್ರಾರಂಭಿಸಿ      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM ಪ್ರೊವೈಡರ್ ಸೆಟಪ್ ಮಾಡಿ | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| ಇತರ ಕಲಿಯುವವರನ್ನು ಭೇಟಿ ಮಾಡಿ | [ನಮ್ಮ Discord ಸೇರಿ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. ಸಮಸ್ಯೆ ಪರಿಹಾರ

| ಸಮಸ್ಯೆಯ ಲಕ್ಷಣ                                   | ಪರಿಹಾರ                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python ಅನ್ನು PATHಗೆ ಸೇರಿಸಿ ಅಥವಾ ಸ್ಥಾಪಿಸಿದ ನಂತರ ಟರ್ಮಿನಲ್ ಅನ್ನು ಮತ್ತೆ ತೆರೆಯಿರಿ            |
| `pip` wheels ನಿರ್ಮಿಸಲಾಗುತ್ತಿಲ್ಲ (Windows)       | `pip install --upgrade pip setuptools wheel` ನಂತರ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.        |
| `ModuleNotFoundError: dotenv`             | ಚಲಾಯಿಸಿ `pip install -r requirements.txt` (env ಸ್ಥಾಪನೆಯಾಗಿರಲಿಲ್ಲ).   |
| Docker ಬಿಲ್ಡ್ ವಿಫಲವಾಗುತ್ತದೆ *ಸ್ಥಳಾವಕಾಶ ಉಳಿದಿಲ್ಲ*        | Docker Desktop ▸ *ಸೆಟ್ಟಿಂಗ್‌ಗಳು* ▸ *ಸಂಪನ್ಮೂಲಗಳು* → ಡಿಸ್ಕ್ ಗಾತ್ರ ಹೆಚ್ಚಿಸಿ. |
| VS Code ನಿರಂತರವಾಗಿ ಮರುತೆರೆಯಲು ಕೇಳುತ್ತದೆ         | ನೀವು ಎರಡೂ ಆಯ್ಕೆಗಳನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿರಬಹುದು; ಒಂದನ್ನು ಆಯ್ಕೆಮಾಡಿ (venv **ಅಥವಾ** ಕಂಟೇನರ್)|
| OpenAI 401 / 429 ದೋಷಗಳು                   | ಪರಿಶೀಲಿಸಿ `OPENAI_API_KEY` ಮೌಲ್ಯ / ವಿನಂತಿ ದರ ಮಿತಿಗಳು.             |
| Condaಗೆ ಕೇಳಿದ Python ಆವೃತ್ತಿ ಸಿಗುತ್ತಿಲ್ಲ    | ಆಯ್ಕೆಮಾಡಿದ ಚಾನಲ್‌ನಲ್ಲಿ ಲಭ್ಯವಿರುವ ಆವೃತ್ತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, ಇಲ್ಲವೇ Python.org ಬಿಡುಗಡೆಯಿಗಾಗಿ ಆಯ್ಕೆ A ಬಳಸಿ. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->