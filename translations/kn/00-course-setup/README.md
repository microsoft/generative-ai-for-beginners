# ಈ ಕೋರ್ಸ್‌ನೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸಿ

ನೀವು ಈ ಕೋರ್ಸ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ, ಜನರೇಟಿವ್ AI ಬಳಸಿ ನಿರ್ಮಿಸಲು ನಿಮಗೆ ಸ್ಫೂರ್ತಿ ನೀಡುವ ವಿಷಯಗಳನ್ನು ನೋಡಲು ನಾವು ಬಹಳ ಉತ್ಸುಕರಾಗಿದ್ದೇವೆ!

ನಿಮ್ಮ ಯಶಸ್ಸನ್ನು ಖಚಿತಪಡಿಸಲು, ಈ ಪುಟವು ಸೆಟಪ್ ಹಂತಗಳು, ತಾಂತ್ರಿಕ ಅವಶ್ಯಕತೆಗಳು ಮತ್ತು ಅಗತ್ಯವಿದ್ದರೆ ಸಹಾಯ ಪಡೆಯುವ ಸ್ಥಳಗಳನ್ನು ವಿವರಿಸುತ್ತದೆ.

## ಸೆಟಪ್ ಹಂತಗಳು

ಈ ಕೋರ್ಸ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಲು, ನೀವು ಈ ಕೆಳಗಿನ ಹಂತಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಬೇಕು.

### 1. ಈ ರೆಪೊವನ್ನು ಫೋರ್ಕ್ ಮಾಡಿ

[ಈ ಸಂಪೂರ್ಣ ರೆಪೊವನ್ನು ಫೋರ್ಕ್ ಮಾಡಿ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ಯಾವುದೇ ಕೋಡ್ ಅನ್ನು ಬದಲಾಯಿಸಲು ಮತ್ತು ಸವಾಲುಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು ನಿಮ್ಮದೇ GitHub ಖಾತೆಗೆ. ನೀವು [ಸ್ಟಾರ್ (🌟) ಈ ರೆಪೊಗೆ](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ಇದನ್ನು ಮತ್ತು ಸಂಬಂಧಿತ ರೆಪೊಗಳನ್ನು ಸುಲಭವಾಗಿ ಹುಡುಕಲು.

### 2. ಕೋಡ್‌ಸ್ಪೇಸ್ ರಚಿಸಿ

ಕೋಡ್ ಚಾಲನೆ ಮಾಡುವಾಗ ಅವಲಂಬನೆಗಳಿಗೆ ಸಂಬಂಧಿಸಿದ ಸಮಸ್ಯೆಗಳನ್ನು ತಪ್ಪಿಸಲು, ಈ ಕೋರ್ಸ್ ಅನ್ನು [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

ನಿಮ್ಮ ಫೋರ್ಕ್‌ನಲ್ಲಿ: **ಕೋಡ್ -> ಕೋಡ್‌ಸ್ಪೇಸ್‌ಗಳು -> ಮುಖ್ಯ ಶಾಖೆಯಲ್ಲಿ ಹೊಸದು**

![ಕೋಡ್‌ಸ್ಪೇಸ್ ರಚಿಸಲು ಬಟನ್‌ಗಳನ್ನು ತೋರಿಸುವ ಸಂವಾದ](../../../translated_images/kn/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI ಉದಾಹರಣೆಗಳಿಗಾಗಿ ರಹಸ್ಯವನ್ನು ಸೇರಿಸಿ

1. ⚙️ ಗೇರ್ ಐಕಾನ್ -> ಕಮಾಂಡ್ ಪ್ಯಾಲೆಟ್-> ಕೋಡ್‌ಸ್ಪೇಸ್‌ಗಳು : ಬಳಕೆದಾರರ ರಹಸ್ಯವನ್ನು ನಿರ್ವಹಿಸಿ -> ಹೊಸ ರಹಸ್ಯವನ್ನು ಸೇರಿಸಿ.
2. ಹೆಸರು OPENAI_API_KEY, ನಿಮ್ಮ ಕೀಲಿಯನ್ನು ಅಂಟಿಸಿ, ಉಳಿಸಿ.

ಪಾಠ [17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ಈ API ಕೀ ಹಂತವನ್ನು ಬಿಟ್ಟುಬಿಡಿ. ಇದರ Python ಮತ್ತು .NET ಮಾದರಿಗಳು Foundry ಪ್ರಾಜೆಕ್ಟ್‌ನೊಂದಿಗೆ Microsoft Entra ID ಸೈನ್-ಇನ್ ಬಳಸುತ್ತವೆ. Python 3.11+ ಅಥವಾ .NET 8 SDK ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ ಸೇರಿದಂತೆ, ಆ ಪಾಠದಲ್ಲಿನ ಅವಲಂಬನೆ ಮತ್ತು ಪರಿಸರ ಸೆಟಪ್ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ.

### 3. ಮುಂದೇನು?

| ನನಗೆ ಬೇಕಿರುವುದು…          | ಇಲ್ಲಿಗೆ ಹೋಗಿ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ಪಾಠ 1 ಪ್ರಾರಂಭಿಸಿ      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಕೆಲಸ ಮಾಡಿ        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM ಒದಗಿಸುವವರನ್ನು ಸೆಟಪ್ ಮಾಡಿ | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| ಇತರ ಕಲಿಯುವವರನ್ನು ಭೇಟಿ ಮಾಡಿ | [ನಮ್ಮ Discord‌ಗೆ ಸೇರಿ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ಸಮಸ್ಯೆ ಪರಿಹಾರ


| ಲಕ್ಷಣ                                   | ಪರಿಹಾರ                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| ಕಂಟೇನರ್ ನಿರ್ಮಾಣ ನಿಂತಿದೆ > 10 ನಿಮಿಷ            | **ಕೋಡ್‌ಸ್ಪೇಸ್‌ಗಳು ➜ “ಕಂಟೇನರ್ ಅನ್ನು ಮರುನಿರ್ಮಿಸಿ”**                            |
| `python: command not found`               | ಟರ್ಮಿನಲ್ ಸಂಪರ್ಕವಾಗದಿದ್ದರೆ; ಕ್ಲಿಕ್ ಮಾಡಿ **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI ನಿಂದ            | ತಪ್ಪಾಗಿದೆ / ಅವಧಿ ಮುಗಿದಿದೆ `OPENAI_API_KEY`                                |
| VS Code “Dev container mounting…” ಎಂದು ತೋರಿಸುತ್ತದೆ   | ಬ್ರೌಸರ್ ಟ್ಯಾಬ್ ಅನ್ನು ರಿಫ್ರೆಶ್ ಮಾಡಿ—ಕೋಡ್‌ಸ್ಪೇಸ್‌ಗಳ ಸಂಪರ್ಕ ಕೆಲವೊಮ್ಮೆ ಕಡಿದುಹೋಗುತ್ತದೆ   |
| ನೋಟ್‌ಬುಕ್ ಕರ್ನಲ್ ಕಾಣೆಯಾಗಿದೆ                   | ನೋಟ್‌ಬುಕ್ ಮೆನು ➜ **ಕರ್ನಲ್ ▸ ಕರ್ನಲ್ ಆಯ್ಕೆಮಾಡಿ ▸ Python 3**           |

   Unix-ಆಧಾರಿತ ವ್ಯವಸ್ಥೆಗಳು:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ಇದನ್ನು ಸಂಪಾದಿಸಿ `.env` ಫೈಲ್**: ಫೈಲ್ ತೆರೆಯಿರಿ `.env` ಪಠ್ಯ ಸಂಪಾದಕದಲ್ಲಿ (ಉದಾ., VS Code, Notepad++ ಅಥವಾ ಬೇರೆ ಯಾವುದೇ ಸಂಪಾದಕ). ನಿಮ್ಮ ನಿಜವಾದ Microsoft Foundry Models ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಕೀಲಿಯನ್ನು ಬಳಸಿ, ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳನ್ನು ಬದಲಾಯಿಸಿ ಕೆಳಗಿನ ಸಾಲುಗಳನ್ನು ಫೈಲ್‌ಗೆ ಸೇರಿಸಿ (ಇವುಗಳನ್ನು ಹೇಗೆ ಪಡೆಯುವುದು ಎಂಬುದಕ್ಕೆ ನೋಡಿ [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ಇವುಗಳನ್ನು ಹೇಗೆ ಪಡೆಯುವುದು):

   > **ಗಮನಿಸಿ:** ಬಳಸಿ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಮಾದರಿಗಳಿಗಾಗಿ. [ಪಾಠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ಮಾದರಿ API ಕೀಗಳ ಬದಲಿಗೆ Microsoft Entra ID ಬಳಸುತ್ತದೆ; ಆ ಪಾಠಕ್ಕೆ ನಿರ್ದಿಷ್ಟವಾದ ಸೆಟಪ್ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ಫೈಲ್ ಉಳಿಸಿ**: ಬದಲಾವಣೆಗಳನ್ನು ಉಳಿಸಿ ಮತ್ತು ಪಠ್ಯ ಸಂಪಾದಕವನ್ನು ಮುಚ್ಚಿ.

5. **ಸ್ಥಾಪಿಸಿ `python-dotenv`**: ನೀವು ಈಗಾಗಲೇ ಸ್ಥಾಪಿಸದಿದ್ದರೆ, ಪರಿಸರ ಚರಗಳನ್ನು `python-dotenv` ಫೈಲ್‌ನಿಂದ ನಿಮ್ಮ Python ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಲೋಡ್ ಮಾಡಲು ಈ ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಸ್ಥಾಪಿಸಬೇಕು. ಇದನ್ನು `.env` ಬಳಸಿ ಸ್ಥಾಪಿಸಬಹುದು `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **ನಿಮ್ಮ Python ಸ್ಕ್ರಿಪ್ಟ್‌ನಲ್ಲಿ ಪರಿಸರ ಚರಗಳನ್ನು ಲೋಡ್ ಮಾಡಿ**: ನಿಮ್ಮ Python ಸ್ಕ್ರಿಪ್ಟ್‌ನಲ್ಲಿ, ಪರಿಸರ ಚರಗಳನ್ನು `python-dotenv` ಫೈಲ್‌ನಿಂದ ಲೋಡ್ ಮಾಡಲು ಪ್ಯಾಕೇಜ್ ಬಳಸಿ `.env` ಫೈಲ್:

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

ಅಷ್ಟೇ! ನೀವು ಯಶಸ್ವಿಯಾಗಿ `.env` ಫೈಲ್ ರಚಿಸಿ, ನಿಮ್ಮ Microsoft Foundry Models ರುಜುವಾತುಗಳನ್ನು ಸೇರಿಸಿ, ಅವುಗಳನ್ನು ನಿಮ್ಮ Python ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಲೋಡ್ ಮಾಡಿದ್ದೀರಿ.

## ನಿಮ್ಮ ಕಂಪ್ಯೂಟರ್‌ನಲ್ಲಿ ಸ್ಥಳೀಯವಾಗಿ ಚಾಲನೆ ಮಾಡುವುದು ಹೇಗೆ

Python ಉದಾಹರಣೆಗಳನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಚಾಲನೆ ಮಾಡಲು, [Python ಅನ್ನು ಸ್ಥಾಪಿಸಿ](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) ಮತ್ತು ನಿಮ್ಮ ಪಾಠದ ಅವಶ್ಯಕತೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಪಾಠ 17ಕ್ಕೆ Python 3.11+ ಮತ್ತು ಅದಕ್ಕೆ ನಿರ್ದಿಷ್ಟವಾದ ಅವಲಂಬನೆಗಳು ಅಗತ್ಯವಿವೆ; ಇದರ .NET ಪರ್ಯಾಯಕ್ಕೆ .NET 8 SDK ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ ಬೇಕು.

ನಂತರ ರೆಪೊಸಿಟರಿಯನ್ನು ಬಳಸಲು, ನೀವು ಅದನ್ನು ಕ್ಲೋನ್ ಮಾಡಬೇಕು:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

ಎಲ್ಲವನ್ನೂ ಚೆಕ್‌ಔಟ್ ಮಾಡಿದ ಬಳಿಕ, ನೀವು ಪ್ರಾರಂಭಿಸಬಹುದು!

## ಐಚ್ಛಿಕ ಹಂತಗಳು

### Miniconda ಸ್ಥಾಪಿಸುವುದು

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ಸ್ಥಾಪಿಸಲು ಬಳಸುವ ಹಗುರವಾದ ಇನ್‌ಸ್ಟಾಲರ್ ಆಗಿದೆ [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ಮತ್ತು ಕೆಲವು ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು.
Conda ಒಂದು ಪ್ಯಾಕೇಜ್ ನಿರ್ವಾಹಕವಾಗಿದ್ದು, ಬೇರೆಬೇರೆ Python ವರ್ಚುವಲ್ ಪರಿಸರಗಳು [**ವರ್ಚುವಲ್ ಪರಿಸರಗಳು**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ಮತ್ತು ಪ್ಯಾಕೇಜ್‌ಗಳ ನಡುವೆ ಸೆಟಪ್ ಮಾಡುವುದು ಮತ್ತು ಬದಲಾಯಿಸುವುದನ್ನು ಸುಲಭಗೊಳಿಸುತ್ತದೆ. ಇದರ ಮೂಲಕ ಲಭ್ಯವಿಲ್ಲದ ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಸ್ಥಾಪಿಸಲು ಸಹ ಇದು ಉಪಯುಕ್ತವಾಗಿದೆ `pip`.

ನೀವು [MiniConda ಸ್ಥಾಪನಾ ಮಾರ್ಗದರ್ಶಿ](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ಅನುಸರಿಸಿ ಅದನ್ನು ಸೆಟಪ್ ಮಾಡಬಹುದು.

Miniconda ಸ್ಥಾಪಿಸಿದ ನಂತರ, ನೀವು [ರೆಪೊಸಿಟರಿಯನ್ನು](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ಈಗಾಗಲೇ ಕ್ಲೋನ್ ಮಾಡದಿದ್ದರೆ ಅದನ್ನು ಕ್ಲೋನ್ ಮಾಡಬೇಕು)

ಮುಂದೆ, ನೀವು ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ರಚಿಸಬೇಕು. ಇದನ್ನು Conda ಮೂಲಕ ಮಾಡಲು, ಹೊಸ ಪರಿಸರ ಫೈಲ್ ರಚಿಸಿ (_environment.yml_). ನೀವು Codespaces ಬಳಸುತ್ತಿದ್ದರೆ, ಇದನ್ನು ಈ ಡೈರೆಕ್ಟರಿಯೊಳಗೆ ರಚಿಸಿ `.devcontainer` ಡೈರೆಕ್ಟರಿ, ಹೀಗೆ `.devcontainer/environment.yml`.

ಕೆಳಗಿನ ತುಣುಕನ್ನು ಬಳಸಿ ನಿಮ್ಮ ಪರಿಸರ ಫೈಲ್ ಅನ್ನು ತುಂಬಿ:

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

Conda ಬಳಸುವಾಗ ದೋಷಗಳು ಬಂದರೆ, ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಕೆಳಗಿನ ಆಜ್ಞೆಯನ್ನು ಬಳಸಿಕೊಂಡು Microsoft AI Libraries ಅನ್ನು ಕೈಯಾರೆ ಸ್ಥಾಪಿಸಬಹುದು.

```
conda install -c microsoft azure-ai-ml
```

ನಮಗೆ ಅಗತ್ಯವಿರುವ ಅವಲಂಬನೆಗಳನ್ನು ಪರಿಸರ ಫೈಲ್ ನಿರ್ದಿಷ್ಟಪಡಿಸುತ್ತದೆ. `<environment-name>` ನಿಮ್ಮ Conda ಪರಿಸರಕ್ಕೆ ನೀವು ಬಳಸಲು ಬಯಸುವ ಹೆಸರನ್ನು ಸೂಚಿಸುತ್ತದೆ, ಮತ್ತು `<python-version>` ನೀವು ಬಳಸಲು ಬಯಸುವ Python ಆವೃತ್ತಿಯನ್ನು ಸೂಚಿಸುತ್ತದೆ. ಪಾಠ 17ಕ್ಕೆ, `3.11` ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು ಈ ಸಾಮಾನ್ಯ ಪರಿಸರವನ್ನು ಮಾತ್ರ ಅವಲಂಬಿಸದೆ, ಆ ಪಾಠಕ್ಕೆ ನಿರ್ದಿಷ್ಟವಾದ ಅಗತ್ಯವಸ್ತುಗಳನ್ನು ಸ್ಥಾಪಿಸಿ.

ಅದನ್ನು ಮಾಡಿದ ನಂತರ, ಕಮಾಂಡ್ ಲೈನ್‌ನಲ್ಲಿ ಕೆಳಗಿನ ಆಜ್ಞೆಗಳನ್ನು ಚಲಾಯಿಸಿ ನಿಮ್ಮ Conda ಪರಿಸರವನ್ನು ರಚಿಸಬಹುದು/ಟರ್ಮಿನಲ್

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

ಯಾವುದೇ ಸಮಸ್ಯೆಗಳು ಎದುರಾದರೆ [Conda ಪರಿಸರಗಳ ಮಾರ್ಗದರ್ಶಿ](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ನೋಡಿ.

### Python ಬೆಂಬಲ ವಿಸ್ತರಣೆಯೊಂದಿಗೆ Visual Studio Code ಬಳಸುವುದು

ಈ ಕೋರ್ಸ್‌ಗಾಗಿ [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) ಸಂಪಾದಕವನ್ನು [Python ಬೆಂಬಲ ವಿಸ್ತರಣೆ](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ಸ್ಥಾಪಿಸಿ ಬಳಸಲು ನಾವು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ. ಆದರೆ, ಇದು ಶಿಫಾರಸು ಮಾತ್ರ; ಕಡ್ಡಾಯ ಅವಶ್ಯಕತೆಯಲ್ಲ

> **ಗಮನಿಸಿ**: ಕೋರ್ಸ್ ರೆಪೊಸಿಟರಿಯನ್ನು VS Code ನಲ್ಲಿ ತೆರೆಯುವ ಮೂಲಕ, ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ಕಂಟೇನರ್‌ನೊಳಗೆ ಸೆಟಪ್ ಮಾಡುವ ಆಯ್ಕೆಯಿದೆ. ಇದಕ್ಕೆ ಕಾರಣ, ಕೋರ್ಸ್ ರೆಪೊಸಿಟರಿಯಲ್ಲಿರುವ [ವಿಶೇಷ `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ಡೈರೆಕ್ಟರಿ. ಇದರ ಕುರಿತು ಮುಂದೆ ಇನ್ನಷ್ಟು.

> **ಗಮನಿಸಿ**: ನೀವು ಡೈರೆಕ್ಟರಿಯನ್ನು ಕ್ಲೋನ್ ಮಾಡಿ VS Code ನಲ್ಲಿ ತೆರೆದಾಗ, ಅದು ಸ್ವಯಂಚಾಲಿತವಾಗಿ Python ಬೆಂಬಲ ವಿಸ್ತರಣೆಯನ್ನು ಸ್ಥಾಪಿಸಲು ಸೂಚಿಸುತ್ತದೆ.

> **ಗಮನಿಸಿ**: ರೆಪೊಸಿಟರಿಯನ್ನು ಕಂಟೇನರ್‌ನಲ್ಲಿ ಮರುತೆರೆಯಲು VS Code ಸೂಚಿಸಿದರೆ, ಸ್ಥಳೀಯವಾಗಿ ಸ್ಥಾಪಿಸಿದ Python ಆವೃತ್ತಿಯನ್ನು ಬಳಸಲು ಆ ವಿನಂತಿಯನ್ನು ನಿರಾಕರಿಸಿ.

### ಬ್ರೌಸರ್‌ನಲ್ಲಿ Jupyter ಬಳಸುವುದು

ನೀವು ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ಕೆಲಸ ಮಾಡಲು [Jupyter ಪರಿಸರ](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ವನ್ನು ನೇರವಾಗಿ ನಿಮ್ಮ ಬ್ರೌಸರ್‌ನಲ್ಲಿಯೂ ಬಳಸಬಹುದು. ಕ್ಲಾಸಿಕ್ Jupyter ಮತ್ತು [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ಸ್ವಯಂಪೂರ್ಣಗೊಳಿಸುವಿಕೆ, ಕೋಡ್ ಹೈಲೈಟಿಂಗ್ ಮುಂತಾದ ವೈಶಿಷ್ಟ್ಯಗಳಿರುವ, ಸಾಕಷ್ಟು ಅನುಕೂಲಕರ ಅಭಿವೃದ್ಧಿ ಪರಿಸರವನ್ನು ಒದಗಿಸುತ್ತವೆ.

Jupyter ಅನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಪ್ರಾರಂಭಿಸಲು, ಟರ್ಮಿನಲ್‌ಗೆ ಹೋಗಿ/ಕಮಾಂಡ್ ಲೈನ್‌ನಲ್ಲಿ ಕೋರ್ಸ್ ಡೈರೆಕ್ಟರಿಗೆ ತೆರಳಿ, ಈ ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸಿ:

```bash
jupyter notebook
```

ಅಥವಾ

```bash
jupyterhub
```

ಇದು Jupyter ಇನ್‌ಸ್ಟನ್ಸ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ ಮತ್ತು ಅದನ್ನು ಪ್ರವೇಶಿಸುವ URL ಕಮಾಂಡ್ ಲೈನ್ ವಿಂಡೋದಲ್ಲಿ ಕಾಣಿಸುತ್ತದೆ.

URL ಅನ್ನು ತೆರೆದಾಗ, ನೀವು ಕೋರ್ಸ್‌ನ ವಿಷಯಸೂಚಿಯನ್ನು ನೋಡಬಹುದು ಮತ್ತು ಯಾವುದಾದರೂ `*.ipynb` ಫೈಲ್‌ಗೆ ಹೋಗಬಹುದು. ಉದಾಹರಣೆಗೆ, `08-building-search-applications/python/oai-solution.ipynb`.

### ಕಂಟೇನರ್‌ನಲ್ಲಿ ಚಾಲನೆ ಮಾಡುವುದು

ನಿಮ್ಮ ಕಂಪ್ಯೂಟರ್ ಅಥವಾ ಕೋಡ್‌ಸ್ಪೇಸ್‌ನಲ್ಲಿ ಎಲ್ಲವನ್ನೂ ಸೆಟಪ್ ಮಾಡುವುದಕ್ಕೆ ಪರ್ಯಾಯವಾಗಿ, ನೀವು [ಕಂಟೇನರ್](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)ಬಳಸಬಹುದು. ವಿಶೇಷ `.devcontainer` ಕೋರ್ಸ್ ರೆಪೊಸಿಟರಿಯಲ್ಲಿರುವ ಫೋಲ್ಡರ್ VS Code ಮೂಲಕ ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ಕಂಟೇನರ್‌ನೊಳಗೆ ಸೆಟಪ್ ಮಾಡಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ. ಕೋಡ್‌ಸ್ಪೇಸ್‌ಗಳ ಹೊರಗೆ ಇದಕ್ಕೆ Docker ಸ್ಥಾಪಿಸಬೇಕಾಗುತ್ತದೆ; ಪ್ರಾಮಾಣಿಕವಾಗಿ ಹೇಳುವುದಾದರೆ, ಇದಕ್ಕೆ ಸ್ವಲ್ಪ ಕೆಲಸ ಬೇಕಾಗುತ್ತದೆ. ಆದ್ದರಿಂದ ಕಂಟೇನರ್‌ಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡಿದ ಅನುಭವ ಇರುವವರಿಗೆ ಮಾತ್ರ ಇದನ್ನು ನಾವು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ.

GitHub Codespaces ಬಳಸುವಾಗ ನಿಮ್ಮ API ಕೀಗಳನ್ನು ಸುರಕ್ಷಿತವಾಗಿಡಲು ಉತ್ತಮ ವಿಧಾನವೆಂದರೆ Codespace Secrets ಬಳಸುವುದು. ಇದರ ಬಗ್ಗೆ ಇನ್ನಷ್ಟು ತಿಳಿಯಲು [Codespaces ರಹಸ್ಯಗಳ ನಿರ್ವಹಣೆ](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಅನುಸರಿಸಿ.


## ಪಾಠಗಳು ಮತ್ತು ತಾಂತ್ರಿಕ ಅವಶ್ಯಕತೆಗಳು

ಈ ಕೋರ್ಸ್‌ನಲ್ಲಿ ಜನರೇಟಿವ್ AI ಪರಿಕಲ್ಪನೆಗಳನ್ನು ವಿವರಿಸುವ “ಕಲಿಯಿರಿ” ಪಾಠಗಳು ಮತ್ತು ಪ್ರಾಯೋಗಿಕ ಕೋಡ್ ಉದಾಹರಣೆಗಳಿರುವ “ನಿರ್ಮಿಸಿ” ಪಾಠಗಳು, ಸಾಧ್ಯವಾದಲ್ಲಿ **Python** ಮತ್ತು **TypeScript** ನಲ್ಲಿ ಇವೆ.

ಕೋಡಿಂಗ್ ಪಾಠಗಳಿಗಾಗಿ, ನಾವು Microsoft Foundry ಯಲ್ಲಿ Azure OpenAI ಬಳಸುತ್ತೇವೆ. ಇದಕ್ಕೆ ನಿಮಗೆ Azure ಚಂದಾದಾರಿಕೆ ಮತ್ತು API ಕೀ ಅಗತ್ಯವಿದೆ. ಪ್ರವೇಶ ಮುಕ್ತವಾಗಿದೆ—ಅರ್ಜಿಯ ಅಗತ್ಯವಿಲ್ಲ—ಆದ್ದರಿಂದ ನೀವು [Microsoft Foundry ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸಿ ಮಾದರಿಯನ್ನು ನಿಯೋಜಿಸಬಹುದು](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ಮತ್ತು ನಿಮ್ಮ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಹಾಗೂ ಕೀಲಿಯನ್ನು ಪಡೆಯಬಹುದು.

ಪ್ರತಿಯೊಂದು ಕೋಡಿಂಗ್ ಪಾಠದಲ್ಲೂ ಒಂದು `README.md` ಫೈಲ್ ಇರುತ್ತದೆ; ಅದರಲ್ಲಿ ಏನನ್ನೂ ಚಾಲನೆ ಮಾಡದೆಯೇ ಕೋಡ್ ಮತ್ತು ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ನೋಡಬಹುದು.

## ಮೊದಲ ಬಾರಿಗೆ Azure OpenAI ಸೇವೆಯನ್ನು ಬಳಸುವುದು

ನೀವು ಮೊದಲ ಬಾರಿಗೆ Azure OpenAI ಸೇವೆಯೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುತ್ತಿದ್ದರೆ, ಇದನ್ನು ಹೇಗೆ ಮಾಡಬೇಕೆಂಬ ಮಾರ್ಗದರ್ಶಿಗಾಗಿ [Azure OpenAI ಸೇವೆಯ ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸಿ ನಿಯೋಜಿಸುವುದು.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## ಮೊದಲ ಬಾರಿಗೆ OpenAI API ಬಳಸುವುದು

ನೀವು ಮೊದಲ ಬಾರಿಗೆ OpenAI API ಬಳಸುತ್ತಿದ್ದರೆ, ಇದನ್ನು ಹೇಗೆ ಮಾಡಬೇಕೆಂಬ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಅನುಸರಿಸಿ [ಇಂಟರ್‌ಫೇಸ್ ಅನ್ನು ರಚಿಸಿ ಬಳಸುವುದು.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## ಇತರ ಕಲಿಯುವವರನ್ನು ಭೇಟಿ ಮಾಡಿ

ನಾವು ನಮ್ಮ ಅಧಿಕೃತ [AI Community Discord ಸರ್ವರ್‌ನಲ್ಲಿ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) ಇತರ ಕಲಿಯುವವರನ್ನು ಭೇಟಿ ಮಾಡಲು ಚಾನೆಲ್‌ಗಳನ್ನು ರಚಿಸಿದ್ದೇವೆ. ಜನರೇಟಿವ್ AI ಕ್ಷೇತ್ರದಲ್ಲಿ ಮುಂದುವರಿಯಲು ಬಯಸುವ, ಒಂದೇ ರೀತಿಯ ಆಸಕ್ತಿಗಳಿರುವ ಉದ್ಯಮಿಗಳು, ನಿರ್ಮಾತೃಗಳು, ವಿದ್ಯಾರ್ಥಿಗಳು ಮತ್ತು ಇತರರೊಂದಿಗೆ ಸಂಪರ್ಕ ಬೆಳೆಸಲು ಇದು ಉತ್ತಮ ಮಾರ್ಗವಾಗಿದೆ.

[![Discord ಚಾನೆಲ್‌ಗೆ ಸೇರಿ](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

ಕಲಿಯುವವರಿಗೆ ಸಹಾಯ ಮಾಡಲು ಪ್ರಾಜೆಕ್ಟ್ ತಂಡವೂ ಈ Discord ಸರ್ವರ್‌ನಲ್ಲಿರುತ್ತದೆ.

## ಕೊಡುಗೆ ನೀಡಿ

ಈ ಕೋರ್ಸ್ ಮುಕ್ತ-ಮೂಲ ಉಪಕ್ರಮವಾಗಿದೆ. ಸುಧಾರಿಸಬಹುದಾದ ಅಂಶಗಳು ಅಥವಾ ಸಮಸ್ಯೆಗಳು ಕಂಡುಬಂದರೆ, ದಯವಿಟ್ಟು [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ರಚಿಸಿ ಅಥವಾ [GitHub ಸಮಸ್ಯೆ](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

ಸಲ್ಲಿಸಿ. ಪ್ರಾಜೆಕ್ಟ್ ತಂಡವು ಎಲ್ಲ ಕೊಡುಗೆಗಳನ್ನು ಗಮನದಲ್ಲಿರಿಸುತ್ತದೆ. ಮುಕ್ತ ಮೂಲಕ್ಕೆ ಕೊಡುಗೆ ನೀಡುವುದು ಜನರೇಟಿವ್ AI ಕ್ಷೇತ್ರದಲ್ಲಿ ನಿಮ್ಮ ವೃತ್ತಿಜೀವನವನ್ನು ಬೆಳೆಸುವ ಅದ್ಭುತ ಮಾರ್ಗವಾಗಿದೆ.

ಹೆಚ್ಚಿನ ಕೊಡುಗೆಗಳಿಗೆ ನೀವು Contributor License Agreement ಗೆ ಒಪ್ಪಿಕೊಳ್ಳಬೇಕಾಗುತ್ತದೆ (CLA) ಅಂದರೆ, ನಿಮ್ಮ ಕೊಡುಗೆಯನ್ನು ಬಳಸುವ ಹಕ್ಕು ನಿಮಗಿದೆ ಮತ್ತು ಆ ಹಕ್ಕನ್ನು ನಮಗೆ ನೀಡುತ್ತೀರಿ ಎಂದು ಘೋಷಿಸುವುದು. ವಿವರಗಳಿಗಾಗಿ, ಭೇಟಿ ನೀಡಿ [CLA, Contributor License Agreement ವೆಬ್‌ಸೈಟ್](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

ಮುಖ್ಯ: ಈ ರೆಪೊದಲ್ಲಿ ಪಠ್ಯವನ್ನು ಅನುವಾದಿಸುವಾಗ, ಯಂತ್ರಾನುವಾದವನ್ನು ಬಳಸಬೇಡಿ. ಸಮುದಾಯದ ಮೂಲಕ ನಾವು ಅನುವಾದಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತೇವೆ; ಆದ್ದರಿಂದ ನಿಮಗೆ ಚೆನ್ನಾಗಿ ತಿಳಿದಿರುವ ಭಾಷೆಗಳ ಅನುವಾದಗಳಿಗೆ ಮಾತ್ರ ಸ್ವಯಂಸೇವಕರಾಗಿ.

ನೀವು pull request ಸಲ್ಲಿಸಿದಾಗ, ನಿಮಗೆ CLA ಒದಗಿಸುವ ಅಗತ್ಯವಿದೆಯೇ ಎಂದು CLA-bot ಸ್ವಯಂಚಾಲಿತವಾಗಿ ನಿರ್ಧರಿಸಿ, PR ಗೆ ಸೂಕ್ತ ಗುರುತುಗಳನ್ನು ಸೇರಿಸುತ್ತದೆ (ಉದಾ., ಲೇಬಲ್, ಕಾಮೆಂಟ್). ಬಾಟ್ ನೀಡುವ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ. ನಮ್ಮ CLA ಬಳಸುವ ಎಲ್ಲಾ ರೆಪೊಸಿಟರಿಗಳಲ್ಲಿ ಇದನ್ನು ನೀವು ಒಮ್ಮೆ ಮಾತ್ರ ಮಾಡಬೇಕಾಗುತ್ತದೆ.

ಈ ಪ್ರಾಜೆಕ್ಟ್ ಅಳವಡಿಸಿಕೊಂಡಿರುವುದು [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)ಅನ್ನು. ಹೆಚ್ಚಿನ ಮಾಹಿತಿಗಾಗಿ Code of Conduct FAQ ಓದಿ ಅಥವಾ ಸಂಪರ್ಕಿಸಿ [opencode ಗೆ ಇಮೇಲ್ ಮಾಡಿ](mailto:opencode@microsoft.com) ಹೆಚ್ಚುವರಿ ಪ್ರಶ್ನೆಗಳು ಅಥವಾ ಪ್ರತಿಕ್ರಿಯೆಗಳಿದ್ದರೆ.

## ಪ್ರಾರಂಭಿಸೋಣ

ಈ ಕೋರ್ಸ್ ಅನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು ಅಗತ್ಯವಿರುವ ಹಂತಗಳನ್ನು ಈಗ ನೀವು ಪೂರ್ಣಗೊಳಿಸಿದ್ದೀರಿ; ಈಗ [ಜನರೇಟಿವ್ AI ಮತ್ತು LLMಗಳ ಪರಿಚಯ](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->