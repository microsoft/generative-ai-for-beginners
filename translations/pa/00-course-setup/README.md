# ਇਸ ਕੋਰਸ ਦੀ ਸ਼ੁਰੂਆਤ

ਅਸੀਂ ਬਹੁਤ ਉਤਸ਼ਾਹਿਤ ਹਾਂ ਕਿ ਤੁਸੀਂ ਇਹ ਕੋਰਸ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਵੇਖੋ ਕਿ ਜਨਰੇਟਿਵ AI ਨਾਲ ਤੁਹਾਨੂੰ ਕੀ ਬਣਾਉਣ ਦੀ ਪ੍ਰੇਰਣਾ ਮਿਲਦੀ ਹੈ!

ਤੁਹਾਡੀ ਸਫਲਤਾ ਯਕੀਨੀ ਬਣਾਉਣ ਲਈ, ਇਸ ਪੰਨੇ 'ਤੇ ਸੈੱਟਅੱਪ ਦੇ ਪੜਾਅ, ਤਕਨੀਕੀ ਲੋੜਾਂ ਅਤੇ ਲੋੜ ਪੈਣ 'ਤੇ ਮਦਦ ਕਿੱਥੋਂ ਮਿਲੇਗੀ, ਇਸ ਬਾਰੇ ਦੱਸਿਆ ਗਿਆ ਹੈ।

## ਸੈੱਟਅੱਪ ਦੇ ਪੜਾਅ

ਇਹ ਕੋਰਸ ਸ਼ੁਰੂ ਕਰਨ ਲਈ, ਤੁਹਾਨੂੰ ਹੇਠਾਂ ਦਿੱਤੇ ਪੜਾਅ ਪੂਰੇ ਕਰਨੇ ਹੋਣਗੇ।

ਪਹਿਲਾਂ ਚੁਣੋ ਕਿ ਤੁਹਾਡਾ **ਮਾਡਲ** ਕਿੱਥੇ ਚੱਲੇਗਾ। ਆਪਣੇ ਲੈਪਟਾਪ 'ਤੇ Python ਚਲਾਉਣ ਨਾਲ
ਪਾਠ ਆਪਣੇ-ਆਪ ਆਫ਼ਲਾਈਨ ਨਹੀਂ ਹੋ ਜਾਂਦਾ: ਕਲਾਊਡ ਦੇ ਨਮੂਨੇ ਅਜੇ ਵੀ ਬੇਨਤੀਆਂ ਭੇਜਦੇ ਹਨ
ਉਸ ਪ੍ਰਦਾਤਾ ਨੂੰ ਜਿਸ ਲਈ ਉਹ ਸੰਰਚਿਤ ਹਨ। ਮਾਡਲ ਚੁਣਨ ਜਾਂ ਡਿਪਲੌਇਮੈਂਟ ਲਈ ਭੁਗਤਾਨ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ [ਪ੍ਰਦਾਤਾ ਅਤੇ ਲਾਈਫਸਾਈਕਲ ਗਾਈਡ ਵੇਖੋ](./03-providers.md?WT.mc_id=academic-105485-koreyst)
।

| ਤੁਹਾਡਾ ਟੀਚਾ | ਸ਼ੁਰੂਆਤੀ ਬਿੰਦੂ |
| --- | --- |
| Microsoft Foundry ਦੇ ਕਲਾਊਡ ਮਾਡਲ ਵਰਤੋ | ਇਸ ਦੀ ਪਾਲਣਾ ਕਰੋ [ਕਲਾਊਡ ਪ੍ਰਦਾਤਾ ਸੈੱਟਅੱਪ](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal)। ਹਰ ਮਾਡਲ ਲਈ ਡਿਪਲੌਇਮੈਂਟ, ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਪ੍ਰਮਾਣੀਕਰਨ ਵਿਧੀ ਅਤੇ ਲਾਈਫਸਾਈਕਲ ਜਾਂਚ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ। |
| API ਕੁੰਜੀਆਂ ਬੰਦ ਵਾਲਾ Foundry ਸਰੋਤ ਵਰਤੋ | ਇਹ ਵਰਤੋ [ਬਿਨਾਂ ਕੁੰਜੀ ਵਾਲਾ Lesson 06 Python ਨਮੂਨਾ](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) ਜਾਂ Lesson 17 ਦਾ ਆਪਣਾ ਸੈੱਟਅੱਪ। ਕੁੰਜੀ-ਆਧਾਰਿਤ ਹੋਰ ਨਮੂਨਿਆਂ ਨੂੰ ਅਨੁਕੂਲਿਤ ਕਰਨਾ ਪਵੇਗਾ; ਸਿਰਫ਼ CLI ਵਿੱਚ ਸਾਈਨ-ਇਨ ਕਰਨ ਨਾਲ ਉਹਨਾਂ ਦਾ ਪ੍ਰਮਾਣੀਕਰਨ ਨਹੀਂ ਬਦਲਦਾ। |
| ਡਾਊਨਲੋਡ ਕੀਤਾ ਮਾਡਲ ਆਪਣੇ ਡਿਵਾਈਸ 'ਤੇ ਜਾਂਚੋ | ਇਸ ਦੀ ਪਾਲਣਾ ਕਰੋ [Foundry Local ਟੈਕਸਟ ਡਾਇਗਨੋਸਟਿਕ](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)। ਇਹ ਵਿਕਲਪਿਕ ਪੂਰਵ-ਝਲਕ ਜਾਂਚ ਹੈ, ਛੇ ਮਹੀਨਿਆਂ ਲਈ ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਕਲਾਊਡ ਲੈਬਾਂ ਦਾ ਬਦਲ ਨਹੀਂ। ਇਸਨੂੰ Codespaces ਤੋਂ ਬਾਹਰ, ਮੂਲ ਰੂਪ ਵਿੱਚ ਚਲਾਓ। |

### 1. ਇਸ ਰਿਪੋ ਨੂੰ ਫੋਰਕ ਕਰੋ

[ਇਸ ਪੂਰੇ ਰਿਪੋ ਨੂੰ ਫੋਰਕ ਕਰੋ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ਤਾਂ ਜੋ ਤੁਸੀਂ ਇਸਨੂੰ ਆਪਣੇ GitHub ਖਾਤੇ ਵਿੱਚ ਰੱਖ ਕੇ ਕੋਈ ਵੀ ਕੋਡ ਬਦਲ ਸਕੋ ਅਤੇ ਚੁਣੌਤੀਆਂ ਪੂਰੀਆਂ ਕਰ ਸਕੋ। ਤੁਸੀਂ [ਸਟਾਰ ਵੀ ਕਰ ਸਕਦੇ ਹੋ (🌟) ਇਸ ਰਿਪੋ ਨੂੰ](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ਤਾਂ ਜੋ ਇਸਨੂੰ ਅਤੇ ਇਸ ਨਾਲ ਸਬੰਧਤ ਰਿਪੋਜ਼ ਨੂੰ ਆਸਾਨੀ ਨਾਲ ਲੱਭ ਸਕੋ।

### 2. ਇੱਕ codespace ਬਣਾਓ

ਕੋਡ ਚਲਾਉਂਦੇ ਸਮੇਂ ਨਿਰਭਰਤਾ-ਸਬੰਧੀ ਸਮੱਸਿਆਵਾਂ ਤੋਂ ਬਚਣ ਲਈ, ਅਸੀਂ ਸਿਫ਼ਾਰਸ਼ ਕਰਦੇ ਹਾਂ ਕਿ ਇਹ ਕੋਰਸ [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

ਆਪਣੇ ਫੋਰਕ ਵਿੱਚ: **Code -> Codespaces -> New on main**

![codespace ਬਣਾਉਣ ਲਈ ਬਟਨ ਦਿਖਾਉਂਦਾ ਡਾਇਲਾਗ](../../../translated_images/pa/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI ਉਦਾਹਰਨਾਂ ਲਈ ਇੱਕ ਸੀਕ੍ਰੇਟ ਜੋੜੋ

1. ⚙️ ਗੀਅਰ ਆਈਕਨ -> Command Pallete-> Codespaces : Manage user secret -> ਇੱਕ ਨਵਾਂ ਸੀਕ੍ਰੇਟ ਜੋੜੋ।
2. ਨਾਮ OPENAI_API_KEY, ਆਪਣੀ ਕੁੰਜੀ ਪੇਸਟ ਕਰੋ ਅਤੇ Save ਦਬਾਓ।

ਲਈ [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ਇਹ API-ਕੁੰਜੀ ਵਾਲਾ ਪੜਾਅ ਛੱਡ ਦਿਓ। ਇਸਦੇ Python ਅਤੇ .NET ਨਮੂਨੇ Foundry ਪ੍ਰੋਜੈਕਟ ਨਾਲ Microsoft Entra ID ਸਾਈਨ-ਇਨ ਵਰਤਦੇ ਹਨ। ਪਾਠ ਦੇ ਆਪਣੇ ਨਿਰਭਰਤਾ ਅਤੇ ਵਾਤਾਵਰਣ ਸੈੱਟਅੱਪ ਦੀ ਪਾਲਣਾ ਕਰੋ, ਜਿਸ ਵਿੱਚ Python 3.12+ ਵੀ ਸ਼ਾਮਲ ਹੈ (3.14.11 ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ) ਜਾਂ .NET 8 SDK ਜਾਂ ਇਸ ਤੋਂ ਨਵਾਂ।

### 3. ਅੱਗੇ ਕੀ?

| ਮੈਂ ਚਾਹੁੰਦਾ/ਚਾਹੁੰਦੀ ਹਾਂ…          | ਇੱਥੇ ਜਾਓ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ਪਾਠ 1 ਸ਼ੁਰੂ ਕਰੋ      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ਆਫ਼ਲਾਈਨ ਕੰਮ ਕਰੋ        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| ਇੱਕ LLM ਪ੍ਰਦਾਤਾ ਸੈੱਟਅੱਪ ਕਰੋ | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| ਹੋਰ ਸਿਖਿਆਰਥੀਆਂ ਨੂੰ ਮਿਲੋ | [ਸਾਡੇ Discord ਨਾਲ ਜੁੜੋ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ


| ਲੱਛਣ                                   | ਹੱਲ                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| ਕੰਟੇਨਰ ਬਣਾਉਣ ਦੀ ਪ੍ਰਕਿਰਿਆ ਅਟਕੀ ਹੋਈ ਹੈ > 10 ਮਿੰਟ            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | Terminal ਜੁੜਿਆ ਨਹੀਂ; ਕਲਿੱਕ ਕਰੋ **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI ਤੋਂ            | ਗਲਤ / ਮਿਆਦ ਪੁੱਗੀ `OPENAI_API_KEY`                                |
| VS Code ਵਿੱਚ “Dev container mounting…” ਦਿਖਦਾ ਹੈ   | ਬ੍ਰਾਊਜ਼ਰ ਟੈਬ ਰਿਫ਼੍ਰੈਸ਼ ਕਰੋ—ਕਈ ਵਾਰ Codespaces ਦਾ ਕਨੈਕਸ਼ਨ ਟੁੱਟ ਜਾਂਦਾ ਹੈ   |
| Notebook kernel ਗੁੰਮ ਹੈ                   | Notebook ਮੀਨੂ ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-ਆਧਾਰਿਤ ਸਿਸਟਮ:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ਸੋਧੋ `.env` File**: ਖੋਲ੍ਹੋ `.env` ਫ਼ਾਈਲ ਕਿਸੇ ਟੈਕਸਟ ਐਡੀਟਰ ਵਿੱਚ (ਜਿਵੇਂ VS Code, Notepad++ ਜਾਂ ਕੋਈ ਹੋਰ ਐਡੀਟਰ)। ਫ਼ਾਈਲ ਵਿੱਚ ਹੇਠ ਲਿਖੀਆਂ ਲਾਈਨਾਂ ਸ਼ਾਮਲ ਕਰੋ ਅਤੇ ਪਲੇਸਹੋਲਡਰਾਂ ਦੀ ਥਾਂ ਆਪਣੇ ਅਸਲ Microsoft Foundry Models ਐਂਡਪੌਇੰਟ ਅਤੇ ਕੁੰਜੀ ਪਾਓ (ਵੇਖੋ [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ਇਹ ਕਿਵੇਂ ਪ੍ਰਾਪਤ ਕਰਨੇ ਹਨ:):

   > **ਨੋਟ:** ਵਰਤੋ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ਹੋਸਟ ਕੀਤੇ ਮਾਡਲਾਂ ਲਈ। [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ਮਾਡਲ API ਕੁੰਜੀਆਂ ਦੀ ਬਜਾਏ Microsoft Entra ID ਵਰਤਦਾ ਹੈ; ਪਾਠ ਵਿੱਚ ਦਿੱਤੇ ਸੈੱਟਅੱਪ ਦੀ ਪਾਲਣਾ ਕਰੋ।

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ਫ਼ਾਈਲ ਸੰਭਾਲੋ**: ਤਬਦੀਲੀਆਂ ਸੰਭਾਲੋ ਅਤੇ ਟੈਕਸਟ ਐਡੀਟਰ ਬੰਦ ਕਰੋ।

5. **ਇੰਸਟਾਲ ਕਰੋ `python-dotenv`**: ਜੇਕਰ ਤੁਸੀਂ ਪਹਿਲਾਂ ਹੀ ਇੰਸਟਾਲ ਨਹੀਂ ਕੀਤਾ, ਤਾਂ ਤੁਹਾਨੂੰ ਇਹ ਇੰਸਟਾਲ ਕਰਨਾ ਪਵੇਗਾ `python-dotenv` ਪੈਕੇਜ, ਜੋ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਨੂੰ `.env` ਫ਼ਾਈਲ ਤੋਂ ਤੁਹਾਡੀ Python ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਲੋਡ ਕਰਦਾ ਹੈ। ਤੁਸੀਂ ਇਸਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਇੰਸਟਾਲ ਕਰ ਸਕਦੇ ਹੋ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **ਆਪਣੀ Python ਸਕ੍ਰਿਪਟ ਵਿੱਚ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਲੋਡ ਕਰੋ**: ਆਪਣੀ Python ਸਕ੍ਰਿਪਟ ਵਿੱਚ, ਵਰਤੋ `python-dotenv` ਪੈਕੇਜ, ਤਾਂ ਜੋ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਨੂੰ `.env` ਫ਼ਾਈਲ ਤੋਂ ਲੋਡ ਕੀਤਾ ਜਾ ਸਕੇ:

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

ਬੱਸ, ਹੋ ਗਿਆ! ਤੁਸੀਂ ਸਫਲਤਾਪੂਰਵਕ ਇੱਕ `.env` ਫ਼ਾਈਲ ਬਣਾਈ, ਆਪਣੇ Microsoft Foundry Models ਪ੍ਰਮਾਣ-ਪੱਤਰ ਜੋੜੇ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਆਪਣੀ Python ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਲੋਡ ਕੀਤਾ।

## ਆਪਣੇ ਕੰਪਿਊਟਰ 'ਤੇ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਕਿਵੇਂ ਚਲਾਉਣਾ ਹੈ

Python ਦੇ ਨਮੂਨੇ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਉਣ ਲਈ, [Python 3.14.11 ਇੰਸਟਾਲ ਕਰੋ](https://www.python.org/downloads/release/python-31411/) ਅਤੇ ਇਸ ਦੀ ਪਾਲਣਾ ਕਰੋ [ਸਥਾਨਕ ਸੈੱਟਅੱਪ ਗਾਈਡ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)। ਕੋਰਸ ਲਈ Python 3.12 ਘੱਟੋ-ਘੱਟ ਲੋੜ ਹੈ। Lesson 17 ਦੀਆਂ ਆਪਣੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਹਨ; ਇਸਦੇ .NET ਵਿਕਲਪ ਲਈ .NET 8 SDK ਜਾਂ ਇਸ ਤੋਂ ਨਵਾਂ ਲੋੜੀਂਦਾ ਹੈ।

ਫਿਰ ਰਿਪੋਜ਼ਟਰੀ ਵਰਤਣ ਲਈ, ਤੁਹਾਨੂੰ ਇਸਨੂੰ ਕਲੋਨ ਕਰਨਾ ਪਵੇਗਾ:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

ਸਭ ਕੁਝ ਚੈੱਕਆਉਟ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਸ਼ੁਰੂ ਕਰ ਸਕਦੇ ਹੋ!

## ਵਿਕਲਪਿਕ ਪੜਾਅ

### Miniconda ਇੰਸਟਾਲ ਕਰਨਾ

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ਇੰਸਟਾਲ ਕਰਨ ਲਈ ਇੱਕ ਹਲਕਾ ਇੰਸਟਾਲਰ ਹੈ [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ਅਤੇ ਕੁਝ ਪੈਕੇਜ ਵੀ।
Conda ਇੱਕ ਪੈਕੇਜ ਮੈਨੇਜਰ ਹੈ, ਜੋ ਵੱਖ-ਵੱਖ Python [**ਵਰਚੁਅਲ ਵਾਤਾਵਰਣਾਂ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ਅਤੇ ਪੈਕੇਜਾਂ ਵਿਚਕਾਰ ਸੈੱਟਅੱਪ ਕਰਨਾ ਅਤੇ ਬਦਲਣਾ ਆਸਾਨ ਬਣਾਉਂਦਾ ਹੈ। ਇਹ ਉਹ ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰਨ ਲਈ ਵੀ ਕੰਮ ਆਉਂਦਾ ਹੈ ਜੋ `pip`.

ਵਿੱਚ ਉਪਲਬਧ ਨਹੀਂ ਹਨ। ਤੁਸੀਂ ਇਸ ਦੀ ਪਾਲਣਾ ਕਰ ਸਕਦੇ ਹੋ [MiniConda ਇੰਸਟਾਲੇਸ਼ਨ ਗਾਈਡ](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ਇਸਨੂੰ ਸੈੱਟਅੱਪ ਕਰਨ ਲਈ।

Miniconda ਇੰਸਟਾਲ ਹੋਣ ਤੋਂ ਬਾਅਦ, ਤੁਹਾਨੂੰ ਕਲੋਨ ਕਰਨੀ ਪਵੇਗੀ [ਰਿਪੋਜ਼ਟਰੀ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ਜੇਕਰ ਤੁਸੀਂ ਪਹਿਲਾਂ ਹੀ ਇਹ ਨਹੀਂ ਕੀਤਾ)

ਦਿੱਤੀ ਗਈ `.devcontainer/environment.yml` ਫ਼ਾਈਲ ਵਰਤੋ। ਇਹ Conda ਦੇ
ਚੈਨਲ ਵਿੱਚ ਉਪਲਬਧ Python ਦਾ ਨਵਾਂ ਪੈਚ `defaults` 3.14 ਚੁਣਦੀ ਹੈ:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda ਵਿੱਚ ਰਿਲੀਜ਼ਾਂ Python.org ਨਾਲੋਂ ਦੇਰ ਨਾਲ ਆ ਸਕਦੀਆਂ ਹਨ। Python 3.14.11 ਦੀ ਬਿਲਕੁਲ ਸਹੀ ਰਿਲੀਜ਼ ਵਰਤਣ ਲਈ,
ਇਸ ਵਿੱਚ ਦਿੱਤੇ ਮੂਲ Python ਵਿਕਲਪ ਦੀ ਪਾਲਣਾ ਕਰੋ [ਸਥਾਨਕ ਸੈੱਟਅੱਪ ਗਾਈਡ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
ਆਪਣੀ ਲੋੜਾਂ ਵਾਲੀ ਫ਼ਾਈਲ ਵਾਲੇ ਪਾਠ ਲਈ, ਵੱਖਰਾ ਵਾਤਾਵਰਣ ਬਣਾਓ ਅਤੇ
SDK ਦੇ ਵੱਖ-ਵੱਖ ਸੈੱਟਾਂ ਨੂੰ ਮਿਲਾਉਣ ਦੀ ਬਜਾਏ ਉਹ ਲੋੜਾਂ ਇੰਸਟਾਲ ਕਰੋ।

ਇਹ ਹੋ ਜਾਣ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਆਪਣੀ ਕਮਾਂਡ ਲਾਈਨ/ਟਰਮੀਨਲ

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

ਵਿੱਚ ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ ਚਲਾ ਕੇ ਆਪਣਾ Conda ਵਾਤਾਵਰਣ ਬਣਾ ਸਕਦੇ ਹੋ। ਜੇ ਕੋਈ ਸਮੱਸਿਆ ਆਵੇ ਤਾਂ ਵੇਖੋ [Conda ਵਾਤਾਵਰਣ ਗਾਈਡ](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ।

### Python ਸਹਾਇਤਾ ਐਕਸਟੈਂਸ਼ਨ ਨਾਲ Visual Studio Code ਵਰਤਣਾ

ਅਸੀਂ ਸਿਫ਼ਾਰਸ਼ ਕਰਦੇ ਹਾਂ ਕਿ ਤੁਸੀਂ ਇਸ ਕੋਰਸ ਲਈ [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) ਐਡੀਟਰ ਦੇ ਨਾਲ [Python ਸਹਾਇਤਾ ਐਕਸਟੈਂਸ਼ਨ](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ਇੰਸਟਾਲ ਕਰੋ। ਹਾਲਾਂਕਿ, ਇਹ ਸਿਰਫ਼ ਸਿਫ਼ਾਰਸ਼ ਹੈ, ਕੋਈ ਲਾਜ਼ਮੀ ਲੋੜ ਨਹੀਂ।

> **ਨੋਟ**: VS Code ਵਿੱਚ ਕੋਰਸ ਰਿਪੋਜ਼ਟਰੀ ਖੋਲ੍ਹਣ ਨਾਲ, ਤੁਹਾਡੇ ਕੋਲ ਪ੍ਰੋਜੈਕਟ ਨੂੰ ਕੰਟੇਨਰ ਦੇ ਅੰਦਰ ਸੈੱਟਅੱਪ ਕਰਨ ਦਾ ਵਿਕਲਪ ਹੁੰਦਾ ਹੈ। ਇਸਦਾ ਕਾਰਨ ਕੋਰਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਮੌਜੂਦ [ਖ਼ਾਸ `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ਡਾਇਰੈਕਟਰੀ ਹੈ। ਇਸ ਬਾਰੇ ਅੱਗੇ ਹੋਰ ਜਾਣਕਾਰੀ।

> **ਨੋਟ**: ਜਦੋਂ ਤੁਸੀਂ VS Code ਵਿੱਚ ਡਾਇਰੈਕਟਰੀ ਕਲੋਨ ਕਰਕੇ ਖੋਲ੍ਹੋਗੇ, ਤਾਂ ਇਹ ਆਪਣੇ-ਆਪ ਤੁਹਾਨੂੰ Python ਸਹਾਇਤਾ ਐਕਸਟੈਂਸ਼ਨ ਇੰਸਟਾਲ ਕਰਨ ਦਾ ਸੁਝਾਅ ਦੇਵੇਗਾ।

> **ਨੋਟ**: ਜੇ VS Code ਤੁਹਾਨੂੰ ਰਿਪੋਜ਼ਟਰੀ ਨੂੰ ਕੰਟੇਨਰ ਵਿੱਚ ਮੁੜ ਖੋਲ੍ਹਣ ਲਈ ਕਹੇ, ਤਾਂ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਇੰਸਟਾਲ ਕੀਤਾ Python ਵਰਤਣ ਲਈ ਇਸ ਬੇਨਤੀ ਨੂੰ ਅਸਵੀਕਾਰ ਕਰੋ।

### ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ Jupyter ਵਰਤਣਾ

ਤੁਸੀਂ ਪ੍ਰੋਜੈਕਟ 'ਤੇ [Jupyter ਵਾਤਾਵਰਣ](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ਰਾਹੀਂ ਸਿੱਧਾ ਆਪਣੇ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਵੀ ਕੰਮ ਕਰ ਸਕਦੇ ਹੋ। ਕਲਾਸਿਕ Jupyter ਅਤੇ [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ਦੋਵੇਂ ਹੀ ਆਟੋ-ਕੰਪਲੀਸ਼ਨ, ਕੋਡ ਹਾਈਲਾਈਟਿੰਗ ਆਦਿ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਵਾਲਾ ਕਾਫ਼ੀ ਸੁਹਾਵਣਾ ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਪ੍ਰਦਾਨ ਕਰਦੇ ਹਨ।

Jupyter ਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਸ਼ੁਰੂ ਕਰਨ ਲਈ, ਟਰਮੀਨਲ/ਕਮਾਂਡ ਲਾਈਨ 'ਤੇ ਜਾਓ, ਕੋਰਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਜਾਓ ਅਤੇ ਇਹ ਚਲਾਓ:

```bash
jupyter notebook
```

ਜਾਂ

```bash
jupyterhub
```

ਇਸ ਨਾਲ Jupyter ਚੱਲ ਪਵੇਗਾ ਅਤੇ ਇਸ ਤੱਕ ਪਹੁੰਚਣ ਲਈ URL ਕਮਾਂਡ ਲਾਈਨ ਵਿੰਡੋ ਵਿੱਚ ਦਿਖਾਇਆ ਜਾਵੇਗਾ।

URL ਖੋਲ੍ਹਣ ਤੋਂ ਬਾਅਦ, ਤੁਹਾਨੂੰ ਕੋਰਸ ਦੀ ਰੂਪਰੇਖਾ ਦਿਖਾਈ ਦੇਣੀ ਚਾਹੀਦੀ ਹੈ ਅਤੇ ਤੁਸੀਂ ਕਿਸੇ ਵੀ `*.ipynb` ਫ਼ਾਈਲ 'ਤੇ ਜਾ ਸਕੋਗੇ। ਉਦਾਹਰਨ ਲਈ, `08-building-search-applications/python/oai-solution.ipynb`.

### ਕੰਟੇਨਰ ਵਿੱਚ ਚਲਾਉਣਾ

ਆਪਣੇ ਕੰਪਿਊਟਰ ਜਾਂ Codespace 'ਤੇ ਸਭ ਕੁਝ ਸੈੱਟਅੱਪ ਕਰਨ ਦਾ ਇੱਕ ਹੋਰ ਵਿਕਲਪ ਹੈ [ਕੰਟੇਨਰ](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)। ਕੋਰਸ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਖ਼ਾਸ `.devcontainer` ਫੋਲਡਰ VS Code ਨੂੰ ਪ੍ਰੋਜੈਕਟ ਕੰਟੇਨਰ ਦੇ ਅੰਦਰ ਸੈੱਟਅੱਪ ਕਰਨ ਯੋਗ ਬਣਾਉਂਦਾ ਹੈ। Codespaces ਤੋਂ ਬਾਹਰ ਇਸ ਲਈ Docker ਇੰਸਟਾਲ ਕਰਨਾ ਪਵੇਗਾ ਅਤੇ ਸੱਚ ਪੁੱਛੋ ਤਾਂ ਇਸ ਵਿੱਚ ਕੁਝ ਮਿਹਨਤ ਲੱਗਦੀ ਹੈ, ਇਸ ਲਈ ਅਸੀਂ ਇਹ ਸਿਰਫ਼ ਕੰਟੇਨਰਾਂ ਨਾਲ ਕੰਮ ਕਰਨ ਦਾ ਤਜਰਬਾ ਰੱਖਣ ਵਾਲਿਆਂ ਨੂੰ ਹੀ ਸਿਫ਼ਾਰਸ਼ ਕਰਦੇ ਹਾਂ।

GitHub Codespaces ਵਰਤਦਿਆਂ ਆਪਣੀਆਂ API ਕੁੰਜੀਆਂ ਸੁਰੱਖਿਅਤ ਰੱਖਣ ਦਾ ਸਭ ਤੋਂ ਵਧੀਆ ਤਰੀਕਾ Codespace Secrets ਵਰਤਣਾ ਹੈ। ਕਿਰਪਾ ਕਰਕੇ ਇਸ ਦੀ ਪਾਲਣਾ ਕਰੋ [Codespaces ਸੀਕ੍ਰੇਟ ਪ੍ਰਬੰਧਨ](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ਇਸ ਬਾਰੇ ਹੋਰ ਜਾਣਨ ਲਈ ਗਾਈਡ।


## ਪਾਠ ਅਤੇ ਤਕਨੀਕੀ ਲੋੜਾਂ

ਇਸ ਕੋਰਸ ਵਿੱਚ ਜਨਰੇਟਿਵ AI ਦੇ ਸੰਕਲਪ ਸਮਝਾਉਣ ਵਾਲੇ "Learn" ਪਾਠ ਅਤੇ ਹੱਥੀਂ ਕੋਡ ਕਰਨ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਵਾਲੇ "Build" ਪਾਠ ਹਨ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ **Python** ਅਤੇ **TypeScript** ਜਿੱਥੇ ਸੰਭਵ ਹੋਵੇ, ਵਰਤੇ ਜਾਂਦੇ ਹਨ।

ਕਈ ਕੋਡਿੰਗ ਪਾਠ Microsoft Foundry ਵਿੱਚ Azure OpenAI ਵਰਤਦੇ ਹਨ। ਤੁਹਾਨੂੰ Azure
ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਯੋਗ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਅਤੇ ਉਸ ਨਮੂਨੇ ਵੱਲੋਂ ਸਮਰਥਿਤ ਪ੍ਰਮਾਣੀਕਰਨ ਵਿਧੀ ਦੀ ਲੋੜ ਹੈ।
ਮਾਡਲ ਦੀ ਪਹੁੰਚ, ਖੇਤਰ, ਕੋਟਾ ਅਤੇ ਲਾਈਫਸਾਈਕਲ ਵੱਖ-ਵੱਖ ਹੋ ਸਕਦੇ ਹਨ। ਇਸ ਦੀ ਪਾਲਣਾ ਕਰੋ
[ਪ੍ਰਦਾਤਾ ਸੈੱਟਅੱਪ](./03-providers.md?WT.mc_id=academic-105485-koreyst) ਇਹ
ਮੰਨਣ ਦੀ ਬਜਾਏ ਕਿ ਹਰ ਸਰੋਤ API ਕੁੰਜੀਆਂ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ ਜਾਂ ਕੈਟਾਲੌਗ ਦਾ ਹਰ ਮਾਡਲ ਡਿਪਲੌਇ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ।

ਹਰੇਕ ਕੋਡਿੰਗ ਪਾਠ ਵਿੱਚ ਇਹ ਵੀ ਸ਼ਾਮਲ ਹੈ `README.md` ਫ਼ਾਈਲ, ਜਿਸ ਵਿੱਚ ਤੁਸੀਂ ਕੁਝ ਵੀ ਚਲਾਏ ਬਿਨਾਂ ਕੋਡ ਅਤੇ ਆਉਟਪੁੱਟ ਵੇਖ ਸਕਦੇ ਹੋ।

## ਪਹਿਲੀ ਵਾਰ Azure OpenAI Service ਵਰਤਣਾ

ਜੇ ਤੁਸੀਂ ਪਹਿਲੀ ਵਾਰ Azure OpenAI service ਨਾਲ ਕੰਮ ਕਰ ਰਹੇ ਹੋ, ਤਾਂ ਕਿਰਪਾ ਕਰਕੇ ਇਸ ਗਾਈਡ ਦੀ ਪਾਲਣਾ ਕਰੋ ਕਿ ਕਿਵੇਂ [Azure OpenAI Service ਸਰੋਤ ਬਣਾਉਣਾ ਅਤੇ ਡਿਪਲੌਇ ਕਰਨਾ ਹੈ।](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## ਪਹਿਲੀ ਵਾਰ OpenAI API ਵਰਤਣਾ

ਜੇ ਤੁਸੀਂ ਪਹਿਲੀ ਵਾਰ OpenAI API ਵਰਤ ਰਹੇ ਹੋ, ਤਾਂ ਕਿਰਪਾ ਕਰਕੇ ਇਹ ਗਾਈਡ ਵੇਖੋ ਕਿ ਕਿਵੇਂ [ਇੰਟਰਫੇਸ ਬਣਾਉਣਾ ਅਤੇ ਵਰਤਣਾ ਹੈ।](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## ਹੋਰ ਸਿਖਿਆਰਥੀਆਂ ਨੂੰ ਮਿਲੋ

ਅਸੀਂ ਆਪਣੇ ਅਧਿਕਾਰਤ [AI Community Discord ਸਰਵਰ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) ਵਿੱਚ ਹੋਰ ਸਿਖਿਆਰਥੀਆਂ ਨੂੰ ਮਿਲਣ ਲਈ ਚੈਨਲ ਬਣਾਏ ਹਨ। ਇਹ ਜਨਰੇਟਿਵ AI ਵਿੱਚ ਅੱਗੇ ਵਧਣ ਦੀ ਇੱਛਾ ਰੱਖਣ ਵਾਲੇ ਹੋਰ ਉੱਦਮੀਆਂ, ਨਿਰਮਾਤਾਵਾਂ, ਵਿਦਿਆਰਥੀਆਂ ਅਤੇ ਹੋਰ ਲੋਕਾਂ ਨਾਲ ਸੰਪਰਕ ਬਣਾਉਣ ਦਾ ਵਧੀਆ ਤਰੀਕਾ ਹੈ।

[![Discord ਚੈਨਲ ਨਾਲ ਜੁੜੋ](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

ਪ੍ਰੋਜੈਕਟ ਟੀਮ ਵੀ ਇਸ Discord ਸਰਵਰ 'ਤੇ ਸਿਖਿਆਰਥੀਆਂ ਦੀ ਮਦਦ ਲਈ ਮੌਜੂਦ ਹੋਵੇਗੀ।

## ਯੋਗਦਾਨ ਦਿਓ

ਇਹ ਕੋਰਸ ਇੱਕ ਓਪਨ-ਸੋਰਸ ਪਹਿਲਕਦਮੀ ਹੈ। ਜੇ ਤੁਹਾਨੂੰ ਸੁਧਾਰ ਦੀ ਕੋਈ ਗੁੰਜਾਇਸ਼ ਜਾਂ ਸਮੱਸਿਆ ਨਜ਼ਰ ਆਵੇ, ਤਾਂ ਕਿਰਪਾ ਕਰਕੇ ਇੱਕ [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ਬਣਾਓ ਜਾਂ ਇੱਕ [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

ਦਰਜ ਕਰੋ। ਪ੍ਰੋਜੈਕਟ ਟੀਮ ਸਾਰੇ ਯੋਗਦਾਨਾਂ 'ਤੇ ਨਜ਼ਰ ਰੱਖੇਗੀ। ਓਪਨ ਸੋਰਸ ਵਿੱਚ ਯੋਗਦਾਨ ਦੇਣਾ ਜਨਰੇਟਿਵ AI ਵਿੱਚ ਆਪਣਾ ਕਰੀਅਰ ਬਣਾਉਣ ਦਾ ਸ਼ਾਨਦਾਰ ਤਰੀਕਾ ਹੈ।

ਜ਼ਿਆਦਾਤਰ ਯੋਗਦਾਨਾਂ ਲਈ ਤੁਹਾਨੂੰ Contributor License Agreement ਨਾਲ ਸਹਿਮਤ ਹੋਣਾ ਪੈਂਦਾ ਹੈ (CLA) ਜਿਸ ਵਿੱਚ ਤੁਸੀਂ ਘੋਸ਼ਣਾ ਕਰਦੇ ਹੋ ਕਿ ਤੁਹਾਨੂੰ ਆਪਣੇ ਯੋਗਦਾਨ ਦੀ ਵਰਤੋਂ ਦੇ ਅਧਿਕਾਰ ਸਾਨੂੰ ਦੇਣ ਦਾ ਹੱਕ ਹੈ ਅਤੇ ਤੁਸੀਂ ਅਸਲ ਵਿੱਚ ਇਹ ਅਧਿਕਾਰ ਦਿੰਦੇ ਹੋ। ਵੇਰਵਿਆਂ ਲਈ ਇੱਥੇ ਜਾਓ [CLA, Contributor License Agreement ਦੀ ਵੈੱਬਸਾਈਟ](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

ਮਹੱਤਵਪੂਰਨ: ਇਸ ਰਿਪੋ ਵਿੱਚ ਲਿਖਤ ਦਾ ਅਨੁਵਾਦ ਕਰਦੇ ਸਮੇਂ, ਕਿਰਪਾ ਕਰਕੇ ਮਸ਼ੀਨੀ ਅਨੁਵਾਦ ਨਾ ਵਰਤੋ। ਅਸੀਂ ਭਾਈਚਾਰੇ ਰਾਹੀਂ ਅਨੁਵਾਦਾਂ ਦੀ ਜਾਂਚ ਕਰਾਂਗੇ, ਇਸ ਲਈ ਕਿਰਪਾ ਕਰਕੇ ਸਿਰਫ਼ ਉਹਨਾਂ ਭਾਸ਼ਾਵਾਂ ਦੇ ਅਨੁਵਾਦ ਲਈ ਸਵੈ-ਇੱਛਾ ਦਿਓ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਤੁਸੀਂ ਨਿਪੁੰਨ ਹੋ।

ਜਦੋਂ ਤੁਸੀਂ pull request ਭੇਜੋਗੇ, ਤਾਂ CLA-bot ਆਪਣੇ-ਆਪ ਪਤਾ ਲਗਾਏਗਾ ਕਿ ਤੁਹਾਨੂੰ CLA ਦੇਣਾ ਪਵੇਗਾ ਜਾਂ ਨਹੀਂ ਅਤੇ PR ਨੂੰ ਢੁਕਵੇਂ ਤਰੀਕੇ ਨਾਲ ਚਿੰਨ੍ਹਿਤ ਕਰੇਗਾ (ਜਿਵੇਂ ਲੇਬਲ, ਟਿੱਪਣੀ)। ਬੋਟ ਵੱਲੋਂ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ। ਸਾਡੇ CLA ਦੀ ਵਰਤੋਂ ਕਰਨ ਵਾਲੀਆਂ ਸਾਰੀਆਂ ਰਿਪੋਜ਼ਟਰੀਆਂ ਲਈ ਤੁਹਾਨੂੰ ਇਹ ਸਿਰਫ਼ ਇੱਕ ਵਾਰ ਕਰਨਾ ਪਵੇਗਾ।

ਇਸ ਪ੍ਰੋਜੈਕਟ ਨੇ ਅਪਣਾਇਆ ਹੈ [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)। ਹੋਰ ਜਾਣਕਾਰੀ ਲਈ Code of Conduct FAQ ਪੜ੍ਹੋ ਜਾਂ ਸੰਪਰਕ ਕਰੋ [Email opencode](mailto:opencode@microsoft.com) ਕੋਈ ਹੋਰ ਸਵਾਲ ਜਾਂ ਟਿੱਪਣੀਆਂ ਹੋਣ ਤਾਂ।

## ਆਓ ਸ਼ੁਰੂ ਕਰੀਏ

ਹੁਣ ਜਦੋਂ ਤੁਸੀਂ ਇਹ ਕੋਰਸ ਪੂਰਾ ਕਰਨ ਲਈ ਲੋੜੀਂਦੇ ਕਦਮ ਪੂਰੇ ਕਰ ਲਏ ਹਨ, ਤਾਂ ਆਓ ਸ਼ੁਰੂ ਕਰੀਏ [ਜਨਰੇਟਿਵ AI ਅਤੇ LLMs ਦੀ ਜਾਣ-ਪਛਾਣ ਨਾਲ](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->