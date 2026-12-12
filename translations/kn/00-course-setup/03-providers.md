# LLM ಪೂರೈಕೆದಾರರನ್ನು ಆಯ್ಕೆಮಾಡುವುದು ಮತ್ತು ಸಂರಚಿಸುವುದು 🔑

ಕಾರ್ಯಗಳು **ಮಾಡಬಹುದು** ಒಂದು ಅಥವಾ ಹೆಚ್ಚಿನ ದೊಡ್ಡ ಭಾಷಾ ಮಾದರಿ (LLM) ನಿಯೋಜನೆಗಳೊಂದಿಗೆ OpenAI, Azure ಅಥವಾ Hugging Face ನಂತಹ ಬೆಂಬಲಿತ ಸೇವಾ ಪೂರೈಕೆದಾರರ ಮೂಲಕವೂ ಕಾರ್ಯನಿರ್ವಹಿಸುವಂತೆ ಹೊಂದಿಸಬಹುದು. ಇವು ನಮಗೆ ಒದಗಿಸುವುದು _ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಎಂಡ್‌ಪಾಯಿಂಟ್_ (API) ಸರಿಯಾದ ರುಜುವಾತುಗಳೊಂದಿಗೆ ಪ್ರೋಗ್ರಾಮ್ಯಾಟಿಕ್ ಆಗಿ ನಾವು ಪ್ರವೇಶಿಸಬಹುದಾದ (API ಕೀ ಅಥವಾ ಟೋಕನ್). ಈ ಕೋರ್ಸ್‌ನಲ್ಲಿ, ನಾವು ಈ ಪೂರೈಕೆದಾರರ ಕುರಿತು ಚರ್ಚಿಸುತ್ತೇವೆ:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) ಮುಖ್ಯ GPT ಸರಣಿ ಸೇರಿದಂತೆ ವಿವಿಧ ಮಾದರಿಗಳೊಂದಿಗೆ.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) ಎಂಟರ್‌ಪ್ರೈಸ್ ಬಳಕೆಗೆ ಸಿದ್ಧವಾಗಿರುವ OpenAI ಮಾದರಿಗಳಿಗಾಗಿ
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft ಮತ್ತು ಇತರರ ಮಾದರಿಗಳಿಗಾಗಿ; ಎಂಡ್‌ಪಾಯಿಂಟ್ ಬೆಂಬಲಿಸುವಂತೆ Microsoft Entra ID ಅಥವಾ ಸಂಪನ್ಮೂಲ API ಕೀ ದೃಢೀಕರಣದೊಂದಿಗೆ
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) ಓಪನ್-ಸೋರ್ಸ್ ಮಾದರಿಗಳು ಮತ್ತು ಇನ್‌ಫರೆನ್ಸ್ ಸರ್ವರ್‌ಗಾಗಿ
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ಅಥವಾ [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ಕ್ಲೌಡ್ ಚಂದಾದಾರಿಕೆ ಇಲ್ಲದೆ, ನಿಮ್ಮ ಸ್ವಂತ ಸಾಧನದಲ್ಲಿ ಸಂಪೂರ್ಣವಾಗಿ ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಮಾದರಿಗಳನ್ನು ಚಲಾಯಿಸಲು ಬಯಸಿದರೆ

**ಈ ಅಭ್ಯಾಸಗಳಿಗಾಗಿ ನಿಮ್ಮ ಸ್ವಂತ ಖಾತೆಗಳನ್ನು ಬಳಸಬೇಕಾಗುತ್ತದೆ**. ಕಾರ್ಯಗಳು ಐಚ್ಛಿಕವಾಗಿವೆ; ಆದ್ದರಿಂದ ನಿಮ್ಮ ಆಸಕ್ತಿಗೆ ಅನುಗುಣವಾಗಿ ಒಂದು, ಎಲ್ಲ ಅಥವಾ ಯಾವುದೂ ಇಲ್ಲದ ಪೂರೈಕೆದಾರರನ್ನು ಹೊಂದಿಸಬಹುದು. ನೋಂದಣಿಗೆ ಕೆಲವು ಮಾರ್ಗದರ್ಶನಗಳು:

| ನೋಂದಣಿ | ವೆಚ್ಚ | API ಕೀ | ಪ್ಲೇಗ್ರೌಂಡ್ | ಟಿಪ್ಪಣಿಗಳು |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [ಬೆಲೆಗಳು](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [ಪ್ರಾಜೆಕ್ಟ್ ಆಧಾರಿತ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ಕೋಡ್ ಇಲ್ಲದೆ, ವೆಬ್](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | ಹಲವು ಮಾದರಿಗಳು ಲಭ್ಯ |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [ಬೆಲೆಗಳು](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK ತ್ವರಿತ ಪ್ರಾರಂಭ](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio ತ್ವರಿತ ಪ್ರಾರಂಭ](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [ಮುಂಚಿತವಾಗಿ ಪ್ರವೇಶಕ್ಕಾಗಿ ಅರ್ಜಿ ಸಲ್ಲಿಸಬೇಕು](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [ಬೆಲೆಗಳು](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [ಪ್ರಾಜೆಕ್ಟ್ ಸೆಟಪ್](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry ಪ್ಲೇಗ್ರೌಂಡ್](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure ಚಂದಾದಾರಿಕೆ ಅಗತ್ಯ; ಮಾದರಿಯ/ಟೂಲ್ ಶುಲ್ಕಗಳು, ಪ್ರಾಯೋಗಿಕ ಬಳಕೆಯ ಅರ್ಹತೆ ಮತ್ತು ಕೋಟಾಗಳನ್ನು ಪರಿಶೀಲಿಸಿ |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [ಬೆಲೆಗಳು](https://huggingface.co/pricing) | [ಪ್ರವೇಶ ಟೋಕನ್‌ಗಳು](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ನಲ್ಲಿ ಸೀಮಿತ ಮಾದರಿಗಳಿವೆ](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | ಉಚಿತ (ನಿಮ್ಮ ಸಾಧನದಲ್ಲೇ ಚಲಿಸುತ್ತದೆ) | ಅಗತ್ಯವಿಲ್ಲ | [ಸ್ಥಳೀಯ CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | ಸಂಪೂರ್ಣ ಆಫ್‌ಲೈನ್, OpenAI-ಹೊಂದಾಣಿಕೆಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ |
| | | | | |

ವಿವಿಧ ಪೂರೈಕೆದಾರರೊಂದಿಗೆ ಬಳಸಲು ಈ ರೆಪೊಸಿಟರಿಯನ್ನು _ಸಂರಚಿಸಲು_ ಕೆಳಗಿನ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ. ನಿರ್ದಿಷ್ಟ ಪೂರೈಕೆದಾರರ ಅಗತ್ಯವಿರುವ ಕಾರ್ಯಗಳ ಫೈಲ್‌ಹೆಸರುಗಳಲ್ಲಿ ಈ ಟ್ಯಾಗ್‌ಗಳಲ್ಲಿ ಒಂದು ಇರುತ್ತದೆ:

- `aoai` - Azure OpenAI ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಕೀ ಅಗತ್ಯವಿದೆ
- `oai` - OpenAI ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಕೀ ಅಗತ್ಯವಿದೆ
- `hf` - Hugging Face ಟೋಕನ್ ಅಗತ್ಯವಿದೆ
- `githubmodels` - ಹಿಂದಿನ ಫೈಲ್‌ಹೆಸರಿನ ಪೂರ್ವಪ್ರತ್ಯಯ; ಈ ಸ್ಥಳಾಂತರಿತ ಮಾದರಿಗಳಿಗೆ Microsoft Foundry Models ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಕೀ ಅಗತ್ಯವಿದೆ

ನೀವು ಒಂದು, ಯಾವುದೂ ಇಲ್ಲದ ಅಥವಾ ಎಲ್ಲ ಪೂರೈಕೆದಾರರನ್ನು ಸಂರಚಿಸಬಹುದು. ಸಂಬಂಧಿತ ಕಾರ್ಯಗಳಿಗೆ ರುಜುವಾತುಗಳು ಇಲ್ಲದಿದ್ದರೆ ದೋಷ ಸಂದೇಶ ಬರುತ್ತದೆ.

## ರಚಿಸಿ `.env` ಫೈಲ್

ಮೇಲಿನ ಮಾರ್ಗದರ್ಶನವನ್ನು ನೀವು ಈಗಾಗಲೇ ಓದಿದ್ದೀರಿ, ಸಂಬಂಧಿತ ಪೂರೈಕೆದಾರರಲ್ಲಿ ನೋಂದಾಯಿಸಿಕೊಂಡಿದ್ದೀರಿ ಮತ್ತು ಅಗತ್ಯ ದೃಢೀಕರಣ ರುಜುವಾತುಗಳನ್ನು ಪಡೆದುಕೊಂಡಿದ್ದೀರಿ ಎಂದು ನಾವು ಭಾವಿಸುತ್ತೇವೆ (API_KEY ಅಥವಾ ಟೋಕನ್). Azure OpenAI ಬಳಸುವ ಸಂದರ್ಭದಲ್ಲಿ, Azure OpenAI Service‌ನ ಮಾನ್ಯ ನಿಯೋಜನೆಯೂ ನಿಮ್ಮಲ್ಲಿದೆ ಎಂದು ನಾವು ಭಾವಿಸುತ್ತೇವೆ (ಎಂಡ್‌ಪಾಯಿಂಟ್) ಚಾಟ್ ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಗಾಗಿ ಕನಿಷ್ಠ ಒಂದು GPT ಮಾದರಿಯನ್ನು ನಿಯೋಜಿಸಿರುವ.

ಮುಂದಿನ ಹಂತವೆಂದರೆ ನಿಮ್ಮ **ಸ್ಥಳೀಯ ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು** ಈ ಕೆಳಗಿನಂತೆ ಸಂರಚಿಸುವುದು:

1. ಮೂಲ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ `.env.copy` ಈ ರೀತಿಯ ವಿಷಯವಿರುವ ಫೈಲ್ ಅನ್ನು ಹುಡುಕಿ:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. ಆ ಫೈಲ್ ಅನ್ನು `.env` ಕೆಳಗಿನ ಆಜ್ಞೆಯನ್ನು ಬಳಸಿ ನಕಲಿಸಿ. ಈ ಫೈಲ್ ಅನ್ನು _gitignore ಮಾಡಲಾಗಿದೆ_, ಆದ್ದರಿಂದ ರಹಸ್ಯಗಳು ಸುರಕ್ಷಿತವಾಗಿರುತ್ತವೆ.

   ```bash
   cp .env.copy .env
   ```

3. ಮೌಲ್ಯಗಳನ್ನು ತುಂಬಿ (ಬಲಭಾಗದಲ್ಲಿರುವ ಸ್ಥಳಪಾಲಕಗಳನ್ನು ಬದಲಾಯಿಸಿ `=`) ಮುಂದಿನ ವಿಭಾಗದಲ್ಲಿ ವಿವರಿಸಿರುವಂತೆ.

4. (ಆಯ್ಕೆ) ನೀವು GitHub Codespaces ಬಳಸಿದರೆ, ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು _Codespaces ರಹಸ್ಯಗಳಾಗಿ_ ಈ ರೆಪೊಸಿಟರಿಗೆ ಸಂಬಂಧಿಸಿ ಉಳಿಸಬಹುದು. ಆ ಸಂದರ್ಭದಲ್ಲಿ, ಸ್ಥಳೀಯ .env ಫೈಲ್ ಹೊಂದಿಸುವ ಅಗತ್ಯವಿಲ್ಲ. **ಆದರೆ, ಈ ಆಯ್ಕೆಯು GitHub Codespaces ಬಳಸಿದಾಗ ಮಾತ್ರ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ಗಮನಿಸಿ.** ಬದಲಿಗೆ Docker Desktop ಬಳಸಿದರೆ, .env ಫೈಲ್ ಅನ್ನು ಇನ್ನೂ ಹೊಂದಿಸಬೇಕಾಗುತ್ತದೆ.

## ತುಂಬಿರಿ `.env` ಫೈಲ್

ವೇರಿಯೇಬಲ್ ಹೆಸರುಗಳು ಏನನ್ನು ಸೂಚಿಸುತ್ತವೆ ಎಂದು ತಿಳಿಯಲು ಅವುಗಳನ್ನು ತ್ವರಿತವಾಗಿ ಪರಿಶೀಲಿಸೋಣ:

| ವೇರಿಯೇಬಲ್  | ವಿವರಣೆ  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | ಇದು ನಿಮ್ಮ ಪ್ರೊಫೈಲ್‌ನಲ್ಲಿ ಹೊಂದಿಸಿದ ಬಳಕೆದಾರ ಪ್ರವೇಶ ಟೋಕನ್ |
| OPENAI_API_KEY | Azure ಅಲ್ಲದ OpenAI ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳಿಗಾಗಿ ಸೇವೆಯನ್ನು ಬಳಸುವ ದೃಢೀಕರಣ ಕೀ ಇದು |
| AZURE_OPENAI_API_KEY | ಆ ಸೇವೆಯನ್ನು ಬಳಸುವ ದೃಢೀಕರಣ ಕೀ ಇದು |
| AZURE_OPENAI_ENDPOINT | Azure OpenAI ಸಂಪನ್ಮೂಲಕ್ಕಾಗಿ ನಿಯೋಜಿಸಲಾದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಇದು |
| AZURE_OPENAI_DEPLOYMENT | ಇದು _ಪಠ್ಯ ರಚನೆ_ ಮಾದರಿಯ ನಿಯೋಜನೆ ಎಂಡ್‌ಪಾಯಿಂಟ್ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | ಇದು _ಪಠ್ಯ ಎಂಬೆಡಿಂಗ್‌ಗಳ_ ಮಾದರಿಯ ನಿಯೋಜನೆ ಎಂಡ್‌ಪಾಯಿಂಟ್ |
| AZURE_INFERENCE_ENDPOINT | ಇದು ನಿಮ್ಮ Microsoft Foundry ಸಂಪನ್ಮೂಲದ ಮೂಲ ಎಂಡ್‌ಪಾಯಿಂಟ್ (ಉದಾ. `https://<resource-name>.services.ai.azure.com`), Microsoft Foundry Models ಗಾಗಿ ಬಳಸಲಾಗುತ್ತದೆ. ಮಾದರಿಗಳು ಇದಕ್ಕೆ `/openai/v1/` ಇದನ್ನು ಸೇರಿಸುತ್ತವೆ |
| AZURE_INFERENCE_CREDENTIAL | ಇದು ನಿಮ್ಮ Microsoft Foundry ಪ್ರಾಜೆಕ್ಟ್‌ನ API ಕೀ |
| | |

ಗಮನಿಸಿ: ಕೊನೆಯ ಎರಡು Azure OpenAI ವೇರಿಯೇಬಲ್‌ಗಳು ಚಾಟ್ ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಗಾಗಿ ಡೀಫಾಲ್ಟ್ ಮಾದರಿಯನ್ನು ಸೂಚಿಸುತ್ತವೆ (ಪಠ್ಯ ರಚನೆ) ಮತ್ತು ವೆಕ್ಟರ್ ಹುಡುಕಾಟ (ಎಂಬೆಡಿಂಗ್‌ಗಳಿಗೆ) ಕ್ರಮವಾಗಿ. ಅವುಗಳನ್ನು ಹೊಂದಿಸುವ ಸೂಚನೆಗಳನ್ನು ಸಂಬಂಧಿತ ಕಾರ್ಯಗಳಲ್ಲಿ ನೀಡಲಾಗುತ್ತದೆ.

## Azure OpenAI ಸಂರಚಿಸಿ: ಪೋರ್ಟಲ್‌ನಿಂದ

> **ಗಮನಿಸಿ:** Azure OpenAI Service ಈಗ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)ನ ಭಾಗವಾಗಿದೆ. ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ನಿಯೋಜನೆಗಳು ಇನ್ನೂ Azure Portal ನಲ್ಲಿ ಕಾಣಿಸುತ್ತವೆ, ಆದರೆ ದೈನಂದಿನ ಮಾದರಿ ನಿರ್ವಹಣೆ (ನಿಯೋಜನೆಗಳು, ಪ್ಲೇಗ್ರೌಂಡ್, ಮೇಲ್ವಿಚಾರಣೆ) ಈಗ ಹಳೆಯ ಸ್ವತಂತ್ರ "Azure OpenAI Studio" ಬದಲಿಗೆ Foundry ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ನಡೆಯುತ್ತದೆ.

Azure OpenAI ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಕೀ ಮೌಲ್ಯಗಳು [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) ನಲ್ಲಿ ದೊರೆಯುತ್ತವೆ; ಆದ್ದರಿಂದ ಅಲ್ಲಿಂದ ಪ್ರಾರಂಭಿಸೋಣ.

1. ಗೆ ಹೋಗಿ [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. ಕ್ಲಿಕ್ ಮಾಡಿ **Keys and Endpoint** ಸೈಡ್‌ಬಾರ್‌ನಲ್ಲಿರುವ ಆಯ್ಕೆ (ಎಡಭಾಗದ ಮೆನುವಿನಲ್ಲಿ).
1. ಕ್ಲಿಕ್ ಮಾಡಿ **Show Keys** - ಕೆಳಗಿನವುಗಳು ಕಾಣಬೇಕು: KEY 1, KEY 2 ಮತ್ತು Endpoint.
1. ಇದಕ್ಕೆ KEY 1 ಮೌಲ್ಯವನ್ನು ಬಳಸಿ AZURE_OPENAI_API_KEY
1. ಇದಕ್ಕೆ Endpoint ಮೌಲ್ಯವನ್ನು ಬಳಸಿ AZURE_OPENAI_ENDPOINT

ಮುಂದೆ, ನಾವು ನಿಯೋಜಿಸಿರುವ ನಿರ್ದಿಷ್ಟ ಮಾದರಿಗಳ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು ಬೇಕಾಗುತ್ತವೆ.

1. ಕ್ಲಿಕ್ ಮಾಡಿ **Model deployments** ಸೈಡ್‌ಬಾರ್‌ನಲ್ಲಿರುವ ಆಯ್ಕೆ (ಎಡಭಾಗದ ಮೆನುವಿನಲ್ಲಿ) Azure OpenAI ಸಂಪನ್ಮೂಲಕ್ಕಾಗಿ.
1. ಗುರಿ ಪುಟದಲ್ಲಿ, ಕ್ಲಿಕ್ ಮಾಡಿ **Go to Microsoft Foundry portal** (ಅಥವಾ **Manage Deployments**, ನಿಮ್ಮ ಸಂಪನ್ಮೂಲದ ಪ್ರಕಾರವನ್ನು ಅವಲಂಬಿಸಿ)

ಇದು ನಿಮ್ಮನ್ನು Microsoft Foundry ಪೋರ್ಟಲ್‌ಗೆ ಕರೆದೊಯ್ಯುತ್ತದೆ; ಕೆಳಗೆ ವಿವರಿಸಿದಂತೆ ಇತರ ಮೌಲ್ಯಗಳನ್ನು ಅಲ್ಲಿ ಹುಡುಕಬಹುದು.

## Azure OpenAI ಸಂರಚಿಸಿ: Microsoft Foundry ಪೋರ್ಟಲ್‌ನಿಂದ

1. ಗೆ ಹೋಗಿ [Microsoft Foundry ಪೋರ್ಟಲ್](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **ನಿಮ್ಮ ಸಂಪನ್ಮೂಲದಿಂದ** ಮೇಲೆ ವಿವರಿಸಿದಂತೆ.
1. ಕ್ಲಿಕ್ ಮಾಡಿ **Deployments** ಟ್ಯಾಬ್ (ಎಡಭಾಗದ ಸೈಡ್‌ಬಾರ್‌ನಲ್ಲಿ) ಪ್ರಸ್ತುತ ನಿಯೋಜಿಸಲಾದ ಮಾದರಿಗಳನ್ನು ವೀಕ್ಷಿಸಲು.
1. ನಿಮಗೆ ಬೇಕಾದ ಮಾದರಿ ನಿಯೋಜನೆಯಾಗದಿದ್ದರೆ, ಬಳಸಿ **Deploy model** ಇದರಿಂದ ಅದನ್ನು ನಿಯೋಜಿಸಲು [ಮಾದರಿ ಕ್ಯಾಟಲಾಗ್](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. ನಿಮಗೆ ಒಂದು _ಪಠ್ಯ-ರಚನೆ_ ಮಾದರಿ ಬೇಕಾಗುತ್ತದೆ - ನಾವು ಶಿಫಾರಸು ಮಾಡುವುದು: **gpt-5-mini**
1. ನಿಮಗೆ ಒಂದು _ಪಠ್ಯ-ಎಂಬೆಡಿಂಗ್_ ಮಾದರಿ ಬೇಕಾಗುತ್ತದೆ - ನಾವು ಶಿಫಾರಸು ಮಾಡುವುದು **text-embedding-3-small**

ಈಗ ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ನವೀಕರಿಸಿ; ಅವು ಬಳಸುವ _ನಿಯೋಜನೆಯ ಹೆಸರು_ ಅನ್ನು ಪ್ರತಿಬಿಂಬಿಸಲಿ. ಹೆಸರನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಬದಲಾಯಿಸದಿದ್ದರೆ, ಅದು ಸಾಮಾನ್ಯವಾಗಿ ಮಾದರಿಯ ಹೆಸರಿನಂತೆಯೇ ಇರುತ್ತದೆ. ಉದಾಹರಣೆಗೆ, ನಿಮ್ಮಲ್ಲಿ ಹೀಗಿರಬಹುದು:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env ಫೈಲ್‌ನಲ್ಲಿ ಮಾಡಿದ ಬದಲಾವಣೆಗಳನ್ನು ಉಳಿಸಲು ಮರೆಯಬೇಡಿ**. ಈಗ ನೀವು ಫೈಲ್‌ನಿಂದ ಹೊರಬಂದು ನೋಟ್‌ಬುಕ್ ಚಲಾಯಿಸುವ ಸೂಚನೆಗಳಿಗೆ ಮರಳಬಹುದು.

## OpenAI ಸಂರಚಿಸಿ: ಪ್ರೊಫೈಲ್‌ನಿಂದ

ನಿಮ್ಮ OpenAI API ಕೀ ನಿಮ್ಮ [OpenAI ಖಾತೆಯಲ್ಲಿ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)ಕಾಣಬಹುದು. ಖಾತೆ ಇಲ್ಲದಿದ್ದರೆ, ಖಾತೆ ತೆರೆದು API ಕೀ ರಚಿಸಬಹುದು. ಕೀ ಪಡೆದ ನಂತರ, ಅದನ್ನು `OPENAI_API_KEY` ವೇರಿಯೇಬಲ್‌ನಲ್ಲಿ `.env` ಫೈಲ್‌ಗೆ ಸೇರಿಸಬಹುದು.

## Hugging Face ಸಂರಚಿಸಿ: ಪ್ರೊಫೈಲ್‌ನಿಂದ

ನಿಮ್ಮ Hugging Face ಟೋಕನ್ ನಿಮ್ಮ ಪ್ರೊಫೈಲ್‌ನಲ್ಲಿರುವ [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)ಅಡಿಯಲ್ಲಿ ಕಾಣಬಹುದು. ಇವುಗಳನ್ನು ಸಾರ್ವಜನಿಕವಾಗಿ ಪ್ರಕಟಿಸಬೇಡಿ ಅಥವಾ ಹಂಚಿಕೊಳ್ಳಬೇಡಿ. ಬದಲಿಗೆ, ಈ ಪ್ರಾಜೆಕ್ಟ್ ಬಳಕೆಗಾಗಿ ಹೊಸ ಟೋಕನ್ ರಚಿಸಿ, ಅದನ್ನು `.env` ವೇರಿಯೇಬಲ್ ಇರುವ `HUGGING_FACE_API_KEY` ಫೈಲ್‌ಗೆ ನಕಲಿಸಿ. _ಗಮನಿಸಿ:_ ತಾಂತ್ರಿಕವಾಗಿ ಇದು API ಕೀ ಅಲ್ಲ; ದೃಢೀಕರಣಕ್ಕಾಗಿ ಬಳಸಲಾಗುತ್ತದೆ. ಸ್ಥಿರತೆಯ ದೃಷ್ಟಿಯಿಂದ ಅದೇ ಹೆಸರಿಸುವ ಪದ್ಧತಿಯನ್ನು ನಾವು ಉಳಿಸಿಕೊಂಡಿದ್ದೇವೆ.

## Microsoft Foundry Models ಸಂರಚಿಸಿ: ಪೋರ್ಟಲ್‌ನಿಂದ

> **ಗಮನಿಸಿ:** Microsoft Foundry Models ಬಹು-ಪೂರೈಕೆದಾರರ ಮಾದರಿ ಕ್ಯಾಟಲಾಗ್ ಒದಗಿಸುತ್ತದೆ. ಬಳಕೆ ಉಚಿತವಾಗಿರಬೇಕೆಂದಿಲ್ಲ: ಚಂದಾದಾರಿಕೆ ಬಿಲ್ಲಿಂಗ್, ಮಾದರಿ ಬೆಲೆಗಳು ಮತ್ತು ಕೋಟಾಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಈ ಕೋರ್ಸ್‌ನಲ್ಲಿರುವ ಮಾದರಿಗಳು ಸಂಪನ್ಮೂಲದ `/openai/v1/` ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮೂಲಕ ಪ್ರಮಾಣಿತ OpenAI SDK ಅನ್ನು ಬಳಸುತ್ತವೆ.

1. ಗೆ ಹೋಗಿ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ಮತ್ತು ರಚಿಸಿ (ಅಥವಾ ತೆರೆಯಿರಿ) Foundry ಪ್ರಾಜೆಕ್ಟ್.
1. ವೀಕ್ಷಿಸಿ [ಮಾದರಿ ಕ್ಯಾಟಲಾಗ್](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ಮತ್ತು ಉದಾಹರಣೆಗೆ ಒಂದು ಮಾದರಿಯನ್ನು ನಿಯೋಜಿಸಿ `gpt-5-mini`.
1. ಪ್ರಾಜೆಕ್ಟ್‌ನ **Overview** ಪುಟದಲ್ಲಿ, ನಕಲಿಸಿ **ಎಂಡ್‌ಪಾಯಿಂಟ್** ಮತ್ತು **API ಕೀ**.
1. ಕೀ ಮೌಲ್ಯವನ್ನು ಇದಕ್ಕಾಗಿ ಬಳಸಿ `AZURE_INFERENCE_CREDENTIAL` ಮತ್ತು ಸಂಪನ್ಮೂಲದ ಮೂಲ URL ಅನ್ನು ಇದಕ್ಕಾಗಿ ಬಳಸಿ `AZURE_INFERENCE_ENDPOINT` ನಿಮ್ಮ `.env` ಫೈಲ್‌ನಲ್ಲಿ - ಕೇವಲ `https://<resource-name>.services.ai.azure.com`ಮಾತ್ರ, ಯಾವುದೇ `/models` ಅಥವಾ `/api/projects/...` ಪ್ರತ್ಯಯವಿಲ್ಲದೆ. ಮಾದರಿಗಳು ಇದನ್ನು ಸೇರಿಸಿ `/openai/v1/` ಅದಕ್ಕೆ, ಮತ್ತು `openai` SDK ಅನ್ನು ಬಳಸುತ್ತವೆ; ಆದ್ದರಿಂದ ಅದೇ ಎಂಡ್‌ಪಾಯಿಂಟ್ OpenAI ಮಾದರಿಗಳಿಗೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ (ಉದಾ. `gpt-5-mini`) ಮತ್ತು ಇತರ ಕ್ಯಾಟಲಾಗ್ ಮಾದರಿಗಳಿಗೂ (ಉದಾ. `Llama-3.3-70B-Instruct`).

### ಪಾಠ 17: ಕೀ ಅಗತ್ಯವಿಲ್ಲದ ಏಜೆಂಟ್ ಸೆಟಪ್

[ಪಾಠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ಇದನ್ನು ಬಳಸುತ್ತದೆ **ಪ್ರಾಜೆಕ್ಟ್‌ನ
ಎಂಡ್‌ಪಾಯಿಂಟ್**, ಮೇಲಿನ ಸಂಪನ್ಮೂಲ ಮೂಲ URL ಬದಲಿಗೆ. ಇದಕ್ಕೆ Python 3.12+ (ಅಥವಾ .NET 8
SDK), ಒಂದು ಮಾದರಿ ನಿಯೋಜನೆ ಮತ್ತು **Foundry User** ಪಾತ್ರ ಹೊಂದಿರುವ Entra ಗುರುತು ಅಗತ್ಯ
(ಹಿಂದೆ **Azure AI User**) ಎಂದು ಕರೆಯಲಾಗುತ್ತಿತ್ತು;
ಸೂಕ್ತ ವ್ಯಾಪ್ತಿಯಲ್ಲಿ. ಸಂಪನ್ಮೂಲ/ನಿಯೋಜನೆ ರಚಿಸಲು ಹೆಚ್ಚುವರಿ ಅನುಮತಿಗಳು ಬೇಕಾಗುತ್ತವೆ.
ಅನುಸರಿಸಿ [Foundry ಸಂಪನ್ಮೂಲ ತ್ವರಿತ ಪ್ರಾರಂಭ](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

ಚಲಾಯಿಸಿ `az login`, ನಿಮ್ಮ ಚಂದಾದಾರಿಕೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ, ನಂತರ ಪಾಠ 17ರ
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ಅನ್ನು `.env` ಆ ಪಾಠದ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ನಕಲಿಸಿ:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Agent Framework ಅನ್ನು ಕೋರ್ಸ್‌ನಾದ್ಯಂತದ ಪರಿಸರಕ್ಕೆ ಸೇರಿಸುವ ಬದಲು, ಪಾಠಕ್ಕೆ ನಿಗದಿಪಡಿಸಿದ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ. ಉದಾಹರಣೆಗಳು ಬಳಸುವುದು
Python ನಲ್ಲಿ `AzureCliCredential` ಮತ್ತು .NET ನಲ್ಲಿ. ನಿಯೋಜಿಸಲಾದ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗಾಗಿ, ನಿರ್ವಹಿತ
`DefaultAzureCredential` ಗುರುತನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಸಂರಚಿಸಿ. ಮಾದರಿ API ಕೀ ಅಥವಾ GitHub ರುಜುವಾತು ಅಗತ್ಯವಿಲ್ಲ.
ಯಾವುದೂ ಅಗತ್ಯವಿಲ್ಲ.

## ಆಫ್‌ಲೈನ್ / ಸ್ಥಳೀಯ ಪೂರೈಕೆದಾರರು

ಕ್ಲೌಡ್ ಚಂದಾದಾರಿಕೆಯನ್ನು ಬಳಸಲು ಬಯಸದಿದ್ದರೆ, ಹೊಂದಾಣಿಕೆಯ ಓಪನ್ ಮಾದರಿಗಳನ್ನು ನಿಮ್ಮ ಸ್ವಂತ ಸಾಧನದಲ್ಲೇ ನೇರವಾಗಿ ಚಲಾಯಿಸಬಹುದು:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft ನ ಸಾಧನದಲ್ಲೇ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ರನ್‌ಟೈಮ್. ಇದು ಅತ್ಯುತ್ತಮ ಎಕ್ಸಿಕ್ಯೂಷನ್ ಪೂರೈಕೆದಾರವನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಆಯ್ಕೆಮಾಡುತ್ತದೆ (NPU, GPU ಅಥವಾ CPU) ಮತ್ತು OpenAI-ಹೊಂದಾಣಿಕೆಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಒದಗಿಸುತ್ತದೆ; ಹೀಗಾಗಿ ಈ ಕೋರ್ಸ್‌ನ ಬಹುತೇಕ ಮಾದರಿ ಕೋಡ್ ಅನ್ನು ಕನಿಷ್ಠ ಬದಲಾವಣೆಗಳೊಂದಿಗೆ ಮರುಬಳಕೆ ಮಾಡಬಹುದು. ಪ್ರಾರಂಭಿಸಲು ನೋಡಿ [Foundry Local ದಸ್ತಾವೇಜನ್ನು](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) ಅಥವಾ ಇದರೊಂದಿಗೆ ಸ್ಥಾಪಿಸಿ `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral ಮತ್ತು Gemma ನಂತಹ ಓಪನ್ ಮಾದರಿಗಳನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಚಲಾಯಿಸಲು ಜನಪ್ರಿಯ ಪರ್ಯಾಯ.

ನೋಡಿ [ಪಾಠ 19: SLM ಗಳೊಂದಿಗೆ ನಿರ್ಮಾಣ](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) ಎರಡೂ ಆಯ್ಕೆಗಳನ್ನು ಬಳಸುವ ಪ್ರಾಯೋಗಿಕ ಉದಾಹರಣೆಗಳಿಗಾಗಿ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->