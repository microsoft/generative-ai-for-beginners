# ਇਸ ਕੋਰਸ ਨਾਲ ਸ਼ੁਰੂਆਤ

ਅਸੀਂ ਬਹੁਤ ਉਤਸ਼ਾਹਿਤ ਹਾਂ ਕਿ ਤੁਸੀਂ ਇਹ ਕੋਰਸ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਵੇਖੋ ਕਿ ਜਨਰੇਟਿਵ AI ਨਾਲ ਬਣਾਉਣ ਲਈ ਤੁਹਾਨੂੰ ਕਿਹੜੀ ਪ੍ਰੇਰਣਾ ਮਿਲਦੀ ਹੈ!

ਤੁਹਾਡੀ ਸਫਲਤਾ ਯਕੀਨੀ ਬਣਾਉਣ ਲਈ, ਇਹ ਪੰਨਾ ਸੈੱਟਅੱਪ ਦੇ ਕਦਮਾਂ, ਤਕਨੀਕੀ ਲੋੜਾਂ ਅਤੇ ਲੋੜ ਪੈਣ 'ਤੇ ਮਦਦ ਕਿੱਥੋਂ ਲੈਣੀ ਹੈ, ਬਾਰੇ ਦੱਸਦਾ ਹੈ।

## ਸੈੱਟਅੱਪ ਦੇ ਕਦਮ

ਇਹ ਕੋਰਸ ਸ਼ੁਰੂ ਕਰਨ ਲਈ, ਤੁਹਾਨੂੰ ਹੇਠ ਲਿਖੇ ਕਦਮ ਪੂਰੇ ਕਰਨੇ ਪੈਣਗੇ।

### 1. ਇਸ ਰਿਪੋ ਨੂੰ ਫੋਰਕ ਕਰੋ

[ਇਸ ਪੂਰੇ ਰਿਪੋ ਨੂੰ ਫੋਰਕ ਕਰੋ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ਆਪਣੇ GitHub ਖਾਤੇ ਵਿੱਚ, ਤਾਂ ਜੋ ਤੁਸੀਂ ਕੋਡ ਬਦਲ ਸਕੋ ਅਤੇ ਚੁਣੌਤੀਆਂ ਪੂਰੀਆਂ ਕਰ ਸਕੋ। ਤੁਸੀਂ ਇਸਨੂੰ ਅਤੇ ਇਸ ਨਾਲ ਸੰਬੰਧਿਤ ਰਿਪੋਜ਼ ਨੂੰ ਆਸਾਨੀ ਨਾਲ ਲੱਭਣ ਲਈ ਇਸ ਰਿਪੋ ਨੂੰ [ਸਟਾਰ (🌟) ਵੀ ਕਰ ਸਕਦੇ ਹੋ](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ।

### 2. ਇੱਕ codespace ਬਣਾਓ

ਕੋਡ ਚਲਾਉਂਦੇ ਸਮੇਂ ਕਿਸੇ ਵੀ ਡਿਪੈਂਡੈਂਸੀ ਸੰਬੰਧੀ ਸਮੱਸਿਆ ਤੋਂ ਬਚਣ ਲਈ, ਅਸੀਂ ਇਹ ਕੋਰਸ [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

ਆਪਣੇ ਫੋਰਕ ਵਿੱਚ: **Code -> Codespaces -> New on main**

![codespace ਬਣਾਉਣ ਵਾਲੇ ਬਟਨਾਂ ਵਾਲਾ ਡਾਇਲਾਗ](../../../translated_images/pa/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI ਉਦਾਹਰਨਾਂ ਲਈ ਇੱਕ ਸੀਕ੍ਰੇਟ ਜੋੜੋ

1. ⚙️ ਗੀਅਰ ਆਈਕਨ -> Command Pallete-> Codespaces : Manage user secret -> ਇੱਕ ਨਵਾਂ ਸੀਕ੍ਰੇਟ ਜੋੜੋ।
2. ਨਾਮ OPENAI_API_KEY, ਆਪਣੀ ਕੁੰਜੀ ਪੇਸਟ ਕਰੋ, Save ਦਬਾਓ।

ਲਈ [ਪਾਠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ਇਹ API-key ਵਾਲਾ ਕਦਮ ਛੱਡ ਦਿਓ। ਇਸਦੇ Python ਅਤੇ .NET ਨਮੂਨਿਆਂ ਵਿੱਚ Foundry ਪ੍ਰੋਜੈਕਟ ਨਾਲ Microsoft Entra ID ਸਾਈਨ-ਇਨ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਪਾਠ ਦੇ ਆਪਣੇ ਡਿਪੈਂਡੈਂਸੀ ਅਤੇ ਵਾਤਾਵਰਣ ਸੈੱਟਅੱਪ ਦੀ ਪਾਲਣਾ ਕਰੋ, ਜਿਸ ਵਿੱਚ Python 3.12+ ਸ਼ਾਮਲ ਹੈ (3.14.11 ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ) ਜਾਂ .NET 8 SDK ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਵਰਜਨ।

### 3. ਅੱਗੇ ਕੀ?

| ਮੈਂ ਚਾਹੁੰਦਾ/ਚਾਹੁੰਦੀ ਹਾਂ ਕਿ…          | ਇੱਥੇ ਜਾਓ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ਪਾਠ 1 ਸ਼ੁਰੂ ਕਰੋ      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ਆਫ਼ਲਾਈਨ ਕੰਮ ਕਰੋ        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| ਇੱਕ LLM ਪ੍ਰਦਾਤਾ ਸੈੱਟ ਅੱਪ ਕਰੋ | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| ਹੋਰ ਸਿਖਿਆਰਥੀਆਂ ਨੂੰ ਮਿਲੋ | [ਸਾਡੇ Discord ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਵੋ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ


| ਲੱਛਣ                                   | ਹੱਲ                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| ਕੰਟੇਨਰ ਬਣਾਉਣਾ ਅਟਕ ਗਿਆ > 10 ਮਿੰਟ            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | ਟਰਮੀਨਲ ਜੁੜਿਆ ਨਹੀਂ; ਕਲਿੱਕ ਕਰੋ **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI ਤੋਂ            | ਗਲਤ / ਮਿਆਦ ਪੁੱਗੀ `OPENAI_API_KEY`                                |
| VS Code ਵਿੱਚ “Dev container mounting…” ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ   | ਬ੍ਰਾਊਜ਼ਰ ਟੈਬ ਰਿਫ਼ਰੈਸ਼ ਕਰੋ—Codespaces ਕਈ ਵਾਰ ਕਨੈਕਸ਼ਨ ਗੁਆ ਲੈਂਦਾ ਹੈ   |
| ਨੋਟਬੁੱਕ ਕਰਨਲ ਗੁੰਮ ਹੈ                   | Notebook ਮੀਨੂ ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-ਆਧਾਰਿਤ ਸਿਸਟਮ:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ਸੋਧੋ `.env` ਫ਼ਾਈਲ**: ਖੋਲ੍ਹੋ `.env` ਫ਼ਾਈਲ ਨੂੰ ਟੈਕਸਟ ਐਡੀਟਰ ਵਿੱਚ (ਜਿਵੇਂ VS Code, Notepad++ ਜਾਂ ਕੋਈ ਹੋਰ ਐਡੀਟਰ). ਫ਼ਾਈਲ ਵਿੱਚ ਹੇਠ ਲਿਖੀਆਂ ਲਾਈਨਾਂ ਜੋੜੋ ਅਤੇ ਪਲੇਸਹੋਲਡਰਾਂ ਦੀ ਥਾਂ ਆਪਣਾ ਅਸਲ Microsoft Foundry Models ਐਂਡਪੌਇੰਟ ਅਤੇ ਕੁੰਜੀ ਦਿਓ (ਵੇਖੋ [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ਇਹ ਪ੍ਰਾਪਤ ਕਰਨ ਦਾ ਤਰੀਕਾ):

   > **ਨੋਟ:** ਵਰਤੋ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ਹੋਸਟ ਕੀਤੇ ਮਾਡਲਾਂ ਲਈ। [ਪਾਠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ਮਾਡਲ API ਕੁੰਜੀਆਂ ਦੀ ਬਜਾਏ Microsoft Entra ID ਵਰਤਦਾ ਹੈ; ਉਸ ਪਾਠ ਦੇ ਸਥਾਨਕ ਸੈੱਟਅੱਪ ਦੀ ਪਾਲਣਾ ਕਰੋ।

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ਫ਼ਾਈਲ ਸੰਭਾਲੋ**: ਤਬਦੀਲੀਆਂ ਸੰਭਾਲੋ ਅਤੇ ਟੈਕਸਟ ਐਡੀਟਰ ਬੰਦ ਕਰੋ।

5. **ਇੰਸਟਾਲ ਕਰੋ `python-dotenv`**: ਜੇ ਤੁਸੀਂ ਪਹਿਲਾਂ ਹੀ ਇੰਸਟਾਲ ਨਹੀਂ ਕੀਤਾ, ਤਾਂ ਤੁਹਾਨੂੰ ਇਹ ਇੰਸਟਾਲ ਕਰਨਾ ਪਵੇਗਾ `python-dotenv` ਪੈਕੇਜ, ਤਾਂ ਜੋ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਨੂੰ `.env` ਫ਼ਾਈਲ ਤੋਂ ਆਪਣੀ Python ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਲੋਡ ਕੀਤਾ ਜਾ ਸਕੇ। ਤੁਸੀਂ ਇਸਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਇੰਸਟਾਲ ਕਰ ਸਕਦੇ ਹੋ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **ਆਪਣੀ Python ਸਕ੍ਰਿਪਟ ਵਿੱਚ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਲੋਡ ਕਰੋ**: ਆਪਣੀ Python ਸਕ੍ਰਿਪਟ ਵਿੱਚ, `python-dotenv` ਪੈਕੇਜ ਦੀ ਵਰਤੋਂ ਕਰਕੇ `.env` ਫ਼ਾਈਲ ਤੋਂ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਲੋਡ ਕਰੋ:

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

ਬੱਸ, ਇੰਨਾ ਹੀ! ਤੁਸੀਂ ਸਫਲਤਾਪੂਰਵਕ ਇੱਕ `.env` ਫ਼ਾਈਲ ਬਣਾਈ, ਆਪਣੇ Microsoft Foundry Models ਪ੍ਰਮਾਣ-ਪੱਤਰ ਜੋੜੇ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਆਪਣੀ Python ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਲੋਡ ਕੀਤਾ।

## ਆਪਣੇ ਕੰਪਿਊਟਰ 'ਤੇ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਕਿਵੇਂ ਚਲਾਉਣਾ ਹੈ

Python ਉਦਾਹਰਨਾਂ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਉਣ ਲਈ, [Python 3.14.11 ਇੰਸਟਾਲ ਕਰੋ](https://www.python.org/downloads/release/python-31411/) ਅਤੇ [ਸਥਾਨਕ ਸੈੱਟਅੱਪ ਗਾਈਡ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)ਦੀ ਪਾਲਣਾ ਕਰੋ। ਕੋਰਸ ਲਈ Python 3.12 ਘੱਟੋ-ਘੱਟ ਲੋੜ ਹੈ। ਪਾਠ 17 ਦੀਆਂ ਆਪਣੀਆਂ ਡਿਪੈਂਡੈਂਸੀਆਂ ਹਨ; ਇਸਦੇ .NET ਵਿਕਲਪ ਲਈ .NET 8 SDK ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਵਰਜਨ ਲੋੜੀਂਦਾ ਹੈ।

ਫਿਰ ਰਿਪੋਜ਼ਟਰੀ ਵਰਤਣ ਲਈ, ਤੁਹਾਨੂੰ ਇਸਨੂੰ ਕਲੋਨ ਕਰਨਾ ਪਵੇਗਾ:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

ਜਦੋਂ ਸਾਰੀਆਂ ਫ਼ਾਈਲਾਂ ਤੁਹਾਡੇ ਕੋਲ ਆ ਜਾਣ, ਤਾਂ ਤੁਸੀਂ ਸ਼ੁਰੂ ਕਰ ਸਕਦੇ ਹੋ!

## ਵਿਕਲਪਿਕ ਕਦਮ

### Miniconda ਇੰਸਟਾਲ ਕਰਨਾ

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ਇੰਸਟਾਲ ਕਰਨ ਲਈ ਇੱਕ ਹਲਕਾ ਇੰਸਟਾਲਰ ਹੈ [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ਅਤੇ ਕੁਝ ਪੈਕੇਜ।
Conda ਇੱਕ ਪੈਕੇਜ ਮੈਨੇਜਰ ਹੈ, ਜੋ ਵੱਖ-ਵੱਖ Python [**ਵਰਚੁਅਲ ਵਾਤਾਵਰਣਾਂ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ਅਤੇ ਪੈਕੇਜਾਂ ਵਿਚਕਾਰ ਸੈੱਟਅੱਪ ਅਤੇ ਬਦਲਾਅ ਕਰਨਾ ਆਸਾਨ ਬਣਾਉਂਦਾ ਹੈ। ਇਹ ਉਹ ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰਨ ਲਈ ਵੀ ਕੰਮ ਆਉਂਦਾ ਹੈ ਜੋ ਇਸ ਰਾਹੀਂ ਉਪਲਬਧ ਨਹੀਂ ਹਨ `pip`.

ਤੁਸੀਂ ਸੈੱਟਅੱਪ ਕਰਨ ਲਈ [MiniConda ਇੰਸਟਾਲੇਸ਼ਨ ਗਾਈਡ](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ਦੀ ਪਾਲਣਾ ਕਰ ਸਕਦੇ ਹੋ।

Miniconda ਇੰਸਟਾਲ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਹਾਨੂੰ [ਰਿਪੋਜ਼ਟਰੀ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ਕਲੋਨ ਕਰਨੀ ਪਵੇਗੀ, ਜੇ ਤੁਸੀਂ ਪਹਿਲਾਂ ਹੀ ਨਹੀਂ ਕੀਤੀ)

ਦਿੱਤੀ ਗਈ `.devcontainer/environment.yml` ਫ਼ਾਈਲ ਵਰਤੋ। ਇਹ Conda ਦੇ
ਚੈਨਲ ਵਿੱਚ ਉਪਲਬਧ Python ਦੇ ਨਵੀਨਤਮ 3.14 ਪੈਚ ਨੂੰ ਚੁਣਦੀ ਹੈ `defaults` :

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda ਰਿਲੀਜ਼ਾਂ Python.org ਤੋਂ ਪਿੱਛੇ ਰਹਿ ਸਕਦੀਆਂ ਹਨ। Python 3.14.11 ਦੀ ਬਿਲਕੁਲ ਉਹੀ ਰਿਲੀਜ਼ ਵਰਤਣ ਲਈ,
ਸਥਾਨਕ ਸੈੱਟਅੱਪ ਗਾਈਡ ਵਿੱਚ ਦਿੱਤੇ ਨੇਟਿਵ Python ਵਿਕਲਪ ਦੀ [ਪਾਲਣਾ ਕਰੋ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
ਜਿਸ ਪਾਠ ਦੀ ਆਪਣੀ requirements ਫ਼ਾਈਲ ਹੋਵੇ, ਉਸ ਲਈ ਵੱਖਰਾ ਵਾਤਾਵਰਣ ਬਣਾਓ ਅਤੇ
SDK ਸਟੈਕਾਂ ਨੂੰ ਮਿਲਾਉਣ ਦੀ ਬਜਾਏ ਉਹ requirements ਇੰਸਟਾਲ ਕਰੋ।

ਇਹ ਹੋ ਜਾਣ 'ਤੇ, ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ ਆਪਣੀ ਕਮਾਂਡ ਲਾਈਨ/ਟਰਮੀਨਲ

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

ਵਿੱਚ ਚਲਾ ਕੇ ਤੁਸੀਂ ਆਪਣਾ Conda ਵਾਤਾਵਰਣ ਬਣਾ ਸਕਦੇ ਹੋ। ਜੇ ਕੋਈ ਸਮੱਸਿਆ ਆਵੇ ਤਾਂ [Conda ਵਾਤਾਵਰਣ ਗਾਈਡ](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ਵੇਖੋ।

### Python support extension ਨਾਲ Visual Studio Code ਵਰਤਣਾ

ਅਸੀਂ ਇਸ ਕੋਰਸ ਲਈ [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) ਐਡੀਟਰ ਨੂੰ [Python support extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ਇੰਸਟਾਲ ਕਰਕੇ ਵਰਤਣ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰਦੇ ਹਾਂ। ਹਾਲਾਂਕਿ, ਇਹ ਸਿਰਫ਼ ਇੱਕ ਸਿਫ਼ਾਰਸ਼ ਹੈ, ਲਾਜ਼ਮੀ ਲੋੜ ਨਹੀਂ।

> **ਨੋਟ**: ਕੋਰਸ ਰਿਪੋਜ਼ਟਰੀ ਨੂੰ VS Code ਵਿੱਚ ਖੋਲ੍ਹਣ ਨਾਲ, ਤੁਹਾਡੇ ਕੋਲ ਪ੍ਰੋਜੈਕਟ ਨੂੰ ਇੱਕ ਕੰਟੇਨਰ ਅੰਦਰ ਸੈੱਟ ਅੱਪ ਕਰਨ ਦਾ ਵਿਕਲਪ ਹੁੰਦਾ ਹੈ। ਇਹ ਇਸ ਲਈ ਹੈ ਕਿਉਂਕਿ ਕੋਰਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ [ਖ਼ਾਸ `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ਡਾਇਰੈਕਟਰੀ ਮੌਜੂਦ ਹੈ। ਇਸ ਬਾਰੇ ਹੋਰ ਜਾਣਕਾਰੀ ਅੱਗੇ ਦਿੱਤੀ ਗਈ ਹੈ।

> **ਨੋਟ**: ਜਦੋਂ ਤੁਸੀਂ ਡਾਇਰੈਕਟਰੀ ਕਲੋਨ ਕਰਕੇ VS Code ਵਿੱਚ ਖੋਲ੍ਹੋਗੇ, ਤਾਂ ਇਹ ਆਪਣੇ ਆਪ ਤੁਹਾਨੂੰ Python support extension ਇੰਸਟਾਲ ਕਰਨ ਦਾ ਸੁਝਾਅ ਦੇਵੇਗਾ।

> **ਨੋਟ**: ਜੇ VS Code ਤੁਹਾਨੂੰ ਰਿਪੋਜ਼ਟਰੀ ਕੰਟੇਨਰ ਵਿੱਚ ਮੁੜ ਖੋਲ੍ਹਣ ਦਾ ਸੁਝਾਅ ਦੇਵੇ, ਤਾਂ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਇੰਸਟਾਲ Python ਵਰਜਨ ਵਰਤਣ ਲਈ ਇਸ ਬੇਨਤੀ ਨੂੰ ਰੱਦ ਕਰੋ।

### ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ Jupyter ਵਰਤਣਾ

ਤੁਸੀਂ ਪ੍ਰੋਜੈਕਟ 'ਤੇ ਕੰਮ ਕਰਨ ਲਈ [Jupyter ਵਾਤਾਵਰਣ](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ਨੂੰ ਸਿੱਧਾ ਆਪਣੇ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਵੀ ਵਰਤ ਸਕਦੇ ਹੋ। ਕਲਾਸਿਕ Jupyter ਅਤੇ [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ਦੋਵੇਂ ਹੀ ਆਟੋ-ਕੰਪਲੀਸ਼ਨ, ਕੋਡ ਹਾਈਲਾਈਟਿੰਗ ਆਦਿ ਵਰਗੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਵਾਲਾ ਕਾਫ਼ੀ ਵਧੀਆ ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਦਿੰਦੇ ਹਨ।

Jupyter ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਸ਼ੁਰੂ ਕਰਨ ਲਈ, ਟਰਮੀਨਲ/ਕਮਾਂਡ ਲਾਈਨ 'ਤੇ ਜਾਓ, ਕੋਰਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਪਹੁੰਚੋ ਅਤੇ ਇਹ ਚਲਾਓ:

```bash
jupyter notebook
```

ਜਾਂ

```bash
jupyterhub
```

ਇਸ ਨਾਲ Jupyter ਇੰਸਟੈਂਸ ਸ਼ੁਰੂ ਹੋਵੇਗਾ ਅਤੇ ਇਸਨੂੰ ਖੋਲ੍ਹਣ ਲਈ URL ਕਮਾਂਡ ਲਾਈਨ ਵਿੰਡੋ ਵਿੱਚ ਦਿਖਾਇਆ ਜਾਵੇਗਾ।

URL ਖੋਲ੍ਹਣ ਤੋਂ ਬਾਅਦ, ਤੁਹਾਨੂੰ ਕੋਰਸ ਦੀ ਰੂਪਰੇਖਾ ਦਿਖਾਈ ਦੇਣੀ ਚਾਹੀਦੀ ਹੈ ਅਤੇ ਤੁਸੀਂ ਕਿਸੇ ਵੀ `*.ipynb` ਫ਼ਾਈਲ 'ਤੇ ਜਾ ਸਕਦੇ ਹੋ। ਉਦਾਹਰਨ ਲਈ, `08-building-search-applications/python/oai-solution.ipynb`.

### ਕੰਟੇਨਰ ਵਿੱਚ ਚਲਾਉਣਾ

ਆਪਣੇ ਕੰਪਿਊਟਰ ਜਾਂ Codespace 'ਤੇ ਸਭ ਕੁਝ ਸੈੱਟ ਅੱਪ ਕਰਨ ਦਾ ਇੱਕ ਵਿਕਲਪ ਹੈ [ਕੰਟੇਨਰ](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). ਕੋਰਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਮੌਜੂਦ ਖ਼ਾਸ `.devcontainer` ਫੋਲਡਰ VS Code ਨੂੰ ਪ੍ਰੋਜੈਕਟ ਕੰਟੇਨਰ ਵਿੱਚ ਸੈੱਟ ਅੱਪ ਕਰਨ ਦੇ ਯੋਗ ਬਣਾਉਂਦਾ ਹੈ। Codespaces ਤੋਂ ਬਾਹਰ ਇਸ ਲਈ Docker ਇੰਸਟਾਲ ਕਰਨਾ ਪਵੇਗਾ ਅਤੇ ਸੱਚ ਪੁੱਛੋ ਤਾਂ ਇਸ ਵਿੱਚ ਥੋੜ੍ਹੀ ਮਿਹਨਤ ਲੱਗਦੀ ਹੈ, ਇਸ ਲਈ ਅਸੀਂ ਇਸਦੀ ਸਿਫ਼ਾਰਸ਼ ਸਿਰਫ਼ ਉਹਨਾਂ ਨੂੰ ਕਰਦੇ ਹਾਂ ਜਿਨ੍ਹਾਂ ਨੂੰ ਕੰਟੇਨਰਾਂ ਨਾਲ ਕੰਮ ਕਰਨ ਦਾ ਤਜਰਬਾ ਹੈ।

GitHub Codespaces ਵਰਤਦੇ ਸਮੇਂ ਆਪਣੀਆਂ API ਕੁੰਜੀਆਂ ਸੁਰੱਖਿਅਤ ਰੱਖਣ ਦਾ ਸਭ ਤੋਂ ਵਧੀਆ ਤਰੀਕਾ Codespace Secrets ਵਰਤਣਾ ਹੈ। ਹੋਰ ਜਾਣਨ ਲਈ ਕਿਰਪਾ ਕਰਕੇ [Codespaces ਸੀਕ੍ਰੇਟ ਪ੍ਰਬੰਧਨ](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ਗਾਈਡ ਦੀ ਪਾਲਣਾ ਕਰੋ।


## ਪਾਠ ਅਤੇ ਤਕਨੀਕੀ ਲੋੜਾਂ

ਕੋਰਸ ਵਿੱਚ ਜਨਰੇਟਿਵ AI ਦੇ ਸੰਕਲਪ ਸਮਝਾਉਣ ਵਾਲੇ "ਸਿੱਖੋ" ਪਾਠ ਅਤੇ ਵਿਹਾਰਕ ਕੋਡ ਉਦਾਹਰਨਾਂ ਵਾਲੇ "ਬਣਾਓ" ਪਾਠ ਹਨ, ਜੋ ਜਿੱਥੇ ਸੰਭਵ ਹੋਵੇ **Python** ਅਤੇ **TypeScript** ਦੋਵਾਂ ਵਿੱਚ ਹਨ।

ਕੋਡਿੰਗ ਪਾਠਾਂ ਲਈ, ਅਸੀਂ Microsoft Foundry ਵਿੱਚ Azure OpenAI ਵਰਤਦੇ ਹਾਂ। ਤੁਹਾਨੂੰ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਅਤੇ API ਕੁੰਜੀ ਦੀ ਲੋੜ ਪਵੇਗੀ। ਪਹੁੰਚ ਖੁੱਲ੍ਹੀ ਹੈ—ਕਿਸੇ ਅਰਜ਼ੀ ਦੀ ਲੋੜ ਨਹੀਂ—ਇਸ ਲਈ ਤੁਸੀਂ [Microsoft Foundry ਸਰੋਤ ਬਣਾ ਸਕਦੇ ਹੋ ਅਤੇ ਮਾਡਲ ਡਿਪਲੌਇ ਕਰ ਸਕਦੇ ਹੋ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ਤਾਂ ਜੋ ਆਪਣਾ ਐਂਡਪੌਇੰਟ ਅਤੇ ਕੁੰਜੀ ਪ੍ਰਾਪਤ ਕਰ ਸਕੋ।

ਹਰੇਕ ਕੋਡਿੰਗ ਪਾਠ ਵਿੱਚ ਇੱਕ `README.md` ਫ਼ਾਈਲ ਵੀ ਸ਼ਾਮਲ ਹੈ, ਜਿਸ ਵਿੱਚ ਤੁਸੀਂ ਕੁਝ ਵੀ ਚਲਾਏ ਬਿਨਾਂ ਕੋਡ ਅਤੇ ਨਤੀਜੇ ਵੇਖ ਸਕਦੇ ਹੋ।

## ਪਹਿਲੀ ਵਾਰ Azure OpenAI Service ਵਰਤਣਾ

ਜੇ ਤੁਸੀਂ ਪਹਿਲੀ ਵਾਰ Azure OpenAI service ਨਾਲ ਕੰਮ ਕਰ ਰਹੇ ਹੋ, ਤਾਂ ਇਹ ਗਾਈਡ ਪੜ੍ਹੋ ਕਿ ਕਿਵੇਂ [Azure OpenAI Service ਸਰੋਤ ਬਣਾਉਣਾ ਅਤੇ ਡਿਪਲੌਇ ਕਰਨਾ ਹੈ।](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## ਪਹਿਲੀ ਵਾਰ OpenAI API ਵਰਤਣਾ

ਜੇ ਤੁਸੀਂ ਪਹਿਲੀ ਵਾਰ OpenAI API ਵਰਤ ਰਹੇ ਹੋ, ਤਾਂ ਇਹ ਗਾਈਡ ਪੜ੍ਹੋ ਕਿ ਕਿਵੇਂ [ਇੰਟਰਫੇਸ ਬਣਾਉਣਾ ਅਤੇ ਵਰਤਣਾ ਹੈ।](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## ਹੋਰ ਸਿਖਿਆਰਥੀਆਂ ਨੂੰ ਮਿਲੋ

ਅਸੀਂ ਆਪਣੇ ਅਧਿਕਾਰਤ [AI Community Discord ਸਰਵਰ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) ਵਿੱਚ ਹੋਰ ਸਿਖਿਆਰਥੀਆਂ ਨੂੰ ਮਿਲਣ ਲਈ ਚੈਨਲ ਬਣਾਏ ਹਨ। ਇਹ ਜਨਰੇਟਿਵ AI ਵਿੱਚ ਅੱਗੇ ਵਧਣ ਦੀ ਇੱਛਾ ਰੱਖਣ ਵਾਲੇ ਸਮਾਨ ਸੋਚ ਵਾਲੇ ਉੱਦਮੀਆਂ, ਬਿਲਡਰਾਂ, ਵਿਦਿਆਰਥੀਆਂ ਅਤੇ ਹੋਰ ਕਿਸੇ ਨਾਲ ਸੰਪਰਕ ਬਣਾਉਣ ਦਾ ਵਧੀਆ ਤਰੀਕਾ ਹੈ।

[![Discord ਚੈਨਲ ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਵੋ](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

ਪ੍ਰੋਜੈਕਟ ਟੀਮ ਵੀ ਇਸ Discord ਸਰਵਰ 'ਤੇ ਸਿਖਿਆਰਥੀਆਂ ਦੀ ਮਦਦ ਲਈ ਮੌਜੂਦ ਹੋਵੇਗੀ।

## ਯੋਗਦਾਨ ਦਿਓ

ਇਹ ਕੋਰਸ ਇੱਕ ਓਪਨ-ਸੋਰਸ ਉਪਰਾਲਾ ਹੈ। ਜੇ ਤੁਹਾਨੂੰ ਸੁਧਾਰ ਦੀ ਸੰਭਾਵਨਾ ਜਾਂ ਕੋਈ ਸਮੱਸਿਆ ਦਿਸੇ, ਤਾਂ ਕਿਰਪਾ ਕਰਕੇ ਇੱਕ [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ਬਣਾਓ ਜਾਂ ਇੱਕ [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

ਦਰਜ ਕਰੋ। ਪ੍ਰੋਜੈਕਟ ਟੀਮ ਸਾਰੇ ਯੋਗਦਾਨਾਂ 'ਤੇ ਨਜ਼ਰ ਰੱਖੇਗੀ। ਓਪਨ ਸੋਰਸ ਵਿੱਚ ਯੋਗਦਾਨ ਦੇਣਾ ਜਨਰੇਟਿਵ AI ਵਿੱਚ ਆਪਣਾ ਕਰੀਅਰ ਬਣਾਉਣ ਦਾ ਸ਼ਾਨਦਾਰ ਤਰੀਕਾ ਹੈ।

ਜ਼ਿਆਦਾਤਰ ਯੋਗਦਾਨਾਂ ਲਈ ਤੁਹਾਨੂੰ Contributor License Agreement (CLA) ਨਾਲ ਸਹਿਮਤ ਹੋਣਾ ਪੈਂਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਤੁਸੀਂ ਐਲਾਨ ਕਰਦੇ ਹੋ ਕਿ ਤੁਹਾਡੇ ਕੋਲ ਆਪਣੇ ਯੋਗਦਾਨ ਦੇ ਵਰਤੋਂ ਅਧਿਕਾਰ ਸਾਨੂੰ ਦੇਣ ਦਾ ਹੱਕ ਹੈ ਅਤੇ ਤੁਸੀਂ ਅਸਲ ਵਿੱਚ ਇਹ ਅਧਿਕਾਰ ਦਿੰਦੇ ਹੋ। ਵੇਰਵਿਆਂ ਲਈ ਵੇਖੋ [CLA, Contributor License Agreement ਵੈੱਬਸਾਈਟ](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

ਮਹੱਤਵਪੂਰਨ: ਇਸ ਰਿਪੋ ਵਿੱਚ ਟੈਕਸਟ ਦਾ ਅਨੁਵਾਦ ਕਰਦੇ ਸਮੇਂ, ਕਿਰਪਾ ਕਰਕੇ ਮਸ਼ੀਨੀ ਅਨੁਵਾਦ ਨਾ ਵਰਤੋ। ਅਸੀਂ ਕਮਿਊਨਿਟੀ ਰਾਹੀਂ ਅਨੁਵਾਦਾਂ ਦੀ ਜਾਂਚ ਕਰਾਂਗੇ, ਇਸ ਲਈ ਸਿਰਫ਼ ਉਹਨਾਂ ਭਾਸ਼ਾਵਾਂ ਦੇ ਅਨੁਵਾਦ ਲਈ ਸਵੈਸੇਵਾ ਕਰੋ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਤੁਸੀਂ ਨਿਪੁੰਨ ਹੋ।

ਜਦੋਂ ਤੁਸੀਂ pull request ਜਮ੍ਹਾਂ ਕਰਵਾਉਂਦੇ ਹੋ, ਤਾਂ CLA-bot ਆਪਣੇ ਆਪ ਪਤਾ ਲਗਾਏਗਾ ਕਿ ਕੀ ਤੁਹਾਨੂੰ CLA ਦੇਣਾ ਲੋੜੀਂਦਾ ਹੈ ਅਤੇ PR ਨੂੰ ਢੁਕਵੇਂ ਤਰੀਕੇ ਨਾਲ ਚਿੰਨ੍ਹਿਤ ਕਰੇਗਾ (ਜਿਵੇਂ ਲੇਬਲ, ਟਿੱਪਣੀ). ਬਸ bot ਵੱਲੋਂ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ। ਸਾਡੇ CLA ਦੀ ਵਰਤੋਂ ਕਰਨ ਵਾਲੀਆਂ ਸਾਰੀਆਂ ਰਿਪੋਜ਼ਟਰੀਆਂ ਲਈ ਤੁਹਾਨੂੰ ਇਹ ਸਿਰਫ਼ ਇੱਕ ਵਾਰ ਕਰਨਾ ਪਵੇਗਾ।

ਇਸ ਪ੍ਰੋਜੈਕਟ ਨੇ [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)ਅਪਣਾਇਆ ਹੈ। ਹੋਰ ਜਾਣਕਾਰੀ ਲਈ Code of Conduct FAQ ਪੜ੍ਹੋ ਜਾਂ ਸੰਪਰਕ ਕਰੋ [Email opencode](mailto:opencode@microsoft.com) ਕਿਸੇ ਵੀ ਵਾਧੂ ਸਵਾਲ ਜਾਂ ਟਿੱਪਣੀ ਲਈ।

## ਆਓ ਸ਼ੁਰੂ ਕਰੀਏ

ਹੁਣ ਜਦੋਂ ਤੁਸੀਂ ਇਹ ਕੋਰਸ ਪੂਰਾ ਕਰਨ ਲਈ ਲੋੜੀਂਦੇ ਕਦਮ ਪੂਰੇ ਕਰ ਲਏ ਹਨ, ਤਾਂ ਆਓ ਇੱਕ [ਜਨਰੇਟਿਵ AI ਅਤੇ LLMs ਦੀ ਜਾਣ-ਪਛਾਣ](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->