# ਇੱਕ LLM ਪ੍ਰਦਾਤਾ ਚੁਣਨਾ ਅਤੇ ਸੰਰਚਨਾ ਕਰਨ 🔑

ਨਿਯੁਕਤੀ **ਸ਼ਾਇਦ** ਇੱਕ ਜਾਂ ਵੱਧ ਲਾਰਜ ਲੈੰਗਵੇਜ਼ ਮਾਡਲ (LLM) ਤੈਅਾਰੀਆਂ ਵਿਰੁੱਧ ਕੰਮ ਕਰਨ ਲਈ ਸੈੱਟਅਪ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹਨ ਇੱਕ ਸਮਰਥਿਤ ਸੇਵਾ ਪ੍ਰਦਾਤਾ ਜਿਵੇਂ ਕਿ OpenAI, Azure ਜਾਂ Hugging Face ਰਾਹੀਂ। ਇਹ ਇਕ _ਹੋਸਟ ਕੀਤਾ ਹੋਇਆ ਐਂਡਪੌਇੰਟ_ (API) ਪ੍ਰਦਾਨ ਕਰਦੇ ਹਨ ਜਿਸ ਨੂੰ ਅਸੀਂ ਸਹੀ ਪ੍ਰਮਾਣ ਪੱਤਰਾਂ (API ਕੀ ਜਾਂ ਟੋਕਨ) ਨਾਲ ਪਰੋਗਰਾਮੈਟਿਕ ਤਰੀਕੇ ਨਾਲ ਦਿੱਤਲ੍ਹ ਕਰ ਸਕਦੇ ਹਾਂ। ਇਸ ਕੋਰਸ ਵਿੱਚ, ਅਸੀਂ ਇਹਨਾਂ ਪ੍ਰਦਾਤਾਵਾਂ ਬਾਰੇ ਚਰਚਾ ਕਰਦੇ ਹਾਂ:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) ਵੱਖ-ਵੱਖ ਮਾਡਲਾਂ ਨਾਲ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਮੁੱਖ GPT ਸੀਰੀਜ਼ ਵੀ ਸ਼ਾਮਲ ਹੈ।
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) OpenAI ਮਾਡਲਾਂ ਲਈ, ਜਿੱਥੇ ਐਂਟਰਪ੍ਰਾਈਜ਼-ਤਿਆਰੀ 'ਤੇ ਧਿਆਨ ਕੇਂਦਰਿਤ ਹੈ
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft ਅਤੇ ਹੋਰਾਂ ਦੇ ਮਾਡਲਾਂ ਲਈ, ਐਂਡਪੌਇੰਟ ਵੱਲੋਂ ਸਮਰਥਿਤ Microsoft Entra ID ਜਾਂ ਰਿਸੋਰਸ API ਕੀਅ ਪ੍ਰਮਾਣੀਕਰਨ ਨਾਲ
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) ਓਪਨ-ਸੋਰਸ ਮਾਡਲਾਂ ਅਤੇ ਇਨਫਰੈਂਸ ਸਰਵਰ ਲਈ
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ਜਾਂ [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst), ਜੇਕਰ ਤੁਸੀਂ ਕਲਾਉਡ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਤੋਂ ਬਿਨਾਂ, ਮਾਡਲਾਂ ਨੂੰ ਆਪਣੇ ਡਿਵਾਈਸ 'ਤੇ ਪੂਰੀ ਤਰ੍ਹਾਂ ਔਫਲਾਈਨ ਚਲਾਉਣਾ ਪਸੰਦ ਕਰੋ

**ਤੁਹਾਨੂੰ ਇਨ੍ਹਾਂ ਅਭਿਆਸਾਂ ਲਈ ਆਪਣੀਆਂ ਖਾਤਿਆਂ ਦੀ ਵਰਤੋਂ ਕਰਨ ਦੀ ਲੋੜ ਪਵੇਗੀ**। ਨਿਯੁਕਤੀਆਂ ਵਿਕਲਪੀ ਹਨ ਇਸ ਲਈ ਤੁਸੀਂ ਆਪਣੀ ਰੁਚੀ ਦੇ ਅਨੁਸਾਰ ਇੱਕ, ਸਾਰੇ ਜਾਂ ਕੋਈ ਨਹੀਂ ਪ੍ਰਦਾਤਾ ਸੈੱਟਅਪ ਕਰ ਸਕਦੇ ਹੋ। ਸਾਈਨਅਪ ਲਈ ਕੁਝ ਮਦਦ:

| ਸਾਈਨ ਅੱਪ | ਲਾਗਤ | API ਕੁੰਜੀ | ਪਲੇਗ੍ਰਾਊਂਡ | ਟਿੱਪਣੀਆਂ |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [ਕੀਮਤ](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [ਪ੍ਰੋਜੈਕਟ-ਅਧਾਰਿਤ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ਨੋ-ਕੋਡ, ਵੈੱਬ](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | ਕਈ ਮਾਡਲ ਉਪਲਬਧ ਹਨ |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [ਕੀਮਤ](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [ਪਹੁੰਚ ਲਈ ਪਹਿਲਾਂ ਅਰਜ਼ੀ ਦੇਣੀ ਲਾਜ਼ਮੀ ਹੈ](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [ਕੀਮਤ](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [ਪ੍ਰੋਜੈਕਟ ਸੈੱਟਅੱਪ](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry ਪਲੇਗ੍ਰਾਊਂਡ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਲੋੜੀਂਦੀ ਹੈ; ਮਾਡਲ/ਟੂਲ ਦੇ ਖਰਚਿਆਂ, ਟ੍ਰਾਇਲ ਲਈ ਯੋਗਤਾ ਅਤੇ ਕੋਟਿਆਂ ਦੀ ਜਾਂਚ ਕਰੋ |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [ਕੀਮਤ](https://huggingface.co/pricing) | [ਪਹੁੰਚ ਟੋਕਨ](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ਵਿੱਚ ਸੀਮਤ ਮਾਡਲ ਹਨ](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | ਮੁਫ਼ਤ (ਤੁਹਾਡੀ ਡਿਵਾਈਸ 'ਤੇ ਚੱਲਦਾ ਹੈ) | ਲੋੜੀਂਦਾ ਨਹੀਂ | [ਲੋਕਲ CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | ਪੂਰੀ ਤਰ੍ਹਾਂ ਔਫ਼ਲਾਈਨ, OpenAI-ਅਨੁਕੂਲ ਐਂਡਪੌਇੰਟ |
| | | | | |

ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰਕੇ ਇਸ ਰਿਪਾਜ਼ਟਰੀ ਨੂੰ ਵੱਖ-ਵੱਖ ਪ੍ਰਦਾਤਿਆਂ ਨਾਲ ਵਰਤੋਂ ਲਈ _ਕੰਫਿਗਰ_ ਕਰੋ। ਨਿਯੁਕਤੀਆਂ ਜੋ ਕਿਸੇ ਖਾਸ ਪ੍ਰਦਾਤਾ ਦੀ ਲੋੜ ਰੱਖਦੀਆਂ ਹਨ ਉਹਨਾਂ ਦੇ ਫਾਈਲਾਂ ਦੇ ਨਾਮ ਵਿੱਚ ਇਹਨਾਂ ਟੈਗਾਂ ਵਿੱਚੋਂ ਕੋਈ ਇੱਕ ਹੋਵੇਗਾ:

- `aoai` - Azure OpenAI ਐਂਡਪੌਇੰਟ ਅਤੇ ਕੁੰਜੀ ਲੋੜੀਂਦੀ ਹੈ
- `oai` - OpenAI ਐਂਡਪੌਇੰਟ ਅਤੇ ਕੁੰਜੀ ਲੋੜੀਂਦੀ ਹੈ
- `hf` - Hugging Face ਟੋਕਨ ਲੋੜੀਂਦਾ ਹੈ
- `githubmodels` - ਪੁਰਾਣਾ ਫ਼ਾਈਲ-ਨਾਂ ਪ੍ਰੀਫਿਕਸ; ਇਹ ਮਾਈਗ੍ਰੇਟ ਕੀਤੇ ਸੈਂਪਲ Microsoft Foundry Models ਐਂਡਪੌਇੰਟ ਅਤੇ ਕੁੰਜੀ ਦੀ ਮੰਗ ਕਰਦੇ ਹਨ

ਤੁਸੀਂ ਇੱਕ, ਕੋਈ ਨਹੀਂ, ਜਾਂ ਸਾਰੇ ਪ੍ਰਦਾਤਾ ਸੰਰਚਿਤ ਕਰ ਸਕਦੇ ਹੋ। ਸੰਬੰਧਿਤ ਨਿਯੁਕਤੀਆਂ ਅਣਉਪਲੱਬਧ ਪ੍ਰਮਾਣਪੱਤਰਾਂ 'ਤੇ ਸਿਰਫ਼ ਗਲਤੀ ਕਰ ਕੇ ਰੁਕ ਜਾਣਗੀਆਂ।

## `.env` ਫਾਇਲ ਬਣਾਓ

ਅਸੀਂ ਧਾਰਨਾ ਕਰਦੇ ਹਾਂ ਕਿ ਤੁਸੀਂ ਉਪਰੋਕਤ ਮਾਰਗਦਰਸ਼ਨ ਪੜ੍ਹ ਲਿਆ ਹੈ ਅਤੇ ਸੰਬੰਧਿਤ ਪ੍ਰਦਾਤਾ ਨਾਲ ਸਾਈਨਅਪ ਕਰ ਚੁੱਕੇ ਹੋ ਅਤੇ ਜ਼ਰੂਰੀ ਪ੍ਰਮਾਣਿਕਤਾ ਦੇ ਪ੍ਰਮਾਣ ਪੱਤਰ (API_KEY ਜਾਂ ਟੋਕਨ) ਪ੍ਰਾਪਤ ਕੀਤੇ ਹਨ। Azure OpenAI ਦੇ ਕੇਸ ਵਿੱਚ, ਅਸੀਂ ਧਾਰਨਾ ਕਰਦੇ ਹਾਂ ਕਿ ਤੁਹਾਡੇ ਕੋਲ ਇੱਕ Azure OpenAI ਸੇਵਾ ਦੀ ਵੈਧ ਤੈਅਾਰੀ (ਐਂਡਪੌਇੰਟ) ਹੈ ਜਿਸ 'ਤੇ ਘੱਟੋ-ਘੱਟ ਇੱਕ GPT ਮਾਡਲ ਚੈਟ ਪੂਰਨ ਕਰਨ ਲਈ ਤੈਅਾਰ ਹੈ।

ਅਗਲਾ ਕਦਮ ਇਹ ਹੈ ਕਿ ਤੁਸੀਂ ਆਪਣੇ **ਲੋਕਲ ਵਾਤਾਵਰਣ ਚਲਨਯੋਗਾਂ** ਨੂੰ ਹੇਠਾਂ ਦਿੱਤੇ ਤਰੀਕੇ ਨਾਲ ਸੰਰਚਿਤ ਕਰੋ:

1. ਰੂਟ ਫੋਲਡਰ ਵਿੱਚ `.env.copy` ਫ਼ਾਈਲ ਲੱਭੋ, ਜਿਸ ਵਿੱਚ ਇਸ ਤਰ੍ਹਾਂ ਦੀ ਸਮੱਗਰੀ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ:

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

2. ਹੇਠਾਂ ਦਿੱਤੀ ਕਮਾਂਡ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਉਸ ਫ਼ਾਈਲ ਨੂੰ `.env` ਵਿੱਚ ਕਾਪੀ ਕਰੋ। ਇਹ ਫ਼ਾਈਲ _gitignore-d_ ਹੈ, ਜੋ ਸੀਕ੍ਰੇਟਾਂ ਨੂੰ ਸੁਰੱਖਿਅਤ ਰੱਖਦੀ ਹੈ।

   ```bash
   cp .env.copy .env
   ```

3. ਅਗਲੇ ਭਾਗ ਵਿੱਚ ਦੱਸੇ ਅਨੁਸਾਰ ਮੁੱਲ ਭਰੋ (`=` ਦੇ ਸੱਜੇ ਪਾਸੇ ਵਾਲੇ ਪਲੇਸਹੋਲਡਰ ਬਦਲੋ)।

4. (ਵਿਕਲਪਿਕ) ਜੇਕਰ ਤੁਸੀਂ GitHub Codespaces ਵਰਤਦੇ ਹੋ, ਤਾਂ ਤੁਹਾਡੇ ਕੋਲ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਨਾਲ ਜੁੜੇ _Codespaces secrets_ ਵਜੋਂ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਸੇਵ ਕਰਨ ਦਾ ਵਿਕਲਪ ਹੈ। ਇਸ ਸਥਿਤੀ ਵਿੱਚ, ਤੁਹਾਨੂੰ ਸਥਾਨਕ .env ਫ਼ਾਈਲ ਸੈੱਟਅੱਪ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ ਪਵੇਗੀ। **ਹਾਲਾਂਕਿ, ਧਿਆਨ ਦਿਓ ਕਿ ਇਹ ਵਿਕਲਪ ਸਿਰਫ਼ ਉਦੋਂ ਹੀ ਕੰਮ ਕਰਦਾ ਹੈ ਜੇਕਰ ਤੁਸੀਂ GitHub Codespaces ਵਰਤਦੇ ਹੋ।** ਜੇਕਰ ਤੁਸੀਂ ਇਸ ਦੀ ਬਜਾਏ Docker Desktop ਵਰਤਦੇ ਹੋ, ਤਾਂ ਤੁਹਾਨੂੰ .env ਫ਼ਾਈਲ ਸੈੱਟਅੱਪ ਕਰਨ ਦੀ ਲੋੜ ਪਵੇਗੀ।

## `.env` ਫਾਇਲ ਭਰੋ

ਆਓ ਚੀਜ਼ਾਂ ਨੂੰ ਸਮਝਣ ਲਈ ਵੈਰੀਏਬਲ ਨਾਮਾਂ ਤੇ ਇੱਕ ਨਜ਼ਰ ਮਾਰੀਏ:

| Variable  | ਵੇਰਵਾ  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | ਇਹ ਉਹ ਯੂਜ਼ਰ ਐਕਸੈੱਸ ਟੋਕਨ ਹੈ ਜੋ ਤੁਸੀਂ ਆਪਣੀ ਪ੍ਰੋਫ਼ਾਈਲ ਵਿੱਚ ਸੈੱਟ ਅੱਪ ਕੀਤਾ ਹੈ |
| OPENAI_API_KEY | ਇਹ ਗੈਰ-Azure OpenAI ਐਂਡਪੌਇੰਟਾਂ ਲਈ ਸੇਵਾ ਦੀ ਵਰਤੋਂ ਕਰਨ ਵਾਸਤੇ ਅਧਿਕਾਰ ਕੁੰਜੀ ਹੈ |
| AZURE_OPENAI_API_KEY | ਇਹ ਉਸ ਸੇਵਾ ਦੀ ਵਰਤੋਂ ਕਰਨ ਵਾਸਤੇ ਅਧਿਕਾਰ ਕੁੰਜੀ ਹੈ |
| AZURE_OPENAI_ENDPOINT | ਇਹ Azure OpenAI ਸਰੋਤ ਲਈ ਤੈਨਾਤ ਕੀਤਾ ਗਿਆ ਐਂਡਪੌਇੰਟ ਹੈ |
| AZURE_OPENAI_DEPLOYMENT | ਇਹ _ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ_ ਮਾਡਲ ਦਾ ਤੈਨਾਤੀ ਐਂਡਪੌਇੰਟ ਹੈ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | ਇਹ _ਟੈਕਸਟ ਐਮਬੈਡਿੰਗਜ਼_ ਮਾਡਲ ਦਾ ਤੈਨਾਤੀ ਐਂਡਪੌਇੰਟ ਹੈ |
| AZURE_INFERENCE_ENDPOINT | ਇਹ ਤੁਹਾਡੇ Microsoft Foundry ਸਰੋਤ ਦਾ ਬੇਸ ਐਂਡਪੌਇੰਟ ਹੈ (ਜਿਵੇਂ `https://<resource-name>.services.ai.azure.com`), ਜੋ Microsoft Foundry Models ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਨਮੂਨਿਆਂ ਵਿੱਚ ਇਸ ਨਾਲ `/openai/v1/` ਜੋੜਿਆ ਜਾਂਦਾ ਹੈ |
| AZURE_INFERENCE_CREDENTIAL | ਇਹ ਤੁਹਾਡੇ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਲਈ API ਕੁੰਜੀ ਹੈ |
| | |

ਟਿੱਪਣੀ: ਆਖਰੀ ਦੋ Azure OpenAI ਵੈਰੀਏਬਲਾਂ ਚੈਟ ਪੂਰਨ ਕਰਨ (ਟੈਕਸਟ ਜੈਨਰੇਸ਼ਨ) ਅਤੇ ਵੇਕਟਰ ਸਰਚ (ਐਮਬੈੱਡਿੰਗ) ਲਈ ਇਕ ਡੀਫੋਲਟ ਮਾਡਲ ਨੂੰ ਦਰਸਾਉਂਦੀਆਂ ਹਨ। ਇਹਨਾਂ ਨੂੰ ਸੈੱਟ ਕਰਨ ਲਈ ਹਦਾਇਤਾਂ ਸੰਬੰਧਿਤ ਨਿਯੁਕਤੀਆਂ ਵਿੱਚ ਦਿੱਤੀਆਂ ਜਾਣਗੀਆਂ।

## Azure OpenAI ਸੰਰਚਨਾ: ਪੋਰਟਲ ਤੋਂ

> **ਟਿੱਪਣੀ:** Azure OpenAI ਸੇਵਾ ਹੁਣ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ਦਾ ਹਿਸ्सा ਹੈ। ਸਰੋਤ ਅਤੇ ਤੈਅਾਰੀਆਂ ਅਜੇ ਵੀ Azure Portal ਵਿੱਚ ਦਿੱਖਦੀਆਂ ਹਨ, ਪਰ ਰੋਜ਼ਾਨਾ ਮਾਡਲ ਮੈਨੇਜਮੈਂਟ (ਤੈਅਾਰੀਆਂ, ਪਲੇਗ੍ਰਾਊਂਡ, ਨਿਗਰਾਨੀ) ਹੁਣ Foundry ਪੋਰਟਲ ਵਿੱਚ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਪੁਰਾਣੇ ਵੱਖਰੇ "Azure OpenAI Studio" ਦੀ ਥਾਂ।

Azure OpenAI ਐਂਡਪੌਇੰਟ ਅਤੇ ਕੀ ਮੁੱਲ [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) ਵਿੱਚ ਮਿਲਣਗੇ, ਇਸ ਲਈ ਅਸੀਂ ਉਥੋਂ ਸ਼ੁਰੂ ਕਰਦੇ ਹਾਂ।

1. [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) 'ਤੇ ਜਾਓ
1. ਸਾਈਡਬਾਰ (ਖੱਬੇ ਮੀਨੂ) ਵਿੱਚ **Keys and Endpoint** ਵਿਕਲਪ 'ਤੇ ਕਲਿੱਕ ਕਰੋ।
1. **Show Keys** 'ਤੇ ਕਲਿੱਕ ਕਰੋ - ਤੁਹਾਨੂੰ KEY 1, KEY 2 ਅਤੇ Endpoint ਵੇਖਣ ਨੂੰ ਮਿਲੇਗਾ।
1. AZURE_OPENAI_API_KEY ਲਈ KEY 1 ਦੀ ਕੀਮਤ ਵਰਤੋ
1. AZURE_OPENAI_ENDPOINT ਲਈ Endpoint ਦੀ ਕੀਮਤ ਵਰਤੋ

ਹੁਣ, ਸਾਨੂੰ ਤੈਅ ਕੀਤੇ ਮਾਡਲਾਂ ਦੇ ਖਾਸ ਐਂਡਪੌਇੰਟਾਂ ਦੀ ਲੋੜ ਹੈ।

1. Azure OpenAI ਸਰੋਤ ਲਈ ਝਾੜੀ ਵਾਲੇ ਮੀਨੂ ਵਿੱਚ **Model deployments** ਵਿਕਲਪ 'ਤੇ ਕਲਿੱਕ ਕਰੋ।
1. ਗੰਤੀ ਸਫਾ 'ਤੇ, **Go to Microsoft Foundry portal** (ਜਾਂ **Manage Deployments**, ਤੁਹਾਡੇ ਸਰੋਤ ਦੇ ਕਿਸਮ ਅਨੁਸਾਰ) 'ਤੇ ਕਲਿੱਕ ਕਰੋ

ਇਹ ਤੁਹਾਨੂੰ Microsoft Foundry ਪੋਰਟਲ 'ਤੇ ਲੈ ਜਾਵੇਗਾ, ਜਿੱਥੇ ਅਸੀਂ ਹੋਰ ਕੀਮਤਾਂ ਹੇਠਾਂ ਦਿੱਤੇ ਤਰੀਕੇ ਨਾਲ ਲੱਭਾਂਗੇ।

## Azure OpenAI ਸੰਰਚਨਾ: Microsoft Foundry ਪੋਰਟਲ ਤੋਂ

1. [Microsoft Foundry ਪੋਰਟਲ](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) 'ਤੇ ਜਾਓ **ਤੁਹਾਡੇ ਸਰੋਤ ਤੋਂ** ਜਿਵੇਂ ਉਪਰ ਦੱਸਿਆ ਗਿਆ ਹੈ।
1. ਚਾਲੂ ਤੈਅਾਰ ਕੀਤੇ ਮਾਡਲਾਂ ਦੇਖਣ ਲਈ ਸਾਈਡਬਾਰ ਵਿਚੋਂ **Deployments** ਟੈਬ 'ਤੇ ਕਲਿੱਕ ਕਰੋ।
1. ਜੇ ਤੁਹਾਡਾ ਮਨਪਸੰਦ ਮਾਡਲ ਤੈਅਾਰ ਨਹੀਂ ਹੈ, ਤਾਂ [ਮਾਡਲ ਕੈਟਾਲੌਗ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ਤੋਂ **Deploy model** ਵਰਤ ਕੇ ਤੈਅਾਰ ਕਰੋ।
1. ਤੁਹਾਨੂੰ ਇੱਕ _ਟੈਕਸਟ-ਜੈਨਰੇਸ਼ਨ_ ਮਾਡਲ ਦੀ ਲੋੜ ਪਵੇਗੀ - ਅਸੀਂ ਸਿਫਾਰਸ਼ ਕਰਦੇ ਹਾਂ: **gpt-5-mini**
1. ਤੁਹਾਨੂੰ ਇੱਕ _ਟੈਕਸਟ-ਐਮਬੈੱਡਿੰਗ_ ਮਾਡਲ ਦੀ ਲੋੜ ਪਵੇਗੀ - ਅਸੀਂ ਸਿਫਾਰਸ਼ ਕਰਦੇ ਹਾਂ **text-embedding-3-small**

ਹੁਣ ਵਾਤਾਵਰਣ ਚਲਨਯੋਗਾਂ ਨੂੰ ਅਪਡੇਟ ਕਰੋ ਤਾਂ ਜੋ ਉਹ ਉਪਯੋਗ ਕੀਤਾ ਗਿਆ _Deployment ਨਾਮ_ ਦਰਸਾਉਂਦਾ ਹੋਵੇ। ਆਮ ਤੌਰ ਤੇ ਇਹ ਮਾਡਲ ਦੇ ਨਾਮ ਵਰਗਾ ਹੀ ਹੁੰਦਾ ਹੈ ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ ਇਸ ਨੂੰ ਖਾਸ ਤੌਰ 'ਤੇ ਨਹੀਂ ਬਦਲਦੇ। ਉਦਾਹਰਨ ਵਜੋਂ:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**ਕੰਮ ਮੁਕੰਮਲ ਹੋਣ 'ਤੇ .env ਫਾਇਲ ਨੂੰ ਸੰਭਾਲਣਾ ਨਾ ਭੁੱਲੋ**। ਹੁਣ ਤੁਸੀਂ ਫਾਇਲ ਬੰਦ ਕਰ ਸਕਦੇ ਹੋ ਅਤੇ ਨੋਟਬੁੱਕ ਚਲਾਉਣ ਦੀਆਂ ਹਦਾਇਤਾਂ ਵੱਲ ਮੁੜ ਜਾ ਸਕਦੇ ਹੋ।

## OpenAI ਸੰਰਚਨਾ: ਪ੍ਰੋਫਾਈਲ ਤੋਂ

ਤੁਹਾਡੀ OpenAI API ਕੁੰਜੀ ਤੁਹਾਡੇ [OpenAI ਖਾਤੇ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) ਵਿੱਚ ਮਿਲ ਸਕਦੀ ਹੈ। ਜੇ ਤੁਹਾਡੇ ਕੋਲ ਕੋਈ ਨਹੀਂ, ਤਾਂ ਤੁਸੀਂ ਖਾਤਾ ਬਣਾਕੇ API ਕੁੰਜੀ ਤਿਆਰ ਕਰ ਸਕਦੇ ਹੋ। ਇੱਕ ਵਾਰ ਤੁਹਾਡੇ ਕੋਲ ਕੁੰਜੀ ਹੋਵੇ, ਤਾਂ ਤੁਸੀਂ ਇਸ ਨੂੰ `.env` ਫਾਇਲ ਵਿੱਚ `OPENAI_API_KEY` ਵੈਰੀਏਬਲ ਵਿੱਚ ਭਰ ਸਕਦੇ ਹੋ।

## Hugging Face ਸੰਰਚਨਾ: ਪ੍ਰੋਫਾਈਲ ਤੋਂ

ਤੁਹਾਡਾ Hugging Face ਟੋਕਨ ਤੁਹਾਡੇ ਪ੍ਰੋਫਾਈਲ ਵਿੱਚ [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst) ਹਿੱਸੇ ਵਿੱਚ ਮਿਲਦਾ ਹੈ। ਇਹਨਾਂ ਨੂੰ ਜਨਤਕ ਤੌਰ 'ਤੇ ਸ਼ੇਅਰ ਜਾਂ ਪੋਸਟ ਨਾ ਕਰੋ। ਇਸ ਪ੍ਰੋਜੈਕਟ ਦੇ ਲਈ ਇੱਕ ਨਵਾਂ ਟੋਕਨ ਬਣਾਓ ਅਤੇ ਉਸ ਨੂੰ `.env` ਫਾਇਲ ਵਿੱਚ `HUGGING_FACE_API_KEY` ਵੈਰੀਏਬਲ ਹੇਠਾਂ ਭਰੋ। _ਨੋਟ:_ ਇਹ ਤਕਨੀਕੀ ਤੌਰ 'ਤੇ API ਕੁੰਜੀ ਨਹੀਂ ਹੈ ਪਰ ਪ੍ਰਮਾਣਿਕਤਾ ਲਈ ਵਰਤੀ ਜਾਂਦੀ ਹੈ ਇਸ ਲਈ ਅਸੀਂ ਨਾਮ ਰਿਵਾਜ ਨੂੰ ਬਣਾਈ ਰੱਖਿਆ ਹੈ।

## Microsoft Foundry Models ਸੰਰਚਨਾ: ਪੋਰਟਲ ਤੋਂ

> **ਨੋਟ:** Microsoft Foundry Models ਕਈ ਪ੍ਰਦਾਤਾਵਾਂ ਵਾਲੀ ਮਾਡਲ ਕੈਟਾਲਾਗ ਦੀ ਪੇਸ਼ਕਸ਼ ਕਰਦਾ ਹੈ। ਵਰਤੋਂ ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ ਮੁਫ਼ਤ ਨਹੀਂ ਹੁੰਦੀ: ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਦੀ ਬਿਲਿੰਗ, ਮਾਡਲ ਦੀਆਂ ਕੀਮਤਾਂ ਅਤੇ ਕੋਟੇ ਜਾਂਚੋ। ਮੌਜੂਦਾ ਕੋਰਸ ਦੇ ਨਮੂਨੇ ਕਿਸੇ ਰਿਸੋਰਸ ਦੇ `/openai/v1/` ਐਂਡਪੁਆਇੰਟ ਰਾਹੀਂ ਮਿਆਰੀ OpenAI SDK ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ।

1. [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) 'ਤੇ ਜਾਓ ਅਤੇ ਇੱਕ Foundry ਪ੍ਰੋਜੈਕਟ ਬਣਾਓ (ਜਾਂ ਖੋਲ੍ਹੋ)।
1. [ਮਾਡਲ ਕੈਟਾਲਾਗ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ਵੇਖੋ ਅਤੇ ਇੱਕ ਮਾਡਲ ਡਿਪਲੌਇ ਕਰੋ, ਉਦਾਹਰਨ ਲਈ `gpt-5-mini`।
1. ਪ੍ਰੋਜੈਕਟ ਦੇ **ਸੰਖੇਪ ਜਾਣਕਾਰੀ** ਪੰਨੇ 'ਤੇ, **ਐਂਡਪੌਇੰਟ** ਅਤੇ **API ਕੁੰਜੀ** ਕਾਪੀ ਕਰੋ।
1. `AZURE_INFERENCE_CREDENTIAL` ਲਈ ਕੁੰਜੀ ਦਾ ਮੁੱਲ ਅਤੇ `AZURE_INFERENCE_ENDPOINT` ਲਈ ਸਰੋਤ ਦਾ ਬੇਸ URL ਆਪਣੀ `.env` ਫ਼ਾਈਲ ਵਿੱਚ ਵਰਤੋ - ਸਿਰਫ਼ `https://<resource-name>.services.ai.azure.com`, ਇਸਦੇ ਨਾਲ ਕੋਈ ਵੀ `/models` ਜਾਂ `/api/projects/...` ਪਿਛੇਤਰ ਨਹੀਂ। ਨਮੂਨੇ ਇਸ ਵਿੱਚ `/openai/v1/` ਜੋੜਦੇ ਹਨ ਅਤੇ `openai` SDK ਵਰਤਦੇ ਹਨ, ਇਸ ਲਈ ਇਹੋ ਐਂਡਪੌਇੰਟ OpenAI ਮਾਡਲਾਂ (ਜਿਵੇਂ ਕਿ `gpt-5-mini`) ਅਤੇ ਕੈਟਾਲਾਗ ਦੇ ਹੋਰ ਮਾਡਲਾਂ (ਜਿਵੇਂ ਕਿ `Llama-3.3-70B-Instruct`) ਲਈ ਕੰਮ ਕਰਦਾ ਹੈ।

### ਪਾਠ 17: ਬਿਨਾਂ-ਕੁੰਜੀ ਵਾਲੇ ਏਜੰਟ ਦਾ ਸੈੱਟਅੱਪ

[ਪਾਠ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ਉੱਪਰ ਦਿੱਤੇ ਸਰੋਤ ਬੇਸ URL ਦੀ ਬਜਾਏ **ਪ੍ਰੋਜੈਕਟ
ਐਂਡਪੌਇੰਟ** ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ। ਇਸ ਲਈ Python 3.11+ (ਜਾਂ .NET 8
SDK), ਇੱਕ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਅਤੇ **Foundry User** ਭੂਮਿਕਾ ਵਾਲੀ ਇੱਕ Entra ਪਛਾਣ
(ਪਹਿਲਾਂ **Azure AI User**) ਦੀ
ਢੁਕਵੇਂ ਸਕੋਪ 'ਤੇ ਲੋੜ ਹੁੰਦੀ ਹੈ। ਸਰੋਤ/ਡਿਪਲੌਇਮੈਂਟ ਬਣਾਉਣ ਲਈ ਵਾਧੂ ਇਜਾਜ਼ਤਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।
[Foundry ਸਰੋਤ ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤੀ ਗਾਈਡ](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) ਦੀ ਪਾਲਣਾ ਕਰੋ।

ਚਲਾਓ `az login`, ਆਪਣੀ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਚੁਣੋ, ਫਿਰ ਪਾਠ 17 ਦੀ
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ਨੂੰ ਉਸ ਪਾਠ ਦੀ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ `.env` ਵਿੱਚ ਕਾਪੀ ਕਰੋ:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

ਕੋਰਸ-ਵਿਆਪੀ ਵਾਤਾਵਰਣ ਵਿੱਚ Agent Framework ਸ਼ਾਮਲ ਕਰਨ ਦੀ ਬਜਾਏ ਪਾਠ ਦੀਆਂ ਪਿੰਨ ਕੀਤੀਆਂ ਨਿਰਭਰਤਾਵਾਂ
ਇੰਸਟਾਲ ਕਰੋ। ਉਦਾਹਰਨਾਂ Python ਵਿੱਚ `AzureCliCredential` ਅਤੇ
.NET ਵਿੱਚ `DefaultAzureCredential` ਵਰਤਦੀਆਂ ਹਨ। ਤੈਨਾਤ ਕੀਤੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ, ਇੱਕ ਪ੍ਰਬੰਧਿਤ
ਪਛਾਣ ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਕੌਂਫਿਗਰ ਕਰੋ। ਕਿਸੇ ਮਾਡਲ API ਕੁੰਜੀ ਜਾਂ GitHub ਪ੍ਰਮਾਣ ਪੱਤਰ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

## ਅਫਲਾਈਨ / ਲੋਕਲ ਪ੍ਰਦਾਤਾ

ਜੇ ਤੁਸੀਂ ਬਿਲਕੁਲ ਕਲਾਉਡ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਇਸਤੇਮਾਲ ਨਾ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ, ਤਾਂ ਤੁਸੀਂ ਆਪਣੇ ਜੰਤਰ 'ਤੇ ਖੁੱਲ੍ਹੇ ਮਾਡਲਾਂ ਨੂੰ ਚਲਾ ਸਕਦੇ ਹੋ:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - ਮਾਇਕ੍ਰੋਸਾਫਟ ਦਾ ਡਿਵਾਈਸ 'ਤੇ ਚਲਣ ਵਾਲਾ ਰuntime। ਇਹ ਆਪਣੇ ਆਪ ਵਿੱਚ ਸਭ ਤੋਂ ਵਧੀਆ ਪ੍ਰਦਾਨ ਕਰਤਾ (NPU, GPU ਜਾਂ CPU) ਚੁਣਦਾ ਹੈ ਅਤੇ OpenAI-ਅਨੁਕੂਲ ਏਂਡਪੌਇੰਟ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ, ਤਾਂ ਜੋ ਤੁਸੀਂ ਇਸ ਕੋਰਸ ਵਿੱਚ ਸੈਮੀਪਲ ਕੋਡ ਨੂੰ ਗੂੰਜਲਦਾਰ ਤਬਦੀਲੀਆਂ ਨਾਲ ਵਰਤ ਸਕੋ। ਸ਼ੁਰੂ ਕਰਨ ਲਈ [Foundry Local ਡੋਕਯੂਮੈਂਟੇਸ਼ਨ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) ਵੇਖੋ, ਜਾਂ `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS) ਨਾਲ ਇੰਸਟਾਲ ਕਰੋ।
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - ਖੁੱਲ੍ਹੇ ਮਾਡਲਾਂ ਨੂੰ ਜਿਵੇਂ Llama, Phi, Mistral, ਅਤੇ Gemma ਨੂੰ ਲੋਕਲ ਤੌਰ 'ਤੇ ਚਲਾਉਣ ਲਈ ਪ੍ਰਸਿੱਧ ਵਿਕਲਪ।


ਦੋਹਾਂ ਵਿਕਲਪਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹੋਏ ਹਥਿਆਰਬੰਦ ਉਦਾਹਰਣਾਂ ਲਈ [ਪਾਠ 19: SLMs ਨਾਲ ਨirmaਾਣ](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) ਵੇਖੋ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->