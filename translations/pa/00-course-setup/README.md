# ਇਸ ਕੋਰਸ ਨਾਲ ਸ਼ੁਰੂਆਤ

ਅਸੀਂ ਬਹੁਤ ਉਤਸ਼ਾਹਿਤ ਹਾਂ ਕਿ ਤੁਸੀਂ ਇਸ ਕੋਰਸ ਨੂੰ ਸ਼ੁਰੂ ਕਰ ਰਹੇ ਹੋ ਅਤੇ ਵੇਖੋ ਕਿ ਤੁਸੀਂ ਜਨਰੇਟਿਵ AI ਨਾਲ ਕੀ ਬਣਾਉਣ ਲਈ ਪ੍ਰੇਰਿਤ ਹੁੰਦੇ ਹੋ!

ਤੁਹਾਡੀ ਸਫਲਤਾ ਸੁਨਿਸ਼ਚਿਤ ਕਰਨ ਲਈ, ਇਹ ਪੰਨਾ ਸੈਟਅਪ ਕਦਮ, ਤਕਨੀਕੀ ਜਰੂਰਤਾਂ, ਅਤੇ ਜੇ ਲੋੜ ਹੋਵੇ ਤਾਂ ਮਦਦ ਕਿੱਥੋਂ ਮਿਲੇਗੀ ਇਸ ਬਾਰੇ ਦੱਸਦਾ ਹੈ।

## ਸੈਟਅਪ ਕਦਮ

ਇਸ ਕੋਰਸ ਨੂੰ ਲੈਣ ਲਈ, ਤੁਹਾਨੂੰ ਹੇਠਾਂ ਦਿੱਤੇ ਕਦਮ ਪੂਰੇ ਕਰਨੇ ਹੋਣਗੇ।

### 1. ਇਸ ਰੈਪੋ ਨੂੰ Fork ਕਰੋ

[ਇਸ ਪੂਰੇ ਰੈਪੋ ਨੂੰ Fork ਕਰੋ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ਆਪਣੇ ਗਿਟਹਬ ਖਾਤੇ ਵਿੱਚ ਤਾਂ ਕਿ ਕੋਈ ਵੀ ਕੋਡ ਬਦਲ ਸਕੋ ਅਤੇ ਚੈਲੈਂਜ ਪੂਰੇ ਕਰ ਸਕੋ। ਤੁਸੀਂ ਇਸ ਰੈਪੋ ਨੂੰ [ਸਟਾਰ (🌟)](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ਵੀ ਕਰ ਸਕਦੇ ਹੋ ਤਾਂ ਜੋ ਇਹ ਤੇ ਸਬੰਧਿਤ ਰੈਪੋਜ਼ ਨੂੰ ਬਹੁਤ ਆਸਾਨੀ ਨਾਲ ਲੱਭ ਸਕੋ।

### 2. ਕੋਡਸਪੇਸ ਬਣਾਓ

ਕੋਡ ਚਲਾਉਂਦੇ ਸਮੇਂ ਕਿਸੇ ਵੀ ਡੀਪੈਂਡੇੰਸੀ ਸਮੱਸਿਆ ਤੋਂ ਬਚਣ ਲਈ, ਅਸੀਂ ਸਿਫਾਰਸ਼ ਕਰਦੇ ਹਾਂ ਕਿ ਤੁਸੀਂ ਇਸ ਕੋਰਸ ਨੂੰ [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst) ਵਿਚ ਚਲਾਓ।

ਤੁਹਾਡੇ Fork ਵਿੱਚ: **Code -> Codespaces -> New on main**

![Dialog showing buttons to create a codespace](../../../translated_images/pa/who-will-pay.4c0609b1c7780f44.webp)

#### 2.1 OpenAI ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਲਈ ਇੱਕ ਸੀਕ੍ਰੇਟ ਜੋੜੋ

1. ⚙️ ਗੀਅਰ ਆਈਕਨ -> Command Pallete-> Codespaces : Manage user secret -> ਨਵਾਂ ਸੀਕ੍ਰੇਟ ਜੋੜੋ।
2. ਨਾਮ OPENAI_API_KEY ਰੱਖੋ, ਆਪਣੀ ਕੀ ਪੇਸਟ ਕਰੋ, ਸੇਵ ਕਰੋ।

[ਪਾਠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ਲਈ, ਇਹ API-ਕੁੰਜੀ ਵਾਲਾ ਪੜਾਅ ਛੱਡ ਦਿਓ। ਇਸਦੇ Python ਅਤੇ .NET ਨਮੂਨੇ Foundry ਪ੍ਰੋਜੈਕਟ ਨਾਲ Microsoft Entra ID ਸਾਈਨ-ਇਨ ਵਰਤਦੇ ਹਨ। ਪਾਠ ਵਿੱਚ ਦਿੱਤੇ ਆਪਣੇ ਨਿਰਭਰਤਾ ਅਤੇ ਵਾਤਾਵਰਣ ਸੈੱਟਅੱਪ ਦੀ ਪਾਲਣਾ ਕਰੋ, ਜਿਸ ਵਿੱਚ Python 3.11+ ਜਾਂ .NET 8 SDK ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਸੰਸਕਰਣ ਸ਼ਾਮਲ ਹੈ।

### 3. ਅਗਲਾ ਕੀ ਹੈ?

| ਮੈਂ ... ਕਰਨਾ ਚਾਹੁੰਦਾ/ਚਾਹੁੰਦੀ ਹਾਂ… | ਇੱਥੇ ਜਾਓ…                                                              |
|---------------------|-------------------------------------------------------------------------|
| ਪਾਠ 1 ਸ਼ੁਰੂ ਕਰੋ      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ਆਫ਼ਲਾਈਨ ਕੰਮ ਕਰੋ        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| ਇੱਕ LLM ਪ੍ਰਦਾਤਾ ਸੈੱਟ ਅੱਪ ਕਰੋ | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| ਹੋਰ ਸਿੱਖਣ ਵਾਲਿਆਂ ਨੂੰ ਮਿਲੋ | [ਸਾਡੇ Discord ਨਾਲ ਜੁੜੋ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ਸਮੱਸਿਆ ਹੱਲ ਕਰਨ ਲਈ


| ਲੱਛਣ                                   | ਹੱਲ                                                              |
|---------------------------------------|------------------------------------------------------------------|
| ਕੰਟੇਨਰ ਬਣਾਉਣਾ 10 ਮਿੰਟ ਤੋਂ ਜ਼ਿਆਦਾ ਰੁਕਿਆ | **Codespaces ➜ “Rebuild Container”**                             |
| `python: command not found`             | ਟਰਮੀਨਲ ਜੁੜਿਆ ਨਹੀਂ; **+** ਤੇ ਕਲਿੱਕ ਕਰੋ ➜ *bash*                 |
| OpenAI ਤੋਂ `401 Unauthorized`            | ਗਲਤ / ਮਿਆਦ ਮੁਕੰਮਲ ਹੋਈ `OPENAI_API_KEY`                         |
| VS Code 'Dev container mounting...' ਦਿਖਾ ਰਿਹਾ ਹੈ | ਬਰਾਊਜ਼ਰ ਟੈਬ ਰਿਫਰੇਸ਼ ਕਰੋ—Codespaces ਕਈ ਵਾਰੀ ਕਨੇਕਸ਼ਨ ਗੁਆਉਂਦਾ ਹੈ   |
| ਨੋਟਬੁੱਕ ਕੰਨੈਕਸ਼ਨ ਗੁੰਮ ਹੈ                | ਨੋਟਬੁੱਕ ਮੀਨੂ ➜ **Kernel ▸ Select Kernel ▸ Python 3**              |

   Unix ਬੇਸਡ ਸਿਸਟਮ:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ਸੰਪਾਦਿਤ ਕਰੋ `.env` ਫ਼ਾਈਲ**: ਖੋਲ੍ਹੋ `.env` ਫ਼ਾਈਲ ਨੂੰ ਟੈਕਸਟ ਐਡੀਟਰ ਵਿੱਚ (ਜਿਵੇਂ ਕਿ VS Code, Notepad++ ਜਾਂ ਕੋਈ ਹੋਰ ਐਡੀਟਰ)। ਫ਼ਾਈਲ ਵਿੱਚ ਹੇਠ ਲਿਖੀਆਂ ਲਾਈਨਾਂ ਸ਼ਾਮਲ ਕਰੋ ਅਤੇ ਪਲੇਸਹੋਲਡਰਾਂ ਦੀ ਥਾਂ ਆਪਣਾ ਅਸਲ Microsoft Foundry Models ਐਂਡਪੁਆਇੰਟ ਅਤੇ ਕੁੰਜੀ ਦਰਜ ਕਰੋ (ਦੇਖੋ [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ਇਹ ਕਿਵੇਂ ਪ੍ਰਾਪਤ ਕਰਨੇ ਹਨ):

   > **ਨੋਟ:** ਵਰਤੋ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ਹੋਸਟ ਕੀਤੇ ਮਾਡਲਾਂ ਲਈ। [ਪਾਠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ਵਿੱਚ ਮਾਡਲ API ਕੁੰਜੀਆਂ ਦੀ ਬਜਾਏ Microsoft Entra ID ਵਰਤੀ ਜਾਂਦੀ ਹੈ; ਇਸ ਪਾਠ ਲਈ ਦਿੱਤੇ ਸੈੱਟਅੱਪ ਦੀ ਪਾਲਣਾ ਕਰੋ।

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ਫ਼ਾਈਲ ਸੰਭਾਲੋ**: ਤਬਦੀਲੀਆਂ ਸੰਭਾਲੋ ਅਤੇ ਟੈਕਸਟ ਐਡੀਟਰ ਬੰਦ ਕਰੋ।

5. **ਇੰਸਟਾਲ ਕਰੋ `python-dotenv`**: ਜੇਕਰ ਤੁਸੀਂ ਪਹਿਲਾਂ ਹੀ ਇਹ ਨਹੀਂ ਕੀਤਾ, ਤਾਂ ਤੁਹਾਨੂੰ `python-dotenv` ਪੈਕੇਜ ਨੂੰ ਇਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲਾਂ ਨੂੰ `.env` ਫ਼ਾਈਲ ਤੋਂ ਆਪਣੀ Python ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਲੋਡ ਕਰਨ ਲਈ ਇੰਸਟਾਲ ਕਰਨਾ ਪਵੇਗਾ। ਤੁਸੀਂ ਇਸਨੂੰ ਇਸ ਕਮਾਂਡ ਨਾਲ ਇੰਸਟਾਲ ਕਰ ਸਕਦੇ ਹੋ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **ਆਪਣੀ Python ਸਕ੍ਰਿਪਟ ਵਿੱਚ ਇਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲ ਲੋਡ ਕਰੋ**: ਆਪਣੀ Python ਸਕ੍ਰਿਪਟ ਵਿੱਚ, `python-dotenv` ਪੈਕੇਜ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਇਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲਾਂ ਨੂੰ `.env` ਫ਼ਾਈਲ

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

ਬਸ ਹੋ ਗਿਆ! ਤੁਸੀਂ ਸਫਲਤਾਪੂਰਕ `.env` ਫਾਈਲ ਬਣਾਈ, ਆਪਣੇ Microsoft Foundry Models ਦੇ ਸਾਕਸ਼ੱਤ ਤੱਥ ਜੋੜੇ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਆਪਣੇ Python ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਲੋਡ ਕੀਤਾ।

## ਤੁਹਾਡੇ ਕਮਪਿਊਟਰ 'ਤੇ ਸਥਾਨਕ ਤੌਰ ਤੇ ਚਲਾਉਣਾ

Python ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਉਣ ਲਈ, [Python ਇੰਸਟਾਲ ਕਰੋ](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) ਅਤੇ ਆਪਣੇ ਪਾਠ ਦੀਆਂ ਲੋੜਾਂ ਜਾਂਚੋ। ਪਾਠ 17 ਲਈ Python 3.11+ ਅਤੇ ਇਸ ਦੀਆਂ ਆਪਣੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਲੋੜੀਂਦੀਆਂ ਹਨ; ਇਸ ਦੇ .NET ਵਿਕਲਪ ਲਈ .NET 8 SDK ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਵਰਜਨ ਲੋੜੀਂਦਾ ਹੈ।

ਫਿਰ ਰੈਪੋਜ਼ ਨੂੰ ਵਰਤਣ ਲਈ, ਤੁਹਾਨੂੰ ਇਹ ਕਲੋਨ ਕਰਨਾ ਪਵੇਗਾ:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

ਜਦੋਂ ਤੁਸੀਂ ਸਾਰਾ ਕੁਝ ਚੈੱਕ ਆਉਟ ਕਰ ਲਓ, ਤਾਂ ਤੁਸੀਂ ਸ਼ੁਰੂ ਕਰ ਸਕਦੇ ਹੋ!

## ਵਿਕਲਪਤ ਕਦਮ

### Miniconda ਇੰਸਟਾਲ ਕਰਨਾ

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ਇੱਕ ਹਲਕੀ-ਫੁਲਕੀ ਇੰਸਟਾਲਰ ਹੈ ਜੋ [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ਅਤੇ ਕੁਝ ਪੈਕੇਜ਼ ਇੰਸਟਾਲ ਕਰਨ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।
Conda ਖੁਦ ਇੱਕ ਪੈਕੇਜ ਮੈਨੇਜਰ ਹੈ, ਜੋ ਤੁਹਾਨੂੰ ਵੱਖ-ਵੱਖ Python [**ਵਰਚੁਅਲ ਇਨਵਾਇਰਨਮੈਂਟਸ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ਅਤੇ ਪੈਕੇਜਾਂ ਦੇ ਵਿਚਕਾਰ ਬਦਲਾਅ ਕਰਨਾ ਆਸਾਨ ਬਣਾ ਦਿੰਦਾ ਹੈ। ਇਹ ਉਹਨਾਂ ਪੈਕੇਜਾਂ ਨੂੰ ਵੀ ਇੰਸਟਾਲ ਕਰਨ ਵਿੱਚ ਮਦਦਗਾਰ ਹੁੰਦਾ ਹੈ ਜੋ `pip` ਦੁਆਰਾ ਉਪਲਬਧ ਨਹੀਂ ਹੁੰਦੇ।

ਤੁਸੀਂ [Miniconda ਇੰਸਟਾਲੇਸ਼ਨ ਗਾਈਡ](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ਦਾ ਪਾਲਣ ਕਰ ਸਕਦੇ ਹੋ ਇਸਨੂੰ ਸੈਟਅਪ ਕਰਨ ਲਈ।

Miniconda ਇੰਸਟਾਲ ਹੋਣ ਤੋਂ ਬਾਅਦ, ਤੁਹਾਨੂੰ [ਰੈਪੋ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ਕਲੋਨ ਕਰਨੀ ਪਵੇਗੀ (ਜੇ ਪਹਿਲਾਂ ਨਹੀਂ ਕੀਤੀ)

ਅਗਲਾ ਕਦਮ ਵਰਚੁਅਲ ਇਨਵਾਇਰਨਮੈਂਟ ਬਣਾਉਣਾ ਹੈ। Conda ਨਾਲ ਇਹ ਕਰਨ ਲਈ, ਇੱਕ ਨਵੀਂ ਇਨਵਾਇਰਨਮੈਂਟ ਫਾਈਲ (_environment.yml_) ਬਣਾਓ। ਜੇ ਤੁਸੀਂ Codespaces ਵਰਤ ਰਹੇ ਹੋ ਤਾਂ ਇਸਨੂੰ `.devcontainer` ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਬਣਾਓ, ਇਸ ਤਰ੍ਹਾਂ `.devcontainer/environment.yml`।

ਆਪਣੀ ਇਨਵਾਇਰਨਮੈਂਟ ਫਾਈਲ ਵਿੱਚ ਹੇਠਾਂ ਦਿਤਾ ਕੋਡ ਪੇਸਟ ਕਰੋ:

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

ਜੇ ਤੁਹਾਨੂੰ conda ਵਰਤਦੇ ਸਮੇਂ ਤਰੁੱਟੀਆਂ ਆ ਰਹੀਆਂ ਹਨ, ਤਾਂ ਤੁਸੀਂ ਮੈਨੁਅਲੀ ਤੌਰ 'ਤੇ Microsoft AI ਲਾਇਬ੍ਰੇਰੀਜ਼ ਨੂੰ ਟਰਮੀਨਲ ਵਿੱਚ ਹੇਠਾਂ ਦਿੱਤੇ ਕਮਾਂਡ ਨਾਲ ਇੰਸਟਾਲ ਕਰ ਸਕਦੇ ਹੋ.

```
conda install -c microsoft azure-ai-ml
```

ਇਨਵਾਇਰਨਮੈਂਟ ਫ਼ਾਈਲ ਉਹ ਨਿਰਭਰਤਾਵਾਂ ਦਰਸਾਉਂਦੀ ਹੈ ਜਿਨ੍ਹਾਂ ਦੀ ਸਾਨੂੰ ਲੋੜ ਹੈ। `<environment-name>` ਉਸ ਨਾਮ ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ ਜੋ ਤੁਸੀਂ ਆਪਣੇ Conda ਇਨਵਾਇਰਨਮੈਂਟ ਲਈ ਵਰਤਣਾ ਚਾਹੁੰਦੇ ਹੋ, ਅਤੇ `<python-version>` Python ਦਾ ਉਹ ਵਰਜਨ ਹੈ ਜਿਸਨੂੰ ਤੁਸੀਂ ਵਰਤਣਾ ਚਾਹੁੰਦੇ ਹੋ। ਪਾਠ 17 ਲਈ, `3.11` ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਵਰਜਨ ਚੁਣੋ ਅਤੇ ਸਿਰਫ਼ ਇਸ ਆਮ ਇਨਵਾਇਰਨਮੈਂਟ 'ਤੇ ਨਿਰਭਰ ਰਹਿਣ ਦੀ ਬਜਾਏ ਇਸ ਦੀਆਂ ਪਾਠ-ਵਿਸ਼ੇਸ਼ ਲੋੜਾਂ ਇੰਸਟਾਲ ਕਰੋ।

ਇਹ ਹੋ ਜਾਣ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਹੇਠਾਂ ਦਿੱਤੇ ਕਮਾਂਡਾਂ ਨੂੰ ਚਲਾਕੇ ਆਪਣਾ Conda ਇਨਵਾਇਰਨਮੈਂਟ ਬਣਾਉਂਦੇ ਹੋ:

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer ਸਬ ਪਾਥ ਸਿਰਫ ਕੋਡਸਪੇਸ ਸੈਟਅਪਸ ਲਈ ਲਾਗੂ ਹੁੰਦਾ ਹੈ
conda activate ai4beg
```

ਗਰ ਕੋਈ ਸਮੱਸਿਆ ਹੋਵੇ ਤਾਂ [Conda ਇਨਵਾਇਰਨਮੈਂਟਸ ਦੀ ਗਾਈਡ](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ਨੂੰ ਦੇਖੋ।

### Python ਸਹਾਇਤਾ ਐਕਸਟੈਂਸ਼ਨ ਦੇ ਨਾਲ Visual Studio Code ਦੀ ਵਰਤੋਂ

ਅਸੀਂ ਇਸ ਕੋਰਸ ਲਈ [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) ਐਡੀਟਰ ਨੂੰ [Python ਸਹਾਇਤਾ ਐਕਸਟੈਂਸ਼ਨ](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ਨਾਲ ਵਰਤਣ ਦੀ ਸਿਫਾਰਸ਼ ਕਰਦੇ ਹਾਂ। ਇਹ ਸਿਫਾਰਸ਼ ਹੈ, ਲਾਜ਼ਮੀ ਨਹੀਂ।

> **ਨੋਟ**: ਕੋਰਸ ਰੈਪੋਜ਼ ਨੂੰ VS Code ਵਿੱਚ ਖੋਲ੍ਹ ਕੇ, ਤੁਹਾਡੇ ਕੋਲ ਪ੍ਰੋਜੈਕਟ ਨੂੰ ਕੰਟੇਨਰ ਵਿੱਚ ਸੈਟਅਪ ਕਰਨ ਦਾ ਵਿਕਲਪ ਹੈ। ਇਹ [ਖਾਸ `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ਡਾਇਰੈਕਟਰੀ ਦੀ ਕਾਰਨ ਹੈ ਜੋ ਕੋਰਸ ਰੈਪੋਜ਼ ਵਿੱਚ ਮਿਲਦੀ ਹੈ। ਇਸ ਬਾਰੇ ਬਾਅਦ ਵਿੱਚ ਹੋਰ ਜਾਣਕਾਰੀ ਦਿੱਤੀ ਜਾਵੇਗੀ।

> **ਨੋਟ**: ਜਦੋਂ ਤੁਸੀਂ ਰੈਪੋਜ਼ ਨੂੰ ਕਲੋਨ ਕਰਕੇ VS Code ਵਿੱਚ ਖੋਲ੍ਹੋਗੇ, ਤਾਂ ਇਹ ਆਪਣੇ ਆਪ ਤੁਹਾਨੂੰ Python ਸਹਾਇਤਾ ਐਕਸਟੈਂਸ਼ਨ ਇੰਸਟਾਲ ਕਰਨ ਦੀ ਸਿਫਾਰਸ਼ ਕਰੇਗਾ।

> **ਨੋਟ**: ਜੇ VS Code ਤੁਹਾਨੂੰ ਰੈਪੋਜ਼ ਨੂੰ ਕੰਟੇਨਰ ਵਿੱਚ ਮੁੜ ਖੋਲ੍ਹਣ ਲਈ ਕਹੇ, ਤਾਂ ਇਹ ਬੇਨਤੀ ਮਨਜ਼ੂਰ ਨਾ ਕਰੋ ਤਾਂ ਜੋ ਤੁਸੀਂ locally ਇੰਸਟਾਲ ਕੀਤਾ Python ਵਰਤ ਸਕੋ।

### ਬਰਾਊਜ਼ਰ ਵਿੱਚ Jupyter ਵਰਤਣਾ

ਤੁਸੀਂ ਪ੍ਰੋਜੈਕਟ 'ਤੇ ਆਪਣੇ ਬਰਾਊਜ਼ਰ ਵਿੱਚ ਸੀਧਾ [Jupyter ਮਾਹੌਲ](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦੇ ਹੋ। ਕਲਾਸਿਕ Jupyter ਅਤੇ [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ਦੋਹਾਂ ਇੱਕ ਸੁਖਦਾਈ ਵਿਕਾਸ ਮਾਹੌਲ ਦਿੰਦੇ ਹਨ ਜਿਸ ਵਿੱਚ ਆਟੋ-ਕంపਲੀਸ਼ਨ, ਕੋਡ ਹਾਈਲਾਈਟਿੰਗ ਵਰਗੀਆਂ ਸੁਵਿਧਾਵਾਂ ਸ਼ਾਮਲ ਹਨ।

ਸਥਾਨਕ ਤੌਰ 'ਤੇ Jupyter ਚਲਾਉਣ ਲਈ, ਟਰਮੀਨਲ/ਕਮਾਂਡ ਲਾਈਨ ਵਿੱਚ ਜਾਓ, ਕੋਰਸ ਡਾਇਰੈਕਟਰੀ ਨੂੰ ਖੋਲ੍ਹੋ ਅਤੇ ਇਹ ਚਲਾਓ:

```bash
jupyter notebook
```

ਜਾਂ

```bash
jupyterhub
```

ਇਹ ਇੱਕ Jupyter ਇੰਸਟੈਂਸ ਸ਼ੁਰੂ ਕਰੇਗਾ ਅਤੇ ਇਸ ਤੱਕ ਪਹੁੰਚ ਲਈ URL ਕਮਾਂਡ ਲਾਈਨ ਵਿੰਡੋ ਵਿੱਚ ਦਿਖਾਇਆ ਜਾਵੇਗਾ।

ਜਦੋਂ ਤੁਸੀਂ URL ਤੇ ਪਹੁੰਚੋਗੇ, ਤਾਂ ਤੁਹਾਨੂੰ ਕੋਰਸ ਦੀ ਢਾਂਚਾ ਅਤੇ ਕਿਸੇ ਵੀ `*.ipynb` ਫਾਈਲ ਤੱਕ ਨੈਵੀਗੇਟ ਕਰਨ ਦੀ ਸਮਰੱਥਾ ਮਿਲੇਗੀ। ਉਦਾਹਰਣ ਵਜੋਂ, `08-building-search-applications/python/oai-solution.ipynb`।

### ਕੰਟੇਨਰ ਵਿੱਚ ਚਲਾਉਣਾ

ਤੁਹਾਡੇ ਕਮਪਿਊਟਰ ਜਾਂ Codespace 'ਤੇ ਸਾਰਾ ਸੈਟਅਪ ਕਰਨ ਦੀ ਥਾਂ, ਤੁਸੀਂ [ਕੰਟੇਨਰ](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>) ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦੇ ਹੋ। ਕੋਰਸ ਰੈਪੋਜ਼ ਦੀ ਖਾਸ `.devcontainer` ਫੋਲਡਰ VS Code ਨੂੰ ਪ੍ਰੋਜੈਕਟ ਨੂੰ ਕੰਟੇਨਰ ਵਿੱਚ ਸੈਟਅਪ ਕਰਨ ਦੀ ਆਗਿਆ ਦਿੰਦਾ ਹੈ। Codespaces ਦੇ ਬਾਹਰ, ਇਹ Docker ਇੰਸਟਾਲ ਕਰਨ ਦੀ ਲੋੜ ਹੋਵੇਗੀ, ਅਤੇ ਇਹ ਕਾਫੀ ਧਿਆਨ-ਮੰਗਦਾ ਕੰਮ ਹੈ, ਇਸ ਲਈ ਅਸੀਂ ਇਸਨੂੰ ਸਿਰਫ ਉਹਨਾਂ ਲਈ ਸੁਝਾਵਾਂ ਦੇਂਦੇ ਹਾਂ ਜਿਨ੍ਹਾਂ ਕੋਲ ਕੰਟੇਨਰਾਂ ਨਾਲ ਕੰਮ ਕਰਨ ਦਾ ਤਜ਼ਰਬਾ ਹੈ।

ਜਦੋਂ GitHub Codespaces ਵਰਤ ਰਹੇ ਹੋ, ਆਪਣੇ API ਕੁੰਜੀਆਂ ਨੂੰ ਸੁਰੱਖਿਅਤ ਰੱਖਣ ਦਾ ਸਭ ਤੋਂ ਵਧੀਆ ਤਰੀਕਾ Codespace Secrets ਦੀ ਵਰਤੋਂ ਕਰਨਾ ਹੈ। ਕਿਰਪਾ ਕਰਕੇ [Codespaces secrets management](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ਦੀ ਗਾਈਡ ਨੂੰ ਪਾਲਣ ਕਰੋ ਇਸ ਬਾਰੇ ਹੋਰ ਜਾਣਣ ਲਈ।


## ਪਾਠ ਅਤੇ ਤਕਨੀਕੀ ਜ਼ਰੂਰਤਾਂ

ਕੋਰਸ ਵਿੱਚ "ਸਿੱਖੋ" ਵਾਲੇ ਪਾਠ ਹਨ ਜੋ ਜਨਰੇਟਿਵ AI ਦੀਆਂ ਸੰਕਲਪਾਵਾਂ ਨੂੰ ਸਮਝਾਉਂਦੇ ਹਨ ਅਤੇ "ਬਣਾਉ" ਵਾਲੇ ਪਾਠ ਹਨ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਹੱਥੋਂ-ਹੱਥ ਕੋਡ ਉਦਾਹਰਨਾਂ ਹਨ, ਦੋਹਾਂ **Python** ਅਤੇ **TypeScript** ਵਿੱਚ ਜਿੱਥੇ ਸੰਭਵ ਹੋਵੇ।

ਕੋਡਿੰਗ ਪਾਠਾਂ ਲਈ, ਅਸੀਂ Microsoft Foundry ਵਿੱਚ Azure OpenAI ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਾਂ। ਤੁਹਾਨੂੰ Azure ਦੀ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਅਤੇ API ਕੁੰਜੀ ਦੀ ਲੋੜ ਹੋਵੇਗੀ। ਐਕਸੈੱਸ ਖੁੱਲ੍ਹਾ ਹੈ - ਕੋਈ ਐਪਲੀਕੇਸ਼ਨ ਲੋੜੀਂਦੀ ਨਹੀਂ - ਇਸ ਲਈ ਤੁਸੀਂ [Microsoft Foundry ਰਿਸੋਰਸ ਬਣਾ ਕੇ ਅਤੇ ਮਾਡਲ ਨਿਯੁਕਤ ਕਰਕੇ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ਆਪਣਾ endpoint ਅਤੇ ਕੁੰਜੀ ਪ੍ਰਾਪਤ ਕਰ ਸਕਦੇ ਹੋ।

ਹਰ ਕੋਡਿੰਗ ਪਾਠ ਵਿੱਚ ਇੱਕ `README.md` ਫਾਈਲ ਵੀ ਸ਼ਾਮਿਲ ਹੈ ਜਿੱਥੇ ਤੁਸੀਂ ਕੋਡ ਅਤੇ ਨਤੀਜੇ ਵਿਖ ਸਕਦੇ ਹੋ ਬਿਨਾਂ ਕੁਝ ਚਲਾਏ।

## Azure OpenAI ਸਰਵਿਸ ਦੀ ਪਹਿਲੀ ਵਰਤੋਂ

ਜੇ ਤੁਸੀਂ Azure OpenAI ਸਰਵਿਸ ਦੀ ਪਹਿਲੀ ਵਾਰੀ ਵਰਤੋਂ ਕਰ ਰਹੇ ਹੋ, ਕਿਰਪਾ ਕਰਕੇ ਇਸ ਗਾਈਡ ਨੂੰ ਫਾਲੋ ਕਰੋ ਕਿ ਕਿਵੇਂ [Azure OpenAI ਸਰਵਿਸ ਸਾਂਬੰਧੀ ਰਿਸੋਰਸ ਬਣਾਉਣਾ ਤੇ ਨਿਯੁਕਤ ਕਰਨਾ ਹੈ।](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API ਦੀ ਪਹਿਲੀ ਵਰਤੋਂ

ਜੇ ਤੁਸੀਂ OpenAI API ਦੀ ਪਹਿਲੀ ਵਾਰੀ ਵਰਤੋਂ ਕਰ ਰਹੇ ਹੋ, ਕਿਰਪਾ ਕਰਕੇ [Interface ਬਣਾਉਣ ਅਤੇ ਵਰਤਣ](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst) ਬਾਰੇ ਗਾਈਡ ਨੂੰ ਪਾਲਣ ਕਰੋ।

## ਹੋਰ ਸਿੱਖਣ ਵਾਲਿਆਂ ਨਾਲ ਮਿਲੋ

ਅਸੀਂ ਆਪਣੇ ਅਧਿਕਾਰਕ [AI Community Discord ਸਰਵਰ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) ਵਿੱਚ ਹੋਰ ਸਿੱਖਣ ਵਾਲਿਆਂ ਨਾਲ ਮਿਲਣ ਲਈ ਚੈਨਲ ਬਣਾਏ ਹਨ। ਇਹ ਇੱਕ ਵਧੀਆ ਤਰੀਕਾ ਹੈ ਹੋਰ ਉਹੀ ਵਿਚਾਰ ਵਾਲੇ ਉਦਯਮੀ, ਬਿਲਡਰ, ਵਿਦਿਆਰਥੀ ਅਤੇGenerative AI ਵਿੱਚ ਮਾਹਿਰ ਹੋਣ ਚਾਹੁੰਨ ਵਾਲਿਆਂ ਨਾਲ ਨੈਟਵਰਕਿੰਗ ਕਰਨ ਦਾ।

[![Join discord channel](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

ਪ੍ਰੋਜੈਕਟ ਟੀਮ ਵੀ ਇਸ Discord ਸਰਵਰ 'ਤੇ ਕਿਸੇ ਵੀ ਸਿੱਖਿਆਰਥੀ ਦੀ ਮਦਦ ਲਈ ਮੌਜੂਦ ਰਹੇਗੀ।

## ਯੋਗਦਾਨ ਦਿਓ

ਇਹ ਕੋਰਸ ਇਕ ਖੁੱਲ੍ਹਾ ਸ੍ਰੋਤ ਉਪਕ੍ਰਮ ਹੈ। ਜੇ ਤੁਸੀਂ ਸੁਧਾਰ ਜਾਂ ਸਮੱਸਿਆਵਾਂ ਵੇਖਦੇ ਹੋ, ਕਿਰਪਾ ਕਰਕੇ ਇੱਕ [ਪੁੱਲ ਰਿਕਵੇਸਟ](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ਬਣਾਓ ਜਾਂ ਇੱਕ [GitHub ਇਸ਼ੂ](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) ਲੌਗ ਕਰੋ।

ਪ੍ਰੋਜੈਕਟ ਟੀਮ ਸਾਰੇ ਯੋਗਦਾਨਾਂ ਦਾ ਟ੍ਰੈਕ ਰੱਖੇਗੀ। ਖੁੱਲ੍ਹੇ ਸ੍ਰੋਤ ਵਿੱਚ ਯੋਗਦਾਨ ਦੇਣਾGenerative AI ਵਿੱਚ ਤੁਹਾਡਾ ਕਰੀਅਰ ਬਣਾਉਣ ਲਈ ਸ਼ਾਨਦਾਰ ਤਰੀਕਾ ਹੈ।

ਜ਼ਿਆਦਾਤਰ ਯੋਗਦਾਨਾਂ ਲਈ ਤੁਹਾਨੂੰ ਇੱਕ Contributor License Agreement (CLA) ਨਾਲ ਸਹਿਮਤ ਹੋਣਾ ਪੈਂਦਾ ਹੈ ਜੋ ਘੋਸ਼ਣਾ ਕਰਦਾ ਹੈ ਕਿ ਤੁਹਾਡੇ ਕੋਲ ਇਹ ਹੱਕ ਹੈ ਅਤੇ ਤੁਸੀਂ ਅਸਲ ਵਿੱਚ ਸਾਡੇ ਨੂੰ ਤੁਹਾਡੇ ਯੋਗਦਾਨ ਦੀ ਵਰਤੋਂ ਕਰਨ ਦੇ ਅਧਿਕਾਰ ਦਿੰਦੇ ਹੋ। ਵੇਰਵੇ ਲਈ, [CLA, Contributor License Agreement ਵੈੱਬਸਾਈਟ](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst) ਵੇਖੋ।

ਮਹੱਤਵਪੂਰਣ: ਇਸ ਰੈਪੋ ਵਿੱਚ ਟੈਕਸਟ ਦਾ ਅਨੁਵਾਦ ਕਰਦੇ ਸਮੇਂ ਕਿਰਪਾ ਕਰਕੇ ਇਹ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਸੀਂ ਮਸ਼ੀਨ ਅਨੁਵਾਦ ਦੀ ਵਰਤੋਂ ਨਾ ਕਰੋ। ਅਸੀਂ ਅਨੁਵਾਦਾਂ ਦੀ ਸਮੁਦਾਇਕ ਜਾਂਚ ਕਰਾਂਗੇ, ਇਸ ਲਈ ਕਿਰਪਾ ਕਰਕੇ ਸਿਰਫ ਉਹਨਾਂ ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਅਨੁਵਾਦ ਲਈ ਸਹਯੋਗ ਦਿਉ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਤੁਸੀਂ ਪ੍ਰਵੀਣ ਹੋ।


ਜਦੋਂ ਤੁਸੀਂ ਇੱਕ ਪੁਲ ਰਿਕਵੇਸਟ ਸਬਮਿਟ ਕਰਦੇ ਹੋ, ਤਾਂ ਇੱਕ CLA-ਬੋਟ ਆਟੋਮੈਟਿਕ ਤੌਰ 'ਤੇ ਇਹ ਨਿਰਧਾਰਤ ਕਰੇਗਾ ਕਿ ਕੀ ਤੁਹਾਨੂੰ CLA ਪ੍ਰਦਾਨ ਕਰਨ ਦੀ ਲੋੜ ਹੈ ਅਤੇ PR ਨੂੰ ਢੰਗ ਨਾਲ ਸਜਾਏਗਾ (ਜਿਵੇਂ ਕਿ ਲੇਬਲ, ਟਿੱਪਣੀ)। ਸਿਰਫ ਬੋਟ ਵੱਲੋਂ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ। ਤੁਹਾਨੂੰ ਸਾਡੇ ਸਾਰੇ ਰਿਪੋਜ਼ਟਰੀਜ਼ ਲਈ ਇਹ ਕੇਵਲ ਇੱਕ ਵਾਰੀ ਹੀ ਕਰਨਾ ਪਵੇਗਾ।

ਇਸ ਪ੍ਰੋਜੈਕਟ ਨੇ [ਮਾਈਕ੍ਰੋਸਾਫਟ ਦੀ ਓਪਨ ਸੋਰਸ ਆਚਾਰ ਸੰਹਿਤਾ](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst) ਅਪਣਾਈ ਹੈ। ਹੋਰ ਜਾਣਕਾਰੀ ਲਈ ਆਚਾਰ ਸੰਹਿਤਾ ਬਾਰੇ ਅਕਸਰ ਪੁੱਛੇ ਜਾਂਦੇ ਸਵਾਲ ਪੜ੍ਹੋ ਜਾਂ ਹੋਰ ਸਵਾਲਾਂ ਜਾਂ ਟਿੱਪਣੀਆਂ ਲਈ [ਓਪਨਕੋਡ ਨੂੰ ਈਮੇਲ ਕਰੋ](mailto:opencode@microsoft.com)।

## ਚਲੋ ਸ਼ੁਰੂ ਕਰੀਏ

ਹੁਣ ਜਦੋਂ ਤੁਸੀਂ ਇਸ ਕੋਰਸ ਨੂੰ ਪੂਰਾ ਕਰਨ ਲਈ ਜ਼ਰੂਰੀ ਕਦਮ ਲਏ ਹਨ, ਆਓ ਸ਼ੁਰੂ ਕਰੀਏ [ਜਨਰੇਟਿਵ AI ਅਤੇ LLMs ਦਾ ਪਰਿਚਯ](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst) ਲਈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->