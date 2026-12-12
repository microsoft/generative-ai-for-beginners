# ਲੋਕਲ ਸੈੱਟਅੱਪ 🖥️

**ਜੇ ਤੁਸੀਂ ਸਭ ਕੁਝ ਆਪਣੇ ਲੈਪਟਾਪ 'ਤੇ ਚਲਾਉਣਾ ਪਸੰਦ ਕਰਦੇ ਹੋ ਤਾਂ ਇਸ ਗਾਈਡ ਦੀ ਵਰਤੋਂ ਕਰੋ.**   
ਤੁਹਾਡੇ ਕੋਲ ਦੋ ਰਸਤੇ ਹਨ: **(A) ਨੇਟਿਵ Python + ਵਰਚੁਅਲ ਐਨਵਾਇਰਨਮੈਂਟ** ਜਾਂ **(B) Docker ਨਾਲ VS Code Dev Container**.  
ਜੋ ਵੀ ਆਸਾਨ ਲੱਗੇ, ਉਹ ਚੁਣੋ—ਦੋਵੇਂ ਇੱਕੋ ਪਾਠਾਂ ਤੱਕ ਲੈ ਜਾਂਦੇ ਹਨ।

## 1. ਲੋੜੀਂਦੀਆਂ ਚੀਜ਼ਾਂ

| ਟੂਲ               | ਵਰਜਨ / ਨੋਟਸ                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ਸਿਫ਼ਾਰਸ਼ ਕੀਤਾ ਵਰਜਨ; ਘੱਟੋ-ਘੱਟ Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) ਪਾਠ 6-9 ਅਤੇ 11 ਵਿੱਚ TypeScript ਨਮੂਨਿਆਂ ਲਈ |
| **Git**            | ਨਵੀਨਤਮ (Xcode ਨਾਲ ਆਉਂਦਾ ਹੈ / Windows ਲਈ Git / Linux ਪੈਕੇਜ ਮੈਨੇਜਰ)                   |
| **VS Code**        | ਵਿਕਲਪਿਕ ਪਰ ਸਿਫ਼ਾਰਸ਼ ਕੀਤਾ ਜਾਂਦਾ ਹੈ <https://code.visualstudio.com>                             |
| **Docker Desktop** | *ਸਿਰਫ਼* ਵਿਕਲਪ B ਲਈ। ਮੁਫ਼ਤ ਇੰਸਟਾਲ ਕਰੋ: <https://docs.docker.com/desktop/>                |

> 💡 **ਸੁਝਾਅ** – ਟਰਮੀਨਲ ਵਿੱਚ ਟੂਲਾਂ ਦੀ ਜਾਂਚ ਕਰੋ:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript ਨਮੂਨਿਆਂ ਲਈ, ਡਿਪੈਂਡੈਂਸੀਜ਼ ਇੰਸਟਾਲ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ `node --version` ਦੀ ਜਾਂਚ ਕਰੋ। ਹਰੇਕ ਨਮੂਨੇ ਦੀ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ `npm ci`, `npm run build`ਅਤੇ `npm start`ਚਲਾਓ। ਸ਼ਾਮਲ TypeScript 5 ਕੰਪਾਈਲਰ ਰੱਖੋ: ਨਮੂਨੇ `ts-node`ਵਰਤਦੇ ਹਨ, ਜਿਸ ਲਈ ਇੱਕ ਕੰਪਾਈਲਰ API ਦੀ ਲੋੜ ਹੈ ਜੋ TypeScript 7 ਵਿੱਚ ਉਪਲਬਧ ਨਹੀਂ ਹੈ।

Python 3.14 ਨੂੰ Python ਪ੍ਰੋਜੈਕਟ ਵੱਲੋਂ ਬੱਗ ਅਤੇ ਸੁਰੱਖਿਆ ਫਿਕਸ ਮਿਲਦੇ ਹਨ। Python
3.12 ਅਤੇ 3.13 ਲਈ ਸੁਰੱਖਿਆ ਫਿਕਸ ਅਜੇ ਵੀ ਮਿਲਦੇ ਹਨ, ਪਰ ਨਵੇਂ ਐਨਵਾਇਰਨਮੈਂਟ ਲਈ
ਉਹ ਸਿਫ਼ਾਰਸ਼ੀ ਸ਼ੁਰੂਆਤੀ ਵਿਕਲਪ ਨਹੀਂ ਹਨ। ਇੰਟਰਪ੍ਰੀਟਰ ਚੁਣਦੇ ਸਮੇਂ [Python ਵਰਜਨ ਦੀ ਸਥਿਤੀ](https://devguide.python.org/versions/)
ਦੀ ਜਾਂਚ ਕਰੋ।

ਇਹ ਮੰਨਣ ਦੀ ਬਜਾਏ ਕਿ Python ਦੀ ਨਵੀਂ ਰਿਲੀਜ਼ ਵਿੱਚ
ਹਰ ਪਾਠ ਲਈ ਪੈਕੇਜ ਹਨ, ਸਿਫ਼ਾਰਸ਼ ਕੀਤੇ ਵਰਜਨ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ। ਖਾਸ ਤੌਰ 'ਤੇ, ਪਾਠ 20 ਵਿੱਚ ਵਰਤੀ ਜਾਣ ਵਾਲੀ FAISS ਲਾਇਬ੍ਰੇਰੀ ਲਈ
ਤੁਹਾਡੇ Python ਵਰਜਨ ਅਤੇ ਓਪਰੇਟਿੰਗ ਸਿਸਟਮ ਅਨੁਸਾਰ ਬਿਲਡ ਦੀ ਲੋੜ ਹੈ।

## 2. ਵਿਕਲਪ A – ਨੇਟਿਵ Python (ਸਭ ਤੋਂ ਤੇਜ਼)

### ਕਦਮ 1 ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਨੂੰ ਕਲੋਨ ਕਰੋ

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ਕਦਮ 2 ਵਰਚੁਅਲ ਐਨਵਾਇਰਨਮੈਂਟ ਬਣਾਓ ਅਤੇ ਸਰਗਰਮ ਕਰੋ

ਪਹਿਲਾਂ, `python --version` ਚਲਾ ਕੇ ਜਾਂਚੋ ਕਿ ਤੁਹਾਡਾ ਟਰਮੀਨਲ ਕਿਹੜਾ ਇੰਟਰਪ੍ਰੀਟਰ ਵਰਤਦਾ ਹੈ।
ਜੇ ਤੁਸੀਂ ਮੌਜੂਦਾ ਐਨਵਾਇਰਨਮੈਂਟ ਨੂੰ ਅੱਪਗ੍ਰੇਡ ਕਰ ਰਹੇ ਹੋ, ਤਾਂ ਪੁਰਾਣੇ ਐਨਵਾਇਰਨਮੈਂਟ ਦੀ ਨਕਲ ਕਰਨ ਦੀ ਬਜਾਏ
ਨਵੀਂ Python ਇੰਸਟਾਲੇਸ਼ਨ ਨਾਲ ਨਵਾਂ ਐਨਵਾਇਰਨਮੈਂਟ ਬਣਾਓ। ਵਰਚੁਅਲ ਐਨਵਾਇਰਨਮੈਂਟ
ਇਸ ਕੋਰਸ ਦੇ ਪੈਕੇਜਾਂ ਨੂੰ ਹੋਰ ਪ੍ਰੋਜੈਕਟਾਂ ਤੋਂ ਵੱਖਰਾ ਰੱਖਦਾ ਹੈ।

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ ਹੁਣ ਪ੍ਰੌਂਪਟ ਦੀ ਸ਼ੁਰੂਆਤ (.venv)ਨਾਲ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ—ਇਸਦਾ ਮਤਲਬ ਹੈ ਕਿ ਤੁਸੀਂ ਐਨਵਾਇਰਨਮੈਂਟ ਦੇ ਅੰਦਰ ਹੋ।

### ਕਦਮ 3 ਡਿਪੈਂਡੈਂਸੀਜ਼ ਇੰਸਟਾਲ ਕਰੋ

```bash
python -m pip install -r requirements.txt
python -m pip check
```

ਜੇ ਕਿਸੇ ਪਾਠ ਦੀ ਆਪਣੀ `requirements.txt`ਹੈ, ਤਾਂ ਉਸ ਪਾਠ ਲਈ ਵੱਖਰਾ ਵਰਚੁਅਲ ਐਨਵਾਇਰਨਮੈਂਟ
ਬਣਾਓ ਅਤੇ ਇਸਦੀ ਬਜਾਏ ਉਹ ਫਾਈਲ ਇੰਸਟਾਲ ਕਰੋ। ਇਸ ਨਾਲ ਉਸਦੇ SDK ਵਰਜਨ ਇਕੱਠੇ ਰਹਿੰਦੇ ਹਨ;
ਉਦਾਹਰਨ ਲਈ, ਪਾਠ 17 ਵਿੱਚ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਨਿਸ਼ਚਿਤ ਵਰਜਨਾਂ ਵਾਲਾ Agent Framework ਸਟੈਕ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।

ਸੈਕਸ਼ਨ 3 'ਤੇ ਜਾਓ: [API ਕੁੰਜੀਆਂ](#3-add-your-api-keys)

## 2. ਵਿਕਲਪ B – VS Code Dev Container (Docker)

ਅਸੀਂ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਅਤੇ ਕੋਰਸ ਨੂੰ ਇੱਕ [ਡਿਵੈਲਪਮੈਂਟ ਕੰਟੇਨਰ](https://containers.dev?WT.mc_id=academic-105485-koreyst) ਨਾਲ ਸੈੱਟਅੱਪ ਕੀਤਾ ਹੈ ਜੋ Universal ਇਮੇਜ ਦੇ .NET, Node.js ਅਤੇ Java ਟੂਲਾਂ ਨੂੰ ਰੱਖਦਾ ਹੈ ਅਤੇ Python 3.14.11 ਚੁਣਦਾ ਹੈ। ਕੌਂਫਿਗਰੇਸ਼ਨ ਇੱਥੇ ਹੈ: `.devcontainer/devcontainer.json`। ਨੋਟਬੁੱਕ ਖੋਲ੍ਹਣ ਵੇਲੇ, **Python (GenAI ਕੋਰਸ)** ਕਰਨਲ ਚੁਣੋ।

>**ਇਹ ਕਿਉਂ ਚੁਣੀਏ?**
>Codespaces ਵਰਗਾ ਹੀ ਐਨਵਾਇਰਨਮੈਂਟ; ਡਿਪੈਂਡੈਂਸੀਜ਼ ਵਿੱਚ ਕੋਈ ਅਣਚਾਹਿਆ ਬਦਲਾਅ ਨਹੀਂ।

### ਕਦਮ 0 ਵਾਧੂ ਚੀਜ਼ਾਂ ਇੰਸਟਾਲ ਕਰੋ

Docker Desktop – ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ```docker --version``` ਕੰਮ ਕਰਦਾ ਹੈ।
VS Code Remote – Containers ਐਕਸਟੈਂਸ਼ਨ (ID: ms-vscode-remote.remote-containers).

### ਕਦਮ 1 VS Code ਵਿੱਚ ਰਿਪੋਜ਼ਟਰੀ ਖੋਲ੍ਹੋ

File ▸ Open Folder… → generative-ai-for-beginners

VS Code ਨੂੰ .devcontainer ਦਾ ਪਤਾ ਲੱਗਦਾ ਹੈ/ ਅਤੇ ਇੱਕ ਪ੍ਰੌਂਪਟ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ।

### ਕਦਮ 2 ਕੰਟੇਨਰ ਵਿੱਚ ਮੁੜ ਖੋਲ੍ਹੋ

“Reopen in Container” 'ਤੇ ਕਲਿੱਕ ਕਰੋ। Python ਅਤੇ ਕੋਰਸ ਦੇ ਪੈਕੇਜ ਇੰਸਟਾਲ ਹੋਣ ਦੌਰਾਨ ਪਹਿਲੀ ਬਿਲਡ ਨੂੰ ਕਈ ਮਿੰਟ ਲੱਗ ਸਕਦੇ ਹਨ।
ਜਦੋਂ ਟਰਮੀਨਲ ਪ੍ਰੌਂਪਟ ਦਿਖਾਈ ਦੇਵੇ, ਤੁਸੀਂ ਕੰਟੇਨਰ ਦੇ ਅੰਦਰ ਹੋ।

## 2. ਵਿਕਲਪ C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ਇੱਕ ਹਲਕਾ ਇੰਸਟਾਲਰ ਹੈ ਜੋ [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ਅਤੇ ਕੁਝ ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰਦਾ ਹੈ।
Conda ਖੁਦ ਇੱਕ ਪੈਕੇਜ ਮੈਨੇਜਰ ਹੈ, ਜੋ ਵੱਖ-ਵੱਖ Python [**ਵਰਚੁਅਲ ਐਨਵਾਇਰਨਮੈਂਟਾਂ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ਅਤੇ ਪੈਕੇਜਾਂ ਨੂੰ ਸੈੱਟਅੱਪ ਕਰਨਾ ਅਤੇ ਉਹਨਾਂ ਵਿਚਕਾਰ ਬਦਲਣਾ ਆਸਾਨ ਬਣਾਉਂਦਾ ਹੈ। ਇਹ ਉਹ ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰਨ ਲਈ ਵੀ ਲਾਭਦਾਇਕ ਹੈ ਜੋ ਇਸ ਰਾਹੀਂ ਉਪਲਬਧ ਨਹੀਂ ਹਨ: `pip`.

### ਕਦਮ 0 Miniconda ਇੰਸਟਾਲ ਕਰੋ

ਇਸ ਨੂੰ ਸੈੱਟਅੱਪ ਕਰਨ ਲਈ [MiniConda ਇੰਸਟਾਲੇਸ਼ਨ ਗਾਈਡ](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ਦੀ ਪਾਲਣਾ ਕਰੋ।

```bash
conda --version
```

### ਕਦਮ 1 ਵਰਚੁਅਲ ਐਨਵਾਇਰਨਮੈਂਟ ਬਣਾਓ

ਰਿਪੋਜ਼ਟਰੀ ਦੀ ਰੂਟ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਦਿੱਤੀ `.devcontainer/environment.yml` ਫਾਈਲ ਵਰਤੋ।

### ਕਦਮ 2 ਆਪਣੀ ਐਨਵਾਇਰਨਮੈਂਟ ਫਾਈਲ ਭਰੋ

ਫਾਈਲ Conda ਦੇ `defaults`
ਚੈਨਲ ਵਿੱਚ ਉਪਲਬਧ Python 3.14 ਦਾ ਨਵੀਨਤਮ ਪੈਚ ਚੁਣਦੀ ਹੈ। Conda ਪੈਕੇਜ Python.org ਰਿਲੀਜ਼ ਤੋਂ ਬਾਅਦ ਆ ਸਕਦੇ ਹਨ;
ਜੇ ਤੁਹਾਨੂੰ ਤੁਰੰਤ ਬਿਲਕੁਲ Python 3.14.11 ਇੰਟਰਪ੍ਰੀਟਰ ਚਾਹੀਦਾ ਹੈ ਤਾਂ ਵਿਕਲਪ A ਵਰਤੋ।

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### ਕਦਮ 3 ਆਪਣਾ Conda ਐਨਵਾਇਰਨਮੈਂਟ ਬਣਾਓ

ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ ਆਪਣੀ ਕਮਾਂਡ ਲਾਈਨ/ਟਰਮੀਨਲ ਵਿੱਚ ਚਲਾਓ

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

ਜੇ ਕੋਈ ਸਮੱਸਿਆ ਆਵੇ, ਤਾਂ [Conda ਐਨਵਾਇਰਨਮੈਂਟ ਗਾਈਡ](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ਵੇਖੋ।

## 2 ਵਿਕਲਪ D – ਕਲਾਸਿਕ Jupyter / Jupyter Lab (ਤੁਹਾਡੇ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ)

> **ਇਹ ਕਿਸ ਲਈ ਹੈ?**  
> ਉਹਨਾਂ ਸਾਰਿਆਂ ਲਈ ਜੋ ਕਲਾਸਿਕ Jupyter ਇੰਟਰਫੇਸ ਪਸੰਦ ਕਰਦੇ ਹਨ ਜਾਂ VS Code ਤੋਂ ਬਿਨਾਂ ਨੋਟਬੁੱਕ ਚਲਾਉਣਾ ਚਾਹੁੰਦੇ ਹਨ।  

### ਕਦਮ 1 ਯਕੀਨੀ ਬਣਾਓ ਕਿ Jupyter ਇੰਸਟਾਲ ਹੈ

Jupyter ਨੂੰ ਲੋਕਲ ਤੌਰ 'ਤੇ ਸ਼ੁਰੂ ਕਰਨ ਲਈ, ਟਰਮੀਨਲ/ਕਮਾਂਡ ਲਾਈਨ 'ਤੇ ਜਾਓ, ਕੋਰਸ ਦੀ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਜਾਓ ਅਤੇ ਚਲਾਓ:

```bash
jupyter notebook
```

ਜਾਂ

```bash
jupyterhub
```

ਇਸ ਨਾਲ Jupyter ਇੰਸਟੈਂਸ ਸ਼ੁਰੂ ਹੋਵੇਗਾ ਅਤੇ ਇਸ ਤੱਕ ਪਹੁੰਚਣ ਦਾ URL ਕਮਾਂਡ ਲਾਈਨ ਵਿੰਡੋ ਵਿੱਚ ਦਿਖਾਈ ਦੇਵੇਗਾ।

URL ਖੋਲ੍ਹਣ ਤੋਂ ਬਾਅਦ, ਤੁਹਾਨੂੰ ਕੋਰਸ ਦੀ ਰੂਪਰੇਖਾ ਦਿਖਾਈ ਦੇਵੇਗੀ ਅਤੇ ਤੁਸੀਂ ਕਿਸੇ ਵੀ `*.ipynb` ਫਾਈਲ 'ਤੇ ਜਾ ਸਕੋਗੇ। ਉਦਾਹਰਨ ਲਈ, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. ਆਪਣੀਆਂ API ਕੁੰਜੀਆਂ ਜੋੜੋ

ਕਿਸੇ ਵੀ ਕਿਸਮ ਦੀ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਉਂਦੇ ਸਮੇਂ ਆਪਣੀਆਂ API ਕੁੰਜੀਆਂ ਨੂੰ ਸੁਰੱਖਿਅਤ ਰੱਖਣਾ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਅਸੀਂ ਸਿਫ਼ਾਰਸ਼ ਕਰਦੇ ਹਾਂ ਕਿ ਕੋਈ ਵੀ API ਕੁੰਜੀ ਸਿੱਧੇ ਆਪਣੇ ਕੋਡ ਵਿੱਚ ਸਟੋਰ ਨਾ ਕਰੋ। ਇਹ ਵੇਰਵੇ ਕਿਸੇ ਜਨਤਕ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਕਮਿਟ ਕਰਨ ਨਾਲ ਸੁਰੱਖਿਆ ਸਮੱਸਿਆਵਾਂ ਪੈਦਾ ਹੋ ਸਕਦੀਆਂ ਹਨ ਅਤੇ ਜੇ ਕੋਈ ਮਾੜੇ ਇਰਾਦੇ ਵਾਲਾ ਵਿਅਕਤੀ ਇਹਨਾਂ ਦੀ ਵਰਤੋਂ ਕਰੇ ਤਾਂ ਅਣਚਾਹੇ ਖਰਚੇ ਵੀ ਹੋ ਸਕਦੇ ਹਨ।
ਇੱਥੇ Python ਲਈ ਇੱਕ `.env` ਫਾਈਲ ਬਣਾਉਣ ਅਤੇ ਆਪਣੇ Microsoft Foundry Models ਕ੍ਰੈਡੈਂਸ਼ਲ ਜੋੜਨ ਦੀ ਕਦਮ-ਦਰ-ਕਦਮ ਗਾਈਡ ਹੈ:

> **ਨੋਟ:** ਇਹ ਗਾਈਡ ਵਰਤਦੀ ਹੈ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [ਪਾਠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ਵਿੱਚ Python ਦੀ ਉਹੀ ਘੱਟੋ-ਘੱਟ ਲੋੜ ਅਤੇ ਮਾਡਲ API ਕੁੰਜੀਆਂ ਦੀ ਬਜਾਏ Microsoft Entra ID ਪ੍ਰਮਾਣੀਕਰਨ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ; ਉਸ ਪਾਠ ਦੇ ਆਪਣੇ ਸੈੱਟਅੱਪ ਦੀ ਪਾਲਣਾ ਕਰੋ। ਪੂਰੀ ਤਰ੍ਹਾਂ ਆਫਲਾਈਨ ਕੰਮ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ? ਵੇਖੋ [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **ਆਪਣੀ ਪ੍ਰੋਜੈਕਟ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਜਾਓ**: ਆਪਣਾ ਟਰਮੀਨਲ ਜਾਂ ਕਮਾਂਡ ਪ੍ਰੌਂਪਟ ਖੋਲ੍ਹੋ ਅਤੇ ਆਪਣੇ ਪ੍ਰੋਜੈਕਟ ਦੀ ਉਸ ਰੂਟ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਜਾਓ ਜਿੱਥੇ ਤੁਸੀਂ `.env` ਫਾਈਲ ਬਣਾਉਣਾ ਚਾਹੁੰਦੇ ਹੋ।

   ```bash
   cd path/to/your/project
   ```

2. **ਬਣਾਓ `.env` ਫਾਈਲ**: ਆਪਣੇ ਪਸੰਦੀਦਾ ਟੈਕਸਟ ਐਡੀਟਰ ਨਾਲ ਇਸ ਨਾਮ ਦੀ ਨਵੀਂ ਫਾਈਲ ਬਣਾਓ: `.env`। ਜੇ ਤੁਸੀਂ ਕਮਾਂਡ ਲਾਈਨ ਵਰਤ ਰਹੇ ਹੋ, ਤਾਂ ਤੁਸੀਂ `touch` (Unix-ਆਧਾਰਿਤ ਸਿਸਟਮਾਂ 'ਤੇ) ਜਾਂ `echo` (Windows 'ਤੇ):

   Unix-ਆਧਾਰਿਤ ਸਿਸਟਮ:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ਸੰਪਾਦਿਤ ਕਰੋ `.env` ਫਾਈਲ**: ਖੋਲ੍ਹੋ `.env` ਫਾਈਲ ਨੂੰ ਕਿਸੇ ਟੈਕਸਟ ਐਡੀਟਰ ਵਿੱਚ (ਜਿਵੇਂ VS Code, Notepad++ ਜਾਂ ਕੋਈ ਹੋਰ ਐਡੀਟਰ)। ਫਾਈਲ ਵਿੱਚ ਹੇਠ ਲਿਖੀਆਂ ਲਾਈਨਾਂ ਜੋੜੋ ਅਤੇ ਪਲੇਸਹੋਲਡਰਾਂ ਦੀ ਥਾਂ ਆਪਣੇ ਅਸਲ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਐਂਡਪੌਇੰਟ ਅਤੇ API ਕੁੰਜੀ ਪਾਓ:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ਫਾਈਲ ਸੇਵ ਕਰੋ**: ਤਬਦੀਲੀਆਂ ਸੇਵ ਕਰੋ ਅਤੇ ਟੈਕਸਟ ਐਡੀਟਰ ਬੰਦ ਕਰੋ।

5. **ਇੰਸਟਾਲ ਕਰੋ `python-dotenv`**: ਜੇ ਤੁਸੀਂ ਪਹਿਲਾਂ ਹੀ ਇੰਸਟਾਲ ਨਹੀਂ ਕੀਤਾ, ਤਾਂ ਤੁਹਾਨੂੰ `python-dotenv` ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰਨਾ ਪਵੇਗਾ ਤਾਂ ਜੋ `.env` ਫਾਈਲ ਤੋਂ ਐਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲ ਆਪਣੀ Python ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਲੋਡ ਕੀਤੇ ਜਾ ਸਕਣ। ਤੁਸੀਂ ਇਸਨੂੰ ਇਸ ਨਾਲ ਇੰਸਟਾਲ ਕਰ ਸਕਦੇ ਹੋ: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **ਆਪਣੀ Python ਸਕ੍ਰਿਪਟ ਵਿੱਚ ਐਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲ ਲੋਡ ਕਰੋ**: ਆਪਣੀ Python ਸਕ੍ਰਿਪਟ ਵਿੱਚ `python-dotenv` ਪੈਕੇਜ ਦੀ ਵਰਤੋਂ ਕਰਕੇ `.env` ਫਾਈਲ ਤੋਂ ਐਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲ ਲੋਡ ਕਰੋ:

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

ਬੱਸ ਹੋ ਗਿਆ! ਤੁਸੀਂ ਸਫਲਤਾਪੂਰਵਕ ਇੱਕ `.env` ਫਾਈਲ ਬਣਾਈ ਹੈ, ਆਪਣੇ Microsoft Foundry Models ਕ੍ਰੈਡੈਂਸ਼ਲ ਜੋੜੇ ਹਨ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਆਪਣੀ Python ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਲੋਡ ਕੀਤਾ ਹੈ।

🔐 .env ਨੂੰ ਕਦੇ ਵੀ ਕਮਿਟ ਨਾ ਕਰੋ—ਇਹ ਪਹਿਲਾਂ ਹੀ .gitignore ਵਿੱਚ ਹੈ।
ਪ੍ਰੋਵਾਈਡਰ ਦੀਆਂ ਪੂਰੀਆਂ ਹਦਾਇਤਾਂ ਇੱਥੇ ਹਨ: [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. ਅੱਗੇ ਕੀ?

| ਮੈਂ ਚਾਹੁੰਦਾ/ਚਾਹੁੰਦੀ ਹਾਂ…          | ਇੱਥੇ ਜਾਓ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ਪਾਠ 1 ਸ਼ੁਰੂ ਕਰਨਾ      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM ਪ੍ਰੋਵਾਈਡਰ ਸੈੱਟਅੱਪ ਕਰਨਾ | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| ਹੋਰ ਸਿੱਖਣ ਵਾਲਿਆਂ ਨੂੰ ਮਿਲਣਾ | [ਸਾਡੇ Discord ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਵੋ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. ਸਮੱਸਿਆ ਨਿਵਾਰਣ

| ਸਮੱਸਿਆ                                   | ਹੱਲ                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python ਨੂੰ PATH ਵਿੱਚ ਜੋੜੋ ਜਾਂ ਇੰਸਟਾਲ ਕਰਨ ਤੋਂ ਬਾਅਦ ਟਰਮੀਨਲ ਮੁੜ ਖੋਲ੍ਹੋ            |
| `pip` ਵ੍ਹੀਲ ਬਿਲਡ ਨਹੀਂ ਕਰ ਸਕਦਾ (Windows)       | `pip install --upgrade pip setuptools wheel` ਫਿਰ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ।        |
| `ModuleNotFoundError: dotenv`             | ਚਲਾਓ `pip install -r requirements.txt` (ਐਨਵਾਇਰਨਮੈਂਟ ਇੰਸਟਾਲ ਨਹੀਂ ਕੀਤਾ ਗਿਆ ਸੀ).   |
| Docker ਬਿਲਡ ਫੇਲ੍ਹ ਹੁੰਦੀ ਹੈ *ਕੋਈ ਥਾਂ ਬਾਕੀ ਨਹੀਂ*        | Docker Desktop ▸ *Settings* ▸ *Resources* → ਡਿਸਕ ਦਾ ਆਕਾਰ ਵਧਾਓ। |
| VS Code ਵਾਰ-ਵਾਰ ਮੁੜ ਖੋਲ੍ਹਣ ਲਈ ਪੁੱਛਦਾ ਹੈ         | ਸ਼ਾਇਦ ਦੋਵੇਂ ਵਿਕਲਪ ਸਰਗਰਮ ਹਨ; ਇੱਕ ਚੁਣੋ (venv **ਜਾਂ** ਕੰਟੇਨਰ)|
| OpenAI 401 / 429 ਗਲਤੀਆਂ                   | ਜਾਂਚੋ `OPENAI_API_KEY` ਦਾ ਮੁੱਲ / ਬੇਨਤੀਆਂ ਦੀ ਦਰ ਸੀਮਾਵਾਂ।             |
| Conda ਨੂੰ ਬੇਨਤੀ ਕੀਤਾ Python ਨਹੀਂ ਮਿਲਦਾ    | ਚੁਣੇ ਹੋਏ ਚੈਨਲ ਦੇ ਉਪਲਬਧ ਵਰਜਨਾਂ ਦੀ ਜਾਂਚ ਕਰੋ ਜਾਂ Python.org ਰਿਲੀਜ਼ ਲਈ ਵਿਕਲਪ A ਵਰਤੋ। |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->