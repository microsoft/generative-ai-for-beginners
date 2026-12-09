# ਸਥਾਨਕ ਸੈੱਟਅੱਪ 🖥️

**ਜੇ ਤੁਸੀਂ ਸਭ ਕੁਝ ਆਪਣੇ ਲੈਪਟਾਪ 'ਤੇ ਚਲਾਉਣਾ ਪਸੰਦ ਕਰਦੇ ਹੋ ਤਾਂ ਇਹ ਗਾਈਡ ਵਰਤੋ।**   
ਤੁਹਾਡੇ ਕੋਲ ਦੋ ਰਾਹ ਹਨ: **(A) ਨੈਟਿਵ ਪਾਈਥਨ + ਵਰਚੁਅਲ-ਇਨਵਾਇਰਨਮੈਂਟ** ਜਾਂ **(B) VS ਕੋਡ ਡੈਵ ਕੰਟੇਨਰ ਨਾਲ ਡੌਕਰ**।  
ਜੋ ਵੀ ਅਸਾਨ ਲਗੇ ਉਹ ਚੁਣੋ—ਦੋਹਾਂ ਦੇ ਰਾਹ ਇੱਕੋ ਹੀ ਪਾਠਾਂ ਤੱਕ ਲੈ ਜਾਂਦੇ ਹਨ।

## 1.  ਜਰੂਰੀਆਂ

| ਟੂਲ               | ਵਰਜਨ / ਨੋਟਸ                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (ਇੱਥੋਂ ਪ੍ਰਾਪਤ ਕਰੋ <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) ਪਾਠ 6–9 ਅਤੇ 11 ਦੇ TypeScript ਨਮੂਨਿਆਂ ਲਈ |
| **Git**            | ਨਵੀਨਤਮ (Xcode ਨਾਲ ਆਉਂਦਾ ਹੈ / Git for Windows / Linux ਪੈਕੇਜ ਮੈਨੇਜਰ)                   |
| **VS Code**        | ਵਿਕਲਪਿਕ ਪਰ ਸਿਫ਼ਾਰਸ਼ੀ <https://code.visualstudio.com>                             |
| **Docker Desktop** | *ਸਿਰਫ਼* Option B ਲਈ। ਮੁਫ਼ਤ ਇੰਸਟਾਲ: <https://docs.docker.com/desktop/>                |

> 💡 **ਟਿਪ** – ਟਰਮੀਨਲ ਵਿੱਚ ਟੂਲਾਂ ਦੀ ਜਾਂਚ ਕਰੋ:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript ਦੇ ਨਮੂਨਿਆਂ ਲਈ, ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ `node --version` ਵੇਖੋ। ਹਰੇਕ ਨਮੂਨਾ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ, `npm ci`, `npm run build`, ਅਤੇ `npm start` ਚਲਾਓ। ਸ਼ਾਮਲ TypeScript 5 ਕੰਪਾਈਲਰ ਨੂੰ ਹੀ ਰੱਖੋ: ਨਮੂਨੇ `ts-node` ਵਰਤਦੇ ਹਨ, ਜਿਸ ਲਈ ਅਜਿਹੀ ਕੰਪਾਈਲਰ API ਦੀ ਲੋੜ ਹੈ ਜੋ TypeScript 7 ਮੁਹੱਈਆ ਨਹੀਂ ਕਰਦਾ।

## 2.  ਵਿਕਲਪ A – ਨੈਟਿਵ ਪਾਈਥਨ (ਸਭ ਤੋਂ ਤੇਜ਼)

### ਕਦਮ 1  ਇਸ ਰਿਪੋ ਨੂੰ ਕਲੋਨ ਕਰੋ

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ਕਦਮ 2 ਵਰਚੁਅਲ ਇਨਵਾਇਰਨਮੈਂਟ ਬਣਾਓ ਅਤੇ ਸક્રਿਯ ਕਰੋ

```bash
python -m venv .venv          # ਇੱਕ ਬਣਾੋ
source .venv/bin/activate     # macOS / ਲਿਨਕਸ
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ ਪ੍ਰਾਂਪਟ ਹੁਣ (.venv) ਨਾਲ ਸ਼ੁਰੂ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ—ਇਸਦਾ ਮਤਲਬ ਹੈ ਤੁਸੀਂ ਇਨਵਾਇਰਨਮੈਂਟ ਦੇ ਅੰਦਰ ਹੋ।

### ਕਦਮ 3 ਡਿਪੈਂਡੈਂਸੀਜ਼ ਇੰਸਟਾਲ ਕਰੋ

```bash
pip install -r requirements.txt
```

[API ਕੀਜ਼](#3-ਆਪਣੀਆਂ-api-ਕੀਜ਼-ਜੋੜੋ) ਵੱਲ ਸਿੱਧਾ ਭਾਗ 3 'ਤੇ ਜਾਓ

## 2. ਵਿਕਲਪ B – VS ਕੋਡ ਡੈਵ ਕੰਟੇਨਰ (ਡੌਕਰ)

ਅਸੀਂ ਇਸ ਰਿਪੋ ਅਤੇ ਕੋਰਸ ਨੂੰ ਇੱਕ [ਡੈਵਲਪਮੈਂਟ ਕੰਟੇਨਰ](https://containers.dev?WT.mc_id=academic-105485-koreyst) ਨਾਲ ਸੈੱਟਅੱਪ ਕੀਤਾ ਹੈ, ਜਿਹੜਾ ਯੂਨੀਵਰਸਲ ਰੰਟਾਈਮ ਰੱਖਦਾ ਹੈ ਜੋ ਪਾਈਥਨ3, .NET, ਨੋਡ.ਜੇਐਸ ਅਤੇ ਜਾਵਾ ਵਿਕਾਸ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ। ਸੰਬੰਧਿਤ ਕਨਫਿਗਰੇਸ਼ਨ `devcontainer.json` ਫਾਇਲ ਵਿੱਚ ਪਰਿਭਾਸ਼ਿਤ ਹੈ ਜੋ ਕਿ ਇਸ ਰਿਪੋ ਦੇ ਰੂਟ `.devcontainer/` ਫੋਲਡਰ 'ਚ ਹੈ।

>**ਇਹ ਕਿਉਂ ਚੁਣੀਏ?**
>ਕੋਡਸਪੇਸز ਦੇ ਬਰਾਬਰ ਦਾ ਵਾਤਾਵਰਣ; ਕੋਈ ਡਿਪੈਂਡੈਂਸੀ ਡ੍ਰਿਫਟ ਨਹੀਂ।

### ਕਦਮ 0 ਐਕਸਟਰਾ ਇੰਸਟਾਲ ਕਰੋ

ਡੌਕਰ ਡੈਸਕਟਾਪ – ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ```docker --version``` ਚੱਲਦਾ ਹੈ।
VS ਕੋਡ ਰਿਮੋਟ – ਕੰਟੇਨਰਜ਼ ਐਕਸਟੇੰਸ਼ਨ (ID: ms-vscode-remote.remote-containers)।

### ਕਦਮ 1 ਰਿਪੋ VS ਕੋਡ ਵਿੱਚ ਖੋਲ੍ਹੋ

ਫਾਇਲ ▸ ਫੋਲਡਰ ਖੋਲ੍ਹੋ… → generative-ai-for-beginners

VS ਕੋਡ `.devcontainer/` ਦਾ ਪਤਾ ਲਗਾਉਂਦਾ ਹੈ ਅਤੇ ਪ੍ਰਾਂਪਟ ਦਿਖਾਉਂਦਾ ਹੈ।

### ਕਦਮ 2 ਕੰਟੇਨਰ ਵਿੱਚ ਮੁੜ ਖੋਲ੍ਹੋ

"Reopen in Container" 'ਤੇ ਕਲਿੱਕ ਕਰੋ। ਡੌਕਰ ਇਮੇਜ਼ ਬਣਾਉਂਦਾ ਹੈ (ਲਗਭਗ 3 ਮਿੰਟ ਪਹਿਲੀ ਵਾਰੀ)।
ਜਦੋ ਟਰਮੀਨਲ ਪ੍ਰਾਂਪਟ ਰਹਿੰਦਾ ਹੈ, ਤੁਹਾਨੂੰ ਕੰਟੇਨਰ ਦੇ ਅੰਦਰ ਹੋ।

## 2.  ਵਿਕਲਪ C – ਮਿਨੀਕੋੰਡਾ

[ਮਿਨੀਕੋੰਡਾ](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ਇੱਕ ਹਲਕਾ ਭਾਰ ਇੰਸਟਾਲਰ ਹੈ ਜਿਸ ਨਾਲ [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), ਪਾਈਥਨ ਅਤੇ ਕੁਝ ਪੈਕੇਜਜ਼ ਇੰਸਟਾਲ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।
Conda ਆਪਣੇ ਆਪ ਵਿੱਚ ਇੱਕ ਪੈਕੇਜ ਮੈਨੇਜਰ ਹੈ, ਜੋ ਵੱਖ-ਵੱਖ ਪਾਈਥਨ [**ਵਰਚੁਅਲ ਇਨਵਾਇਰਨਮੈਂਟਸ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ਅਤੇ ਪੈਕੇਜਜ਼ ਦੇ ਵਿੱਚ ਸੈੱਟਅੱਪ ਅਤੇ ਬਦਲਣਾ ਆਸਾਨ ਬਣਾਉਂਦਾ ਹੈ। ਇਹ ਉਨ੍ਹਾਂ ਪੈਕੇਜਾਂ ਲਈ ਵੀ ਲਾਭਦਾਇਕ ਹੈ ਜੋ `pip` ਰਾਹੀਂ ਉਪਲਬਧ ਨਹੀਂ ਹਨ।

### ਕਦਮ 0  ਮਿਨੀਕੋੰਡਾ ਇੰਸਟਾਲ ਕਰੋ

ਮਿਨੀਕੋੰਡਾ ਸੈੱਟਅੱਪ ਕਰਨ ਲਈ [MiniConda ਇੰਸਟਾਲੇਸ਼ਨ ਗਾਈਡ](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ਦਾ ਪਾਲਣ ਕਰੋ।

```bash
conda --version
```

### ਕਦਮ 1 ਇੱਕ ਨਵਾਂ ਵਾਤਾਵਰਣ ਬਣਾਓ

ਇੱਕ ਨਵੀਂ ਵਾਤਾਵਰਣ ਫਾਇਲ ਬਣਾਓ (*environment.yml*). ਜੇ ਤੁਸੀਂ ਕੋਡਸਪੇਸ ਦੇ ਨਾਲ ਅਗੇ ਵਧ ਰਹੇ ਹੋ, ਤਾਂ ਇਸਨੂੰ `.devcontainer` ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਬਣਾਓ, ਜਿਵੇਂ `.devcontainer/environment.yml`।

### ਕਦਮ 2 ਆਪਣੀ ਵਾਤਾਵਰਣ ਫਾਇਲ ਨੂੰ ਭਰੋ

ਹੇਠਾਂ ਦਿੱਤਾ ਟੁਕੜਾ ਆਪਣੀ `environment.yml` ਵਿੱਚ ਸ਼ਾਮਿਲ ਕਰੋ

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

### ਕਦਮ 3 ਆਪਣਾ ਕੋੰਡਾ ਵਾਤਾਵਰਣ ਬਣਾਓ

ਹੇਠਾਂ ਦਿੱਤੇ ਕਮਾਂਡਾਂ ਆਪਣੇ ਕਮਾਂਡ ਲਾਈਨ/ਟਰਮੀਨਲ ਵਿੱਚ ਚਲਾਓ

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer ਉਪ-ਪਥ ਸਿਰਫ਼ Codespace ਸੈਟਅੱਪ ਲਈ ਲਾਗੂ ਹੁੰਦਾ ਹੈ
conda activate ai4beg
```

ਜੇ ਕੋਈ ਸਮੱਸਿਆ ਆਵੇ ਤਾਂ [Conda ਵਾਤਾਵਰਣ ਗਾਈਡ](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ਨੂੰ ਵੇਖੋ।

## 2  ਵਿਕਲਪ D – ਕਲਾਸਿਕ ਜੂਪੀਟਰ / ਜੂਪੀਟਰ ਲੈਬ (ਆਪਣੇ ਬਰਾਊਜ਼ਰ ਵਿੱਚ)

> **ਇਹ ਕਿਸ ਲਈ ਹੈ?**  
> ਜੋ ਕੋਈ ਵੀ ਕਲਾਸਿਕ ਜੂਪੀਟਰ ਇੰਟਰਫੇਸ ਨੂੰ ਪਸੰਦ ਕਰਦਾ ਹੈ ਜਾਂ ਬਿਨਾ VS ਕੋਡ ਦੇ ਨੋਟਬੁੱਕ ਚਲਾਉਣਾ ਚਾਹੁੰਦਾ ਹੈ।  

### ਕਦਮ 1  ਨਿਸ਼ਚਿਤ ਕਰੋ ਕਿ ਜੂਪੀਟਰ ਇੰਸਟਾਲ ਹੈ

ਜੂਪੀਟਰ ਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਉਣ ਲਈ, ਟਰਮੀਨਲ/ਕਮਾਂਡ ਲਾਈਨ ਵਿੱਚ ਜਾਓ, ਕੋਰਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਜਾਓ ਅਤੇ ਐਗਜ਼ੈਕਿਊਟ ਕਰੋ:

```bash
jupyter notebook
```

ਜਾਂ

```bash
jupyterhub
```

ਇਸ ਨਾਲ ਜੂਪੀਟਰ ਇੰਸਟੈਂਸ ਸ਼ੁਰੂ ਹੋਵੇਗਾ ਅਤੇ ਇਸ ਵਿਚਲੋਂ ਐਕਸੈਸ ਕਰਨ ਵਾਲਾ URL ਕਮਾਂਡ ਲਾਈਨ ਵਿਂਡੋ ਵਿੱਚ ਦਿਖਾਇਆ ਜਾਵੇਗਾ।

ਜਦੋਂ ਤੁਸੀਂ URL ਤੱਕ ਪਹੁੰਚੋਗੇ, ਤਾਂ ਤੁਹਾਨੂੰ ਕੋਰਸ ਦਾ ਢਾਂਚਾ ਦੇਖਾਈ ਦੇਵੇਗਾ ਅਤੇ ਕਿਸੇ ਵੀ `*.ipynb` ਫਾਇਲ ਵੱਲ ਜਾ ਸਕੋਗੇ। ਉਦਾਹਰਨ ਵਜੋਂ, `08-building-search-applications/python/oai-solution.ipynb`।

## 3. ਆਪਣੀਆਂ API ਕੀਜ਼ ਜੋੜੋ

ਆਪਣੀਆਂ API ਕੀਜ਼ ਨੂੰ ਸੁਰੱਖਿਅਤ ਰੱਖਣਾ ਕਿਸੇ ਵੀ ਕਿਸਮ ਦੀ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਉਂਦੇ ਸਮੇਂ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਅਸੀਂ ਸਿਫਾਰਸ਼ ਕਰਦੇ ਹਾਂ ਕਿ ਕੋਈ ਵੀ API ਕੀਜ਼ ਸਿੱਧਾ ਆਪਣੇ ਕੋਡ ਵਿੱਚ ਸਟੋਰ ਨਾ ਕਰੋ। ਜੇ ਇਹ ਵੇਰਵੇ ਕਿਸੇ ਪਬਲਿਕ ਰਿਪੋ ਵਿੱਚ ਦਾਖਲ ਹੋ ਜਾਣ, ਤਾਂ ਸੁਰੱਖਿਆ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਨੁਕਸਾਨਦਾਇਕ ਖਰਚ ਵਰਗੀਆਂ ਮੁਸ਼ਕਲਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ ਜੋ ਬੁਰੇ ਇਰਾਦੇ ਵਾਲੇ ਵਰਤੋਂਕਾਰ ਦਾ ਨਤੀਜਾ ਹੋ ਸਕਦੀਆਂ ਹਨ।
ਹੇਠਾਂ ਇੱਕ ਕਦਮ-ਬਾਈ-ਕਦਮ ਗਾਈਡ ਹੈ ਕਿ ਕਿਵੇਂ Python ਲਈ `.env` ਫਾਈਲ ਬਣਾਈਏ ਅਤੇ ਆਪਣੀਆਂ Microsoft Foundry Models ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼ ਸ਼ਾਮਲ ਕਰੋ:

> **ਨੋਟ:** ਇਹ ਗਾਈਡ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ। [ਪਾਠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ਲਈ Python 3.11+ ਦੀ ਲੋੜ ਹੈ ਅਤੇ ਮਾਡਲ API ਕੁੰਜੀਆਂ ਦੀ ਬਜਾਏ Microsoft Entra ID ਪ੍ਰਮਾਣੀਕਰਨ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ; ਇਸ ਦੇ ਪਾਠ-ਵਿਸ਼ੇਸ਼ ਸੈੱਟਅੱਪ ਦੀ ਪਾਲਣਾ ਕਰੋ। ਪੂਰੀ ਤਰ੍ਹਾਂ ਆਫ਼ਲਾਈਨ ਕੰਮ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ? [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ਵੇਖੋ।

1. **ਆਪਣੀ ਪ੍ਰੋਜੈਕਟ ਡਾਇਰੈਕਟਰੀ 'ਤੇ ਜਾਓ**: ਆਪਣਾ ਟਰਮੀਨਲ ਜਾਂ ਕਮਾਂਡ ਪ੍ਰੌਮਪਟ ਖੋਲ੍ਹੋ ਅਤੇ ਆਪਣੇ ਪ੍ਰੋਜੈਕਟ ਦੀ ਰੂਟ ਡਾਇਰੈਕਟਰੀ 'ਤੇ ਜਾਓ, ਜਿੱਥੇ ਤੁਸੀਂ `.env` ਫਾਈਲ ਬਣਾਉਣਾ ਚਾਹੁੰਦੇ ਹੋ।

   ```bash
   cd path/to/your/project
   ```

2. **`.env` ਫਾਈਲ ਬਣਾਓ**: ਇੱਕ ਨਵੀਂ ਫਾਈਲ ਬਣਾਉਣ ਲਈ ਆਪਣਾ ਪਸੰਦੀਦਾ ਟੈਕਸਟ ਐਡੀਟਰ ਵਰਤੋ, ਜਿਸਦਾ ਨਾਮ `.env` ਰੱਖੋ। ਜੇ ਤੁਸੀਂ ਕਮਾਂਡ ਲਾਈਨ ਵਰਤ ਰਹੇ ਹੋ, ਤਾਂ ਤੁਸੀਂ `touch` (Unix-ਆਧਾਰਿਤ ਸਿਸਟਮਾਂ 'ਤੇ) ਜਾਂ `echo` (Windows 'ਤੇ) ਵਰਤ ਸਕਦੇ ਹੋ:

   Unix-ਆਧਾਰਿਤ ਸਿਸਟਮ:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **`.env` ਫਾਈਲ ਸੰਪਾਦਿਤ ਕਰੋ**: `.env` ਫਾਈਲ ਨੂੰ ਟੈਕਸਟ ਐਡੀਟਰ (ਜਿਵੇਂ ਕਿ VS Code, Notepad++, ਜਾਂ ਕੋਈ ਹੋਰ ਐਡੀਟਰ) ਵਿੱਚ ਖੋਲ੍ਹੋ। ਫਾਈਲ ਵਿੱਚ ਹੇਠ ਲਿਖੀਆਂ ਲਾਈਨਾਂ ਸ਼ਾਮਲ ਕਰੋ ਅਤੇ ਪਲੇਸਹੋਲਡਰਾਂ ਦੀ ਥਾਂ ਆਪਣੇ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਦਾ ਅਸਲ ਐਂਡਪੁਆਇੰਟ ਅਤੇ API ਕੁੰਜੀ ਪਾਓ:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ਫਾਈਲ ਸੰਭਾਲੋ**: ਤਬਦੀਲੀਆਂ ਸੰਭਾਲੋ ਅਤੇ ਟੈਕਸਟ ਐਡੀਟਰ ਬੰਦ ਕਰੋ।

5. **`python-dotenv` ਇੰਸਟਾਲ ਕਰੋ**: ਜੇ ਤੁਸੀਂ ਪਹਿਲਾਂ ਹੀ ਇਹ ਨਹੀਂ ਕੀਤਾ, ਤਾਂ ਤੁਹਾਨੂੰ `python-dotenv` ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰਨਾ ਪਵੇਗਾ, ਤਾਂ ਜੋ `.env` ਫਾਈਲ ਤੋਂ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਨੂੰ ਆਪਣੀ Python ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਲੋਡ ਕੀਤਾ ਜਾ ਸਕੇ। ਤੁਸੀਂ ਇਸਨੂੰ `pip` ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਇੰਸਟਾਲ ਕਰ ਸਕਦੇ ਹੋ:

   ```bash
   pip install python-dotenv
   ```

6. **ਆਪਣੀ Python ਸਕ੍ਰਿਪਟ ਵਿੱਚ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਲੋਡ ਕਰੋ**: ਆਪਣੀ Python ਸਕ੍ਰਿਪਟ ਵਿੱਚ, `python-dotenv` ਪੈਕੇਜ ਦੀ ਵਰਤੋਂ ਕਰਕੇ `.env` ਫਾਈਲ ਤੋਂ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਲੋਡ ਕਰੋ:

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

ਹੋ ਗਿਆ! ਤੁਸੀਂ ਸਫਲਤਾਪੂਰਵਕ `.env` ਫਾਈਲ ਬਣਾਈ, ਆਪਣੀਆਂ Microsoft Foundry Models ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼ ਜੋੜੀਆਂ, ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਆਪਣੀ ਪਾਈਥਨ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਲੋਡ ਕੀਤਾ।

🔐 ਕਦੇ ਵੀ .env ਨੂੰ ਕਮਿਟ ਨਾ ਕਰੋ—ਇਹ ਪਹਿਲਾਂ ਹੀ .gitignore ਵਿੱਚ ਹੈ।
ਪ੍ਰਦਾਤਾ ਲਈ ਪੂਰੇ ਨਿਰਦੇਸ਼ [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ਵਿੱਚ ਹਨ।

## 4. ਅਗਲਾ ਕੀ?

| ਮੈਂ ਕਰਨਾ ਚਾਹੁੰਦਾ/ਚਾਹੁੰਦੀ ਹਾਂ…          | ਇੱਥੇ ਜਾਓ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ਪਾਠ 1 ਸ਼ੁਰੂ ਕਰੋ      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ਇੱਕ LLM ਪ੍ਰਦਾਤਾ ਸੈੱਟ ਅੱਪ ਕਰੋ | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| ਹੋਰ ਸਿਖਿਆਰਥੀਆਂ ਨੂੰ ਮਿਲੋ | [ਸਾਡੇ Discord ਨਾਲ ਜੁੜੋ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. ਸਮੱਸਿਆ ਸਮਾਧਾਨ

| ਲੱਛਣ                                    | ਸਮਾਧਾਨ                                                        |
|------------------------------------------|------------------------------------------------------------------|
| `python not found`                       | ਪਾਈਥਨ ਨੂੰ PATH ਵਿੱਚ ਜੋੜੋ ਜਾਂ ਇੰਸਟਾਲ ਤੋਂ ਬਾਅਦ ਟਰਮੀਨਲ ਮੁੜ ਖੋਲ੍ਹੋ  |
| `pip` ਵ੍ਹੀਲ ਬਣਾਉਣ ਵਿੱਚ ਅਸਮਰਥ (Windows)      | `pip install --upgrade pip setuptools wheel` ਫਿਰ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ |
| `ModuleNotFoundError: dotenv`            | `pip install -r requirements.txt` ਚਲਾਓ (ਇਨਵਾਇਰਨਮੈਂਟ ਇੰਸਟਾਲ ਨਹੀਂ ਸੀ)  |
| ਡਾਕਰ ਬਿਲਡ ਫੇਲ *No space left*            | ਡੌਕਰ ਡੈਸਕਟਾਪ ▸ *ਸੈਟਿੰਗ* ▸ *ਰਿਸੋਰਸ* → ਡਿਸਕ ਸਾਈਜ਼ ਵਧਾਓ          |
| VS ਕੋਡ ਮੁੜ ਖੋਲ੍ਹਣ ਲਈ ਜ਼ਬਰਦਸਤੀ ਕਰਦਾ ਰਹਿੰਦਾ ਹੈ | ਤੁਸੀਂ ਦੋਹਾਂ ਵਿਕਲਪਾਂ ਨੂੰ ਚਾਲੂ ਰੱਖਿਆ ਹੋ ਸਕਦਾ ਹੈ; ਇੱਕ ਚੁਣੋ (venv **ਜਾਂ** container) |
| OpenAI 401 / 429 ਗਲਤੀਆਂ                   | `OPENAI_API_KEY` ਮੁੱਲ ਜਾਂ ਬੇਨਤੀ ਦੀ ਰਫ਼ਤਾਰ ਦੇ ਸੀਮਾ ਵੇਖੋ                |
| ਕੋੰਡਾ ਵਰਤੋਂ ਵਿੱਚ ਗਲਤੀਆਂ                     | Microsoft AI ਲਾਇਬ੍ਰੇਰੀਜ਼ ਨੂੰ `conda install -c microsoft azure-ai-ml` ਨਾਲ ਇੰਸਟਾਲ ਕਰੋ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->