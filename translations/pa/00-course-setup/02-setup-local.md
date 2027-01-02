# ਲੋਕਲ ਸੈਟਅੱਪ 🖥️

**ਜੇ ਤੁਸੀਂ ਸਭ ਕੁਝ ਆਪਣੇ ਲੈਪਟਾਪ 'ਤੇ ਚਲਾਉਣਾ ਪਸੰਦ ਕਰਦੇ ਹੋ, ਤਾਂ ਇਹ ਗਾਈਡ ਵਰਤੋ.**   
ਤੁਹਾਡੇ ਕੋਲ ਦੋ ਰਸਤੇ ਹਨ: **(A) ਨੇਟਿਵ Python + ਵਰਚੁਅਲ-ਐਨਵਾਇਰਨਮੈਂਟ** ਜਾਂ **(B) Docker ਨਾਲ VS Code Dev Container**.  
ਜੋ ਵੀ ਤੁਹਾਨੂੰ ਆਸਾਨ ਲੱਗੇ, ਉਹ ਚੁਣੋ—ਦੋਵੇਂ ਇੱਕੋ ਜਿਹੇ ਪਾਠਾਂ ਤੱਕ ਲੈ ਜਾਂਦੇ ਹਨ।

**ਲੋਕਲ ਕੋਡ ਅਤੇ ਲੋਕਲ ਇਨਫ਼ਰੈਂਸ ਵੱਖਰੇ ਹਨ.** ਹੇਠਾਂ ਦਿੱਤੇ ਵਿਕਲਪ ਕੋਰਸ ਦੇ
ਟੂਲ ਤੁਹਾਡੀ ਮਸ਼ੀਨ 'ਤੇ ਇੰਸਟਾਲ ਕਰਦੇ ਹਨ; ਕਲਾਊਡ ਉਦਾਹਰਨਾਂ ਲਈ ਹਾਲੇ ਵੀ ਉਨ੍ਹਾਂ ਦੇ ਪ੍ਰਦਾਤਾ ਦੀ ਲੋੜ ਹੈ। ਡਿਵਾਈਸ 'ਤੇ
ਇਨਫ਼ਰੈਂਸ ਲਈ, ਨੇਟਿਵ ਵਾਤਾਵਰਨ ਅਤੇ [Foundry Local ਡਾਇਗਨੋਸਟਿਕ](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces ਤੁਹਾਡੇ ਲੈਪਟਾਪ ਦੇ loopback ਪਤੇ ਤੱਕ ਨਹੀਂ ਪਹੁੰਚ ਸਕਦਾ, ਅਤੇ ਕੰਟੇਨਰ ਦਾ
`localhost` ਉਸ ਕੰਟੇਨਰ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦਾ ਹੈ, ਹੋਸਟ ਮਸ਼ੀਨ ਵੱਲ ਨਹੀਂ।

## 1. ਪੂਰਵ-ਲੋੜਾਂ

| ਟੂਲ               | ਵਰਜਨ / ਨੋਟਸ                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ਸਿਫ਼ਾਰਸ਼ੀ; ਘੱਟੋ-ਘੱਟ Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) ਪਾਠ 6-9 ਅਤੇ 11 ਦੇ TypeScript ਨਮੂਨਿਆਂ ਲਈ |
| **Git**            | ਨਵੀਨਤਮ (Xcode ਨਾਲ ਆਉਂਦਾ ਹੈ / Windows ਲਈ Git / Linux ਪੈਕੇਜ ਮੈਨੇਜਰ)                   |
| **VS Code**        | ਵਿਕਲਪਿਕ, ਪਰ ਸਿਫ਼ਾਰਸ਼ੀ <https://code.visualstudio.com>                             |
| **Docker Desktop** | *ਸਿਰਫ਼* ਵਿਕਲਪ B ਲਈ। ਮੁਫ਼ਤ ਇੰਸਟਾਲੇਸ਼ਨ: <https://docs.docker.com/desktop/>                |

> 💡 **ਸੁਝਾਅ** – ਟਰਮੀਨਲ ਵਿੱਚ ਟੂਲਾਂ ਦੀ ਜਾਂਚ ਕਰੋ:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript ਨਮੂਨਿਆਂ ਲਈ, ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ `node --version` ਦੀ ਜਾਂਚ ਕਰੋ। ਹਰੇਕ ਨਮੂਨਾ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਇਹ ਚਲਾਓ `npm ci`, `npm run build`, ਅਤੇ `npm start`। ਨਾਲ ਦਿੱਤਾ TypeScript 5 ਕੰਪਾਈਲਰ ਰੱਖੋ: ਨਮੂਨਿਆਂ ਵਿੱਚ `ts-node`ਵਰਤਿਆ ਗਿਆ ਹੈ, ਜਿਸ ਲਈ ਇੱਕ ਅਜਿਹਾ ਕੰਪਾਈਲਰ API ਚਾਹੀਦਾ ਹੈ ਜੋ TypeScript 7 ਮੁਹੱਈਆ ਨਹੀਂ ਕਰਦਾ।

Python 3.14 ਨੂੰ Python ਪ੍ਰੋਜੈਕਟ ਵੱਲੋਂ ਬੱਗ-ਫਿਕਸ ਅਤੇ ਸੁਰੱਖਿਆ-ਫਿਕਸ ਮਿਲਦੇ ਹਨ। Python
3.12 ਅਤੇ 3.13 ਨੂੰ ਸੁਰੱਖਿਆ-ਫਿਕਸ ਮਿਲਦੇ ਰਹਿੰਦੇ ਹਨ, ਪਰ ਨਵੇਂ ਵਾਤਾਵਰਨ ਲਈ ਇਹ ਸਿਫ਼ਾਰਸ਼ੀ
ਸ਼ੁਰੂਆਤੀ ਚੋਣ ਨਹੀਂ ਹਨ। ਚੋਣ ਕਰਦੇ ਸਮੇਂ [Python ਵਰਜਨ ਦੀ ਸਥਿਤੀ](https://devguide.python.org/versions/)
ਵੇਖੋ।

ਇਹ ਮੰਨਣ ਦੀ ਬਜਾਏ ਕਿ Python ਦਾ ਨਵਾਂ ਰਿਲੀਜ਼ ਹਰ ਪਾਠ ਲਈ ਪੈਕੇਜ ਰੱਖਦਾ ਹੈ, ਸਿਫ਼ਾਰਸ਼ੀ ਵਰਜਨ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ।
ਖ਼ਾਸ ਤੌਰ 'ਤੇ, ਪਾਠ 20 ਵਿੱਚ ਵਰਤੀ ਗਈ FAISS ਲਾਇਬ੍ਰੇਰੀ
ਲਈ ਤੁਹਾਡੇ Python ਵਰਜਨ ਅਤੇ ਓਪਰੇਟਿੰਗ ਸਿਸਟਮ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਬਿਲਡ ਲੋੜੀਂਦੀ ਹੈ।

## 2. ਵਿਕਲਪ A – ਨੇਟਿਵ Python (ਸਭ ਤੋਂ ਤੇਜ਼)

### ਕਦਮ 1 ਇਸ ਰਿਪੋ ਨੂੰ ਕਲੋਨ ਕਰੋ

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ਕਦਮ 2 ਵਰਚੁਅਲ ਵਾਤਾਵਰਨ ਬਣਾਓ ਅਤੇ ਸਰਗਰਮ ਕਰੋ

ਪਹਿਲਾਂ, ਇਹ ਚਲਾਓ `python --version` ਤਾਂ ਜੋ ਪਤਾ ਲੱਗੇ ਕਿ ਤੁਹਾਡਾ ਟਰਮੀਨਲ ਕਿਹੜਾ ਇੰਟਰਪ੍ਰੀਟਰ ਵਰਤਦਾ ਹੈ।
ਜੇ ਤੁਸੀਂ ਮੌਜੂਦਾ ਵਾਤਾਵਰਨ ਨੂੰ ਅੱਪਗ੍ਰੇਡ ਕਰ ਰਹੇ ਹੋ, ਤਾਂ ਪੁਰਾਣੇ ਵਾਤਾਵਰਨ ਦੀ ਨਕਲ ਕਰਨ ਦੀ ਬਜਾਏ
ਨਵੀਂ Python ਇੰਸਟਾਲੇਸ਼ਨ ਨਾਲ ਨਵਾਂ ਵਾਤਾਵਰਨ ਬਣਾਓ। ਵਰਚੁਅਲ ਵਾਤਾਵਰਨ
ਇਸ ਕੋਰਸ ਦੇ ਪੈਕੇਜਾਂ ਨੂੰ ਹੋਰ ਪ੍ਰੋਜੈਕਟਾਂ ਤੋਂ ਵੱਖ ਰੱਖਦਾ ਹੈ।

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ ਹੁਣ ਪ੍ਰੌਂਪਟ ਦੀ ਸ਼ੁਰੂਆਤ (.venv)ਨਾਲ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ—ਇਸਦਾ ਮਤਲਬ ਹੈ ਕਿ ਤੁਸੀਂ ਵਾਤਾਵਰਨ ਦੇ ਅੰਦਰ ਹੋ।

### ਕਦਮ 3 ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ

```bash
python -m pip install -r requirements.txt
python -m pip check
```

ਜੇ ਕਿਸੇ ਪਾਠ ਦੀ ਆਪਣੀ `requirements.txt`ਫ਼ਾਈਲ ਹੈ, ਤਾਂ ਉਸ ਪਾਠ ਲਈ ਵੱਖਰਾ ਵਰਚੁਅਲ ਵਾਤਾਵਰਨ ਬਣਾਓ
ਅਤੇ ਇਸਦੀ ਬਜਾਏ ਉਹ ਫ਼ਾਈਲ ਇੰਸਟਾਲ ਕਰੋ। ਇਸ ਨਾਲ ਇਸਦੇ SDK ਵਰਜਨ ਇਕੱਠੇ ਰਹਿੰਦੇ ਹਨ;
ਉਦਾਹਰਨ ਲਈ, ਪਾਠ 17 ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਪਿੰਨ ਕੀਤਾ Agent Framework ਸਟੈਕ ਵਰਤਦਾ ਹੈ।

API ਕੁੰਜੀਆਂ ਬਾਰੇ [ਭਾਗ 3 'ਤੇ ਜਾਓ](#3-add-your-api-keys)

## 2. ਵਿਕਲਪ B – VS Code Dev Container (Docker)

ਅਸੀਂ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਅਤੇ ਕੋਰਸ ਨੂੰ ਇੱਕ [ਵਿਕਾਸ ਕੰਟੇਨਰ](https://containers.dev?WT.mc_id=academic-105485-koreyst) ਨਾਲ ਸੈੱਟ ਕੀਤਾ ਹੈ, ਜੋ Universal ਇਮੇਜ ਦੇ .NET, Node.js ਅਤੇ Java ਟੂਲ ਰੱਖਦਾ ਹੈ ਅਤੇ Python 3.14.11 ਚੁਣਦਾ ਹੈ। ਸੰਰਚਨਾ ਇੱਥੇ ਹੈ `.devcontainer/devcontainer.json`। ਨੋਟਬੁੱਕ ਖੋਲ੍ਹਦੇ ਸਮੇਂ, **Python (GenAI ਕੋਰਸ)** ਕਰਨਲ ਚੁਣੋ।

>**ਇਹ ਕਿਉਂ ਚੁਣੀਏ?**
>Codespaces ਵਰਗਾ ਹੀ ਵਾਤਾਵਰਨ; ਨਿਰਭਰਤਾਵਾਂ ਵਿੱਚ ਕੋਈ ਅਣਚਾਹੀ ਤਬਦੀਲੀ ਨਹੀਂ।

### ਕਦਮ 0 ਵਾਧੂ ਚੀਜ਼ਾਂ ਇੰਸਟਾਲ ਕਰੋ

Docker Desktop – ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ```docker --version``` ਕੰਮ ਕਰਦਾ ਹੈ।
VS Code Remote – Containers ਐਕਸਟੈਂਸ਼ਨ (ID: ms-vscode-remote.remote-containers).

### ਕਦਮ 1 VS Code ਵਿੱਚ ਰਿਪੋ ਖੋਲ੍ਹੋ

File ▸ Open Folder… → generative-ai-for-beginners

VS Code .devcontainer ਨੂੰ ਪਛਾਣ ਲੈਂਦਾ ਹੈ/ ਅਤੇ ਇੱਕ ਪ੍ਰੌਂਪਟ ਦਿਖਾਉਂਦਾ ਹੈ।

### ਕਦਮ 2 ਕੰਟੇਨਰ ਵਿੱਚ ਮੁੜ ਖੋਲ੍ਹੋ

“Reopen in Container” 'ਤੇ ਕਲਿੱਕ ਕਰੋ। ਪਹਿਲੀ ਬਿਲਡ ਵਿੱਚ Python ਅਤੇ ਕੋਰਸ ਦੇ ਪੈਕੇਜ ਇੰਸਟਾਲ ਹੋਣ ਦੌਰਾਨ ਕਈ ਮਿੰਟ ਲੱਗ ਸਕਦੇ ਹਨ।
ਜਦੋਂ ਟਰਮੀਨਲ ਪ੍ਰੌਂਪਟ ਦਿਖਾਈ ਦੇਵੇ, ਤਾਂ ਤੁਸੀਂ ਕੰਟੇਨਰ ਦੇ ਅੰਦਰ ਹੋ।

## 2. ਵਿਕਲਪ C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ਇੰਸਟਾਲ ਕਰਨ ਲਈ ਇੱਕ ਹਲਕਾ ਇੰਸਟਾਲਰ [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)ਅਤੇ Python ਦੇ ਨਾਲ ਕੁਝ ਪੈਕੇਜ ਵੀ ਇੰਸਟਾਲ ਕਰਦਾ ਹੈ।
Conda ਖ਼ੁਦ ਇੱਕ ਪੈਕੇਜ ਮੈਨੇਜਰ ਹੈ, ਜੋ ਵੱਖ-ਵੱਖ Python ਵਰਚੁਅਲ ਵਾਤਾਵਰਨਾਂ [**ਅਤੇ ਪੈਕੇਜਾਂ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ਵਿਚਕਾਰ ਸੈੱਟਅੱਪ ਅਤੇ ਬਦਲਾਅ ਕਰਨਾ ਆਸਾਨ ਬਣਾਉਂਦਾ ਹੈ। ਇਹ ਉਹ ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰਨ ਲਈ ਵੀ ਕੰਮ ਆਉਂਦਾ ਹੈ ਜੋ ਇੱਥੇ ਉਪਲਬਧ ਨਹੀਂ ਹਨ `pip`.

### ਕਦਮ 0 Miniconda ਇੰਸਟਾਲ ਕਰੋ

ਇਸ ਦੀ ਪਾਲਣਾ ਕਰੋ [MiniConda ਇੰਸਟਾਲੇਸ਼ਨ ਗਾਈਡ](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ਤਾਂ ਜੋ ਇਸਨੂੰ ਸੈੱਟ ਕੀਤਾ ਜਾ ਸਕੇ।

```bash
conda --version
```

### ਕਦਮ 1 ਵਰਚੁਅਲ ਵਾਤਾਵਰਨ ਬਣਾਓ

ਦਿੱਤੀ ਹੋਈ `.devcontainer/environment.yml` ਫ਼ਾਈਲ ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ ਵਰਤੋ।

### ਕਦਮ 2 ਆਪਣੀ ਵਾਤਾਵਰਨ ਫ਼ਾਈਲ ਭਰੋ

ਇਹ ਫ਼ਾਈਲ Conda ਦੇ `defaults`
ਚੈਨਲ ਵਿੱਚ ਉਪਲਬਧ Python 3.14 ਦਾ ਨਵੀਨਤਮ ਪੈਚ ਚੁਣਦੀ ਹੈ। Conda ਪੈਕੇਜ Python.org ਰਿਲੀਜ਼ ਤੋਂ ਬਾਅਦ ਆ ਸਕਦੇ ਹਨ; ਜੇ ਤੁਹਾਨੂੰ ਤੁਰੰਤ ਬਿਲਕੁਲ Python 3.14.11 ਇੰਟਰਪ੍ਰੀਟਰ ਚਾਹੀਦਾ ਹੈ, ਤਾਂ ਵਿਕਲਪ A ਵਰਤੋ।
ਜੇ ਤੁਹਾਨੂੰ ਤੁਰੰਤ ਬਿਲਕੁਲ Python 3.14.11 ਇੰਟਰਪ੍ਰੀਟਰ ਚਾਹੀਦਾ ਹੈ, ਤਾਂ ਵਿਕਲਪ A ਵਰਤੋ।

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### ਕਦਮ 3 ਆਪਣਾ Conda ਵਾਤਾਵਰਨ ਬਣਾਓ

ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ ਆਪਣੀ ਕਮਾਂਡ ਲਾਈਨ/ਟਰਮੀਨਲ

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

ਜੇ ਕੋਈ ਸਮੱਸਿਆ ਆਵੇ ਤਾਂ [Conda ਵਾਤਾਵਰਨ ਗਾਈਡ](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ਵੇਖੋ।

## 2 ਵਿਕਲਪ D – ਕਲਾਸਿਕ Jupyter / Jupyter Lab (ਤੁਹਾਡੇ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ)

> **ਇਹ ਕਿਸ ਲਈ ਹੈ?**  
> ਉਹ ਹਰ ਕੋਈ ਜਿਸਨੂੰ ਕਲਾਸਿਕ Jupyter ਇੰਟਰਫ਼ੇਸ ਪਸੰਦ ਹੈ ਜਾਂ ਜੋ VS Code ਤੋਂ ਬਿਨਾਂ ਨੋਟਬੁੱਕ ਚਲਾਉਣਾ ਚਾਹੁੰਦਾ ਹੈ।  

### ਕਦਮ 1 ਯਕੀਨੀ ਬਣਾਓ ਕਿ Jupyter ਇੰਸਟਾਲ ਹੈ

Jupyter ਨੂੰ ਲੋਕਲ ਤੌਰ 'ਤੇ ਸ਼ੁਰੂ ਕਰਨ ਲਈ, ਟਰਮੀਨਲ/ਕਮਾਂਡ ਲਾਈਨ 'ਤੇ ਜਾਓ, ਕੋਰਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਪਹੁੰਚੋ ਅਤੇ ਇਹ ਚਲਾਓ:

```bash
jupyter notebook
```

ਜਾਂ

```bash
jupyterhub
```

ਇਸ ਨਾਲ ਇੱਕ Jupyter ਇੰਸਟੈਂਸ ਸ਼ੁਰੂ ਹੋਵੇਗਾ ਅਤੇ ਇਸ ਤੱਕ ਪਹੁੰਚਣ ਲਈ URL ਕਮਾਂਡ ਲਾਈਨ ਵਿੰਡੋ ਵਿੱਚ ਦਿਖਾਇਆ ਜਾਵੇਗਾ।

URL ਖੋਲ੍ਹਣ ਤੋਂ ਬਾਅਦ, ਤੁਹਾਨੂੰ ਕੋਰਸ ਦੀ ਰੂਪਰੇਖਾ ਦਿਖਾਈ ਦੇਣੀ ਚਾਹੀਦੀ ਹੈ ਅਤੇ ਤੁਸੀਂ ਕਿਸੇ ਵੀ `*.ipynb` ਫ਼ਾਈਲ 'ਤੇ ਜਾ ਸਕੋਗੇ। ਉਦਾਹਰਨ ਲਈ, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. ਆਪਣੀਆਂ API ਕੁੰਜੀਆਂ ਸ਼ਾਮਲ ਕਰੋ

ਕਿਸੇ ਵੀ ਕਿਸਮ ਦੀ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਉਂਦੇ ਸਮੇਂ ਆਪਣੀਆਂ API ਕੁੰਜੀਆਂ ਨੂੰ ਸੁਰੱਖਿਅਤ ਰੱਖਣਾ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਅਸੀਂ ਸਿਫ਼ਾਰਸ਼ ਕਰਦੇ ਹਾਂ ਕਿ API ਕੁੰਜੀਆਂ ਸਿੱਧੀਆਂ ਆਪਣੇ ਕੋਡ ਵਿੱਚ ਨਾ ਰੱਖੋ। ਇਹ ਵੇਰਵੇ ਕਿਸੇ ਜਨਤਕ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਕਮਿਟ ਕਰਨ ਨਾਲ ਸੁਰੱਖਿਆ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਕਿਸੇ ਗਲਤ ਇਰਾਦੇ ਵਾਲੇ ਵਿਅਕਤੀ ਵੱਲੋਂ ਵਰਤੋਂ ਹੋਣ 'ਤੇ ਅਣਚਾਹੇ ਖ਼ਰਚੇ ਵੀ ਹੋ ਸਕਦੇ ਹਨ।
ਇੱਥੇ ਬਣਾਉਣ ਬਾਰੇ ਕਦਮ-ਦਰ-ਕਦਮ ਗਾਈਡ ਹੈ `.env` Python ਲਈ ਫ਼ਾਈਲ ਅਤੇ ਆਪਣੇ Microsoft Foundry Models ਪ੍ਰਮਾਣ-ਪੱਤਰ ਸ਼ਾਮਲ ਕਰਨ ਬਾਰੇ:

> **ਨੋਟ:** ਇਹ ਭਾਗ ਕੁੰਜੀ-ਆਧਾਰਿਤ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ਉਦਾਹਰਨਾਂ ਸੰਰਚਿਤ ਕਰਦਾ ਹੈ। ਜੇ ਤੁਹਾਡਾ ਰਿਸੋਰਸ API ਕੁੰਜੀਆਂ ਬੰਦ ਕਰਦਾ ਹੈ, ਤਾਂ ਸਿਰਫ਼ ਕੋਰਸ ਲਈ ਕੁੰਜੀਆਂ ਚਾਲੂ ਨਾ ਕਰੋ: ਇਸਦੀ ਬਜਾਏ [ਬਿਨਾਂ ਕੁੰਜੀ ਵਾਲਾ ਪਾਠ 06 ਸੈੱਟਅੱਪ](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) ਜਾਂ [ਪਾਠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)ਵਰਤੋ। Foundry Local ਨੂੰ ਕਲਾਊਡ ਕੁੰਜੀ ਦੀ ਲੋੜ ਨਹੀਂ, ਪਰ ਸ਼ੁਰੂਆਤੀ ਮਾਡਲ/ਰਨਟਾਈਮ ਡਾਊਨਲੋਡਾਂ ਲਈ ਨੈੱਟਵਰਕ ਕਨੈਕਸ਼ਨ ਲੋੜੀਂਦਾ ਹੈ ਅਤੇ ਇਸਦੀ ਪ੍ਰੀਵਿਊ ਸਹਾਇਤਾ ਦੀ ਮਿਆਦ ਦੀ ਹਾਲੇ ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੋਈ।

1. **ਆਪਣੀ ਪ੍ਰੋਜੈਕਟ ਡਾਇਰੈਕਟਰੀ 'ਤੇ ਜਾਓ**: ਆਪਣਾ ਟਰਮੀਨਲ ਜਾਂ ਕਮਾਂਡ ਪ੍ਰੌਂਪਟ ਖੋਲ੍ਹੋ ਅਤੇ ਆਪਣੇ ਪ੍ਰੋਜੈਕਟ ਦੀ ਰੂਟ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਜਾਓ, ਜਿੱਥੇ ਤੁਸੀਂ `.env` ਫ਼ਾਈਲ ਬਣਾਉਣਾ ਚਾਹੁੰਦੇ ਹੋ।

   ```bash
   cd path/to/your/project
   ```

2. **ਬਣਾਓ `.env` ਫ਼ਾਈਲ**: ਆਪਣੇ ਪਸੰਦੀਦਾ ਟੈਕਸਟ ਐਡੀਟਰ ਨਾਲ `.env`ਨਾਂ ਦੀ ਨਵੀਂ ਫ਼ਾਈਲ ਬਣਾਓ। ਜੇ ਤੁਸੀਂ ਕਮਾਂਡ ਲਾਈਨ ਵਰਤ ਰਹੇ ਹੋ, ਤਾਂ ਤੁਸੀਂ ਵਰਤ ਸਕਦੇ ਹੋ `touch` (Unix-ਆਧਾਰਿਤ ਸਿਸਟਮਾਂ 'ਤੇ) ਜਾਂ `echo` (Windows 'ਤੇ):

   Unix-ਆਧਾਰਿਤ ਸਿਸਟਮ:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ਸੋਧੋ `.env` ਫ਼ਾਈਲ**: ਖੋਲ੍ਹੋ `.env` ਫ਼ਾਈਲ ਨੂੰ ਟੈਕਸਟ ਐਡੀਟਰ ਵਿੱਚ (ਜਿਵੇਂ VS Code, Notepad++ ਜਾਂ ਕੋਈ ਹੋਰ ਐਡੀਟਰ)। ਫ਼ਾਈਲ ਵਿੱਚ ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਲਾਈਨਾਂ ਸ਼ਾਮਲ ਕਰੋ ਅਤੇ ਥਾਂ-ਧਾਰਕਾਂ ਦੀ ਜਗ੍ਹਾ ਆਪਣੇ ਅਸਲ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਐਂਡਪੌਇੰਟ ਅਤੇ API ਕੁੰਜੀ ਪਾਓ:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ਫ਼ਾਈਲ ਸੰਭਾਲੋ**: ਤਬਦੀਲੀਆਂ ਸੰਭਾਲੋ ਅਤੇ ਟੈਕਸਟ ਐਡੀਟਰ ਬੰਦ ਕਰੋ।

5. **ਇੰਸਟਾਲ ਕਰੋ `python-dotenv`**: ਜੇ ਤੁਸੀਂ ਪਹਿਲਾਂ ਹੀ ਨਹੀਂ ਕੀਤਾ, ਤਾਂ ਤੁਹਾਨੂੰ `python-dotenv` ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰਨਾ ਪਵੇਗਾ, ਤਾਂ ਜੋ ਵਾਤਾਵਰਨ ਵੇਰੀਏਬਲਾਂ ਨੂੰ `.env` ਫ਼ਾਈਲ ਤੋਂ ਆਪਣੀ Python ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਲੋਡ ਕੀਤਾ ਜਾ ਸਕੇ। ਤੁਸੀਂ ਇਸਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਇੰਸਟਾਲ ਕਰ ਸਕਦੇ ਹੋ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **ਆਪਣੀ Python ਸਕ੍ਰਿਪਟ ਵਿੱਚ ਵਾਤਾਵਰਨ ਵੇਰੀਏਬਲ ਲੋਡ ਕਰੋ**: ਆਪਣੀ Python ਸਕ੍ਰਿਪਟ ਵਿੱਚ, `python-dotenv` ਪੈਕੇਜ ਨਾਲ ਵਾਤਾਵਰਨ ਵੇਰੀਏਬਲ `.env` ਫ਼ਾਈਲ ਤੋਂ ਲੋਡ ਕਰੋ:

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

ਬੱਸ, ਹੋ ਗਿਆ! ਤੁਸੀਂ ਸਫ਼ਲਤਾਪੂਰਵਕ `.env` ਫ਼ਾਈਲ ਬਣਾਈ, ਆਪਣੇ Microsoft Foundry Models ਪ੍ਰਮਾਣ-ਪੱਤਰ ਸ਼ਾਮਲ ਕੀਤੇ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਆਪਣੀ Python ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਲੋਡ ਕੀਤਾ।

🔐 .env ਨੂੰ ਕਦੇ ਵੀ ਕਮਿਟ ਨਾ ਕਰੋ—ਇਹ ਪਹਿਲਾਂ ਹੀ .gitignore ਵਿੱਚ ਹੈ।
ਪ੍ਰਦਾਤਾਵਾਂ ਲਈ ਪੂਰੀਆਂ ਹਦਾਇਤਾਂ ਇੱਥੇ ਹਨ [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. ਅੱਗੇ ਕੀ?

| ਮੈਂ ਚਾਹੁੰਦਾ/ਚਾਹੁੰਦੀ ਹਾਂ…          | ਇੱਥੇ ਜਾਓ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ਪਾਠ 1 ਸ਼ੁਰੂ ਕਰੋ      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ਇੱਕ LLM ਪ੍ਰਦਾਤਾ ਸੈੱਟਅੱਪ ਕਰੋ | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| ਹੋਰ ਸਿੱਖਣ ਵਾਲਿਆਂ ਨੂੰ ਮਿਲੋ | [ਸਾਡੇ Discord ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਵੋ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

| ਲੱਛਣ                                   | ਹੱਲ                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python ਨੂੰ PATH ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ ਜਾਂ ਇੰਸਟਾਲੇਸ਼ਨ ਤੋਂ ਬਾਅਦ ਟਰਮੀਨਲ ਮੁੜ ਖੋਲ੍ਹੋ            |
| `pip` wheels ਬਿਲਡ ਨਹੀਂ ਕਰ ਸਕਦਾ (Windows)       | `pip install --upgrade pip setuptools wheel` ਫਿਰ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ।        |
| `ModuleNotFoundError: dotenv`             | ਚਲਾਓ `pip install -r requirements.txt` (ਵਾਤਾਵਰਨ ਇੰਸਟਾਲ ਨਹੀਂ ਹੋਇਆ).   |
| Docker ਬਿਲਡ ਅਸਫ਼ਲ *ਥਾਂ ਬਾਕੀ ਨਹੀਂ*        | Docker Desktop ▸ *ਸੈਟਿੰਗਾਂ* ▸ *ਸਰੋਤ* → ਡਿਸਕ ਦਾ ਆਕਾਰ ਵਧਾਓ। |
| VS Code ਮੁੜ ਖੋਲ੍ਹਣ ਲਈ ਵਾਰ-ਵਾਰ ਕਹਿੰਦਾ ਹੈ         | ਹੋ ਸਕਦਾ ਹੈ ਦੋਵੇਂ ਵਿਕਲਪ ਸਰਗਰਮ ਹੋਣ; ਇੱਕ ਚੁਣੋ (venv **ਜਾਂ** ਕੰਟੇਨਰ)|
| OpenAI 401 / 429 ਗਲਤੀਆਂ                   | ਜਾਂਚੋ `OPENAI_API_KEY` ਮੁੱਲ / ਬੇਨਤੀ ਦੀ ਦਰ ਦੀਆਂ ਸੀਮਾਵਾਂ।             |
| Conda ਨੂੰ ਮੰਗਿਆ ਗਿਆ Python ਨਹੀਂ ਲੱਭਦਾ    | ਚੁਣੇ ਹੋਏ ਚੈਨਲ ਵਿੱਚ ਉਪਲਬਧ ਵਰਜਨਾਂ ਦੀ ਜਾਂਚ ਕਰੋ, ਜਾਂ Python.org ਰਿਲੀਜ਼ ਲਈ ਵਿਕਲਪ A ਵਰਤੋ। |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->