# LLM ಪೂರೈಕೆದಾರರನ್ನು ಆಯ್ಕೆಮಾಡುವುದು ಮತ್ತು ಸಂರಚಿಸುವುದು 🔑

ಕಾರ್ಯಯೋಜನೆಗಳು **ಸಂರಚಿಸಿಯೂ** ಒಂದು ಅಥವಾ ಹೆಚ್ಚಿನ ದೊಡ್ಡ ಭಾಷಾ ಮಾದರಿ (LLM) OpenAI, Azure ಅಥವಾ Hugging Face ನಂತಹ ಬೆಂಬಲಿತ ಸೇವಾ ಪೂರೈಕೆದಾರರ ಮೂಲಕ ನಿಯೋಜನೆಗಳೊಂದಿಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುವಂತೆ. ಇವು ನಮಗೆ ಪ್ರೋಗ್ರಾಮ್ಯಾಟಿಕ್ ಆಗಿ ಪ್ರವೇಶಿಸಲು ಸಾಧ್ಯವಾಗುವ _ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಎಂಡ್‌ಪಾಯಿಂಟ್_ (API) ಸರಿಯಾದ ರುಜುವಾತುಗಳೊಂದಿಗೆ ನಾವು ಪ್ರೋಗ್ರಾಮ್ಯಾಟಿಕ್ ಆಗಿ ಪ್ರವೇಶಿಸಬಹುದಾದ (API ಕೀ ಅಥವಾ ಟೋಕನ್)ಅನ್ನು ಒದಗಿಸುತ್ತವೆ. ಈ ಕೋರ್ಸ್‌ನಲ್ಲಿ, ನಾವು ಈ ಪೂರೈಕೆದಾರರ ಕುರಿತು ಚರ್ಚಿಸುತ್ತೇವೆ:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) ಕೋರ್ GPT ಸರಣಿ ಸೇರಿದಂತೆ ವೈವಿಧ್ಯಮಯ ಮಾದರಿಗಳೊಂದಿಗೆ.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) ಎಂಟರ್‌ಪ್ರೈಸ್ ಬಳಕೆಗೆ ಸಿದ್ಧವಾಗಿರುವ OpenAI ಮಾದರಿಗಳಿಗಾಗಿ
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft ಮತ್ತು ಇತರರ ಮಾದರಿಗಳಿಗಾಗಿ; ಎಂಡ್‌ಪಾಯಿಂಟ್ ಬೆಂಬಲಿಸುವಂತೆ Microsoft Entra ID ಅಥವಾ ಸಂಪನ್ಮೂಲದ API ಕೀ ದೃಢೀಕರಣದೊಂದಿಗೆ
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) ಓಪನ್-ಸೋರ್ಸ್ ಮಾದರಿಗಳು ಮತ್ತು ಇನ್‌ಫರೆನ್ಸ್ ಸರ್ವರ್‌ಗಾಗಿ
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ಅಥವಾ [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ಕ್ಲೌಡ್ ಚಂದಾದಾರಿಕೆ ಅಗತ್ಯವಿಲ್ಲದೆ, ನಿಮ್ಮ ಸ್ವಂತ ಸಾಧನದಲ್ಲಿ ಮಾದರಿಗಳನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಚಲಾಯಿಸಲು ಬಯಸಿದರೆ

**ಈ ಅಭ್ಯಾಸಗಳಿಗಾಗಿ ನೀವು ನಿಮ್ಮ ಸ್ವಂತ ಖಾತೆಗಳನ್ನು ಬಳಸಬೇಕಾಗುತ್ತದೆ**. ಕಾರ್ಯಯೋಜನೆಗಳು ಐಚ್ಛಿಕವಾಗಿವೆ; ಆದ್ದರಿಂದ ನಿಮ್ಮ ಆಸಕ್ತಿಗೆ ಅನುಗುಣವಾಗಿ ಒಂದು, ಎಲ್ಲವನ್ನೂ ಅಥವಾ ಯಾವುದನ್ನೂ ಸಂರಚಿಸದಿರಲು ನೀವು ಆಯ್ಕೆ ಮಾಡಬಹುದು. ಸೈನ್ ಅಪ್ ಮಾಡಲು ಕೆಲವು ಸೂಚನೆಗಳು:

| ಸೈನ್ ಅಪ್ | ವೆಚ್ಚ | API ಕೀ | ಪ್ಲೇಗ್ರೌಂಡ್ | ಟಿಪ್ಪಣಿಗಳು |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [ಬೆಲೆ ನಿಗದಿ](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [ಪ್ರಾಜೆಕ್ಟ್ ಆಧಾರಿತ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ಕೋಡ್ ಇಲ್ಲದೆ, ವೆಬ್](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | ಹಲವಾರು ಮಾದರಿಗಳು ಲಭ್ಯವಿವೆ |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [ಬೆಲೆ ನಿಗದಿ](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK ತ್ವರಿತ ಪ್ರಾರಂಭ](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio ತ್ವರಿತ ಪ್ರಾರಂಭ](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [ಪ್ರವೇಶಕ್ಕಾಗಿ ಮುಂಚಿತವಾಗಿ ಅರ್ಜಿ ಸಲ್ಲಿಸಬೇಕು](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [ಬೆಲೆ ನಿಗದಿ](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [ಪ್ರಾಜೆಕ್ಟ್ ಸಂರಚನೆ](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry ಪ್ಲೇಗ್ರೌಂಡ್](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure ಚಂದಾದಾರಿಕೆ ಅಗತ್ಯ; ಮಾದರಿಯ/ಉಪಕರಣದ ಶುಲ್ಕಗಳು, ಪ್ರಯೋಗಾವಧಿಗೆ ಅರ್ಹತೆ ಮತ್ತು ಕೋಟಾಗಳನ್ನು ಪರಿಶೀಲಿಸಿ |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [ಬೆಲೆ ನಿಗದಿ](https://huggingface.co/pricing) | [ಪ್ರವೇಶ ಟೋಕನ್‌ಗಳು](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ನಲ್ಲಿ ಸೀಮಿತ ಮಾದರಿಗಳಿವೆ](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | ಉಚಿತ (ನಿಮ್ಮ ಸಾಧನದಲ್ಲಿ ಚಲಿಸುತ್ತದೆ) | ಅಗತ್ಯವಿಲ್ಲ | [ಸ್ಥಳೀಯ CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | ಸಂಪೂರ್ಣ ಆಫ್‌ಲೈನ್, OpenAI-ಹೊಂದಾಣಿಕೆಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ |
| | | | | |

ವಿಭಿನ್ನ ಪೂರೈಕೆದಾರರೊಂದಿಗೆ ಬಳಸಲು ಈ ರೆಪೊಸಿಟರಿಯನ್ನು _ಸಂರಚಿಸಲು_ ಕೆಳಗಿನ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ. ನಿರ್ದಿಷ್ಟ ಪೂರೈಕೆದಾರರ ಅಗತ್ಯವಿರುವ ಕಾರ್ಯಯೋಜನೆಗಳ ಫೈಲ್ ಹೆಸರಿನಲ್ಲಿ ಈ ಟ್ಯಾಗ್‌ಗಳಲ್ಲಿ ಒಂದು ಇರುತ್ತದೆ:

- `aoai` - Azure OpenAI ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಕೀ ಅಗತ್ಯವಿದೆ
- `oai` - OpenAI ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಕೀ ಅಗತ್ಯವಿದೆ
- `hf` - Hugging Face ಟೋಕನ್ ಅಗತ್ಯವಿದೆ
- `githubmodels` - ಹಳೆಯ ಫೈಲ್ ಹೆಸರು ಪೂರ್ವಪ್ರತ್ಯಯ; ಈ ಸ್ಥಳಾಂತರಿತ ಮಾದರಿಗಳಿಗೆ Microsoft Foundry Models ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಕೀ ಅಗತ್ಯವಿದೆ

ನೀವು ಒಂದು, ಯಾವುದೂ ಇಲ್ಲದಂತೆ ಅಥವಾ ಎಲ್ಲ ಪೂರೈಕೆದಾರರನ್ನು ಸಂರಚಿಸಬಹುದು. ರುಜುವಾತುಗಳಿಲ್ಲದಿದ್ದರೆ ಸಂಬಂಧಿತ ಕಾರ್ಯಯೋಜನೆಗಳು ದೋಷ ತೋರಿಸುತ್ತವೆ.

## ರಚಿಸಿ `.env` ಫೈಲ್

ಮೇಲಿನ ಮಾರ್ಗದರ್ಶನವನ್ನು ನೀವು ಈಗಾಗಲೇ ಓದಿದ್ದೀರಿ, ಸಂಬಂಧಿತ ಪೂರೈಕೆದಾರರೊಂದಿಗೆ ಸೈನ್ ಅಪ್ ಮಾಡಿದ್ದೀರಿ ಮತ್ತು ಅಗತ್ಯ ದೃಢೀಕರಣ ರುಜುವಾತುಗಳನ್ನು ಪಡೆದುಕೊಂಡಿದ್ದೀರಿ ಎಂದು ನಾವು ಊಹಿಸುತ್ತೇವೆ (API_KEY ಅಥವಾ ಟೋಕನ್)ಎಂದು. Azure OpenAI ಸಂದರ್ಭದಲ್ಲಿ, Azure OpenAI Service ನ ಮಾನ್ಯ ನಿಯೋಜನೆಯೂ ನಿಮ್ಮ ಬಳಿ ಇದೆ ಎಂದು ನಾವು ಊಹಿಸುತ್ತೇವೆ (ಎಂಡ್‌ಪಾಯಿಂಟ್) ಮತ್ತು ಚಾಟ್ ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಗಾಗಿ ಕನಿಷ್ಠ ಒಂದು GPT ಮಾದರಿಯನ್ನು ನಿಯೋಜಿಸಲಾಗಿದೆ.

ಮುಂದಿನ ಹಂತವೆಂದರೆ ನಿಮ್ಮ **ಸ್ಥಳೀಯ ಪರಿಸರ ಚರಗಳನ್ನು** ಈ ಕೆಳಗಿನಂತೆ ಸಂರಚಿಸುವುದು:

1. ರೂಟ್ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ ಈ `.env.copy` ಫೈಲ್ ಅನ್ನು ಹುಡುಕಿ; ಅದರಲ್ಲಿ ಈ ರೀತಿಯ ವಿಷಯ ಇರಬೇಕು:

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

2. ಆ ಫೈಲ್ ಅನ್ನು `.env` ಗೆ ನಕಲಿಸಲು ಕೆಳಗಿನ ಆಜ್ಞೆಯನ್ನು ಬಳಸಿ. ಈ ಫೈಲ್ ಅನ್ನು _gitignore ಮಾಡಲಾಗಿದೆ_, ರಹಸ್ಯಗಳನ್ನು ಸುರಕ್ಷಿತವಾಗಿಡಲು.

   ```bash
   cp .env.copy .env
   ```

3. ಮೌಲ್ಯಗಳನ್ನು ಭರ್ತಿ ಮಾಡಿ (ನ ಬಲಭಾಗದಲ್ಲಿರುವ ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳನ್ನು ಬದಲಾಯಿಸಿ `=`) ಮುಂದಿನ ವಿಭಾಗದಲ್ಲಿ ವಿವರಿಸಿದಂತೆ.

4. (ಆಯ್ಕೆ) ನೀವು GitHub Codespaces ಬಳಸುತ್ತಿದ್ದರೆ, ಪರಿಸರ ಚರಗಳನ್ನು _Codespaces ರಹಸ್ಯಗಳು_ ಎಂದು ಈ ರೆಪೊಸಿಟರಿಗೆ ಸಂಬಂಧಿಸಿ ಉಳಿಸಬಹುದು. ಹಾಗಿದ್ದಲ್ಲಿ, ಸ್ಥಳೀಯ .env ಫೈಲ್ ಅನ್ನು ಸಂರಚಿಸುವ ಅಗತ್ಯವಿಲ್ಲ. **ಆದರೆ, ಈ ಆಯ್ಕೆಯು GitHub Codespaces ಬಳಸಿದಾಗ ಮಾತ್ರ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ಗಮನಿಸಿ.** ಬದಲಿಗೆ Docker Desktop ಬಳಸುತ್ತಿದ್ದರೆ, .env ಫೈಲ್ ಅನ್ನು ನೀವು ಇನ್ನೂ ಸಂರಚಿಸಬೇಕಾಗುತ್ತದೆ.

## ತುಂಬಿರಿ `.env` ಫೈಲ್

ಅವು ಏನನ್ನು ಸೂಚಿಸುತ್ತವೆ ಎಂಬುದನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು ಚರಗಳ ಹೆಸರುಗಳನ್ನು ತ್ವರಿತವಾಗಿ ನೋಡೋಣ:

| ಚರ  | ವಿವರಣೆ  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | ಇದು ನಿಮ್ಮ ಪ್ರೊಫೈಲ್‌ನಲ್ಲಿ ನೀವು ಹೊಂದಿಸಿರುವ ಬಳಕೆದಾರ ಪ್ರವೇಶ ಟೋಕನ್ |
| OPENAI_API_KEY | Azure ಅಲ್ಲದ OpenAI ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳಿಗಾಗಿ ಸೇವೆಯನ್ನು ಬಳಸುವ ದೃಢೀಕರಣ ಕೀ ಇದು |
| AZURE_OPENAI_API_KEY | ಆ ಸೇವೆಯನ್ನು ಬಳಸುವ ದೃಢೀಕರಣ ಕೀ ಇದು |
| AZURE_OPENAI_ENDPOINT | Azure OpenAI ಸಂಪನ್ಮೂಲಕ್ಕಾಗಿ ನಿಯೋಜಿಸಲಾದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಇದು |
| AZURE_OPENAI_DEPLOYMENT | ಇದು _ಪಠ್ಯ ರಚನೆ_ ಮಾದರಿಯ ನಿಯೋಜನೆ ಎಂಡ್‌ಪಾಯಿಂಟ್ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | ಇದು _ಪಠ್ಯ ಎಂಬೆಡಿಂಗ್‌ಗಳ_ ಮಾದರಿಯ ನಿಯೋಜನೆ ಎಂಡ್‌ಪಾಯಿಂಟ್ |
| AZURE_INFERENCE_ENDPOINT | ಇದು ನಿಮ್ಮ Microsoft Foundry ಸಂಪನ್ಮೂಲದ ಮೂಲ ಎಂಡ್‌ಪಾಯಿಂಟ್ (ಉದಾ. `https://<resource-name>.services.ai.azure.com`)Microsoft Foundry Models ಗಾಗಿ ಬಳಸಲಾಗುತ್ತದೆ. ಮಾದರಿಗಳು ಇದನ್ನು ಸೇರಿಸುತ್ತವೆ `/openai/v1/` ಇದಕ್ಕೆ |
| AZURE_INFERENCE_CREDENTIAL | ಇದು ನಿಮ್ಮ Microsoft Foundry ಪ್ರಾಜೆಕ್ಟ್‌ನ API ಕೀ |
| | |

ಗಮನಿಸಿ: ಕೊನೆಯ ಎರಡು Azure OpenAI ಚರಗಳು ಚಾಟ್ ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಗಾಗಿ ಡೀಫಾಲ್ಟ್ ಮಾದರಿಯನ್ನು ಸೂಚಿಸುತ್ತವೆ (ಪಠ್ಯ ರಚನೆ) ಮತ್ತು ವೆಕ್ಟರ್ ಹುಡುಕಾಟ (ಎಂಬೆಡಿಂಗ್‌ಗಳ) ಮಾದರಿಗಳನ್ನು ಕ್ರಮವಾಗಿ ಸೂಚಿಸುತ್ತವೆ. ಅವುಗಳನ್ನು ಹೊಂದಿಸುವ ಸೂಚನೆಗಳನ್ನು ಸಂಬಂಧಿತ ಕಾರ್ಯಯೋಜನೆಗಳಲ್ಲಿ ನೀಡಲಾಗುತ್ತದೆ.

## Azure OpenAI ಸಂರಚನೆ: ಪೋರ್ಟಲ್‌ನಿಂದ

> **ಗಮನಿಸಿ:** Azure OpenAI Service ಈಗ ಇದರ ಭಾಗವಾಗಿದೆ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ನಿಯೋಜನೆಗಳು ಇನ್ನೂ Azure Portal ನಲ್ಲಿ ಕಾಣಿಸುತ್ತವೆ, ಆದರೆ ದಿನನಿತ್ಯದ ಮಾದರಿ ನಿರ್ವಹಣೆ (ನಿಯೋಜನೆಗಳು, ಪ್ಲೇಗ್ರೌಂಡ್, ಮೇಲ್ವಿಚಾರಣೆ) ಈಗ ಹಳೆಯ ಸ್ವತಂತ್ರ "Azure OpenAI Studio" ಬದಲಿಗೆ Foundry ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ನಡೆಯುತ್ತದೆ.

Azure OpenAI ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಕೀ ಮೌಲ್ಯಗಳು [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) ನಲ್ಲಿ ಸಿಗುತ್ತವೆ; ಆದ್ದರಿಂದ ಅಲ್ಲಿಂದ ಪ್ರಾರಂಭಿಸೋಣ.

1. ಇಲ್ಲಿಗೆ ಹೋಗಿ [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. ಇದನ್ನು ಕ್ಲಿಕ್ ಮಾಡಿ **Keys and Endpoint** ಸೈಡ್‌ಬಾರ್‌ನಲ್ಲಿರುವ ಆಯ್ಕೆ (ಎಡಭಾಗದ ಮೆನುವಿನಲ್ಲಿ).
1. ಕ್ಲಿಕ್ ಮಾಡಿ **Show Keys** — ಆಗ ನಿಮಗೆ KEY 1, KEY 2 ಮತ್ತು Endpoint ಕಾಣಿಸುತ್ತವೆ.
1. ಇದಕ್ಕಾಗಿ KEY 1 ಮೌಲ್ಯವನ್ನು ಬಳಸಿ AZURE_OPENAI_API_KEY
1. ಇದಕ್ಕಾಗಿ Endpoint ಮೌಲ್ಯವನ್ನು ಬಳಸಿ AZURE_OPENAI_ENDPOINT

ಮುಂದೆ, ನಾವು ನಿಯೋಜಿಸಿರುವ ನಿರ್ದಿಷ್ಟ ಮಾದರಿಗಳ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು ಬೇಕಾಗುತ್ತವೆ.

1. ಇದನ್ನು ಕ್ಲಿಕ್ ಮಾಡಿ **Model deployments** ಸೈಡ್‌ಬಾರ್‌ನಲ್ಲಿರುವ ಆಯ್ಕೆ (ಎಡಭಾಗದ ಮೆನುವಿನಲ್ಲಿ) Azure OpenAI ಸಂಪನ್ಮೂಲಕ್ಕಾಗಿ.
1. ಗಮ್ಯಸ್ಥಾನ ಪುಟದಲ್ಲಿ, ಕ್ಲಿಕ್ ಮಾಡಿ **Go to Microsoft Foundry portal** (ಅಥವಾ **Manage Deployments**, ನಿಮ್ಮ ಸಂಪನ್ಮೂಲದ ಪ್ರಕಾರವನ್ನು ಅವಲಂಬಿಸಿ)

ಇದು ನಿಮ್ಮನ್ನು Microsoft Foundry ಪೋರ್ಟಲ್‌ಗೆ ಕರೆದೊಯ್ಯುತ್ತದೆ; ಅಲ್ಲಿ ಕೆಳಗೆ ವಿವರಿಸಿದ ಇತರ ಮೌಲ್ಯಗಳನ್ನು ಕಂಡುಕೊಳ್ಳುತ್ತೇವೆ.

## Azure OpenAI ಸಂರಚನೆ: Microsoft Foundry ಪೋರ್ಟಲ್‌ನಿಂದ

1. ಇಲ್ಲಿಗೆ ತೆರಳಿ [Microsoft Foundry ಪೋರ್ಟಲ್](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **ನಿಮ್ಮ ಸಂಪನ್ಮೂಲದಿಂದ** ಮೇಲೆ ವಿವರಿಸಿದಂತೆ.
1. ಇದನ್ನು ಕ್ಲಿಕ್ ಮಾಡಿ **Deployments** ಟ್ಯಾಬ್ (ಎಡಭಾಗದ ಸೈಡ್‌ಬಾರ್‌ನಲ್ಲಿ) ಪ್ರಸ್ತುತ ನಿಯೋಜಿಸಲಾದ ಮಾದರಿಗಳನ್ನು ವೀಕ್ಷಿಸಲು.
1. ನಿಮಗೆ ಬೇಕಾದ ಮಾದರಿ ನಿಯೋಜಿಸದಿದ್ದರೆ, ಬಳಸಿ **Deploy model** ಇದರಿಂದ ಅದನ್ನು ನಿಯೋಜಿಸಲು [ಮಾದರಿ ಕ್ಯಾಟಲಾಗ್](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. ನಿಮಗೆ ಒಂದು _ಪಠ್ಯ-ರಚನೆಯ_ ಮಾದರಿ ಬೇಕಾಗುತ್ತದೆ — ನಾವು ಇದನ್ನು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ: **gpt-5-mini**
1. ನಿಮಗೆ ಒಂದು _ಪಠ್ಯ-ಎಂಬೆಡಿಂಗ್_ ಮಾದರಿ ಬೇಕಾಗುತ್ತದೆ — ನಾವು ಇದನ್ನು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ **text-embedding-3-small**

ಈಗ ಪರಿಸರ ಚರಗಳನ್ನು ಬಳಸಿದ _ನಿಯೋಜನೆಯ ಹೆಸರನ್ನು_ ಪ್ರತಿಬಿಂಬಿಸುವಂತೆ ನವೀಕರಿಸಿ. ನೀವು ಸ್ಪಷ್ಟವಾಗಿ ಬದಲಾಯಿಸದಿದ್ದರೆ, ಇದು ಸಾಮಾನ್ಯವಾಗಿ ಮಾದರಿಯ ಹೆಸರೇ ಆಗಿರುತ್ತದೆ. ಉದಾಹರಣೆಗೆ, ನಿಮ್ಮಲ್ಲಿ ಹೀಗಿರಬಹುದು:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env ಫೈಲ್‌ನಲ್ಲಿ ಮಾಡಿದ ಬದಲಾವಣೆಗಳನ್ನು ಉಳಿಸಲು ಮರೆಯಬೇಡಿ**. ಈಗ ಫೈಲ್‌ನಿಂದ ಹೊರಬಂದು ನೋಟ್‌ಬುಕ್ ಅನ್ನು ಚಾಲನೆ ಮಾಡುವ ಸೂಚನೆಗಳಿಗೆ ಹಿಂತಿರುಗಬಹುದು.

## OpenAI ಸಂರಚನೆ: ಪ್ರೊಫೈಲ್‌ನಿಂದ

ನಿಮ್ಮ OpenAI API ಕೀ ಇಲ್ಲಿ ಸಿಗುತ್ತದೆ [OpenAI ಖಾತೆಯಲ್ಲಿ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). ನಿಮ್ಮ ಬಳಿ ಖಾತೆ ಇಲ್ಲದಿದ್ದರೆ, ಖಾತೆಗೆ ಸೈನ್ ಅಪ್ ಮಾಡಿ API ಕೀ ರಚಿಸಬಹುದು. ಕೀ ಸಿಕ್ಕ ನಂತರ, ಅದನ್ನು ಇದರಲ್ಲಿ ತುಂಬಲು ಬಳಸಬಹುದು `OPENAI_API_KEY` ಚರವನ್ನು `.env` ಫೈಲ್‌ನಲ್ಲಿ.

## Hugging Face ಸಂರಚನೆ: ಪ್ರೊಫೈಲ್‌ನಿಂದ

ನಿಮ್ಮ Hugging Face ಟೋಕನ್ ನಿಮ್ಮ ಪ್ರೊಫೈಲ್‌ನ [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)ವಿಭಾಗದಲ್ಲಿ ಸಿಗುತ್ತದೆ. ಇವುಗಳನ್ನು ಸಾರ್ವಜನಿಕವಾಗಿ ಪೋಸ್ಟ್ ಮಾಡಬೇಡಿ ಅಥವಾ ಹಂಚಿಕೊಳ್ಳಬೇಡಿ. ಬದಲಿಗೆ, ಈ ಪ್ರಾಜೆಕ್ಟ್ ಬಳಕೆಗಾಗಿ ಹೊಸ ಟೋಕನ್ ರಚಿಸಿ ಅದನ್ನು ನಕಲಿಸಿ `.env` ಫೈಲ್‌ನಲ್ಲಿರುವ `HUGGING_FACE_API_KEY` ಚರಕ್ಕೆ. _ಗಮನಿಸಿ:_ ತಾಂತ್ರಿಕವಾಗಿ ಇದು API ಕೀ ಅಲ್ಲ, ಆದರೆ ದೃಢೀಕರಣಕ್ಕಾಗಿ ಬಳಸಲಾಗುತ್ತದೆ; ಆದ್ದರಿಂದ ಏಕರೂಪತೆಗಾಗಿ ನಾವು ಅದೇ ಹೆಸರಿಸುವ ಪದ್ಧತಿಯನ್ನು ಉಳಿಸಿಕೊಂಡಿದ್ದೇವೆ.

## Microsoft Foundry Models ಸಂರಚನೆ: ಪೋರ್ಟಲ್‌ನಿಂದ

> **ಗಮನಿಸಿ:** Microsoft Foundry Models ಬಹು-ಪೂರೈಕೆದಾರರ ಮಾದರಿ ಕ್ಯಾಟಲಾಗ್ ಅನ್ನು ಒದಗಿಸುತ್ತದೆ. ಬಳಕೆ ಕಡ್ಡಾಯವಾಗಿ ಉಚಿತವಲ್ಲ: ಚಂದಾದಾರಿಕೆಯ ಬಿಲ್ಲಿಂಗ್, ಮಾದರಿಯ ಬೆಲೆ ಮತ್ತು ಕೋಟಾಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಈ ಕೋರ್ಸ್‌ನ ಈಗಿರುವ ಮಾದರಿಗಳು ಸಂಪನ್ಮೂಲದ `/openai/v1/` ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮೂಲಕ ಪ್ರಮಾಣಿತ OpenAI SDK ಅನ್ನು ಬಳಸುತ್ತವೆ.

1. ಇಲ್ಲಿಗೆ ಹೋಗಿ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ಮತ್ತು ರಚಿಸಿ (ಅಥವಾ ತೆರೆಯಿರಿ) Foundry ಪ್ರಾಜೆಕ್ಟ್.
1. ವೀಕ್ಷಿಸಿ [ಮಾದರಿ ಕ್ಯಾಟಲಾಗ್](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ಮತ್ತು ಮಾದರಿಯನ್ನು ನಿಯೋಜಿಸಿ; ಉದಾಹರಣೆಗೆ `gpt-5-mini`.
1. ಪ್ರಾಜೆಕ್ಟ್‌ನ **Overview** ಪುಟದಲ್ಲಿ, ನಕಲಿಸಿ **ಎಂಡ್‌ಪಾಯಿಂಟ್** ಮತ್ತು **API ಕೀ**.
1. ಕೀ ಮೌಲ್ಯವನ್ನು ಇದಕ್ಕಾಗಿ ಬಳಸಿ `AZURE_INFERENCE_CREDENTIAL` ಮತ್ತು ಸಂಪನ್ಮೂಲದ ಮೂಲ URL ಅನ್ನು ಇದಕ್ಕಾಗಿ ಬಳಸಿ `AZURE_INFERENCE_ENDPOINT` ನಿಮ್ಮ `.env` ಫೈಲ್‌ನಲ್ಲಿ — ಕೇವಲ `https://<resource-name>.services.ai.azure.com`; ಯಾವುದೇ `/models` ಅಥವಾ `/api/projects/...` ಪ್ರತ್ಯಯವಿಲ್ಲದೆ. ಮಾದರಿಗಳು ಇದನ್ನು ಸೇರಿಸಿ `/openai/v1/` ಅದನ್ನು ಬಳಸುತ್ತವೆ `openai` SDK; ಹೀಗಾಗಿ ಅದೇ ಎಂಡ್‌ಪಾಯಿಂಟ್ OpenAI ಮಾದರಿಗಳಿಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ (ಉದಾ. `gpt-5-mini`) ಮತ್ತು ಕ್ಯಾಟಲಾಗ್‌ನ ಇತರ ಮಾದರಿಗಳಿಗೂ (ಉದಾ. `Llama-3.3-70B-Instruct`).

### ಪಾಠ 17: ಕೀ ಇಲ್ಲದ ಏಜೆಂಟ್ ಸಂರಚನೆ

[ಪಾಠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ಇದನ್ನು ಬಳಸುತ್ತದೆ **ಪ್ರಾಜೆಕ್ಟ್‌ನ
ಎಂಡ್‌ಪಾಯಿಂಟ್**, ಮೇಲಿನ ಸಂಪನ್ಮೂಲದ ಮೂಲ URL ಬದಲಿಗೆ. ಇದಕ್ಕೆ Python 3.11+ (ಅಥವಾ .NET 8
SDK)ಮಾದರಿ ನಿಯೋಜನೆ ಮತ್ತು ಈ ಪಾತ್ರ ಹೊಂದಿರುವ Entra ಗುರುತು ಅಗತ್ಯವಿದೆ: **Foundry User** ಪಾತ್ರ
(ಹಿಂದೆ **Azure AI User**) ಈ
ಸೂಕ್ತ ವ್ಯಾಪ್ತಿಯಲ್ಲಿ. ಸಂಪನ್ಮೂಲ/ನಿಯೋಜನೆ ರಚಿಸಲು ಹೆಚ್ಚುವರಿ ಅನುಮತಿಗಳು ಅಗತ್ಯವಿದೆ.
ಇದನ್ನು ಅನುಸರಿಸಿ [Foundry ಸಂಪನ್ಮೂಲದ ತ್ವರಿತ ಪ್ರಾರಂಭ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

ಚಲಾಯಿಸಿ `az login`, ನಿಮ್ಮ ಚಂದಾದಾರಿಕೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ, ನಂತರ ಪಾಠ 17 ರ
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ಅನ್ನು ಇದಕ್ಕೆ ನಕಲಿಸಿ `.env` ಆ ಪಾಠದ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

ಕೋರ್ಸ್‌ನಾದ್ಯಂತ ಬಳಸುವ ಪರಿಸರಕ್ಕೆ Agent Framework ಸೇರಿಸುವ ಬದಲಿಗೆ, ಪಾಠಕ್ಕೆ ನಿಗದಿಪಡಿಸಿದ ಅವಶ್ಯಕತೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ. ಉದಾಹರಣೆಗಳು Python ನಲ್ಲಿ
ಮತ್ತು `AzureCliCredential` ಅನ್ನು ಬಳಸುತ್ತವೆ; .NET ನಲ್ಲಿ
`DefaultAzureCredential` ಅನ್ನು ಬಳಸುತ್ತವೆ. ನಿಯೋಜಿಸಲಾದ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗಾಗಿ, ನಿರ್ವಹಿತ
ಗುರುತನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಸಂರಚಿಸಿ. ಯಾವುದೇ ಮಾದರಿ API ಕೀ ಅಥವಾ GitHub ರುಜುವಾತು ಅಗತ್ಯವಿಲ್ಲ.

## ಆಫ್‌ಲೈನ್ / ಸ್ಥಳೀಯ ಪೂರೈಕೆದಾರರು

ಕ್ಲೌಡ್ ಚಂದಾದಾರಿಕೆಯನ್ನು ಬಳಸಲು ನಿಮಗೆ ಇಷ್ಟವಿಲ್ಲದಿದ್ದರೆ, ನಿಮ್ಮ ಸ್ವಂತ ಸಾಧನದಲ್ಲೇ ಹೊಂದಾಣಿಕೆಯ ಓಪನ್ ಮಾದರಿಗಳನ್ನು ಚಲಾಯಿಸಬಹುದು:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — Microsoft ನ ಸಾಧನದಲ್ಲೇ ಚಲಿಸುವ ರನ್‌ಟೈಮ್. ಇದು ಅತ್ಯುತ್ತಮ ಕಾರ್ಯಗತಗೊಳಿಸುವ ಪೂರೈಕೆದಾರವನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಆಯ್ಕೆಮಾಡುತ್ತದೆ (NPU, GPU ಅಥವಾ CPU) ಮತ್ತು OpenAI-ಹೊಂದಾಣಿಕೆಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಒದಗಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಈ ಕೋರ್ಸ್‌ನ ಹೆಚ್ಚಿನ ಮಾದರಿ ಕೋಡ್‌ಗಳನ್ನು ಅತಿ ಕಡಿಮೆ ಬದಲಾವಣೆಗಳೊಂದಿಗೆ ಮರುಬಳಕೆ ಮಾಡಬಹುದು. ಪ್ರಾರಂಭಿಸಲು ನೋಡಿ [Foundry Local ದಸ್ತಾವೇಜು](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) ಅಥವಾ ಹೀಗೆ ಸ್ಥಾಪಿಸಿ `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — Llama, Phi, Mistral ಮತ್ತು Gemma ನಂತಹ ಓಪನ್ ಮಾದರಿಗಳನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಚಲಾಯಿಸಲು ಜನಪ್ರಿಯ ಪರ್ಯಾಯ.

ಇದನ್ನು ನೋಡಿ [ಪಾಠ 19: SLM ಗಳೊಂದಿಗೆ ನಿರ್ಮಿಸುವುದು](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) ಎರಡೂ ಆಯ್ಕೆಗಳನ್ನು ಬಳಸುವ ಪ್ರಾಯೋಗಿಕ ಉದಾಹರಣೆಗಳಿಗಾಗಿ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->