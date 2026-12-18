# ಈ ಕೋರ್ಸ್‌ನೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸಿ

ಈ ಕೋರ್ಸ್ ಅನ್ನು ನೀವು ಪ್ರಾರಂಭಿಸುವುದನ್ನು ಮತ್ತು ಜನರೇಟಿವ್ AI ಮೂಲಕ ಏನನ್ನು ನಿರ್ಮಿಸಲು ಪ್ರೇರಿತರಾಗುತ್ತೀರಿ ಎಂಬುದನ್ನು ನೋಡಲು ನಾವು ಬಹಳ ಉತ್ಸುಕರಾಗಿದ್ದೇವೆ!

ನಿಮ್ಮ ಯಶಸ್ಸನ್ನು ಖಚಿತಪಡಿಸಲು, ಈ ಪುಟದಲ್ಲಿ ಸೆಟಪ್ ಹಂತಗಳು, ತಾಂತ್ರಿಕ ಅವಶ್ಯಕತೆಗಳು ಮತ್ತು ಅಗತ್ಯವಿದ್ದರೆ ಸಹಾಯ ಪಡೆಯುವ ಸ್ಥಳಗಳ ವಿವರಗಳಿವೆ.

## ಸೆಟಪ್ ಹಂತಗಳು

ಈ ಕೋರ್ಸ್ ಕಲಿಯಲು ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು, ನೀವು ಈ ಕೆಳಗಿನ ಹಂತಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಬೇಕು.

### 1. ಈ ರೆಪೊವನ್ನು ಫೋರ್ಕ್ ಮಾಡಿ

[ಈ ಸಂಪೂರ್ಣ ರೆಪೊವನ್ನು ಫೋರ್ಕ್ ಮಾಡಿ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ಯಾವುದೇ ಕೋಡ್ ಬದಲಾಯಿಸಲು ಮತ್ತು ಸವಾಲುಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು ನಿಮ್ಮ ಸ್ವಂತ GitHub ಖಾತೆಗೆ. ನೀವು [ಸ್ಟಾರ್ (🌟) ಈ ರೆಪೊವನ್ನೂ ಮಾಡಬಹುದು](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ಇದನ್ನು ಮತ್ತು ಸಂಬಂಧಿತ ರೆಪೊಗಳನ್ನು ಸುಲಭವಾಗಿ ಹುಡುಕಲು.

### 2. codespace ರಚಿಸಿ

ಕೋಡ್ ರನ್ ಮಾಡುವಾಗ ಅವಲಂಬನೆಗಳಿಗೆ ಸಂಬಂಧಿಸಿದ ಸಮಸ್ಯೆಗಳನ್ನು ತಪ್ಪಿಸಲು, ಈ ಕೋರ್ಸ್ ಅನ್ನು [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

ನಲ್ಲಿ ರನ್ ಮಾಡಲು ನಾವು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ. ನಿಮ್ಮ ಫೋರ್ಕ್‌ನಲ್ಲಿ: **Code -> Codespaces -> New on main**

![codespace ರಚಿಸುವ ಬಟನ್‌ಗಳನ್ನು ತೋರಿಸುವ ಡೈಲಾಗ್](../../../translated_images/kn/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI ಉದಾಹರಣೆಗಳಿಗಾಗಿ ರಹಸ್ಯವೊಂದನ್ನು ಸೇರಿಸಿ

1. ⚙️ ಗೇರ್ ಐಕಾನ್ -> Command Pallete-> Codespaces : Manage user secret -> ಹೊಸ ರಹಸ್ಯವೊಂದನ್ನು ಸೇರಿಸಿ.
2. ಹೆಸರು OPENAI_API_KEY, ನಿಮ್ಮ ಕೀ ಅಂಟಿಸಿ, Save ಆಯ್ಕೆಮಾಡಿ.

ಇದಕ್ಕಾಗಿ [ಪಾಠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ಈ API ಕೀ ಹಂತವನ್ನು ಬಿಟ್ಟುಬಿಡಿ. ಇದರ Python ಮತ್ತು .NET ಮಾದರಿಗಳು Foundry ಪ್ರಾಜೆಕ್ಟ್‌ನೊಂದಿಗೆ Microsoft Entra ID ಸೈನ್-ಇನ್ ಬಳಸುತ್ತವೆ. Python 3.12+ ಸೇರಿದಂತೆ, ಪಾಠದಲ್ಲಿನ ಅವಲಂಬನೆ ಮತ್ತು ಪರಿಸರ ಸೆಟಪ್ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ (3.14.11 ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ) ಅಥವಾ .NET 8 SDK ಅಥವಾ ಅದರ ನಂತರದ ಆವೃತ್ತಿಯನ್ನು ಬಳಸಿ.

### 3. ಮುಂದೇನು?

| ನಾನು…          | ಇಲ್ಲಿಗೆ ಹೋಗಲು ಬಯಸುತ್ತೇನೆ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ಪಾಠ 1 ಪ್ರಾರಂಭಿಸಿ      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಕೆಲಸ ಮಾಡಿ        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM ಪೂರೈಕೆದಾರರನ್ನು ಹೊಂದಿಸಿ | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| ಇತರ ಕಲಿಯುವವರನ್ನು ಭೇಟಿಯಾಗಿ | [ನಮ್ಮ Discord‌ಗೆ ಸೇರಿ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ದೋಷನಿವಾರಣೆ


| ಲಕ್ಷಣ                                   | ಪರಿಹಾರ                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| ಕಂಟೇನರ್ ನಿರ್ಮಾಣ ಸಿಲುಕಿಕೊಂಡಿದೆ > 10 ನಿಮಿಷ            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | Terminal ಸಂಪರ್ಕಗೊಂಡಿಲ್ಲ; ಕ್ಲಿಕ್ ಮಾಡಿ **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI ಇಂದ            | ತಪ್ಪಾದ / ಅವಧಿ ಮೀರಿದ `OPENAI_API_KEY`                                |
| VS Code ನಲ್ಲಿ “Dev container mounting…” ಎಂದು ತೋರಿಸುತ್ತದೆ   | ಬ್ರೌಸರ್ ಟ್ಯಾಬ್ ಅನ್ನು ರಿಫ್ರೆಶ್ ಮಾಡಿ—ಕೆಲವೊಮ್ಮೆ Codespaces ಸಂಪರ್ಕ ಕಳೆದುಕೊಳ್ಳುತ್ತದೆ   |
| Notebook ಕರ್ನಲ್ ಕಾಣೆಯಾಗಿದೆ                   | Notebook ಮೆನು ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-ಆಧಾರಿತ ಸಿಸ್ಟಮ್‌ಗಳು:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ಇದನ್ನು ಸಂಪಾದಿಸಿ `.env` ಫೈಲ್**: ತೆರೆಯಿರಿ `.env` ಫೈಲ್ ಅನ್ನು ಪಠ್ಯ ಸಂಪಾದಕದಲ್ಲಿ (ಉದಾ., VS Code, Notepad++ ಅಥವಾ ಬೇರೆ ಯಾವುದೇ ಸಂಪಾದಕದಲ್ಲಿ). ಕೆಳಗಿನ ಸಾಲುಗಳನ್ನು ಫೈಲ್‌ಗೆ ಸೇರಿಸಿ; ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳನ್ನು ನಿಮ್ಮ ನಿಜವಾದ Microsoft Foundry Models ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಕೀಯಿಂದ ಬದಲಾಯಿಸಿ (ಇವುಗಳನ್ನು ಹೇಗೆ ಪಡೆಯಬೇಕೆಂದು [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ನೋಡಿ):

   > **ಗಮನಿಸಿ:** ಹೋಸ್ಟ್ ಮಾಡಿದ ಮಾದರಿಗಳಿಗಾಗಿ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ಬಳಸಿ. [ಪಾಠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ಮಾದರಿ API ಕೀಗಳ ಬದಲಿಗೆ Microsoft Entra ID ಬಳಸುತ್ತದೆ; ಆ ಪಾಠದಲ್ಲಿನ ಸೆಟಪ್ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ಫೈಲ್ ಉಳಿಸಿ**: ಬದಲಾವಣೆಗಳನ್ನು ಉಳಿಸಿ ಮತ್ತು ಪಠ್ಯ ಸಂಪಾದಕವನ್ನು ಮುಚ್ಚಿ.

5. **ಸ್ಥಾಪಿಸಿ `python-dotenv`**: ನೀವು ಈಗಾಗಲೇ ಸ್ಥಾಪಿಸದಿದ್ದರೆ, ಪರಿಸರ ಚರಾಂಶಗಳನ್ನು `python-dotenv` ಫೈಲ್‌ನಿಂದ ನಿಮ್ಮ Python ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಲೋಡ್ ಮಾಡಲು `.env` ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಸ್ಥಾಪಿಸಬೇಕಾಗುತ್ತದೆ. ಇದನ್ನು ಈ ಕೆಳಗಿನಂತೆ ಸ್ಥಾಪಿಸಬಹುದು `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **ನಿಮ್ಮ Python ಸ್ಕ್ರಿಪ್ಟ್‌ನಲ್ಲಿ ಪರಿಸರ ಚರಾಂಶಗಳನ್ನು ಲೋಡ್ ಮಾಡಿ**: ನಿಮ್ಮ Python ಸ್ಕ್ರಿಪ್ಟ್‌ನಲ್ಲಿ, `python-dotenv` ಫೈಲ್‌ನಿಂದ ಪರಿಸರ ಚರಾಂಶಗಳನ್ನು ಲೋಡ್ ಮಾಡಲು `.env` ಪ್ಯಾಕೇಜ್ ಬಳಸಿ:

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

ಅಷ್ಟೇ! ನೀವು ಯಶಸ್ವಿಯಾಗಿ `.env` ಫೈಲ್ ರಚಿಸಿದ್ದೀರಿ, ನಿಮ್ಮ Microsoft Foundry Models ರುಜುವಾತುಗಳನ್ನು ಸೇರಿಸಿದ್ದೀರಿ ಮತ್ತು ಅವುಗಳನ್ನು ನಿಮ್ಮ Python ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಲೋಡ್ ಮಾಡಿದ್ದೀರಿ.

## ನಿಮ್ಮ ಕಂಪ್ಯೂಟರ್‌ನಲ್ಲಿ ಸ್ಥಳೀಯವಾಗಿ ರನ್ ಮಾಡುವುದು ಹೇಗೆ

Python ಉದಾಹರಣೆಗಳನ್ನು ಸ್ಥಳೀಯವಾಗಿ ರನ್ ಮಾಡಲು, [Python 3.14.11 ಅನ್ನು ಸ್ಥಾಪಿಸಿ](https://www.python.org/downloads/release/python-31411/) ಮತ್ತು ಸ್ಥಳೀಯ ಸೆಟಪ್ ಮಾರ್ಗದರ್ಶಿಯನ್ನು [ಅನುಸರಿಸಿ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). ಈ ಕೋರ್ಸ್‌ಗೆ ಕನಿಷ್ಠ Python 3.12 ಅಗತ್ಯವಿದೆ. ಪಾಠ 17ಕ್ಕೆ ಅದರದೇ ಅವಲಂಬನೆಗಳಿವೆ; ಅದರ .NET ಪರ್ಯಾಯಕ್ಕೆ .NET 8 SDK ಅಥವಾ ಅದರ ನಂತರದ ಆವೃತ್ತಿ ಅಗತ್ಯವಿದೆ.

ನಂತರ ರೆಪೊಸಿಟರಿಯನ್ನು ಬಳಸಲು, ಅದನ್ನು ಕ್ಲೋನ್ ಮಾಡಬೇಕು:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

ಎಲ್ಲವನ್ನೂ ಚೆಕ್‌ಔಟ್ ಮಾಡಿದ ನಂತರ, ನೀವು ಪ್ರಾರಂಭಿಸಬಹುದು!

## ಐಚ್ಛಿಕ ಹಂತಗಳು

### Miniconda ಸ್ಥಾಪಿಸುವುದು

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ಸ್ಥಾಪಿಸಲು ಬಳಸುವ ಹಗುರವಾದ ಇನ್‌ಸ್ಟಾಲರ್ ಆಗಿದೆ [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ಮತ್ತು ಕೆಲವು ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು.
Conda ಸ್ವತಃ ಒಂದು ಪ್ಯಾಕೇಜ್ ಮ್ಯಾನೇಜರ್ ಆಗಿದ್ದು, ವಿಭಿನ್ನ Python [**ವರ್ಚುವಲ್ ಪರಿಸರಗಳು**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ಮತ್ತು ಪ್ಯಾಕೇಜ್‌ಗಳ ನಡುವೆ ಸೆಟಪ್ ಮಾಡುವುದು ಹಾಗೂ ಬದಲಾಯಿಸುವುದನ್ನು ಸುಲಭಗೊಳಿಸುತ್ತದೆ. ಇದರ ಮೂಲಕ `pip`.

ಮೂಲಕ ಲಭ್ಯವಿಲ್ಲದ ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಸ್ಥಾಪಿಸಲು ಸಹ ಇದು ಉಪಯುಕ್ತವಾಗಿದೆ. ನೀವು [MiniConda ಸ್ಥಾಪನೆ ಮಾರ್ಗದರ್ಶಿಯನ್ನು](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ಅನುಸರಿಸಿ ಅದನ್ನು ಸೆಟಪ್ ಮಾಡಬಹುದು.

Miniconda ಸ್ಥಾಪಿಸಿದ ನಂತರ, ನೀವು [ರೆಪೊಸಿಟರಿಯನ್ನು ಕ್ಲೋನ್ ಮಾಡಬೇಕು](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ಈಗಾಗಲೇ ಮಾಡಿಲ್ಲದಿದ್ದರೆ)

ಒದಗಿಸಿದ `.devcontainer/environment.yml` ಫೈಲ್ ಬಳಸಿ. ಇದು Conda ಯ
ಚಾನಲ್‌ನಲ್ಲಿ ಲಭ್ಯವಿರುವ ಇತ್ತೀಚಿನ Python `defaults` 3.14 ಪ್ಯಾಚ್ ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda ಬಿಡುಗಡೆಗಳು Python.org ಗಿಂತ ತಡವಾಗಿರಬಹುದು. ನಿಖರವಾದ Python 3.14.11 ಆವೃತ್ತಿಯನ್ನು ಬಳಸಲು,
ಸ್ಥಳೀಯ ಸೆಟಪ್ ಮಾರ್ಗದರ್ಶಿಯಲ್ಲಿರುವ ಸ್ವತಂತ್ರ Python ಆಯ್ಕೆಯನ್ನು [ಅನುಸರಿಸಿ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
ತನ್ನದೇ requirements ಫೈಲ್ ಹೊಂದಿರುವ ಪಾಠಕ್ಕಾಗಿ, ಪ್ರತ್ಯೇಕ ಪರಿಸರವನ್ನು ರಚಿಸಿ ಮತ್ತು
SDK ಸ್ಟ್ಯಾಕ್‌ಗಳನ್ನು ಒಟ್ಟಿಗೆ ಬೆರೆಸುವ ಬದಲು ಆ ಅವಶ್ಯಕತೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ.

ಇದಾದ ನಂತರ, ಕೆಳಗಿನ ಆಜ್ಞೆಗಳನ್ನು ನಿಮ್ಮ ಕಮಾಂಡ್ ಲೈನ್‌ನಲ್ಲಿ ರನ್ ಮಾಡಿ Conda ಪರಿಸರವನ್ನು ರಚಿಸಬಹುದು/ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

ಯಾವುದೇ ಸಮಸ್ಯೆ ಎದುರಾದರೆ [Conda ಪರಿಸರಗಳ ಮಾರ್ಗದರ್ಶಿಯನ್ನು](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ನೋಡಿ.

### Python ಬೆಂಬಲ ವಿಸ್ತರಣೆಯೊಂದಿಗೆ Visual Studio Code ಬಳಸುವುದು

ಈ ಕೋರ್ಸ್‌ಗಾಗಿ [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) ಎಡಿಟರ್ ಅನ್ನು [Python ಬೆಂಬಲ ವಿಸ್ತರಣೆಯೊಂದಿಗೆ](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ಸ್ಥಾಪಿಸಿ ಬಳಸಲು ನಾವು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ. ಆದರೆ ಇದು ಕೇವಲ ಶಿಫಾರಸು; ಕಡ್ಡಾಯ ಅವಶ್ಯಕತೆಯಲ್ಲ

> **ಗಮನಿಸಿ**: ಕೋರ್ಸ್ ರೆಪೊಸಿಟರಿಯನ್ನು VS Code ನಲ್ಲಿ ತೆರೆಯುವ ಮೂಲಕ, ಕಂಟೇನರ್‌ನೊಳಗೆ ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ಸೆಟಪ್ ಮಾಡುವ ಆಯ್ಕೆ ನಿಮಗಿರುತ್ತದೆ. ಇದಕ್ಕೆ ಕಾರಣವೆಂದರೆ ಕೋರ್ಸ್ ರೆಪೊಸಿಟರಿಯಲ್ಲಿರುವ [ವಿಶೇಷ `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ಡೈರೆಕ್ಟರಿ. ಇದರ ಬಗ್ಗೆ ಮುಂದೆ ಇನ್ನಷ್ಟು ತಿಳಿಸಲಾಗುತ್ತದೆ.

> **ಗಮನಿಸಿ**: ರೆಪೊಸಿಟರಿಯನ್ನು ಕ್ಲೋನ್ ಮಾಡಿ VS Code ನಲ್ಲಿ ತೆರೆದ ನಂತರ, Python ಬೆಂಬಲ ವಿಸ್ತರಣೆಯನ್ನು ಸ್ಥಾಪಿಸಲು ಅದು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಸೂಚಿಸುತ್ತದೆ.

> **ಗಮನಿಸಿ**: ರೆಪೊಸಿಟರಿಯನ್ನು ಕಂಟೇನರ್‌ನಲ್ಲಿ ಮತ್ತೆ ತೆರೆಯಲು VS Code ಸೂಚಿಸಿದರೆ, ಸ್ಥಳೀಯವಾಗಿ ಸ್ಥಾಪಿಸಿದ Python ಆವೃತ್ತಿಯನ್ನು ಬಳಸಲು ಆ ವಿನಂತಿಯನ್ನು ನಿರಾಕರಿಸಿ.

### ಬ್ರೌಸರ್‌ನಲ್ಲಿ Jupyter ಬಳಸುವುದು

ನೀವು ಈ [Jupyter ಪರಿಸರವನ್ನು](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ನೇರವಾಗಿ ನಿಮ್ಮ ಬ್ರೌಸರ್‌ನಲ್ಲಿಯೇ ಬಳಸಿ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ಕೆಲಸ ಮಾಡಬಹುದು. ಕ್ಲಾಸಿಕ್ Jupyter ಮತ್ತು [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ಸ್ವಯಂ-ಪೂರ್ಣಗೊಳಿಸುವಿಕೆ, ಕೋಡ್ ಹೈಲೈಟಿಂಗ್ ಮುಂತಾದ ವೈಶಿಷ್ಟ್ಯಗಳಿರುವ ಸಾಕಷ್ಟು ಅನುಕೂಲಕರ ಅಭಿವೃದ್ಧಿ ಪರಿಸರವನ್ನು ಒದಗಿಸುತ್ತವೆ.

Jupyter ಅನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಪ್ರಾರಂಭಿಸಲು, ಟರ್ಮಿನಲ್‌ಗೆ ಹೋಗಿ/ಕಮಾಂಡ್ ಲೈನ್‌ನಲ್ಲಿ ಕೋರ್ಸ್ ಡೈರೆಕ್ಟರಿಗೆ ನ್ಯಾವಿಗೇಟ್ ಮಾಡಿ ಈ ಆಜ್ಞೆಯನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಿ:

```bash
jupyter notebook
```

ಅಥವಾ

```bash
jupyterhub
```

ಇದು Jupyter ಇನ್‌ಸ್ಟನ್ಸ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ ಮತ್ತು ಅದನ್ನು ಪ್ರವೇಶಿಸುವ URL ಕಮಾಂಡ್ ಲೈನ್ ವಿಂಡೋದಲ್ಲಿ ತೋರಿಸುತ್ತದೆ.

URL ಅನ್ನು ಪ್ರವೇಶಿಸಿದ ನಂತರ, ಕೋರ್ಸ್‌ನ ರೂಪರೇಖೆಯನ್ನು ನೋಡಬಹುದು ಮತ್ತು ಯಾವುದೇ `*.ipynb` ಫೈಲ್‌ಗೆ ನ್ಯಾವಿಗೇಟ್ ಮಾಡಬಹುದು. ಉದಾಹರಣೆಗೆ, `08-building-search-applications/python/oai-solution.ipynb`.

### ಕಂಟೇನರ್‌ನಲ್ಲಿ ರನ್ ಮಾಡುವುದು

ನಿಮ್ಮ ಕಂಪ್ಯೂಟರ್‌ನಲ್ಲಿ ಅಥವಾ Codespace ನಲ್ಲಿ ಎಲ್ಲವನ್ನೂ ಸೆಟಪ್ ಮಾಡುವುದಕ್ಕೆ ಪರ್ಯಾಯವಾಗಿ, ನೀವು [ಕಂಟೇನರ್](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)ಅನ್ನು ಬಳಸಬಹುದು. ವಿಶೇಷ `.devcontainer` ಫೋಲ್ಡರ್‌ನಿಂದಾಗಿ VS Code ಕೋರ್ಸ್ ರೆಪೊಸಿಟರಿಯೊಳಗೆ ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ಕಂಟೇನರ್‌ನಲ್ಲಿ ಸೆಟಪ್ ಮಾಡಬಹುದು. Codespaces ಹೊರಗೆ ಇದಕ್ಕೆ Docker ಅನ್ನು ಸ್ಥಾಪಿಸಬೇಕಾಗುತ್ತದೆ; ನಿಜ ಹೇಳಬೇಕೆಂದರೆ, ಇದಕ್ಕೆ ಸ್ವಲ್ಪ ಶ್ರಮ ಬೇಕಾಗುವುದರಿಂದ ಕಂಟೇನರ್‌ಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡಿದ ಅನುಭವ ಇರುವವರಿಗೆ ಮಾತ್ರ ಇದನ್ನು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ.

GitHub Codespaces ಬಳಸುವಾಗ ನಿಮ್ಮ API ಕೀಗಳನ್ನು ಸುರಕ್ಷಿತವಾಗಿಡಲು ಉತ್ತಮ ಮಾರ್ಗಗಳಲ್ಲಿ ಒಂದು Codespace Secrets ಬಳಸುವುದು. ಇದರ ಬಗ್ಗೆ ಇನ್ನಷ್ಟು ತಿಳಿಯಲು [Codespaces ರಹಸ್ಯ ನಿರ್ವಹಣೆ](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಅನುಸರಿಸಿ.


## ಪಾಠಗಳು ಮತ್ತು ತಾಂತ್ರಿಕ ಅವಶ್ಯಕತೆಗಳು

ಈ ಕೋರ್ಸ್‌ನಲ್ಲಿ ಜನರೇಟಿವ್ AI ಪರಿಕಲ್ಪನೆಗಳನ್ನು ವಿವರಿಸುವ "Learn" ಪಾಠಗಳು ಮತ್ತು ಪ್ರಾಯೋಗಿಕ ಕೋಡ್ ಉದಾಹರಣೆಗಳಿರುವ "Build" ಪಾಠಗಳು **Python** ಮತ್ತು **TypeScript** ಭಾಷೆಗಳಲ್ಲಿ ಸಾಧ್ಯವಾದಲ್ಲಿ ಲಭ್ಯವಿವೆ.

ಕೋಡಿಂಗ್ ಪಾಠಗಳಿಗಾಗಿ, ನಾವು Microsoft Foundry ಯಲ್ಲಿ Azure OpenAI ಬಳಸುತ್ತೇವೆ. ನಿಮಗೆ Azure ಚಂದಾದಾರಿಕೆ ಮತ್ತು API ಕೀ ಅಗತ್ಯವಿದೆ. ಪ್ರವೇಶ ಮುಕ್ತವಾಗಿದೆ—ಅರ್ಜಿಯ ಅಗತ್ಯವಿಲ್ಲ—ಆದ್ದರಿಂದ ನೀವು [Microsoft Foundry ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸಿ ಮಾದರಿಯನ್ನು ನಿಯೋಜಿಸಬಹುದು](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ಮತ್ತು ನಿಮ್ಮ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಹಾಗೂ ಕೀಯನ್ನು ಪಡೆಯಬಹುದು.

ಪ್ರತಿಯೊಂದು ಕೋಡಿಂಗ್ ಪಾಠದಲ್ಲೂ ಒಂದು `README.md` ಫೈಲ್ ಇದೆ; ಅದರಲ್ಲಿ ಏನನ್ನೂ ರನ್ ಮಾಡದೆ ಕೋಡ್ ಮತ್ತು ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ವೀಕ್ಷಿಸಬಹುದು.

## Azure OpenAI ಸೇವೆಯನ್ನು ಮೊದಲ ಬಾರಿಗೆ ಬಳಸುವುದು

ನೀವು Azure OpenAI ಸೇವೆಯನ್ನು ಮೊದಲ ಬಾರಿಗೆ ಬಳಸುತ್ತಿದ್ದರೆ, ಹೇಗೆಂದು ತಿಳಿಯಲು ಈ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಅನುಸರಿಸಿ [Azure OpenAI ಸೇವಾ ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸಿ ನಿಯೋಜಿಸುವುದು.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API ಅನ್ನು ಮೊದಲ ಬಾರಿಗೆ ಬಳಸುವುದು

ನೀವು OpenAI API ಅನ್ನು ಮೊದಲ ಬಾರಿಗೆ ಬಳಸುತ್ತಿದ್ದರೆ, ಹೇಗೆಂದು ತಿಳಿಯಲು ಈ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಅನುಸರಿಸಿ [ಇಂಟರ್ಫೇಸ್ ಅನ್ನು ರಚಿಸಿ ಬಳಸುವುದು.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## ಇತರ ಕಲಿಯುವವರನ್ನು ಭೇಟಿಯಾಗಿ

ನಮ್ಮ ಅಧಿಕೃತ [AI Community Discord ಸರ್ವರ್‌ನಲ್ಲಿ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) ಇತರ ಕಲಿಯುವವರನ್ನು ಭೇಟಿಯಾಗಲು ಚಾನಲ್‌ಗಳನ್ನು ರಚಿಸಿದ್ದೇವೆ. ಜನರೇಟಿವ್ AI ಕ್ಷೇತ್ರದಲ್ಲಿ ತಮ್ಮನ್ನು ತಾವು ಉತ್ತಮಗೊಳಿಸಿಕೊಳ್ಳಲು ಬಯಸುವ ಸಮಾನ ಮನಸ್ಕ ಉದ್ಯಮಿಗಳು, ನಿರ್ಮಾತೃಗಳು, ವಿದ್ಯಾರ್ಥಿಗಳು ಮತ್ತು ಇತರರೊಂದಿಗೆ ಸಂಪರ್ಕ ಬೆಳೆಸಲು ಇದು ಉತ್ತಮ ಮಾರ್ಗವಾಗಿದೆ.

[![Discord ಚಾನಲ್‌ಗೆ ಸೇರಿ](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

ಕಲಿಯುವವರಿಗೆ ಸಹಾಯ ಮಾಡಲು ಪ್ರಾಜೆಕ್ಟ್ ತಂಡವೂ ಈ Discord ಸರ್ವರ್‌ನಲ್ಲಿ ಇರುತ್ತದೆ.

## ಕೊಡುಗೆ ನೀಡಿ

ಈ ಕೋರ್ಸ್ ಒಂದು ಓಪನ್-ಸೋರ್ಸ್ ಉಪಕ್ರಮವಾಗಿದೆ. ಸುಧಾರಿಸಬಹುದಾದ ಅಂಶಗಳು ಅಥವಾ ಸಮಸ್ಯೆಗಳು ಕಂಡುಬಂದರೆ, ದಯವಿಟ್ಟು [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ರಚಿಸಿ ಅಥವಾ [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

ಸಲ್ಲಿಸಿ. ಪ್ರಾಜೆಕ್ಟ್ ತಂಡವು ಎಲ್ಲ ಕೊಡುಗೆಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ಓಪನ್ ಸೋರ್ಸ್‌ಗೆ ಕೊಡುಗೆ ನೀಡುವುದು ಜನರೇಟಿವ್ AI ಕ್ಷೇತ್ರದಲ್ಲಿ ನಿಮ್ಮ ವೃತ್ತಿಜೀವನವನ್ನು ರೂಪಿಸಿಕೊಳ್ಳಲು ಅದ್ಭುತ ಮಾರ್ಗವಾಗಿದೆ.

ಹೆಚ್ಚಿನ ಕೊಡುಗೆಗಳಿಗೆ ಕೊಡುಗೆದಾರರ ಪರವಾನಗಿ ಒಪ್ಪಂದಕ್ಕೆ ಸಮ್ಮತಿಸಬೇಕಾಗುತ್ತದೆ (CLA) ಅಂದರೆ, ನಿಮ್ಮ ಕೊಡುಗೆಯನ್ನು ಬಳಸುವ ಹಕ್ಕು ನಿಮಗಿದೆ ಮತ್ತು ಆ ಹಕ್ಕುಗಳನ್ನು ನಮಗೆ ನೀಡುತ್ತೀರಿ ಎಂದು ಘೋಷಿಸುವ ಒಪ್ಪಂದ. ವಿವರಗಳಿಗಾಗಿ, ಈ ತಾಣಕ್ಕೆ ಭೇಟಿ ನೀಡಿ [CLA, ಕೊಡುಗೆದಾರರ ಪರವಾನಗಿ ಒಪ್ಪಂದದ ವೆಬ್‌ಸೈಟ್](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

ಮುಖ್ಯ: ಈ ರೆಪೊದಲ್ಲಿ ಪಠ್ಯವನ್ನು ಅನುವಾದಿಸುವಾಗ, ಯಂತ್ರ ಅನುವಾದವನ್ನು ಬಳಸಬೇಡಿ. ಸಮುದಾಯದ ಮೂಲಕ ಅನುವಾದಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತೇವೆ; ಆದ್ದರಿಂದ ನಿಮಗೆ ಚೆನ್ನಾಗಿ ತಿಳಿದಿರುವ ಭಾಷೆಗಳಿಗೆ ಮಾತ್ರ ಅನುವಾದಿಸಲು ಸ್ವಯಂಸೇವಕರಾಗಿ.

ನೀವು pull request ಸಲ್ಲಿಸಿದಾಗ, CLA-bot ಗೆ CLA ಒದಗಿಸಬೇಕೇ ಎಂಬುದನ್ನು ಅದು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ನಿರ್ಧರಿಸಿ PR ಗೆ ಸೂಕ್ತ ಗುರುತುಗಳನ್ನು ಸೇರಿಸುತ್ತದೆ (ಉದಾ., ಲೇಬಲ್, ಕಾಮೆಂಟ್). ಬಾಟ್ ಒದಗಿಸುವ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ. ನಮ್ಮ CLA ಬಳಸುವ ಎಲ್ಲಾ ರೆಪೊಸಿಟರಿಗಳಿಗೆ ಇದನ್ನು ಒಮ್ಮೆ ಮಾತ್ರ ಮಾಡಬೇಕಾಗುತ್ತದೆ.

ಈ ಪ್ರಾಜೆಕ್ಟ್ [Microsoft ಓಪನ್ ಸೋರ್ಸ್ ನೀತಿ ಸಂಹಿತೆಯನ್ನು](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)ಅಳವಡಿಸಿಕೊಂಡಿದೆ. ಹೆಚ್ಚಿನ ಮಾಹಿತಿಗಾಗಿ ನೀತಿ ಸಂಹಿತೆಯ FAQ ಓದಿ ಅಥವಾ ಸಂಪರ್ಕಿಸಿ [Email opencode](mailto:opencode@microsoft.com) ಹೆಚ್ಚುವರಿ ಪ್ರಶ್ನೆಗಳು ಅಥವಾ ಅಭಿಪ್ರಾಯಗಳಿಗಾಗಿ.

## ಪ್ರಾರಂಭಿಸೋಣ

ಈ ಕೋರ್ಸ್ ಪೂರ್ಣಗೊಳಿಸಲು ಅಗತ್ಯವಾದ ಹಂತಗಳನ್ನು ಮುಗಿಸಿರುವುದರಿಂದ, ಈಗ [ಜನರೇಟಿವ್ AI ಮತ್ತು LLMಗಳ ಪರಿಚಯದೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸೋಣ.](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->