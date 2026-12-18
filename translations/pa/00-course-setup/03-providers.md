# LLM ਪ੍ਰਦਾਤਾ ਚੁਣਨਾ ਅਤੇ ਕੌਂਫਿਗਰ ਕਰਨਾ 🔑

ਅਸਾਈਨਮੈਂਟਾਂ **ਨੂੰ** ਇੱਕ ਜਾਂ ਵੱਧ ਵੱਡੇ ਭਾਸ਼ਾ ਮਾਡਲਾਂ ਨਾਲ ਕੰਮ ਕਰਨ ਲਈ ਵੀ ਸੈੱਟਅੱਪ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ (LLM) ਕਿਸੇ ਸਹਾਇਕ ਸੇਵਾ ਪ੍ਰਦਾਤਾ, ਜਿਵੇਂ OpenAI, Azure ਜਾਂ Hugging Face ਰਾਹੀਂ ਡਿਪਲੌਇਮੈਂਟ। ਇਹ ਇੱਕ _ਹੋਸਟ ਕੀਤਾ ਐਂਡਪੌਇੰਟ_ (API) ਮੁਹੱਈਆ ਕਰਦੇ ਹਨ, ਜਿਸ ਤੱਕ ਅਸੀਂ ਸਹੀ ਪ੍ਰਮਾਣ ਪੱਤਰਾਂ ਨਾਲ ਪ੍ਰੋਗਰਾਮ ਰਾਹੀਂ ਪਹੁੰਚ ਸਕਦੇ ਹਾਂ (API ਕੁੰਜੀ ਜਾਂ ਟੋਕਨ)। ਇਸ ਕੋਰਸ ਵਿੱਚ, ਅਸੀਂ ਇਨ੍ਹਾਂ ਪ੍ਰਦਾਤਾਵਾਂ ਬਾਰੇ ਗੱਲ ਕਰਦੇ ਹਾਂ:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) ਵੱਖ-ਵੱਖ ਮਾਡਲਾਂ ਸਮੇਤ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਮੁੱਖ GPT ਲੜੀ ਵੀ ਸ਼ਾਮਲ ਹੈ।
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) ਜਿੱਥੇ OpenAI ਮਾਡਲਾਂ ਲਈ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਤਿਆਰੀ ਮੁੱਖ ਧਿਆਨ ਹੈ
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft ਅਤੇ ਹੋਰਾਂ ਦੇ ਮਾਡਲਾਂ ਲਈ; ਐਂਡਪੌਇੰਟ ਵੱਲੋਂ ਸਮਰਥਿਤ ਹੋਣ ਅਨੁਸਾਰ Microsoft Entra ID ਜਾਂ ਸਰੋਤ API ਕੁੰਜੀ ਪ੍ਰਮਾਣੀਕਰਨ ਨਾਲ
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) ਓਪਨ-ਸੋਰਸ ਮਾਡਲਾਂ ਅਤੇ ਇਨਫ਼ਰੈਂਸ ਸਰਵਰ ਲਈ
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ਜਾਂ [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ਜੇ ਤੁਸੀਂ ਮਾਡਲਾਂ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਔਫ਼ਲਾਈਨ ਆਪਣੇ ਡਿਵਾਈਸ ਉੱਤੇ ਚਲਾਉਣਾ ਚਾਹੁੰਦੇ ਹੋ, ਜਿਸ ਲਈ ਕਲਾਉਡ ਗਾਹਕੀ ਦੀ ਲੋੜ ਨਹੀਂ

**ਇਨ੍ਹਾਂ ਅਭਿਆਸਾਂ ਲਈ ਤੁਹਾਨੂੰ ਆਪਣੇ ਖਾਤੇ ਵਰਤਣੇ ਪੈਣਗੇ**. ਅਸਾਈਨਮੈਂਟਾਂ ਵਿਕਲਪਿਕ ਹਨ, ਇਸ ਲਈ ਤੁਸੀਂ ਆਪਣੀ ਰੁਚੀ ਅਨੁਸਾਰ ਇੱਕ, ਸਾਰੇ ਜਾਂ ਕੋਈ ਵੀ ਪ੍ਰਦਾਤਾ ਸੈੱਟਅੱਪ ਕਰਨ ਦੀ ਚੋਣ ਕਰ ਸਕਦੇ ਹੋ। ਸਾਈਨ ਅੱਪ ਕਰਨ ਲਈ ਕੁਝ ਮਾਰਗਦਰਸ਼ਨ:

| ਸਾਈਨ ਅੱਪ | ਲਾਗਤ | API ਕੁੰਜੀ | ਪਲੇਗ੍ਰਾਊਂਡ | ਟਿੱਪਣੀਆਂ |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [ਕੀਮਤ](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [ਪ੍ਰੋਜੈਕਟ-ਅਧਾਰਿਤ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ਕੋਡ ਤੋਂ ਬਿਨਾਂ, ਵੈੱਬ](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | ਕਈ ਮਾਡਲ ਉਪਲਬਧ |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [ਕੀਮਤ](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [ਪਹੁੰਚ ਲਈ ਪਹਿਲਾਂ ਹੀ ਅਰਜ਼ੀ ਦੇਣੀ ਲਾਜ਼ਮੀ](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [ਕੀਮਤ](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [ਪ੍ਰੋਜੈਕਟ ਸੈੱਟਅੱਪ](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure ਗਾਹਕੀ ਲੋੜੀਂਦੀ ਹੈ; ਮਾਡਲ/ਟੂਲ ਦੇ ਖ਼ਰਚੇ, ਅਜ਼ਮਾਇਸ਼ ਲਈ ਯੋਗਤਾ ਅਤੇ ਕੋਟੇ ਜਾਂਚੋ |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [ਕੀਮਤ](https://huggingface.co/pricing) | [ਪਹੁੰਚ ਟੋਕਨ](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ਵਿੱਚ ਮਾਡਲਾਂ ਦੀ ਗਿਣਤੀ ਸੀਮਤ ਹੈ](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | ਮੁਫ਼ਤ (ਤੁਹਾਡੇ ਡਿਵਾਈਸ ਉੱਤੇ ਚੱਲਦਾ ਹੈ) | ਲੋੜੀਂਦਾ ਨਹੀਂ | [ਲੋਕਲ CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | ਪੂਰੀ ਤਰ੍ਹਾਂ ਔਫ਼ਲਾਈਨ, OpenAI-ਅਨੁਕੂਲ ਐਂਡਪੌਇੰਟ |
| | | | | |

ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰਕੇ _ਕੌਂਫਿਗਰ_ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਨੂੰ ਵੱਖ-ਵੱਖ ਪ੍ਰਦਾਤਾਵਾਂ ਨਾਲ ਵਰਤਣ ਲਈ ਸੈੱਟ ਕਰੋ। ਕਿਸੇ ਖ਼ਾਸ ਪ੍ਰਦਾਤਾ ਦੀ ਲੋੜ ਵਾਲੀਆਂ ਅਸਾਈਨਮੈਂਟਾਂ ਦੀਆਂ ਫ਼ਾਈਲਾਂ ਦੇ ਨਾਂ ਵਿੱਚ ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਇੱਕ ਟੈਗ ਹੋਵੇਗਾ:

- `aoai` - Azure OpenAI ਐਂਡਪੌਇੰਟ ਅਤੇ ਕੁੰਜੀ ਲੋੜੀਂਦੇ ਹਨ
- `oai` - OpenAI ਐਂਡਪੌਇੰਟ ਅਤੇ ਕੁੰਜੀ ਲੋੜੀਂਦੇ ਹਨ
- `hf` - Hugging Face ਟੋਕਨ ਲੋੜੀਂਦਾ ਹੈ
- `githubmodels` - ਪੁਰਾਣਾ ਫ਼ਾਈਲ-ਨਾਂ ਪ੍ਰੀਫ਼ਿਕਸ; ਇਹ ਮਾਈਗ੍ਰੇਟ ਕੀਤੇ ਨਮੂਨੇ Microsoft Foundry Models ਐਂਡਪੌਇੰਟ ਅਤੇ ਕੁੰਜੀ ਦੀ ਮੰਗ ਕਰਦੇ ਹਨ

ਤੁਸੀਂ ਇੱਕ, ਕੋਈ ਨਹੀਂ ਜਾਂ ਸਾਰੇ ਪ੍ਰਦਾਤਾ ਕੌਂਫਿਗਰ ਕਰ ਸਕਦੇ ਹੋ। ਸੰਬੰਧਿਤ ਅਸਾਈਨਮੈਂਟਾਂ ਸਿਰਫ਼ ਗੁੰਮ ਪ੍ਰਮਾਣ ਪੱਤਰਾਂ ਬਾਰੇ ਗ਼ਲਤੀ ਦੇਣਗੀਆਂ।

## ਬਣਾਓ `.env` ਫ਼ਾਈਲ

ਅਸੀਂ ਮੰਨਦੇ ਹਾਂ ਕਿ ਤੁਸੀਂ ਉੱਪਰ ਦਿੱਤਾ ਮਾਰਗਦਰਸ਼ਨ ਪਹਿਲਾਂ ਹੀ ਪੜ੍ਹ ਲਿਆ ਹੈ, ਸੰਬੰਧਿਤ ਪ੍ਰਦਾਤਾ ਨਾਲ ਸਾਈਨ ਅੱਪ ਕਰ ਲਿਆ ਹੈ ਅਤੇ ਲੋੜੀਂਦੇ ਪ੍ਰਮਾਣੀਕਰਨ ਪ੍ਰਮਾਣ ਪੱਤਰ ਪ੍ਰਾਪਤ ਕਰ ਲਏ ਹਨ (API_KEY ਜਾਂ ਟੋਕਨ)। Azure OpenAI ਦੇ ਮਾਮਲੇ ਵਿੱਚ, ਅਸੀਂ ਇਹ ਵੀ ਮੰਨਦੇ ਹਾਂ ਕਿ ਤੁਹਾਡੇ ਕੋਲ Azure OpenAI Service ਦਾ ਇੱਕ ਵੈਧ ਡਿਪਲੌਇਮੈਂਟ ਹੈ (ਐਂਡਪੌਇੰਟ) ਜਿਸ ਵਿੱਚ ਚੈਟ ਪੂਰਾ ਕਰਨ ਲਈ ਘੱਟੋ-ਘੱਟ ਇੱਕ GPT ਮਾਡਲ ਡਿਪਲੌਇ ਕੀਤਾ ਹੋਇਆ ਹੈ।

ਅਗਲਾ ਕਦਮ ਤੁਹਾਡੇ **ਲੋਕਲ ਇਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲਾਂ** ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਕੌਂਫਿਗਰ ਕਰਨਾ ਹੈ:

1. ਰੂਟ ਫੋਲਡਰ ਵਿੱਚ `.env.copy` ਫ਼ਾਈਲ ਲੱਭੋ, ਜਿਸ ਦੀ ਸਮੱਗਰੀ ਕੁਝ ਇਸ ਤਰ੍ਹਾਂ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ:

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

2. ਉਸ ਫ਼ਾਈਲ ਨੂੰ `.env` ਵਿੱਚ ਹੇਠਾਂ ਦਿੱਤੀ ਕਮਾਂਡ ਨਾਲ ਕਾਪੀ ਕਰੋ। ਇਹ ਫ਼ਾਈਲ _gitignore ਕੀਤੀ ਹੋਈ ਹੈ_, ਤਾਂ ਜੋ ਰਾਜ਼ ਸੁਰੱਖਿਅਤ ਰਹਿਣ।

   ```bash
   cp .env.copy .env
   ```

3. ਮੁੱਲ ਭਰੋ (ਸੱਜੇ ਪਾਸੇ ਦੇ ਪਲੇਸਹੋਲਡਰਾਂ ਦੀ ਥਾਂ ਅਸਲ ਮੁੱਲ ਦਿਓ `=`) ਜਿਵੇਂ ਅਗਲੇ ਭਾਗ ਵਿੱਚ ਦੱਸਿਆ ਗਿਆ ਹੈ।

4. (ਵਿਕਲਪ) ਜੇ ਤੁਸੀਂ GitHub Codespaces ਵਰਤਦੇ ਹੋ, ਤਾਂ ਤੁਹਾਡੇ ਕੋਲ ਇਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲਾਂ ਨੂੰ _Codespaces secrets_ ਵਜੋਂ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਨਾਲ ਜੋੜ ਕੇ ਸੰਭਾਲਣ ਦਾ ਵਿਕਲਪ ਹੈ। ਇਸ ਹਾਲਤ ਵਿੱਚ, ਤੁਹਾਨੂੰ ਲੋਕਲ .env ਫ਼ਾਈਲ ਸੈੱਟਅੱਪ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ ਪਵੇਗੀ। **ਹਾਲਾਂਕਿ, ਧਿਆਨ ਦਿਓ ਕਿ ਇਹ ਵਿਕਲਪ ਸਿਰਫ਼ GitHub Codespaces ਵਰਤਣ ਵੇਲੇ ਹੀ ਕੰਮ ਕਰਦਾ ਹੈ.** ਜੇ ਤੁਸੀਂ ਇਸ ਦੀ ਥਾਂ Docker Desktop ਵਰਤਦੇ ਹੋ, ਤਾਂ ਤੁਹਾਨੂੰ ਫਿਰ ਵੀ .env ਫ਼ਾਈਲ ਸੈੱਟਅੱਪ ਕਰਨੀ ਪਵੇਗੀ।

## ਭਰੋ `.env` ਫ਼ਾਈਲ

ਆਓ ਵੇਰੀਏਬਲਾਂ ਦੇ ਨਾਂਵਾਂ ਉੱਤੇ ਝਾਤ ਮਾਰ ਕੇ ਸਮਝੀਏ ਕਿ ਉਹ ਕੀ ਦਰਸਾਉਂਦੇ ਹਨ:

| ਵੇਰੀਏਬਲ  | ਵੇਰਵਾ  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | ਇਹ ਉਹ ਯੂਜ਼ਰ ਪਹੁੰਚ ਟੋਕਨ ਹੈ ਜੋ ਤੁਸੀਂ ਆਪਣੀ ਪ੍ਰੋਫ਼ਾਈਲ ਵਿੱਚ ਸੈੱਟਅੱਪ ਕੀਤਾ ਹੈ |
| OPENAI_API_KEY | ਇਹ ਗੈਰ-Azure OpenAI ਐਂਡਪੌਇੰਟਾਂ ਲਈ ਸੇਵਾ ਵਰਤਣ ਵਾਸਤੇ ਪ੍ਰਮਾਣੀਕਰਨ ਕੁੰਜੀ ਹੈ |
| AZURE_OPENAI_API_KEY | ਇਹ ਉਸ ਸੇਵਾ ਦੀ ਵਰਤੋਂ ਲਈ ਪ੍ਰਮਾਣੀਕਰਨ ਕੁੰਜੀ ਹੈ |
| AZURE_OPENAI_ENDPOINT | ਇਹ Azure OpenAI ਸਰੋਤ ਦਾ ਡਿਪਲੌਇ ਕੀਤਾ ਐਂਡਪੌਇੰਟ ਹੈ |
| AZURE_OPENAI_DEPLOYMENT | ਇਹ _ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ_ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਐਂਡਪੌਇੰਟ ਹੈ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | ਇਹ _ਟੈਕਸਟ ਐਂਬੈਡਿੰਗਜ਼_ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਐਂਡਪੌਇੰਟ ਹੈ |
| AZURE_INFERENCE_ENDPOINT | ਇਹ ਤੁਹਾਡੇ Microsoft Foundry ਸਰੋਤ ਦਾ ਬੇਸ ਐਂਡਪੌਇੰਟ ਹੈ (ਉਦਾਹਰਨ ਲਈ `https://<resource-name>.services.ai.azure.com`); Microsoft Foundry Models ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਨਮੂਨੇ ਇਸ ਨਾਲ ਜੋੜਦੇ ਹਨ `/openai/v1/` ਇਸ ਨੂੰ |
| AZURE_INFERENCE_CREDENTIAL | ਇਹ ਤੁਹਾਡੇ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਦੀ API ਕੁੰਜੀ ਹੈ |
| | |

ਨੋਟ: ਆਖ਼ਰੀ ਦੋ Azure OpenAI ਵੇਰੀਏਬਲ ਚੈਟ ਪੂਰਾ ਕਰਨ ਲਈ ਡਿਫ਼ੌਲਟ ਮਾਡਲ ਦਰਸਾਉਂਦੇ ਹਨ (ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ) ਅਤੇ ਵੈਕਟਰ ਖੋਜ (ਐਂਬੈਡਿੰਗਜ਼) ਕ੍ਰਮਵਾਰ। ਇਨ੍ਹਾਂ ਨੂੰ ਸੈੱਟ ਕਰਨ ਦੀਆਂ ਹਦਾਇਤਾਂ ਸੰਬੰਧਿਤ ਅਸਾਈਨਮੈਂਟਾਂ ਵਿੱਚ ਦਿੱਤੀਆਂ ਜਾਣਗੀਆਂ।

## Azure OpenAI ਕੌਂਫਿਗਰ ਕਰੋ: ਪੋਰਟਲ ਰਾਹੀਂ

> **ਨੋਟ:** Azure OpenAI Service ਹੁਣ ਇਸ ਦਾ ਹਿੱਸਾ ਹੈ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)। ਸਰੋਤ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਹਾਲੇ ਵੀ Azure Portal ਵਿੱਚ ਦਿਖਾਈ ਦਿੰਦੇ ਹਨ, ਪਰ ਰੋਜ਼ਾਨਾ ਦੇ ਮਾਡਲ ਪ੍ਰਬੰਧਨ ਦਾ ਕੰਮ (ਡਿਪਲੌਇਮੈਂਟਾਂ, ਪਲੇਗ੍ਰਾਊਂਡ ਅਤੇ ਨਿਗਰਾਨੀ ਸਮੇਤ) ਹੁਣ ਪੁਰਾਣੇ ਵੱਖਰੇ "Azure OpenAI Studio" ਦੀ ਬਜਾਏ Foundry ਪੋਰਟਲ ਵਿੱਚ ਹੁੰਦਾ ਹੈ।

Azure OpenAI ਐਂਡਪੌਇੰਟ ਅਤੇ ਕੁੰਜੀ ਦੇ ਮੁੱਲ [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) ਵਿੱਚ ਮਿਲਣਗੇ, ਇਸ ਲਈ ਆਓ ਉੱਥੋਂ ਸ਼ੁਰੂ ਕਰੀਏ।

1. ਇਸ ਉੱਤੇ ਜਾਓ [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. ਉੱਤੇ ਕਲਿੱਕ ਕਰੋ **Keys and Endpoint** ਵਿਕਲਪ, ਜੋ ਸਾਈਡਬਾਰ ਵਿੱਚ ਹੈ (ਖੱਬੇ ਪਾਸੇ ਵਾਲੇ ਮੀਨੂ ਵਿੱਚ).
1. ਕਲਿੱਕ ਕਰੋ **Show Keys** — ਤੁਹਾਨੂੰ ਇਹ ਦਿਖਾਈ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ: KEY 1, KEY 2 ਅਤੇ Endpoint।
1. ਇਸ ਲਈ KEY 1 ਦਾ ਮੁੱਲ ਵਰਤੋ AZURE_OPENAI_API_KEY
1. ਇਸ ਲਈ Endpoint ਦਾ ਮੁੱਲ ਵਰਤੋ AZURE_OPENAI_ENDPOINT

ਅਗਲਾ, ਸਾਨੂੰ ਡਿਪਲੌਇ ਕੀਤੇ ਖ਼ਾਸ ਮਾਡਲਾਂ ਦੇ ਐਂਡਪੌਇੰਟ ਚਾਹੀਦੇ ਹਨ।

1. ਕਲਿੱਕ ਕਰੋ **Model deployments** ਵਿਕਲਪ, ਜੋ ਸਾਈਡਬਾਰ ਵਿੱਚ ਹੈ (ਖੱਬੇ ਪਾਸੇ ਵਾਲੇ ਮੀਨੂ ਵਿੱਚ) Azure OpenAI ਸਰੋਤ ਲਈ।
1. ਅਗਲੇ ਪੰਨੇ ਉੱਤੇ, ਕਲਿੱਕ ਕਰੋ **Go to Microsoft Foundry portal** (ਜਾਂ **Manage Deployments**, ਤੁਹਾਡੇ ਸਰੋਤ ਦੀ ਕਿਸਮ ਅਨੁਸਾਰ)

ਇਸ ਨਾਲ ਤੁਸੀਂ Microsoft Foundry ਪੋਰਟਲ ਉੱਤੇ ਪਹੁੰਚੋਗੇ, ਜਿੱਥੇ ਹੇਠਾਂ ਦੱਸੇ ਹੋਰ ਮੁੱਲ ਮਿਲਣਗੇ।

## Azure OpenAI ਕੌਂਫਿਗਰ ਕਰੋ: Microsoft Foundry ਪੋਰਟਲ ਰਾਹੀਂ

1. ਇਸ ਉੱਤੇ ਜਾਓ [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **ਆਪਣੇ ਸਰੋਤ ਤੋਂ** ਜਿਵੇਂ ਉੱਪਰ ਦੱਸਿਆ ਗਿਆ ਹੈ।
1. ਕਲਿੱਕ ਕਰੋ **Deployments** ਟੈਬ (ਸਾਈਡਬਾਰ ਦੇ ਖੱਬੇ ਪਾਸੇ) ਮੌਜੂਦਾ ਡਿਪਲੌਇ ਕੀਤੇ ਮਾਡਲ ਦੇਖਣ ਲਈ।
1. ਜੇ ਤੁਹਾਡਾ ਚਾਹਿਆ ਮਾਡਲ ਡਿਪਲੌਇ ਨਹੀਂ ਕੀਤਾ ਹੋਇਆ, ਤਾਂ ਵਰਤੋ **Deploy model** ਇਸ ਨੂੰ ਇੱਥੋਂ ਡਿਪਲੌਇ ਕਰਨ ਲਈ [ਮਾਡਲ ਕੈਟਾਲੌਗ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. ਤੁਹਾਨੂੰ ਇੱਕ _ਟੈਕਸਟ-ਜਨਰੇਸ਼ਨ_ ਮਾਡਲ ਦੀ ਲੋੜ ਹੋਵੇਗੀ — ਅਸੀਂ ਇਹ ਸਿਫ਼ਾਰਸ਼ ਕਰਦੇ ਹਾਂ: **gpt-5-mini**
1. ਤੁਹਾਨੂੰ ਇੱਕ _ਟੈਕਸਟ-ਐਂਬੈਡਿੰਗ_ ਮਾਡਲ ਦੀ ਲੋੜ ਹੋਵੇਗੀ — ਅਸੀਂ ਇਹ ਸਿਫ਼ਾਰਸ਼ ਕਰਦੇ ਹਾਂ **text-embedding-3-small**

ਹੁਣ ਇਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲਾਂ ਨੂੰ ਵਰਤੇ ਗਏ _ਡਿਪਲੌਇਮੈਂਟ ਨਾਂ_ ਅਨੁਸਾਰ ਅੱਪਡੇਟ ਕਰੋ। ਆਮ ਤੌਰ 'ਤੇ ਇਹ ਮਾਡਲ ਦੇ ਨਾਂ ਵਰਗਾ ਹੀ ਹੁੰਦਾ ਹੈ, ਜਦ ਤੱਕ ਤੁਸੀਂ ਇਸ ਨੂੰ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਨਾ ਬਦਲਿਆ ਹੋਵੇ। ਇਸ ਲਈ, ਉਦਾਹਰਨ ਵਜੋਂ, ਤੁਹਾਡੇ ਕੋਲ ਇਹ ਹੋ ਸਕਦਾ ਹੈ:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env ਫ਼ਾਈਲ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਕਰਨ ਤੋਂ ਬਾਅਦ ਇਸ ਨੂੰ ਸੰਭਾਲਣਾ ਨਾ ਭੁੱਲੋ**. ਹੁਣ ਤੁਸੀਂ ਫ਼ਾਈਲ ਬੰਦ ਕਰਕੇ ਨੋਟਬੁੱਕ ਚਲਾਉਣ ਦੀਆਂ ਹਦਾਇਤਾਂ ਵੱਲ ਵਾਪਸ ਜਾ ਸਕਦੇ ਹੋ।

## OpenAI ਕੌਂਫਿਗਰ ਕਰੋ: ਪ੍ਰੋਫ਼ਾਈਲ ਰਾਹੀਂ

ਤੁਹਾਡੀ OpenAI API ਕੁੰਜੀ ਇੱਥੇ ਮਿਲੇਗੀ [OpenAI ਖਾਤੇ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)ਵਿੱਚ। ਜੇ ਤੁਹਾਡੇ ਕੋਲ ਖਾਤਾ ਨਹੀਂ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਖਾਤਾ ਬਣਾ ਕੇ API ਕੁੰਜੀ ਤਿਆਰ ਕਰ ਸਕਦੇ ਹੋ। ਕੁੰਜੀ ਮਿਲਣ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਇਸ ਨੂੰ ਭਰਨ ਲਈ ਵਰਤ ਸਕਦੇ ਹੋ `OPENAI_API_KEY` ਵੇਰੀਏਬਲ ਨੂੰ `.env` ਫ਼ਾਈਲ ਵਿੱਚ।

## Hugging Face ਕੌਂਫਿਗਰ ਕਰੋ: ਪ੍ਰੋਫ਼ਾਈਲ ਰਾਹੀਂ

ਤੁਹਾਡਾ Hugging Face ਟੋਕਨ ਤੁਹਾਡੀ ਪ੍ਰੋਫ਼ਾਈਲ ਵਿੱਚ ਇੱਥੇ ਮਿਲੇਗਾ [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)ਦੇ ਹੇਠਾਂ। ਇਨ੍ਹਾਂ ਨੂੰ ਜਨਤਕ ਤੌਰ 'ਤੇ ਪੋਸਟ ਜਾਂ ਸਾਂਝਾ ਨਾ ਕਰੋ। ਇਸ ਦੀ ਬਜਾਏ, ਇਸ ਪ੍ਰੋਜੈਕਟ ਦੀ ਵਰਤੋਂ ਲਈ ਨਵਾਂ ਟੋਕਨ ਬਣਾਓ ਅਤੇ ਉਸ ਨੂੰ ਕਾਪੀ ਕਰਕੇ ਇੱਥੇ ਰੱਖੋ `.env` ਫ਼ਾਈਲ ਦੇ ਅੰਦਰ `HUGGING_FACE_API_KEY` ਵੇਰੀਏਬਲ ਹੇਠਾਂ। _ਨੋਟ:_ ਤਕਨੀਕੀ ਤੌਰ 'ਤੇ ਇਹ API ਕੁੰਜੀ ਨਹੀਂ ਹੈ, ਪਰ ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ ਵਰਤੀ ਜਾਂਦੀ ਹੈ, ਇਸ ਲਈ ਇਕਸਾਰਤਾ ਵਾਸਤੇ ਅਸੀਂ ਇਹ ਨਾਂਕਰਨ ਰੀਤ ਰੱਖ ਰਹੇ ਹਾਂ।

## Microsoft Foundry Models ਕੌਂਫਿਗਰ ਕਰੋ: ਪੋਰਟਲ ਰਾਹੀਂ

> **ਨੋਟ:** Microsoft Foundry Models ਕਈ ਪ੍ਰਦਾਤਾਵਾਂ ਵਾਲਾ ਮਾਡਲ ਕੈਟਾਲੌਗ ਦਿੰਦਾ ਹੈ। ਇਸ ਦੀ ਵਰਤੋਂ ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ ਮੁਫ਼ਤ ਨਹੀਂ ਹੁੰਦੀ: ਗਾਹਕੀ ਦੀ ਬਿਲਿੰਗ, ਮਾਡਲ ਦੀਆਂ ਕੀਮਤਾਂ ਅਤੇ ਕੋਟੇ ਜਾਂਚੋ। ਕੋਰਸ ਦੇ ਮੌਜੂਦਾ ਨਮੂਨੇ ਸਰੋਤ ਦੇ `/openai/v1/` ਐਂਡਪੌਇੰਟ ਰਾਹੀਂ ਮਿਆਰੀ OpenAI SDK ਵਰਤਦੇ ਹਨ।

1. ਇੱਥੇ ਜਾਓ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ਅਤੇ ਬਣਾਓ (ਜਾਂ ਖੋਲ੍ਹੋ) ਇੱਕ Foundry ਪ੍ਰੋਜੈਕਟ।
1. ਝਾਤ ਮਾਰੋ [ਮਾਡਲ ਕੈਟਾਲੌਗ ਵਿੱਚ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ਅਤੇ ਕੋਈ ਮਾਡਲ ਡਿਪਲੌਇ ਕਰੋ, ਉਦਾਹਰਨ ਵਜੋਂ `gpt-5-mini`.
1. ਪ੍ਰੋਜੈਕਟ ਦੇ **Overview** ਪੰਨੇ ਉੱਤੇ, ਕਾਪੀ ਕਰੋ **ਐਂਡਪੌਇੰਟ** ਅਤੇ **API ਕੁੰਜੀ**.
1. ਕੁੰਜੀ ਦਾ ਮੁੱਲ ਇਸ ਲਈ ਵਰਤੋ `AZURE_INFERENCE_CREDENTIAL` ਅਤੇ ਸਰੋਤ ਦਾ ਬੇਸ URL ਇਸ ਲਈ ਵਰਤੋ `AZURE_INFERENCE_ENDPOINT` ਆਪਣੀ `.env` ਫ਼ਾਈਲ ਵਿੱਚ — ਸਿਰਫ਼ `https://<resource-name>.services.ai.azure.com`ਇਸ ਤੋਂ ਬਿਨਾਂ `/models` ਜਾਂ `/api/projects/...` ਪਿਛੇਤਰ। ਨਮੂਨੇ ਇਸ ਨਾਲ ਜੋੜਦੇ ਹਨ `/openai/v1/` ਅਤੇ `openai` SDK ਵਰਤਦੇ ਹਨ, ਇਸ ਲਈ ਇਹੀ ਐਂਡਪੌਇੰਟ OpenAI ਮਾਡਲਾਂ ਲਈ ਕੰਮ ਕਰਦਾ ਹੈ (ਉਦਾਹਰਨ ਲਈ `gpt-5-mini`) ਅਤੇ ਕੈਟਾਲੌਗ ਦੇ ਹੋਰ ਮਾਡਲਾਂ ਲਈ (ਉਦਾਹਰਨ ਲਈ `Llama-3.3-70B-Instruct`).

### ਪਾਠ 17: ਬਿਨਾਂ ਕੁੰਜੀ ਵਾਲਾ ਏਜੰਟ ਸੈੱਟਅੱਪ

[ਪਾਠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ਵਰਤਦਾ ਹੈ **ਪ੍ਰੋਜੈਕਟ ਦਾ
ਐਂਡਪੌਇੰਟ**, ਉੱਪਰ ਦਿੱਤੇ ਸਰੋਤ ਦੇ ਬੇਸ URL ਦੀ ਬਜਾਏ। ਇਸ ਲਈ Python 3.12+ (ਜਾਂ .NET 8
SDK)ਦੀ ਲੋੜ ਹੈ; ਨਾਲ ਹੀ ਇੱਕ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਅਤੇ ਅਜਿਹੀ Entra ਪਛਾਣ, ਜਿਸ ਕੋਲ **Foundry User** ਭੂਮਿਕਾ ਹੋਵੇ
(ਜਿਸ ਨੂੰ ਪਹਿਲਾਂ **Azure AI User**) ਕਿਹਾ ਜਾਂਦਾ ਸੀ,
ਉਚਿਤ ਸਕੋਪ ਉੱਤੇ। ਸਰੋਤ/ਡਿਪਲੌਇਮੈਂਟ ਬਣਾਉਣ ਲਈ ਵਾਧੂ ਅਨੁਮਤੀਆਂ ਲੋੜੀਂਦੀਆਂ ਹਨ।
ਇਸ ਦੀ ਪਾਲਣਾ ਕਰੋ [Foundry ਸਰੋਤ ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

ਚਲਾਓ `az login`, ਆਪਣੀ ਗਾਹਕੀ ਚੁਣੋ, ਫਿਰ ਪਾਠ 17 ਦਾ ਇਹ ਕਾਪੀ ਕਰੋ
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ਇੱਥੇ `.env` ਉਸ ਪਾਠ ਦੀ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

ਕੋਰਸ-ਪੱਧਰੀ ਇਨਵਾਇਰਨਮੈਂਟ ਵਿੱਚ Agent Framework ਜੋੜਨ ਦੀ ਬਜਾਏ ਪਾਠ ਦੀਆਂ ਪਿੰਨ ਕੀਤੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ। ਉਦਾਹਰਨਾਂ
Python ਵਿੱਚ `AzureCliCredential` ਅਤੇ
`DefaultAzureCredential` .NET ਵਿੱਚ ਵਰਤਦੀਆਂ ਹਨ। ਡਿਪਲੌਇ ਕੀਤੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ, managed
ਪਛਾਣ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਕੌਂਫਿਗਰ ਕਰੋ। ਕਿਸੇ ਮਾਡਲ API ਕੁੰਜੀ ਜਾਂ GitHub ਪ੍ਰਮਾਣ ਪੱਤਰ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

## ਔਫ਼ਲਾਈਨ / ਲੋਕਲ ਪ੍ਰਦਾਤਾ

ਜੇ ਤੁਸੀਂ ਕਲਾਉਡ ਗਾਹਕੀ ਬਿਲਕੁਲ ਵੀ ਨਹੀਂ ਵਰਤਣਾ ਚਾਹੁੰਦੇ, ਤਾਂ ਤੁਸੀਂ ਆਪਣੇ ਡਿਵਾਈਸ ਉੱਤੇ ਹੀ ਅਨੁਕੂਲ ਓਪਨ ਮਾਡਲ ਚਲਾ ਸਕਦੇ ਹੋ:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft ਦਾ ਡਿਵਾਈਸ ਉੱਤੇ ਚੱਲਣ ਵਾਲਾ ਰਨਟਾਈਮ। ਇਹ ਆਪਣੇ ਆਪ ਸਭ ਤੋਂ ਵਧੀਆ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਪ੍ਰਦਾਤਾ ਚੁਣਦਾ ਹੈ (NPU, GPU ਜਾਂ CPU) ਅਤੇ OpenAI-ਅਨੁਕੂਲ ਐਂਡਪੌਇੰਟ ਦਿੰਦਾ ਹੈ, ਇਸ ਲਈ ਤੁਸੀਂ ਇਸ ਕੋਰਸ ਦੇ ਜ਼ਿਆਦਾਤਰ ਨਮੂਨਾ ਕੋਡ ਨੂੰ ਬਹੁਤ ਘੱਟ ਤਬਦੀਲੀਆਂ ਨਾਲ ਮੁੜ ਵਰਤ ਸਕਦੇ ਹੋ। ਸ਼ੁਰੂਆਤ ਕਰਨ ਲਈ ਵੇਖੋ [Foundry Local ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) ਜਾਂ ਇਸ ਨਾਲ ਇੰਸਟਾਲ ਕਰੋ `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral ਅਤੇ Gemma ਵਰਗੇ ਓਪਨ ਮਾਡਲਾਂ ਨੂੰ ਲੋਕਲ ਤੌਰ 'ਤੇ ਚਲਾਉਣ ਲਈ ਇੱਕ ਪ੍ਰਸਿੱਧ ਵਿਕਲਪ।

ਵੇਖੋ [ਪਾਠ 19: SLMs ਨਾਲ ਬਣਾਉਣਾ](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) ਦੋਹਾਂ ਵਿਕਲਪਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਅਭਿਆਸੀ ਉਦਾਹਰਨਾਂ ਲਈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->