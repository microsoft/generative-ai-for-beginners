# ಈ ಕೋರ್ಸ್‌ನೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸಿ

ಈ ಕೋರ್ಸ್ ಅನ್ನು ನೀವು ಪ್ರಾರಂಭಿಸಿ, ಜನರೇಟಿವ್ AI ಮೂಲಕ ಏನನ್ನು ನಿರ್ಮಿಸಲು ಪ್ರೇರಿತರಾಗುತ್ತೀರಿ ಎಂದು ನೋಡಲು ನಾವು ತುಂಬಾ ಉತ್ಸುಕರಾಗಿದ್ದೇವೆ!

ನಿಮ್ಮ ಯಶಸ್ಸನ್ನು ಖಚಿತಪಡಿಸಲು, ಈ ಪುಟವು ಸೆಟಪ್ ಹಂತಗಳು, ತಾಂತ್ರಿಕ ಅವಶ್ಯಕತೆಗಳು ಮತ್ತು ಅಗತ್ಯವಿದ್ದರೆ ಸಹಾಯ ಪಡೆಯುವ ಸ್ಥಳಗಳನ್ನು ವಿವರಿಸುತ್ತದೆ.

## ಸೆಟಪ್ ಹಂತಗಳು

ಈ ಕೋರ್ಸ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಲು, ನೀವು ಈ ಕೆಳಗಿನ ಹಂತಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಬೇಕು.

ಮೊದಲು ನಿಮ್ಮ **ಮಾದರಿ** ಎಲ್ಲಿ ರನ್ ಆಗುತ್ತದೆ ಎಂಬುದನ್ನು ಆಯ್ಕೆಮಾಡಿ. ನಿಮ್ಮ ಲ್ಯಾಪ್‌ಟಾಪ್‌ನಲ್ಲಿ Python ರನ್ ಮಾಡಿದರೆ
ಪಾಠವು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಆಫ್‌ಲೈನ್ ಆಗುವುದಿಲ್ಲ: ಕ್ಲೌಡ್ ಮಾದರಿಗಳು ಇನ್ನೂ ವಿನಂತಿಗಳನ್ನು
ಅವುಗಳ ಕಾನ್ಫಿಗರ್ ಮಾಡಿದ ಪೂರೈಕೆದಾರರಿಗೆ ಕಳುಹಿಸುತ್ತವೆ. ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡುವ ಅಥವಾ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗೆ ಹಣ ಪಾವತಿಸುವ ಮೊದಲು [ಪೂರೈಕೆದಾರ ಮತ್ತು ಜೀವನಚಕ್ರ ಮಾರ್ಗದರ್ಶಿ](./03-providers.md?WT.mc_id=academic-105485-koreyst)
ಪರಿಶೀಲಿಸಿ.

| ನಿಮ್ಮ ಗುರಿ | ಆರಂಭಿಕ ಹಂತ |
| --- | --- |
| Microsoft Foundry ಕ್ಲೌಡ್ ಮಾದರಿಗಳನ್ನು ಬಳಸಿ | ಅನುಸರಿಸಿ [ಕ್ಲೌಡ್ ಪೂರೈಕೆದಾರರ ಸೆಟಪ್](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). ಪ್ರತಿಯೊಂದು ಮಾದರಿಗೂ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್, ಅನುಮತಿಸಲಾದ ದೃಢೀಕರಣ ವಿಧಾನ ಮತ್ತು ಜೀವನಚಕ್ರ ಪರಿಶೀಲನೆ ಅಗತ್ಯವಿದೆ. |
| API ಕೀಗಳನ್ನು ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಿರುವ Foundry ಸಂಪನ್ಮೂಲವನ್ನು ಬಳಸಿ | ಬಳಸಿ [ಕೀಗಳಿಲ್ಲದ Lesson 06 Python ಮಾದರಿ](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) ಅಥವಾ Lesson 17 ರ ಸ್ವಂತ ಸೆಟಪ್ ಬಳಸಿ. ಇತರ ಕೀ-ಆಧಾರಿತ ಮಾದರಿಗಳಿಗೆ ಹೊಂದಾಣಿಕೆ ಅಗತ್ಯವಿದೆ; CLI ಗೆ ಸೈನ್ ಇನ್ ಮಾಡುವುದರಿಂದ ಅವುಗಳ ದೃಢೀಕರಣ ವಿಧಾನ ಬದಲಾಗುವುದಿಲ್ಲ. |
| ನಿಮ್ಮ ಸ್ವಂತ ಸಾಧನದಲ್ಲಿ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿದ ಮಾದರಿಯನ್ನು ಪರಿಶೀಲಿಸಿ | ಅನುಸರಿಸಿ [Foundry Local ಪಠ್ಯ ಡಯಾಗ್ನೋಸ್ಟಿಕ್](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). ಇದು ಐಚ್ಛಿಕ ಪೂರ್ವವೀಕ್ಷಣೆ ಪರಿಶೀಲನೆಯಷ್ಟೇ; ಆರು ತಿಂಗಳವರೆಗೆ ಅನುಮೋದಿತವಾದ ಕ್ಲೌಡ್ ಲ್ಯಾಬ್‌ಗಳಿಗೆ ಬದಲಿಯಲ್ಲ. ಇದನ್ನು Codespaces ಹೊರಗೆ, ಸ್ಥಳೀಯವಾಗಿ ರನ್ ಮಾಡಿ. |

### 1. ಈ ರೆಪೊವನ್ನು ಫೋರ್ಕ್ ಮಾಡಿ

[ಈ ಸಂಪೂರ್ಣ ರೆಪೊವನ್ನು ಫೋರ್ಕ್ ಮಾಡಿ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ಯಾವುದೇ ಕೋಡ್ ಬದಲಾಯಿಸಲು ಮತ್ತು ಸವಾಲುಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು ಅದನ್ನು ನಿಮ್ಮ ಸ್ವಂತ GitHub ಖಾತೆಗೆ ಸೇರಿಸಿಕೊಳ್ಳಿ. ನೀವು [ಸ್ಟಾರ್ (🌟) ಈ ರೆಪೊಗೆ](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ಸಹ ಹಾಕಬಹುದು; ಇದರಿಂದ ಇದನ್ನು ಮತ್ತು ಸಂಬಂಧಿತ ರೆಪೊಗಳನ್ನು ಸುಲಭವಾಗಿ ಹುಡುಕಬಹುದು.

### 2. Codespace ರಚಿಸಿ

ಕೋಡ್ ರನ್ ಮಾಡುವಾಗ ಅವಲಂಬನೆ ಸಮಸ್ಯೆಗಳನ್ನು ತಪ್ಪಿಸಲು, ಈ ಕೋರ್ಸ್ ಅನ್ನು ಇಲ್ಲಿ ರನ್ ಮಾಡಲು ನಾವು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

ನಿಮ್ಮ ಫೋರ್ಕ್‌ನಲ್ಲಿ: **Code -> Codespaces -> New on main**

![Codespace ರಚಿಸಲು ಬಟನ್‌ಗಳನ್ನು ತೋರಿಸುವ ಸಂವಾದ](../../../translated_images/kn/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI ಉದಾಹರಣೆಗಳಿಗಾಗಿ ಸೀಕ್ರೆಟ್ ಸೇರಿಸಿ

1. ⚙️ ಗೇರ್ ಐಕಾನ್ -> Command Pallete-> Codespaces : Manage user secret -> ಹೊಸ ಸೀಕ್ರೆಟ್ ಸೇರಿಸಿ.
2. ಹೆಸರು OPENAI_API_KEY, ನಿಮ್ಮ ಕೀ ಅನ್ನು ಅಂಟಿಸಿ, Save ಒತ್ತಿ.

ಇದಕ್ಕಾಗಿ [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ಈ API ಕೀ ಹಂತವನ್ನು ಬಿಟ್ಟುಬಿಡಿ. ಇದರ Python ಮತ್ತು .NET ಮಾದರಿಗಳು Foundry ಪ್ರಾಜೆಕ್ಟ್‌ನೊಂದಿಗೆ Microsoft Entra ID ಸೈನ್-ಇನ್ ಬಳಸುತ್ತವೆ. Python 3.12+ ಸೇರಿದಂತೆ, ಪಾಠದ ಸ್ವಂತ ಅವಲಂಬನೆ ಮತ್ತು ಪರಿಸರ ಸೆಟಪ್ ಅನ್ನು ಅನುಸರಿಸಿ (3.14.11 ಅನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ) ಅಥವಾ .NET 8 SDK ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ ಬಳಸಿ.

### 3. ಮುಂದೇನು?

| ನಾನು…          | ಇಲ್ಲಿಗೆ ಹೋಗಲು ಬಯಸುತ್ತೇನೆ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Lesson 1 ಪ್ರಾರಂಭಿಸಿ      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಕೆಲಸ ಮಾಡಿ        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM ಪೂರೈಕೆದಾರರನ್ನು ಸೆಟಪ್ ಮಾಡಿ | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| ಇತರ ಕಲಿಯುವವರನ್ನು ಭೇಟಿ ಮಾಡಿ | [ನಮ್ಮ Discord ಗೆ ಸೇರಿ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ದೋಷನಿವಾರಣೆ


| ಲಕ್ಷಣ                                   | ಪರಿಹಾರ                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| ಕಂಟೇನರ್ ನಿರ್ಮಾಣ ಸ್ಥಗಿತಗೊಂಡಿದೆ > 10 ನಿಮಿಷ            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | ಟರ್ಮಿನಲ್ ಸಂಪರ್ಕವಾಗದಿದ್ದರೆ; ಕ್ಲಿಕ್ ಮಾಡಿ **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI ನಿಂದ            | ತಪ್ಪಾಗಿದೆ / ಅವಧಿ ಮುಗಿದಿದೆ `OPENAI_API_KEY`                                |
| VS Code ನಲ್ಲಿ “Dev container mounting…” ಎಂದು ತೋರಿಸುತ್ತದೆ   | ಬ್ರೌಸರ್ ಟ್ಯಾಬ್ ಅನ್ನು ರಿಫ್ರೆಶ್ ಮಾಡಿ—ಕೆಲವೊಮ್ಮೆ Codespaces ಸಂಪರ್ಕ ಕಳೆದುಕೊಳ್ಳುತ್ತದೆ   |
| ನೋಟ್‌ಬುಕ್ ಕರ್ನಲ್ ಕಾಣೆಯಾಗಿದೆ                   | ನೋಟ್‌ಬುಕ್ ಮೆನು ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-ಆಧಾರಿತ ವ್ಯವಸ್ಥೆಗಳು:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ಸಂಪಾದಿಸಿ `.env` ಫೈಲ್**: ತೆರೆಯಿರಿ `.env` ಫೈಲ್ ಅನ್ನು ಪಠ್ಯ ಸಂಪಾದಕದಲ್ಲಿ (ಉದಾ., VS Code, Notepad++ ಅಥವಾ ಬೇರೆ ಯಾವುದೇ ಸಂಪಾದಕದಲ್ಲಿ). ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳನ್ನು ನಿಮ್ಮ ನಿಜವಾದ Microsoft Foundry Models ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಕೀಗಳಿಂದ ಬದಲಾಯಿಸಿ, ಈ ಸಾಲುಗಳನ್ನು ಫೈಲ್‌ಗೆ ಸೇರಿಸಿ (ನೋಡಿ [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ಇವುಗಳನ್ನು ಹೇಗೆ ಪಡೆಯುವುದು ಎಂಬುದಕ್ಕೆ):

   > **ಗಮನಿಸಿ:** ಬಳಸಿ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಮಾದರಿಗಳಿಗಾಗಿ. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ಮಾದರಿ API ಕೀಗಳ ಬದಲಿಗೆ Microsoft Entra ID ಬಳಸುತ್ತದೆ; ಆ ಪಾಠದೊಳಗಿನ ಸೆಟಪ್ ಅನ್ನು ಅನುಸರಿಸಿ.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ಫೈಲ್ ಉಳಿಸಿ**: ಬದಲಾವಣೆಗಳನ್ನು ಉಳಿಸಿ ಮತ್ತು ಪಠ್ಯ ಸಂಪಾದಕವನ್ನು ಮುಚ್ಚಿ.

5. **ಸ್ಥಾಪಿಸಿ `python-dotenv`**: ನೀವು ಈಗಾಗಲೇ ಸ್ಥಾಪಿಸದಿದ್ದರೆ, ಇದನ್ನು ಸ್ಥಾಪಿಸಬೇಕು `python-dotenv` ಪ್ಯಾಕೇಜ್; ಇದು ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು `.env` ಫೈಲ್‌ನಿಂದ ನಿಮ್ಮ Python ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಲೋಡ್ ಮಾಡುತ್ತದೆ. ಇದನ್ನು ಈ ಕೆಳಗಿನಂತೆ ಸ್ಥಾಪಿಸಬಹುದು `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **ನಿಮ್ಮ Python ಸ್ಕ್ರಿಪ್ಟ್‌ನಲ್ಲಿ ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಲೋಡ್ ಮಾಡಿ**: ನಿಮ್ಮ Python ಸ್ಕ್ರಿಪ್ಟ್‌ನಲ್ಲಿ, ಬಳಸಿ `python-dotenv` ಪ್ಯಾಕೇಜ್; ಇದು ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು `.env` ಫೈಲ್‌ನಿಂದ ಲೋಡ್ ಮಾಡುತ್ತದೆ:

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

ಅಷ್ಟೇ! ನೀವು ಯಶಸ್ವಿಯಾಗಿ ರಚಿಸಿದ್ದೀರಿ `.env` ಫೈಲ್ ಅನ್ನು, ನಿಮ್ಮ Microsoft Foundry Models ರುಜುವಾತುಗಳನ್ನು ಸೇರಿಸಿದ್ದೀರಿ ಮತ್ತು ಅವನ್ನು ನಿಮ್ಮ Python ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಲೋಡ್ ಮಾಡಿದ್ದೀರಿ.

## ನಿಮ್ಮ ಕಂಪ್ಯೂಟರ್‌ನಲ್ಲಿ ಸ್ಥಳೀಯವಾಗಿ ರನ್ ಮಾಡುವುದು ಹೇಗೆ

Python ಉದಾಹರಣೆಗಳನ್ನು ಸ್ಥಳೀಯವಾಗಿ ರನ್ ಮಾಡಲು, [Python 3.14.11 ಅನ್ನು ಸ್ಥಾಪಿಸಿ](https://www.python.org/downloads/release/python-31411/) ಮತ್ತು ಅನುಸರಿಸಿ [ಸ್ಥಳೀಯ ಸೆಟಪ್ ಮಾರ್ಗದರ್ಶಿ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 ಈ ಕೋರ್ಸ್‌ಗೆ ಕನಿಷ್ಠ ಆವೃತ್ತಿ. Lesson 17 ಗೆ ಅದರದೇ ಅವಲಂಬನೆಗಳಿವೆ; ಅದರ .NET ಪರ್ಯಾಯಕ್ಕೆ .NET 8 SDK ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ ಬೇಕಾಗುತ್ತದೆ.

ನಂತರ ರೆಪೊಸಿಟರಿಯನ್ನು ಬಳಸಲು, ಅದನ್ನು ಕ್ಲೋನ್ ಮಾಡಬೇಕು:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

ಎಲ್ಲವನ್ನೂ ಚೆಕ್‌ಔಟ್ ಮಾಡಿದ ಬಳಿಕ, ನೀವು ಪ್ರಾರಂಭಿಸಬಹುದು!

## ಐಚ್ಛಿಕ ಹಂತಗಳು

### Miniconda ಸ್ಥಾಪಿಸುವುದು

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ಸ್ಥಾಪಿಸಲು ಬಳಸುವ ಹಗುರವಾದ ಇನ್‌ಸ್ಟಾಲರ್ ಆಗಿದೆ [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ಮತ್ತು ಕೆಲವು ಪ್ಯಾಕೇಜುಗಳನ್ನು.
Conda ಒಂದು ಪ್ಯಾಕೇಜ್ ಮ್ಯಾನೇಜರ್ ಆಗಿದ್ದು, ಬೇರೆ ಬೇರೆ Python [**ವರ್ಚುವಲ್ ಪರಿಸರಗಳು**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ಮತ್ತು ಪ್ಯಾಕೇಜುಗಳ ನಡುವೆ ಸೆಟಪ್ ಮಾಡಿ ಬದಲಾಯಿಸುವುದನ್ನು ಸುಲಭಗೊಳಿಸುತ್ತದೆ. ಇದರ ಮೂಲಕ ಲಭ್ಯವಿಲ್ಲದ ಪ್ಯಾಕೇಜುಗಳನ್ನು ಸ್ಥಾಪಿಸಲು ಸಹ ಇದು ಅನುಕೂಲಕರವಾಗಿದೆ `pip`.

ನೀವು ಅನುಸರಿಸಬಹುದು [MiniConda ಸ್ಥಾಪನಾ ಮಾರ್ಗದರ್ಶಿ](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ಅದನ್ನು ಸೆಟಪ್ ಮಾಡಲು.

Miniconda ಸ್ಥಾಪಿಸಿದ ನಂತರ, ನೀವು ಕ್ಲೋನ್ ಮಾಡಬೇಕು [ರೆಪೊಸಿಟರಿ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ಈಗಾಗಲೇ ಮಾಡದಿದ್ದರೆ)

ಒದಗಿಸಿರುವ `.devcontainer/environment.yml` ಫೈಲ್ ಬಳಸಿ. ಇದು Conda ದ
ಚಾನಲ್‌ನಲ್ಲಿ ಲಭ್ಯವಿರುವ ಇತ್ತೀಚಿನ Python `defaults` 3.14 ಪ್ಯಾಚ್ ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda ಆವೃತ್ತಿಗಳು Python.org ಗಿಂತ ತಡವಾಗಿ ಲಭ್ಯವಾಗಬಹುದು. ನಿಖರವಾದ Python 3.14.11 ಆವೃತ್ತಿಯನ್ನು ಬಳಸಲು,
ಸ್ಥಳೀಯ Python ಆಯ್ಕೆಯನ್ನು [ಸ್ಥಳೀಯ ಸೆಟಪ್ ಮಾರ್ಗದರ್ಶಿಯಲ್ಲಿ ಅನುಸರಿಸಿ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
ತನ್ನದೇ ಅವಶ್ಯಕತೆಗಳ ಫೈಲ್ ಹೊಂದಿರುವ ಪಾಠಕ್ಕಾಗಿ, ಪ್ರತ್ಯೇಕ ಪರಿಸರವನ್ನು ರಚಿಸಿ ಮತ್ತು
SDK ಸ್ಟ್ಯಾಕ್‌ಗಳನ್ನು ಬೆರೆಸುವ ಬದಲು ಆ ಅವಶ್ಯಕತೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ.

ಇದಾದ ಬಳಿಕ, ಕೆಳಗಿನ ಆಜ್ಞೆಗಳನ್ನು ನಿಮ್ಮ ಆಜ್ಞಾ ಸಾಲಿನಲ್ಲಿ ರನ್ ಮಾಡುವ ಮೂಲಕ Conda ಪರಿಸರವನ್ನು ರಚಿಸಬಹುದು/ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

ಉಲ್ಲೇಖಿಸಿ [Conda ಪರಿಸರಗಳ ಮಾರ್ಗದರ್ಶಿ](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ಯಾವುದೇ ಸಮಸ್ಯೆ ಎದುರಾದರೆ.

### Python ಬೆಂಬಲ ವಿಸ್ತರಣೆಯೊಂದಿಗೆ Visual Studio Code ಬಳಸುವುದು

ಬಳಸಲು ನಾವು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) ಸಂಪಾದಕವನ್ನು; ಜೊತೆಗೆ [Python ಬೆಂಬಲ ವಿಸ್ತರಣೆ](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ಈ ಕೋರ್ಸ್‌ಗಾಗಿ ಸ್ಥಾಪಿಸಿರಲಿ. ಆದರೂ, ಇದು ಕಡ್ಡಾಯ ಅವಶ್ಯಕತೆಯಲ್ಲ, ಕೇವಲ ಶಿಫಾರಸು ಮಾತ್ರ

> **ಗಮನಿಸಿ**: VS Code ನಲ್ಲಿ ಕೋರ್ಸ್ ರೆಪೊಸಿಟರಿಯನ್ನು ತೆರೆಯುವ ಮೂಲಕ, ಕಂಟೇನರ್‌ನೊಳಗೆ ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ಸೆಟಪ್ ಮಾಡುವ ಆಯ್ಕೆಯನ್ನು ನೀವು ಪಡೆಯುತ್ತೀರಿ. ಇದಕ್ಕೆ ಕಾರಣ [ವಿಶೇಷ `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ಕೋರ್ಸ್ ರೆಪೊಸಿಟರಿಯಲ್ಲಿರುವ ಡೈರೆಕ್ಟರಿ. ಇದರ ಕುರಿತು ಮುಂದೆ ಇನ್ನಷ್ಟು.

> **ಗಮನಿಸಿ**: ನೀವು ಡೈರೆಕ್ಟರಿಯನ್ನು ಕ್ಲೋನ್ ಮಾಡಿ VS Code ನಲ್ಲಿ ತೆರೆದಾಗ, Python ಬೆಂಬಲ ವಿಸ್ತರಣೆಯನ್ನು ಸ್ಥಾಪಿಸಲು ಅದು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಸೂಚಿಸುತ್ತದೆ.

> **ಗಮನಿಸಿ**: VS Code ರೆಪೊಸಿಟರಿಯನ್ನು ಕಂಟೇನರ್‌ನಲ್ಲಿ ಮರುತೆರೆಯಲು ಸೂಚಿಸಿದರೆ, ಸ್ಥಳೀಯವಾಗಿ ಸ್ಥಾಪಿಸಿರುವ Python ಆವೃತ್ತಿಯನ್ನು ಬಳಸಲು ಆ ವಿನಂತಿಯನ್ನು ನಿರಾಕರಿಸಿ.

### ಬ್ರೌಸರ್‌ನಲ್ಲಿ Jupyter ಬಳಸುವುದು

ನೀವು ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ಕೆಲಸ ಮಾಡಲು [Jupyter ಪರಿಸರ](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ಅನ್ನು ನೇರವಾಗಿ ನಿಮ್ಮ ಬ್ರೌಸರ್‌ನಲ್ಲಿಯೂ ಬಳಸಬಹುದು. ಕ್ಲಾಸಿಕ್ Jupyter ಮತ್ತು [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ಸ್ವಯಂಪೂರ್ಣಗೊಳಿಸುವಿಕೆ, ಕೋಡ್ ಹೈಲೈಟ್ ಮಾಡುವಿಕೆ ಮುಂತಾದ ವೈಶಿಷ್ಟ್ಯಗಳಿರುವ ಆಹ್ಲಾದಕರ ಅಭಿವೃದ್ಧಿ ಪರಿಸರವನ್ನು ಒದಗಿಸುತ್ತವೆ.

ಸ್ಥಳೀಯವಾಗಿ Jupyter ಪ್ರಾರಂಭಿಸಲು, ಟರ್ಮಿನಲ್/ಆಜ್ಞಾ ಸಾಲಿಗೆ ಹೋಗಿ, ಕೋರ್ಸ್ ಡೈರೆಕ್ಟರಿಗೆ ನ್ಯಾವಿಗೇಟ್ ಮಾಡಿ ಮತ್ತು ಈ ಕೆಳಗಿನುದನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಿ:

```bash
jupyter notebook
```

ಅಥವಾ

```bash
jupyterhub
```

ಇದು Jupyter ಇನ್‌ಸ್ಟಾನ್ಸ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ ಮತ್ತು ಅದನ್ನು ಪ್ರವೇಶಿಸಲು ಬೇಕಾದ URL ಆಜ್ಞಾ ಸಾಲಿನ ವಿಂಡೋದಲ್ಲಿ ತೋರಿಸಲಾಗುತ್ತದೆ.

URL ಅನ್ನು ಪ್ರವೇಶಿಸಿದ ಬಳಿಕ, ನೀವು ಕೋರ್ಸ್‌ನ ರೂಪರೇಖೆಯನ್ನು ನೋಡಬಹುದು ಮತ್ತು ಯಾವುದೇ `*.ipynb` ಫೈಲ್‌ಗೆ ನ್ಯಾವಿಗೇಟ್ ಮಾಡಬಹುದು. ಉದಾಹರಣೆಗೆ, `08-building-search-applications/python/oai-solution.ipynb`.

### ಕಂಟೇನರ್‌ನಲ್ಲಿ ರನ್ ಮಾಡುವುದು

ನಿಮ್ಮ ಕಂಪ್ಯೂಟರ್‌ನಲ್ಲಿ ಅಥವಾ Codespace ನಲ್ಲಿ ಎಲ್ಲವನ್ನೂ ಸೆಟಪ್ ಮಾಡುವುದಕ್ಕೆ ಪರ್ಯಾಯವಾಗಿ, ನೀವು [ಕಂಟೇನರ್](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)ಬಳಸಬಹುದು. ವಿಶೇಷ `.devcontainer` ಕೋರ್ಸ್ ರೆಪೊಸಿಟರಿಯಲ್ಲಿರುವ ಫೋಲ್ಡರ್‌ನಿಂದ VS Code ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ಕಂಟೇನರ್‌ನಲ್ಲಿ ಸೆಟಪ್ ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ. Codespaces ಹೊರಗೆ ಇದಕ್ಕೆ Docker ಸ್ಥಾಪಿಸಬೇಕಾಗುತ್ತದೆ; ಹಾಗೆ ಮಾಡುವುದು ಸ್ವಲ್ಪ ಶ್ರಮದ ಕೆಲಸವಾದ್ದರಿಂದ, ಕಂಟೇನರ್‌ಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡಿದ ಅನುಭವ ಇರುವವರಿಗೆ ಮಾತ್ರ ಇದನ್ನು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ.

GitHub Codespaces ಬಳಸುವಾಗ ನಿಮ್ಮ API ಕೀಗಳನ್ನು ಸುರಕ್ಷಿತವಾಗಿಡಲು ಉತ್ತಮ ಮಾರ್ಗವೆಂದರೆ Codespace Secrets ಬಳಸುವುದು. ಇನ್ನಷ್ಟು ತಿಳಿಯಲು ದಯವಿಟ್ಟು [Codespaces ಸೀಕ್ರೆಟ್‌ಗಳ ನಿರ್ವಹಣೆ](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಅನುಸರಿಸಿ.


## ಪಾಠಗಳು ಮತ್ತು ತಾಂತ್ರಿಕ ಅವಶ್ಯಕತೆಗಳು

ಈ ಕೋರ್ಸ್‌ನಲ್ಲಿ ಜನರೇಟಿವ್ AI ಪರಿಕಲ್ಪನೆಗಳನ್ನು ವಿವರಿಸುವ “Learn” ಪಾಠಗಳೂ, ಸಾಧ್ಯವಾದಲ್ಲಿ **Python** ಮತ್ತು **TypeScript** ಎರಡರಲ್ಲೂ ಪ್ರಾಯೋಗಿಕ ಕೋಡ್ ಉದಾಹರಣೆಗಳಿರುವ “Build” ಪಾಠಗಳೂ ಇವೆ.

ಹಲವು ಕೋಡಿಂಗ್ ಪಾಠಗಳು Microsoft Foundry ಯಲ್ಲಿ Azure OpenAI ಬಳಸುತ್ತವೆ. ನಿಮಗೆ Azure
ಚಂದಾದಾರಿಕೆ, ಅರ್ಹ ಮಾದರಿ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಮತ್ತು ಆ ಮಾದರಿ ಬೆಂಬಲಿಸುವ ದೃಢೀಕರಣ ವಿಧಾನ ಅಗತ್ಯವಿದೆ.
ಮಾದರಿಯ ಪ್ರವೇಶ, ಪ್ರದೇಶ, ಕೋಟಾ ಮತ್ತು ಜೀವನಚಕ್ರ ಬದಲಾಗುತ್ತವೆ. ಅನುಸರಿಸಿ
[ಪೂರೈಕೆದಾರರ ಸೆಟಪ್](./03-providers.md?WT.mc_id=academic-105485-koreyst) ಪ್ರತಿಯೊಂದು ಸಂಪನ್ಮೂಲವೂ API ಕೀಗಳನ್ನು ಅನುಮತಿಸುತ್ತದೆ ಅಥವಾ ಕ್ಯಾಟಲಾಗ್‌ನ ಪ್ರತಿಯೊಂದು ಮಾದರಿಯನ್ನೂ ಡಿಪ್ಲಾಯ್ ಮಾಡಬಹುದು ಎಂದು
ಊಹಿಸುವ ಬದಲು.

ಪ್ರತಿಯೊಂದು ಕೋಡಿಂಗ್ ಪಾಠದಲ್ಲೂ `README.md` ಫೈಲ್ ಇರುತ್ತದೆ; ಅದರಲ್ಲಿ ಏನನ್ನೂ ರನ್ ಮಾಡದೆಯೇ ಕೋಡ್ ಮತ್ತು ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ನೋಡಬಹುದು.

## Azure OpenAI Service ಅನ್ನು ಮೊದಲ ಬಾರಿಗೆ ಬಳಸುವುದು

Azure OpenAI ಸೇವೆಯೊಂದಿಗೆ ನೀವು ಮೊದಲ ಬಾರಿಗೆ ಕೆಲಸ ಮಾಡುತ್ತಿದ್ದರೆ, Azure OpenAI Service ಸಂಪನ್ಮೂಲವನ್ನು ಹೇಗೆ [ರಚಿಸಿ ಡಿಪ್ಲಾಯ್ ಮಾಡುವುದು ಎಂಬುದರ ಕುರಿತು ಈ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಅನುಸರಿಸಿ.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API ಅನ್ನು ಮೊದಲ ಬಾರಿಗೆ ಬಳಸುವುದು

OpenAI API ಯೊಂದಿಗೆ ನೀವು ಮೊದಲ ಬಾರಿಗೆ ಕೆಲಸ ಮಾಡುತ್ತಿದ್ದರೆ, ಇದನ್ನು ಹೇಗೆ [ರಚಿಸಿ ಇಂಟರ್‌ಫೇಸ್ ಬಳಸುವುದು ಎಂಬ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಅನುಸರಿಸಿ.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## ಇತರ ಕಲಿಯುವವರನ್ನು ಭೇಟಿ ಮಾಡಿ

ನಮ್ಮ ಅಧಿಕೃತ [AI Community Discord ಸರ್ವರ್‌ನಲ್ಲಿ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) ಇತರ ಕಲಿಯುವವರನ್ನು ಭೇಟಿ ಮಾಡಲು ನಾವು ಚಾನಲ್‌ಗಳನ್ನು ರಚಿಸಿದ್ದೇವೆ. ಸಮಾನ ಮನಸ್ಕ ಉದ್ಯಮಿಗಳು, ನಿರ್ಮಾತೃಗಳು, ವಿದ್ಯಾರ್ಥಿಗಳು ಮತ್ತು ಜನರೇಟಿವ್ AI ಯಲ್ಲಿ ತಮ್ಮ ಕೌಶಲ್ಯವನ್ನು ಹೆಚ್ಚಿಸಿಕೊಳ್ಳಲು ಬಯಸುವ ಯಾರೊಂದಿಗಾದರೂ ಸಂಪರ್ಕ ಬೆಳೆಸಲು ಇದು ಉತ್ತಮ ಮಾರ್ಗವಾಗಿದೆ.

[![Discord ಚಾನಲ್‌ಗೆ ಸೇರಿ](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

ಕಲಿಯುವವರಿಗೆ ಸಹಾಯ ಮಾಡಲು ಯೋಜನಾ ತಂಡವೂ ಈ Discord ಸರ್ವರ್‌ನಲ್ಲಿ ಇರುತ್ತದೆ.

## ಕೊಡುಗೆ ನೀಡಿ

ಈ ಕೋರ್ಸ್ ಮುಕ್ತ-ಮೂಲ ಉಪಕ್ರಮವಾಗಿದೆ. ಸುಧಾರಿಸಬೇಕಾದ ಅಂಶಗಳು ಅಥವಾ ಸಮಸ್ಯೆಗಳು ಕಂಡುಬಂದರೆ, ದಯವಿಟ್ಟು [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ರಚಿಸಿ ಅಥವಾ [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

ಸಲ್ಲಿಸಿ. ಯೋಜನಾ ತಂಡವು ಎಲ್ಲ ಕೊಡುಗೆಗಳನ್ನೂ ಗಮನಿಸಲಿದೆ. ಮುಕ್ತ ಮೂಲಕ್ಕೆ ಕೊಡುಗೆ ನೀಡುವುದು ಜನರೇಟಿವ್ AI ಕ್ಷೇತ್ರದಲ್ಲಿ ನಿಮ್ಮ ವೃತ್ತಿಜೀವನವನ್ನು ಬೆಳೆಸಲು ಅದ್ಭುತ ಮಾರ್ಗವಾಗಿದೆ.

ಹೆಚ್ಚಿನ ಕೊಡುಗೆಗಳಿಗೆ ನೀವು Contributor License Agreement ಗೆ ಒಪ್ಪಿಗೆ ನೀಡಬೇಕಾಗುತ್ತದೆ (CLA) ನಿಮ್ಮ ಕೊಡುಗೆಯನ್ನು ಬಳಸುವ ಹಕ್ಕು ನಿಮಗಿದೆ ಮತ್ತು ಆ ಹಕ್ಕನ್ನು ನಮಗೆ ನೀಡುತ್ತೀರಿ ಎಂದು ಘೋಷಿಸುವುದು. ವಿವರಗಳಿಗಾಗಿ ಭೇಟಿ ನೀಡಿ [CLA, Contributor License Agreement ವೆಬ್‌ಸೈಟ್](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

ಮುಖ್ಯ: ಈ ರೆಪೊದಲ್ಲಿನ ಪಠ್ಯವನ್ನು ಅನುವಾದಿಸುವಾಗ, ಯಂತ್ರ ಅನುವಾದವನ್ನು ಬಳಸಬೇಡಿ. ಸಮುದಾಯದ ಮೂಲಕ ನಾವು ಅನುವಾದಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತೇವೆ; ಆದ್ದರಿಂದ ನಿಮಗೆ ಪ್ರಾವೀಣ್ಯವಿರುವ ಭಾಷೆಗಳ ಅನುವಾದಕ್ಕೆ ಮಾತ್ರ ಸ್ವಯಂಸೇವಕರಾಗಿ.

ನೀವು pull request ಸಲ್ಲಿಸಿದಾಗ, ನಿಮಗೆ CLA ಒದಗಿಸುವ ಅಗತ್ಯವಿದೆಯೇ ಎಂಬುದನ್ನು CLA-bot ಸ್ವಯಂಚಾಲಿತವಾಗಿ ನಿರ್ಧರಿಸಿ, PR ಗೆ ಸೂಕ್ತ ಗುರುತುಗಳನ್ನು ಸೇರಿಸುತ್ತದೆ (ಉದಾ., ಲೇಬಲ್, ಕಾಮೆಂಟ್). ಬಾಟ್ ಒದಗಿಸುವ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ. ನಮ್ಮ CLA ಬಳಸುವ ಎಲ್ಲಾ ರೆಪೊಸಿಟರಿಗಳಾದ್ಯಂತ ಇದನ್ನು ನೀವು ಒಮ್ಮೆ ಮಾತ್ರ ಮಾಡಬೇಕಾಗುತ್ತದೆ.

ಈ ಪ್ರಾಜೆಕ್ಟ್ ಅಳವಡಿಸಿಕೊಂಡಿರುವುದು [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). ಹೆಚ್ಚಿನ ಮಾಹಿತಿಗಾಗಿ, Code of Conduct FAQ ಓದಿ ಅಥವಾ ಸಂಪರ್ಕಿಸಿ [Email opencode](mailto:opencode@microsoft.com) ಹೆಚ್ಚುವರಿ ಪ್ರಶ್ನೆಗಳು ಅಥವಾ ಅಭಿಪ್ರಾಯಗಳಿದ್ದರೆ.

## ಪ್ರಾರಂಭಿಸೋಣ

ಈ ಕೋರ್ಸ್ ಪೂರ್ಣಗೊಳಿಸಲು ಅಗತ್ಯವಾದ ಹಂತಗಳನ್ನು ನೀವು ಪೂರ್ಣಗೊಳಿಸಿರುವುದರಿಂದ, ಈಗ [ಜನರೇಟಿವ್ AI ಮತ್ತು LLMಗಳ ಪರಿಚಯದೊಂದಿಗೆ ಆರಂಭಿಸೋಣ](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->