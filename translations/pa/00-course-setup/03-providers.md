# LLM ਪ੍ਰਦਾਤਾ ਚੁਣਨਾ ਅਤੇ ਕੌਂਫਿਗਰ ਕਰਨਾ 🔑

ਅਸਾਈਨਮੈਂਟਾਂ **ਨੂੰ** ਇੱਕ ਜਾਂ ਵੱਧ ਵੱਡੇ ਭਾਸ਼ਾ ਮਾਡਲਾਂ ਨਾਲ ਕੰਮ ਕਰਨ ਲਈ ਵੀ ਸੈੱਟਅੱਪ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ (LLM) ਕਿਸੇ ਸਮਰਥਿਤ ਸੇਵਾ ਪ੍ਰਦਾਤਾ, ਜਿਵੇਂ OpenAI, Azure ਜਾਂ Hugging Face, ਰਾਹੀਂ ਡਿਪਲੌਇਮੈਂਟਾਂ। ਇਹ ਇੱਕ _ਹੋਸਟ ਕੀਤਾ ਐਂਡਪੌਇੰਟ_ (API) ਦਿੰਦੇ ਹਨ, ਜਿਸਨੂੰ ਅਸੀਂ ਸਹੀ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਨਾਲ ਪ੍ਰੋਗਰਾਮ ਰਾਹੀਂ ਵਰਤ ਸਕਦੇ ਹਾਂ (API ਕੁੰਜੀ ਜਾਂ ਟੋਕਨ)। ਇਸ ਕੋਰਸ ਵਿੱਚ, ਅਸੀਂ ਇਨ੍ਹਾਂ ਪ੍ਰਦਾਤਾਵਾਂ ਬਾਰੇ ਗੱਲ ਕਰਦੇ ਹਾਂ:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) ਵੱਖ-ਵੱਖ ਮਾਡਲਾਂ ਸਮੇਤ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਮੁੱਖ GPT ਲੜੀ ਸ਼ਾਮਲ ਹੈ।
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) ਉਦਯੋਗਿਕ ਵਰਤੋਂ ਲਈ ਤਿਆਰ OpenAI ਮਾਡਲਾਂ ਵਾਸਤੇ
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft ਅਤੇ ਹੋਰਾਂ ਦੇ ਮਾਡਲਾਂ ਲਈ; ਐਂਡਪੌਇੰਟ ਵੱਲੋਂ ਸਮਰਥਿਤ ਹੋਣ ਅਨੁਸਾਰ Microsoft Entra ID ਜਾਂ ਸਰੋਤ API ਕੁੰਜੀ ਪ੍ਰਮਾਣੀਕਰਨ ਨਾਲ
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) ਓਪਨ-ਸੋਰਸ ਮਾਡਲਾਂ ਅਤੇ ਇਨਫ਼ਰੈਂਸ ਸਰਵਰ ਲਈ
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ਜਾਂ [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ਸ਼ੁਰੂਆਤੀ ਡਾਊਨਲੋਡਾਂ ਤੋਂ ਬਾਅਦ ਡਿਵਾਈਸ ਉੱਤੇ ਇਨਫ਼ਰੈਂਸ ਲਈ, ਵੱਖਰੀ ਮਾਡਲ/ਰਨਟਾਈਮ ਸਮਰਥਨ ਜਾਂਚਾਂ ਨਾਲ

**ਇਨ੍ਹਾਂ ਅਭਿਆਸਾਂ ਲਈ ਤੁਹਾਨੂੰ ਆਪਣੇ ਖਾਤੇ ਵਰਤਣੇ ਪੈਣਗੇ**. ਅਸਾਈਨਮੈਂਟਾਂ ਵਿਕਲਪਿਕ ਹਨ, ਇਸ ਲਈ ਤੁਸੀਂ ਆਪਣੀ ਦਿਲਚਸਪੀ ਮੁਤਾਬਕ ਇੱਕ, ਸਾਰੇ ਜਾਂ ਕੋਈ ਵੀ ਪ੍ਰਦਾਤਾ ਸੈੱਟਅੱਪ ਨਾ ਕਰਨ ਦੀ ਚੋਣ ਕਰ ਸਕਦੇ ਹੋ। ਸਾਈਨ-ਅੱਪ ਲਈ ਕੁਝ ਮਾਰਗਦਰਸ਼ਨ:

| ਸਾਈਨ-ਅੱਪ | ਲਾਗਤ | API ਕੁੰਜੀ | ਪਲੇਗ੍ਰਾਊਂਡ | ਟਿੱਪਣੀਆਂ |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [ਕੀਮਤਾਂ](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [ਪ੍ਰੋਜੈਕਟ-ਅਧਾਰਿਤ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ਕੋਡ ਤੋਂ ਬਿਨਾਂ, ਵੈੱਬ](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | ਕਈ ਮਾਡਲ ਉਪਲਬਧ |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [ਕੀਮਤਾਂ](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [ਪਹੁੰਚ ਲਈ ਪਹਿਲਾਂ ਅਰਜ਼ੀ ਦੇਣੀ ਲਾਜ਼ਮੀ ਹੈ](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [ਕੀਮਤਾਂ](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [ਪ੍ਰੋਜੈਕਟ ਸੈੱਟਅੱਪ](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਲੋੜੀਂਦੀ ਹੈ; ਮਾਡਲ/ਟੂਲ ਖਰਚੇ, ਅਜ਼ਮਾਇਸ਼ ਯੋਗਤਾ ਅਤੇ ਕੋਟੇ ਜਾਂਚੋ |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [ਕੀਮਤਾਂ](https://huggingface.co/pricing) | [ਪਹੁੰਚ ਟੋਕਨ](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ਵਿੱਚ ਸੀਮਿਤ ਮਾਡਲ ਹਨ](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | ਤੁਹਾਡੀ ਡਿਵਾਈਸ ਉੱਤੇ ਚੱਲਦਾ ਹੈ; ਹਾਰਡਵੇਅਰ/ਅਤੇ ਸਟੋਰੇਜ ਲੋੜੀਂਦੀ ਹੈ | ਲੋੜੀਂਦਾ ਨਹੀਂ | [ਸਥਾਨਕ CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | ਪ੍ਰੀਵਿਊ; ਡਾਊਨਲੋਡਾਂ ਤੋਂ ਬਾਅਦ ਔਫ਼ਲਾਈਨ ਇਨਫ਼ਰੈਂਸ, ਕਲਾਉਡ API ਨਾਲ ਪੂਰੀ ਸਮਾਨਤਾ ਨਹੀਂ |
| | | | | |

ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰਕੇ ਇਸ _ਰਿਪੋਜ਼ਟਰੀ ਨੂੰ_ ਵੱਖ-ਵੱਖ ਪ੍ਰਦਾਤਾਵਾਂ ਨਾਲ ਵਰਤਣ ਲਈ ਕੌਂਫਿਗਰ ਕਰੋ। ਕਿਸੇ ਖ਼ਾਸ ਪ੍ਰਦਾਤਾ ਦੀ ਲੋੜ ਵਾਲੀਆਂ ਅਸਾਈਨਮੈਂਟਾਂ ਦੇ ਫ਼ਾਈਲ-ਨਾਂ ਵਿੱਚ ਇਹਨਾਂ ਵਿੱਚੋਂ ਇੱਕ ਟੈਗ ਹੋਵੇਗਾ:

- `aoai` - Azure OpenAI ਐਂਡਪੌਇੰਟ ਅਤੇ ਕੁੰਜੀ ਦੀ ਲੋੜ ਹੈ
- `oai` - OpenAI ਐਂਡਪੌਇੰਟ ਅਤੇ ਕੁੰਜੀ ਦੀ ਲੋੜ ਹੈ
- `hf` - Hugging Face ਟੋਕਨ ਦੀ ਲੋੜ ਹੈ
- `githubmodels` - ਪੁਰਾਣਾ ਫ਼ਾਈਲ-ਨਾਂ ਪ੍ਰੀਫ਼ਿਕਸ; ਇਹ ਨਮੂਨੇ Microsoft Foundry Models ਵਰਤਦੇ ਹਨ। ਜ਼ਿਆਦਾਤਰ ਲਈ ਕੁੰਜੀ ਲੋੜੀਂਦੀ ਹੈ; ਇਕੱਲੀ Lesson 06 Python ਰੈਸਿਪੀ ਸਕ੍ਰਿਪਟ Entra ID ਦਾ ਵੀ ਸਮਰਥਨ ਕਰਦੀ ਹੈ।

ਤੁਸੀਂ ਇੱਕ, ਕੋਈ ਵੀ ਨਹੀਂ ਜਾਂ ਸਾਰੇ ਪ੍ਰਦਾਤਾ ਕੌਂਫਿਗਰ ਕਰ ਸਕਦੇ ਹੋ। ਸੰਬੰਧਿਤ ਅਸਾਈਨਮੈਂਟਾਂ ਵਿੱਚ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਨਾ ਹੋਣ 'ਤੇ ਸਿਰਫ਼ ਗ਼ਲਤੀ ਆਵੇਗੀ।

## ਮਾਡਲ ਜੀਵਨ-ਚੱਕਰ ਦੀ ਸਮੀਖਿਆ

ਡਿਪਲੌਇ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਜਾਂਚੋ ਕਿ ਤੁਹਾਡਾ ਚੁਣਿਆ ਮਾਡਲ ਤੁਹਾਡੀ ਲੋੜੀਂਦੀ ਮਿਆਦ ਤੱਕ ਉਪਲਬਧ ਰਹੇਗਾ। **ਪੁਰਾਣਾ ਘੋਸ਼ਿਤ ਕਰਨਾ** ਨਵੇਂ ਸਿਖਿਆਰਥੀਆਂ ਨੂੰ ਮਾਡਲ ਡਿਪਲੌਇ ਕਰਨ ਤੋਂ ਰੋਕ ਸਕਦਾ ਹੈ, ਭਾਵੇਂ ਮੌਜੂਦਾ ਡਿਪਲੌਇਮੈਂਟਾਂ ਹਾਲੇ ਵੀ ਕੰਮ ਕਰਦੀਆਂ ਹੋਣ; **ਸੇਵਾ ਤੋਂ ਹਟਾਉਣਾ** ਇਨਫ਼ਰੈਂਸ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ। ਇਹ ਸਮੀਖਿਆ **11 ਦਸੰਬਰ 2026** ਨੂੰ, ਇਸ ਸਿੱਖਣ ਮਿਆਦ ਲਈ ਜਾਂਚੀ ਗਈ ਸੀ, ਜੋ **11 ਜੂਨ 2027**.

ਨੂੰ ਖ਼ਤਮ ਹੁੰਦੀ ਹੈ। ਹੇਠਾਂ ਦਿੱਤੇ ਵਿਕਲਪ ਮੌਜੂਦਾ ਪ੍ਰਕਾਸ਼ਿਤ ਜਾਣਕਾਰੀ 'ਤੇ ਆਧਾਰਿਤ ਹਨ, ਇਸ ਵਾਅਦੇ 'ਤੇ ਨਹੀਂ ਕਿ ਪ੍ਰਦਾਤਾ ਕੋਈ ਨਵੀਆਂ ਘੋਸ਼ਣਾਵਾਂ ਨਹੀਂ ਕਰਨਗੇ। Azure ਅਤੇ ਸਿੱਧੇ OpenAI ਦੇ ਸਮਾਂ-ਸਾਰਣੀਆਂ ਵੱਖਰੀਆਂ ਹਨ। ਸਿਰਫ਼ ਮਾਡਲ ਦੇ ਨਾਂ 'ਤੇ ਭਰੋਸਾ ਕਰਨ ਦੀ ਬਜਾਏ ਸਹੀ ਮਾਡਲ **ਵਰਜਨ**, ਹੋਸਟਿੰਗ ਸੇਵਾ, ਖੇਤਰ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਕਿਸਮ (ਮਾਡਲ ਨੂੰ Azure ਕਿਵੇਂ ਸੇਵਾ ਦਿੰਦਾ ਹੈ ਅਤੇ ਬਿਲ ਕਰਦਾ ਹੈ)ਦੀ ਜਾਂਚ ਕਰੋ।

| ਨਮੂਨਾ ਮਾਰਗ | ਚੋਣ ਜਾਂ ਮੌਜੂਦਾ ਸੀਮਾ | ਸਮੀਖਿਆ ਦਾ ਨਤੀਜਾ |
| --- | --- | --- |
| Azure/Foundry ਟੈਕਸਟ, Responses API | `gpt-6-luna`, ਵਰਜਨ `2026-09-22` | **ਆਮ ਨੀਤੀ ਅਧੀਨ ਜੀਵਨ-ਚੱਕਰ ਦੀ ਮਿਆਦ ਸਮਰਥਿਤ; ਸੀਮਿਤ ਲਾਈਵ ਟੈਕਸਟ ਜਾਂਚਾਂ ਸਫ਼ਲ ਰਹੀਆਂ.** ਇਸਦੀ ਪੁਸ਼ਟੀਸ਼ੁਦਾ GA ਸ਼ੁਰੂਆਤ **22 ਸਤੰਬਰ 2026** ਅਤੇ Azure ਦੀ ਬਾਰ੍ਹਾਂ ਮਹੀਨਿਆਂ ਦੀ ਨੀਤੀ ਦੇ ਆਧਾਰ 'ਤੇ **ਨੀਤੀ ਤੋਂ ਨਿਕਲੀ ਪੁਰਾਣਾ-ਘੋਸ਼ਿਤ ਕਰਨ ਦੀ ਹੱਦ 22 ਸਤੰਬਰ 2027 ਹੈ**. ਇਸ ਤੋਂ ਇਲਾਵਾ, ਨਿਯਤ ਸੇਵਾ-ਮੁਕਤੀ **11 ਮਾਰਚ 2028**, ਨੂੰ ਹੈ, ਜਿਸਦੀ ਸਮਾਂ-ਸਾਰਣੀ ਅਤੇ Models API ਤੋਂ ਪੁਸ਼ਟੀ ਹੁੰਦੀ ਹੈ। ਦੋਵੇਂ ਤਾਰੀਖਾਂ ਸਮੀਖਿਆ ਦੀ ਆਖ਼ਰੀ ਮਿਤੀ ਤੋਂ ਬਾਅਦ ਹਨ; ਜੀਵਨ-ਚੱਕਰ ਦੀਆਂ ਤਾਰੀਖਾਂ ਪੂਰੀ ਲੈਬ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦੀਆਂ। ਹੇਠਾਂ ਸਮੋਕ-ਚੈੱਕ ਦਾ ਘੇਰਾ ਵੇਖੋ। |
| ਤਾਪਮਾਨ ਅਭਿਆਸ, ਪਾਠ 04/06 | `gpt-6-luna` ਤੋਂ Chat Completions ਰਾਹੀਂ | ਨਿਰਧਾਰਤ ਕਰੋ `reasoning_effort="none"` ਅਤੇ ਵਰਤੋ `max_completion_tokens`। ਸੈਂਪਲਿੰਗ ਕੰਟਰੋਲ ਅਭਿਆਸ ਦਾ ਹਿੱਸਾ ਹਨ; ਇਹ ਸਾਰੇ ਰੀਜ਼ਨਿੰਗ ਮਾਡਲਾਂ ਲਈ ਕੋਈ ਆਮ ਨਿਯਮ ਨਹੀਂ ਹੈ। |
| ਸਿੱਧਾ OpenAI ਟੈਕਸਟ, Responses API | `gpt-6-luna` | ਜਾਂਚੀ ਗਈ ਸਮਾਂ-ਸਾਰਣੀ ਵਿੱਚ ਬੰਦ ਹੋਣ ਦੀ ਕੋਈ ਘੋਸ਼ਣਾ ਨਹੀਂ ਅਤੇ ਸਰਗਰਮ ਹੈ; ਇਹ ਗੱਲ ਇਕੱਲੀ **ਛੇ ਮਹੀਨੇ ਤੱਕ ਪੁਰਾਣਾ ਘੋਸ਼ਿਤ ਨਾ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦੀ**. ਸਿੱਧਾ OpenAI `gpt-5-mini` ਨੂੰ ਬੰਦ ਕਰਦਾ ਹੈ **11 ਦਸੰਬਰ 2026**, Azure ਦੀ ਸਮਾਂ-ਸਾਰਣੀ ਤੋਂ ਵੱਖਰਾ। |
| Azure embeddings, ਪਾਠ 20 ਸਮੇਤ | `text-embedding-3-small`, ਵਰਜਨ `1` | ਇਸ ਵੇਲੇ GA; ਨਿਯਤ ਸੇਵਾ-ਮੁਕਤੀ **9 ਫ਼ਰਵਰੀ 2028** ਉਹਨਾਂ ਸਬਸਕ੍ਰਿਪਸ਼ਨਾਂ ਲਈ ਇਨਫ਼ਰੈਂਸ ਮਿਆਦ ਦਾ ਸਮਰਥਨ ਕਰਦੀ ਹੈ ਜੋ ਯੋਗਤਾ ਹੋਣ ਦੌਰਾਨ ਡਿਪਲੌਇ ਕਰਦੀਆਂ ਹਨ। **ਸਿੱਖਣ ਮਿਆਦ ਦੌਰਾਨ ਨਵੀਆਂ ਸਬਸਕ੍ਰਿਪਸ਼ਨਾਂ ਲਈ ਉਪਲਬਧਤਾ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੋਈ.** ਸੇਵਾ-ਮੁਕਤੀ ਦੀ ਵਧਾਈ ਤਾਰੀਖ ਨਵੇਂ ਗਾਹਕਾਂ ਦੀ ਪਹੁੰਚ ਨਹੀਂ ਵਧਾਉਂਦੀ। ਦਸਤਾਵੇਜ਼ਾਂ ਅਤੇ ਸਵਾਲਾਂ ਲਈ ਇੱਕੋ ਡਿਪਲੌਇਮੈਂਟ ਅਤੇ ਮੇਲ ਖਾਂਦੇ ਮਾਪ ਵਰਤੋ; ਮਾਡਲ ਬਦਲਣ ਵੇਲੇ ਸਾਰੇ ਸਟੋਰ ਕੀਤੇ ਵੈਕਟਰ ਅਤੇ ਇੰਡੈਕਸ ਮੁੜ ਬਣਾਓ। |
| ਚਿੱਤਰ ਬਣਾਉਣਾ, ਪਾਠ 09 | Python/TypeScript: `gpt-image-2.5-flare` v1 Images API ਰਾਹੀਂ | **ਸਖ਼ਤ ਜੀਵਨ-ਚੱਕਰ ਮਿਆਦ ਲਈ ਰੋਕਿਆ ਗਿਆ; ਸਿਰਫ਼ ਔਫ਼ਲਾਈਨ ਮਾਈਗ੍ਰੇਸ਼ਨ.** Azure ਦੀ ਸਮਾਂ-ਸਾਰਣੀ ਵਰਜਨ `2026-09-09` ਅਤੇ ਸੇਵਾ-ਮੁਕਤੀ **9 ਸਤੰਬਰ 2027**, ਦੱਸਦੀ ਹੈ, ਜਦਕਿ API ਹਵਾਲਾ ਸਨੈਪਸ਼ਾਟ `2026-09-08`ਦੱਸਦਾ ਹੈ; ਇਹ ਦੋਵੇਂ ਇੱਕੋ ਜਿਹੇ ਨਹੀਂ ਹਨ। ਜਾਂਚੇ ਸਰੋਤ ਦੇ ਖੇਤਰੀ ਕੈਟਾਲੌਗ ਵਿੱਚ ਕੋਈ Flare ਐਂਟਰੀ ਨਹੀਂ ਮਿਲੀ। ਸਿੱਧਾ OpenAI ਸਨੈਪਸ਼ਾਟ `gpt-image-2.5-flare-2026-09-08` ਦੱਸਦਾ ਹੈ, ਜਿਸਦੇ ਬੰਦ ਹੋਣ ਦੀ ਕੋਈ ਘੋਸ਼ਣਾ ਨਹੀਂ, ਪਰ ਚਿੱਤਰ ਮਾਡਲਾਂ ਲਈ ਘੱਟੋ-ਘੱਟ ਸੇਵਾ-ਮੁਕਤੀ ਨੋਟਿਸ ਸਿਰਫ਼ ਤਿੰਨ ਮਹੀਨਿਆਂ ਦਾ ਹੈ। .NET SDK ਮਾਰਗ ਦੀ ਹਾਲੇ ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੋਈ। |
| SFT ਟ੍ਰੇਨਿੰਗ, ਪਾਠ 18 | ਮੌਜੂਦਾ `gpt-4.1-mini` ਅਭਿਆਸ | **ਰੋਕਿਆ ਗਿਆ.** ਸਿੱਧਾ OpenAI ਸਵੈ-ਸੇਵਾ ਫ਼ਾਈਨ-ਟਿਊਨਿੰਗ ਬੰਦ ਕਰਦਾ ਹੈ **15 ਦਸੰਬਰ 2026**. Azure ਟ੍ਰੇਨਿੰਗ ਦੀ ਸੇਵਾ-ਮੁਕਤੀ ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਨਹੀਂ ਦੱਸਦਾ **14 ਅਪ੍ਰੈਲ 2027** (ਮੌਜੂਦਾ ਗਾਹਕਾਂ ਲਈ) ਅਤੇ ਫ਼ਾਈਨ-ਟਿਊਨ ਕੀਤੇ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਸੇਵਾ-ਮੁਕਤੀ **14 ਅਕਤੂਬਰ 2027**; —ਇਹ ਵੱਖ-ਵੱਖ ਗਾਰੰਟੀਆਂ ਹਨ। ਸਿਰਫ਼ ਇਨਫ਼ਰੈਂਸ ਵਾਲਾ ਮਾਡਲ SFT ਦਾ ਬਦਲ ਨਹੀਂ ਹੈ। |
| Mistral ਜਨਰੇਸ਼ਨ, ਪਾਠ 20 | ਮੌਜੂਦਾ Mistral Small/Large ਅਭਿਆਸ | **ਰੋਕਿਆ ਗਿਆ.** `mistral-small-2503` ਪੁਰਾਣਾ ਘੋਸ਼ਿਤ ਹੈ ਅਤੇ ਸੇਵਾ ਤੋਂ ਹਟਦਾ ਹੈ **15 ਫ਼ਰਵਰੀ 2027**. `Mistral-Large-3` ਪ੍ਰੀਵਿਊ ਵਿੱਚ ਹੈ ਅਤੇ ਇਸਦੀ ਸੇਵਾ-ਮੁਕਤੀ ਦੀ ਕੋਈ ਪ੍ਰਕਾਸ਼ਿਤ ਤਾਰੀਖ ਨਹੀਂ। ਸੁਝਾਇਆ ਗਿਆ Small ਬਦਲ ਪ੍ਰਬੰਧਿਤ ਕੰਪਿਊਟ ਵਰਤਦਾ ਹੈ ਅਤੇ ਇਸਦੇ ਸਿੱਧੇ ਬਦਲ ਵਜੋਂ ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੋਈ। |
| Meta ਹੋਸਟ ਕੀਤੀ ਇਨਫ਼ਰੈਂਸ, ਪਾਠ 21 | ਮੌਜੂਦਾ Llama 3.3/4 ਪੇਸ਼ਕਸ਼ਾਂ | **ਰੋਕਿਆ ਗਿਆ.** ਇਹ ਹੋਸਟ ਕੀਤੀਆਂ ਪੇਸ਼ਕਸ਼ਾਂ ਸੇਵਾ ਤੋਂ ਹਟਦੀਆਂ ਹਨ **3 ਫ਼ਰਵਰੀ 2027**. Meta ਦੀ ਥਾਂ ਕਿਸੇ ਹੋਰ ਪ੍ਰਕਾਸ਼ਕ ਨੂੰ ਵਰਤਣ ਨਾਲ ਪਾਠ ਦਾ ਉਦੇਸ਼ ਬਦਲ ਜਾਵੇਗਾ। |
| ਹੋਸਟ ਕੀਤੇ ਕੈਟਾਲੌਗ ਦੀਆਂ ਹੋਰ ਉਦਾਹਰਨਾਂ | Phi-4 ਪਰਿਵਾਰ; Cohere v3 embeddings | **ਇਸ ਮਿਆਦ ਲਈ ਬਦਲ ਨਹੀਂ.** ਹੋਸਟ ਕੀਤੀਆਂ Phi-4 ਪੇਸ਼ਕਸ਼ਾਂ ਸੇਵਾ ਤੋਂ ਹਟਦੀਆਂ ਹਨ **17 ਜਨਵਰੀ 2027**; Cohere v3 embedding ਪੇਸ਼ਕਸ਼ਾਂ ਸੇਵਾ ਤੋਂ ਹਟਦੀਆਂ ਹਨ **15 ਫ਼ਰਵਰੀ 2027**. ਇਹ ਤਾਰੀਖਾਂ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਡਾਊਨਲੋਡ ਕੀਤੇ ਵਜ਼ਨਾਂ 'ਤੇ ਲਾਗੂ ਨਹੀਂ ਹੁੰਦੀਆਂ। |
| ਡਾਊਨਲੋਡ ਕੀਤੇ ਮਾਡਲ/ਟੋਕਨਾਈਜ਼ਰ, ਪਾਠ 19 ਅਤੇ ਪਾਠ 20 ਦੇ ਸਥਾਨਕ ਹਿੱਸੇ/21 | ਸਥਾਨਕ ਵਜ਼ਨ ਅਤੇ ਟੋਕਨਾਈਜ਼ਰ ਫ਼ਾਈਲਾਂ | ਹੋਸਟ ਕੀਤੀ ਪੇਸ਼ਕਸ਼ ਦੀ ਸੇਵਾ-ਮੁਕਤੀ ਇਹਨਾਂ ਡਾਊਨਲੋਡਾਂ ਨੂੰ **ਨਹੀਂ** ਹਟਾਉਂਦੀ। ਲਾਇਸੰਸ, ਹਾਰਡਵੇਅਰ ਅਤੇ ਸਥਾਨਕ ਰਨਟਾਈਮ ਦੀ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਪੁਸ਼ਟੀ ਕਰੋ; ਇੱਥੇ ਲਗਾਤਾਰ ਡਾਊਨਲੋਡ ਉਪਲਬਧਤਾ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਹੈ। |
| Foundry Local, ਪਾਠ 19 ਡਾਇਗਨੋਸਟਿਕ | CLI `0.14.0`, ਕੈਸ਼ ਕੀਤੀਆਂ `Phi-4-mini-instruct-generic-cpu:5` | CLI ਅਤੇ OpenAI SDK ਟੈਕਸਟ ਬੇਨਤੀਆਂ ਨੇ ਗ਼ੈਰ-ਖਾਲੀ ਜਵਾਬ ਦਿੱਤੇ। **ਛੇ ਮਹੀਨਿਆਂ ਦੇ ਸਮਰਥਨ ਦੀ ਮਨਜ਼ੂਰੀ ਹਾਲੇ ਰੋਕੀ ਹੋਈ ਹੈ:** CLI/REST API ਪ੍ਰੀਵਿਊ ਵਿੱਚ ਹੈ ਅਤੇ ਇਸਦੇ ਦਸਤਾਵੇਜ਼ ਬਿਨਾਂ ਨੋਟਿਸ ਦੇ ਤੋੜਫੋੜ ਵਾਲੀਆਂ ਤਬਦੀਲੀਆਂ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦੇ ਹਨ। ਇਹ ਅੱਜ ਦੇ ਟੈਕਸਟ ਮਾਰਗ ਦਾ ਸਬੂਤ ਹੈ, ਜੀਵਨ-ਚੱਕਰ ਦੀ ਗਾਰੰਟੀ ਜਾਂ ਪੂਰੇ ਪਾਠ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ। |

ਤੁਲਨਾ ਲਈ, Azure `gpt-5-mini` ਵਰਜਨ `2025-08-07` ਇਸ ਵੇਲੇ GA ਵਿੱਚ ਹੈ, ਜਿਸਦੀ
ਨਿਯਤ ਇਨਫ਼ਰੈਂਸ ਸੇਵਾ-ਮੁਕਤੀ **13 ਜੁਲਾਈ 2027**. ਨੂੰ ਹੈ, ਜੋ ਆਖ਼ਰੀ ਮਿਤੀ ਤੋਂ ਬਾਅਦ ਹੈ,
ਪਰ ਇਹ ਨਹੀਂ ਦੱਸਦੀ ਕਿ ਨਵੇਂ ਗਾਹਕਾਂ ਲਈ ਪੁਰਾਣਾ ਘੋਸ਼ਿਤ ਕਰਨਾ ਕਦੋਂ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ। ਸਿੱਧਾ OpenAI
ਨੇ ਪੁਰਾਣਾ ਘੋਸ਼ਿਤ ਕਰਨ ਦਾ ਐਲਾਨ ਕੀਤਾ `gpt-5-mini` / `gpt-5-mini-2025-08-07` ਨੂੰ **11 ਜੂਨ 2026**
ਅਤੇ ਬੰਦ ਹੋਣ ਦੀ ਤਾਰੀਖ ਦੱਸਦਾ ਹੈ **11 ਦਸੰਬਰ 2026**. ਦੋਵਾਂ ਸਮਾਂ-ਸਾਰਣੀਆਂ ਨੂੰ ਇੱਕ-ਦੂਜੇ ਦੀ ਥਾਂ ਨਹੀਂ ਵਰਤਿਆ ਜਾ ਸਕਦਾ। OpenAI ਦੇ ਸਰਗਰਮ ਆਮ-ਉਦੇਸ਼ ਮਾਡਲਾਂ ਲਈ ਘੱਟੋ-ਘੱਟ ਛੇ ਮਹੀਨਿਆਂ ਦਾ
ਸੇਵਾ-ਮੁਕਤੀ ਨੋਟਿਸ ਹੁੰਦਾ ਹੈ, ਜੋ ਸੁਰੱਖਿਆ
ਅਤੇ ਪਾਲਣਾ ਸੰਬੰਧੀ ਅਪਵਾਦਾਂ ਦੇ ਅਧੀਨ ਹੈ; ਇਹ ਵਾਅਦਾ ਨਹੀਂ/ਕਿ ਪੁਰਾਣਾ ਘੋਸ਼ਿਤ ਕਰਨ ਦਾ ਐਲਾਨ ਨਹੀਂ ਕੀਤਾ ਜਾਵੇਗਾ।
ਸ਼ੁਰੂਆਤੀ ਸਿਰਫ਼-ਪੜ੍ਹਨ ਜਾਂਚ ਵਿੱਚ ਕੋਈ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਨਹੀਂ ਮਿਲੀ। ਵੱਖਰੀ ਮਨਜ਼ੂਰੀ ਤੋਂ ਬਾਅਦ,

ਸੀਮਿਤ ਲਾਈਵ ਜਾਂਚਾਂ ਵਿੱਚ 7 ਟੈਕਸਟ ਅਤੇ 4 embedding ਬੇਨਤੀਆਂ ਸਫ਼ਲ ਰਹੀਆਂ
**ਅਸਥਾਈ** Azure
ਅਤੇ `gpt-6-luna` ਡਿਪਲੌਇਮੈਂਟਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ। ਇੱਕ `text-embedding-3-small` ਸਮੋਕ-ਚੈੱਕ **ਚੁਣੇ ਹੋਏ ਵਿਹਾਰ ਦੀ ਛੋਟੀ, ਸੀਮਿਤ ਸਮੇਂ ਵਾਲੀ ਜਾਂਚ** ਹੈ
ਨਾ ਕਿ ਪੂਰੇ ਪਾਠ ਨੂੰ ਚਲਾਉਣਾ। ਜਾਂਚ ਮਗਰੋਂ ਦੋਵੇਂ ਅਸਥਾਈ ਡਿਪਲੌਇਮੈਂਟਾਂ ਮਿਟਾ ਦਿੱਤੀਆਂ ਗਈਆਂ।
ਇਹ ਜਾਂਚਾਂ ਵਿੱਚ keyless Lesson 06 ਰੈਸਿਪੀ, ਚੁਣੇ ਹੋਏ Lesson 04

ਹੈਲਪਰ, Lesson 08 embedding ਤੁਲਨਾ ਅਤੇ ਛੋਟੀਆਂ chat
function API ਜਾਂਚਾਂ ਸ਼ਾਮਲ ਸਨ।/ਉਹ
ਨਹੀਂ **ਨਮੂਨੇ ਦੇ ਸਾਰੇ ਮਾਰਗਾਂ, ਪੂਰੀਆਂ ਨੋਟਬੁੱਕਾਂ, TypeScript** ਨਮੂਨਿਆਂ ਜਾਂ ਪੂਰੇ ਕੋਰਸ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦੀਆਂ। ਨੋਟਬੁੱਕ ਹੈਲਪਰ ਜਾਂਚਾਂ ਨੇ ਟੈਸਟ ਰਨਰ ਵੱਲੋਂ ਦਿੱਤਾ Entra ID ਕਲਾਇੰਟ ਵਰਤਿਆ ਸੀ, ਨਾ ਕਿ ਉਹਨਾਂ ਦੇ ਕੁੰਜੀ-ਅਧਾਰਿਤ ਸੈੱਟਅੱਪ ਸੈੱਲ। ਕੁੰਜੀ-ਅਧਾਰਿਤ ਸੈੱਟਅੱਪ ਉਹਨਾਂ ਸਰੋਤਾਂ ਨਾਲ ਹਾਲੇ ਵੀ ਅਣਕੂਲ ਹਨ ਜਿੱਥੇ API ਕੁੰਜੀਆਂ ਬੰਦ ਹਨ, ਜਦ ਤੱਕ ਵੱਖਰੇ ਤੌਰ 'ਤੇ
ਢਾਲੇ ਨਾ ਜਾਣ। ਨਤੀਜੇ ਸਾਂਝੇ ਕਰਦੇ ਸਮੇਂ ਅਸਲ ਖਾਤੇ, ਸਰੋਤ ਅਤੇ ਐਂਡਪੌਇੰਟ ਦੇ ਵੇਰਵੇ ਗੁਪਤ ਰੱਖੋ।
ਇਕੱਠੇ ਵਰਤੋ
ਅਤੇ
। Azure ਦੀ ਮਿਆਰੀ ਨੀਤੀ 12 ਮਹੀਨਿਆਂ 'ਤੇ ਪੁਰਾਣਾ ਘੋਸ਼ਿਤ ਕਰਨਾ ਅਤੇ 18 ਮਹੀਨਿਆਂ 'ਤੇ ਸੇਵਾ-ਮੁਕਤੀ ਸ਼ੁਰੂ ਕਰਦੀ ਹੈ, ਪ੍ਰਕਾਸ਼ਕ-ਵਿਸ਼ੇਸ਼ ਅਪਵਾਦਾਂ ਸਮੇਤ। ਮਾਡਲ ਵਰਜਨ ਸਤਰ ਤੋਂ ਪੁਰਾਣਾ ਘੋਸ਼ਿਤ ਕਰਨ ਦੀ ਸਹੀ ਤਾਰੀਖ ਨਾ ਕੱਢੋ ਅਤੇ ਇਹ ਨਾ ਮੰਨੋ ਕਿ ਵਧਾਈ ਸੇਵਾ-ਮੁਕਤੀ ਤਾਰੀਖ ਨਵੇਂ ਗਾਹਕਾਂ ਦੀ ਪਹੁੰਚ ਵਧਾਉਂਦੀ ਹੈ।
Azure Luna ਲਈ,

ਅਧਿਕਾਰਤ GA ਸ਼ੁਰੂਆਤ ਦੀ ਘੋਸ਼ਣਾ [ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਪੁਸ਼ਟੀ ਕਰਦੀ ਹੈ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [22 ਸਤੰਬਰ 2026](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)ਦਾ [ਵਰਜਨ ਸਤਰ ਤੋਂ ਇਲਾਵਾ। ਨੀਤੀ ਦੇ ਬਾਰ੍ਹਾਂ ਮਹੀਨੇ ਜੋੜਨ ਨਾਲ](https://developers.openai.com/api/docs/deprecations) 22 ਸਤੰਬਰ 2027

ਮਿਲਦਾ ਹੈ। ਇਹ ਨੀਤੀ ਤੋਂ ਨਿਕਲੀ ਹੱਦ ਹੈ, ਮਾਡਲ-ਵਿਸ਼ੇਸ਼ ਤੌਰ 'ਤੇ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਪ੍ਰਕਾਸ਼ਿਤ ਪੁਰਾਣਾ-ਘੋਸ਼ਿਤ ਕਰਨ ਦੀ ਤਾਰੀਖ ਨਹੀਂ। ਨਿਯਤ ਸੇਵਾ-ਮੁਕਤੀ ਤਾਰੀਖ [11 ਮਾਰਚ 2028](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) ਨੂੰ ਵੱਖ ਰੱਖੋ, ਇਸਨੂੰ ਮੁੜ ਗਿਣੋ ਨਾ। ਆਮ ਨੀਤੀ ਦੀਆਂ ਵਚਨਬੱਧਤਾਵਾਂ ਇਸ ਸਮੀਖਿਆ ਲਈ ਯੋਜਨਾ ਬਣਾਉਣ ਦਾ ਕਾਫ਼ੀ ਸਬੂਤ ਹਨ; ਇਹ ਖੇਤਰੀ ਸਮਰੱਥਾ ਸੀਮਾਵਾਂ ਜਾਂ ਸੁਰੱਖਿਆ ਕਾਰਨਾਂ ਕਰਕੇ ਹੋਣ ਵਾਲੀਆਂ ਅਸਧਾਰਨ ਸੇਵਾ-ਮੁਕਤੀਆਂ ਨੂੰ ਰੋਕਦੀਆਂ ਨਹੀਂ। **Azure ਮੌਜੂਦਾ ਗਾਹਕ ਨੂੰ** ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਅਤੇ ਸਹੀ ਮਾਡਲ-ਵਰਜਨ **ਦੇ ਪੱਧਰ 'ਤੇ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ: ਉਸ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਨੇ ਇਹ ਵਰਜਨ ਪਹਿਲਾਂ ਡਿਪਲੌਇ ਕੀਤਾ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਇੱਕੋ ਟੈਨੈਂਟ ਵਿੱਚ ਨਵੀਂ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਨੂੰ ਪਹੁੰਚ ਆਪਣੇ ਆਪ ਨਹੀਂ ਮਿਲਦੀ। ਇਹ embeddings ਲਈ ਮਹੱਤਵਪੂਰਨ ਹੈ: ਇਸ ਵੇਲੇ ਯੋਗ ਵਰਜਨ ਡਿਪਲੌਇ ਕਰਨ ਨਾਲ ਨਿਯਤ ਸੇਵਾ-ਮੁਕਤੀ ਤੱਕ ਵਰਤੋਂ ਜਾਰੀ ਰੱਖਣ ਦਾ ਆਧਾਰ ਮਿਲਦਾ ਹੈ, ਪਰ ਇਹ ਨਹੀਂ ਦੱਸਦਾ ਕਿ ਭਵਿੱਖ ਦੇ ਸਿਖਿਆਰਥੀ ਦੀ ਨਵੀਂ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਇਸਨੂੰ ਪਹਿਲੀ ਵਾਰ ਕਦੋਂ ਡਿਪਲੌਇ ਕਰ ਸਕੇਗੀ।**. ਆਪਣੇ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਜਾਂਚ ਕਰੋ **ਜਾਂਚੋ** ਅਤੇ ਹਰੇਕ SKU ਦੀ

ਵਿੱਚ। ਪੂਰੀ ਜੀਵਨ-ਚੱਕਰ ਨੀਤੀ ਦੀ API ਮੈਪਿੰਗ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਇਹ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੀ ਹੈ ਕਿ **GA ਹੈ,** ਪੁਰਾਣਾ ਘੋਸ਼ਿਤ ਹੈ ਪਰ ਮੌਜੂਦਾ ਗਾਹਕਾਂ ਨੂੰ ਸੇਵਾ ਦਿੰਦਾ ਹੈ, ਅਤੇ

• **ਸੇਵਾ ਤੋਂ ਹਟਾਇਆ ਗਿਆ ਹੈ। ਸਥਿਤੀ ਅਤੇ ਤਾਰੀਖਾਂ ਨੂੰ ਇਕੱਠੇ ਪੜ੍ਹੋ:**: ਇਨਫ਼ਰੈਂਸ ਸੇਵਾ-ਮੁਕਤੀ ਦੀ ਹੱਦ ਹੈ, ਨਵੇਂ ਗਾਹਕਾਂ ਲਈ ਪੁਰਾਣਾ ਘੋਸ਼ਿਤ ਕਰਨ ਦੀ ਸ਼ੁਰੂਆਤ ਨਹੀਂ। ਮੌਜੂਦਾ ਸਮਾਂ-ਸਾਰਣੀ ਨਾਲ ਤੁਲਨਾ ਕਰੋ ਅਤੇ ਪ੍ਰਕਾਸ਼ਿਤ ਤਾਰੀਖਾਂ, ਨੀਤੀ ਤੋਂ ਨਿਕਲੀਆਂ ਹੱਦਾਂ ਅਤੇ ਅਣਸੁਲਝੀਆਂ ਤਾਰੀਖਾਂ ਵਿੱਚ ਫ਼ਰਕ ਪਛਾਣੋ। `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` ਬੇਨਤੀ ਦੀ ਜਾਂਚ ਕਰੋ `deprecationDate` ਪੁਸ਼ਟੀ ਕਰੋ [Responses ਸਮਰਥਨ](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)ਰੀਜ਼ਨਿੰਗ ਅਤੇ ਸੈਂਪਲਿੰਗ ਪੈਰਾਮੀਟਰਾਂ ਦੀ [ਅਤੇ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) GPT-6 ਮਾਈਗ੍ਰੇਸ਼ਨ ਮਾਰਗਦਰਸ਼ਨ `GenerallyAvailable` । ਸਾਡੇ ਛੋਟੇ, ਟੋਕਨ-ਸੀਮਿਤ ਉਦਾਹਰਨ ਦਿਖਣਯੋਗ ਟੈਕਸਟ ਬਣਾਉਣ ਲਈ ਰੀਜ਼ਨਿੰਗ ਬੰਦ ਕਰਦੇ ਹਨ। `Deprecating` ਦੀ ਥਾਂ `Deprecated` ਵਰਤਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਨਾ ਕਰੋ `deprecation.inference` ਇੱਕ ਛੋਟਾ ਉਦਾਹਰਨ ਅਜ਼ਮਾਓ
• **ਪੂਰਾ ਪਾਠ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਆਪਣੇ ਡਿਪਲੌਇਮੈਂਟ ਉੱਤੇ ਨਮੂਨਾਤਮਕ ਪ੍ਰੌੰਪਟਾਂ, function calls, embeddings ਅਤੇ ਚਿੱਤਰ ਆਉਟਪੁੱਟਾਂ ਦੀ ਜਾਂਚ ਕਰੋ। ਸਥਾਨਕ ਸਿੰਟੈਕਸ ਜਾਂ ਨਕਲੀ ਬੇਨਤੀ ਟੈਸਟ ਸੇਵਾ ਦੀ ਉਪਲਬਧਤਾ, ਜਵਾਬ ਦੀ ਗੁਣਵੱਤਾ ਜਾਂ ਲਾਗਤ ਸਾਬਤ ਨਹੀਂ ਕਰ ਸਕਦੇ।**: GPT-6 Luna ਮਾਡਲ ਕਾਰਡ [ਇਸਨੂੰ ਲਾਗਤ-ਕੁਸ਼ਲ ਵਿਕਲਪ ਦੱਸਦਾ ਹੈ; ਆਪਣੇ ਪ੍ਰਦਾਤਾ ਦੀਆਂ ਅਸਲ ਕੀਮਤਾਂ ਅਤੇ ਕੋਟੇ ਜਾਂਚੋ।](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [ਕੌਂਫਿਗਰੇਸ਼ਨ ਗੁਪਤ ਰੱਖੋ](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)ਅਸਲ ਕੁੰਜੀਆਂ ਅਤੇ ਐਂਡਪੌਇੰਟ ਸਿਰਫ਼ ਆਪਣੀ ਅਣ-ਟ੍ਰੈਕ ਕੀਤੀ [ਫ਼ਾਈਲ ਵਿੱਚ ਰੱਖੋ। ਸਰੋਤ, ਸਕ੍ਰੀਨਸ਼ਾਟ ਅਤੇ ਨੋਟਬੁੱਕ ਆਉਟਪੁੱਟਾਂ ਵਿੱਚ ਥਾਂ-ਧਾਰਕ ਵਰਤੋ। ਹਰ ਕੋਰਸ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਜੀਵਨ-ਚੱਕਰ ਦੀਆਂ ਤਾਰੀਖਾਂ ਮੁੜ ਜਾਂਚੋ ਅਤੇ ਪ੍ਰਦਾਤਾ ਦੇ ਨੋਟਿਸਾਂ 'ਤੇ ਨਜ਼ਰ ਰੱਖੋ।](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)ਬਣਾਓ `max_tokens` ਫ਼ਾਈਲ `max_output_tokens`.
• **ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਤੋਂ ਬਿਨਾਂ ਗੁੰਮ ਹੋਣ 'ਤੇ ਸੰਬੰਧਿਤ ਅਸਾਈਨਮੈਂਟਾਂ ਵਿੱਚ ਸਿਰਫ਼ ਗ਼ਲਤੀ ਆਵੇਗੀ।**: ਕੋਈ ਨਹੀਂ [ਸਾਰੇ ਪ੍ਰਦਾਤਾ](https://developers.openai.com/api/docs/models/gpt-6-luna) ਸੈੱਟਅੱਪ ਕਰੋ
• **ਮਾਡਲ ਜੀਵਨ-ਚੱਕਰ ਦੀ ਸਮੀਖਿਆ**: ਰੈਸਿਪੀ `.env`ਅਭਿਆਸ

## ਬਣਾਓ `.env` ਫ਼ਾਈਲ

ਅਸੀਂ ਮੰਨਦੇ ਹਾਂ ਕਿ ਤੁਸੀਂ ਉੱਪਰ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਪਹਿਲਾਂ ਹੀ ਪੜ੍ਹ ਲਈਆਂ ਹਨ ਅਤੇ ਸੰਬੰਧਿਤ ਪ੍ਰਦਾਤਾ ਨਾਲ ਸਾਈਨ ਅੱਪ ਕਰ ਲਿਆ ਹੈ, ਅਤੇ ਲੋੜੀਂਦੇ ਪ੍ਰਮਾਣੀਕਰਨ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਪ੍ਰਾਪਤ ਕਰ ਲਏ ਹਨ (API_KEY ਜਾਂ ਟੋਕਨ)। Azure OpenAI ਦੇ ਮਾਮਲੇ ਵਿੱਚ, ਅਸੀਂ ਇਹ ਵੀ ਮੰਨਦੇ ਹਾਂ ਕਿ ਤੁਹਾਡੇ ਕੋਲ Azure OpenAI Service ਦੀ ਇੱਕ ਵੈਧ ਡਿਪਲੌਇਮੈਂਟ ਹੈ (ਐਂਡਪੌਇੰਟ) ਜਿਸ ਵਿੱਚ ਚੈਟ ਪੂਰਨਤਾ ਲਈ ਘੱਟੋ-ਘੱਟ ਇੱਕ GPT ਮਾਡਲ ਡਿਪਲੌਇ ਕੀਤਾ ਗਿਆ ਹੈ।

ਅਗਲਾ ਕਦਮ ਆਪਣੇ **ਸਥਾਨਕ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ** ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਕੌਂਫਿਗਰ ਕਰਨਾ ਹੈ:

1. ਰੂਟ ਫੋਲਡਰ ਵਿੱਚ ਇਹ `.env.copy` ਫਾਈਲ ਲੱਭੋ, ਜਿਸ ਵਿੱਚ ਇਸ ਤਰ੍ਹਾਂ ਦੀ ਸਮੱਗਰੀ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. ਉਸ ਫਾਈਲ ਨੂੰ `.env` ਹੇਠਾਂ ਦਿੱਤੀ ਕਮਾਂਡ ਵਰਤ ਕੇ ਕਾਪੀ ਕਰੋ। ਇਹ ਫਾਈਲ _gitignore ਕੀਤੀ ਹੋਈ ਹੈ_, ਜਿਸ ਨਾਲ ਰਾਜ਼ ਸੁਰੱਖਿਅਤ ਰਹਿੰਦੇ ਹਨ।

   ```bash
   cp .env.copy .env
   ```

3. ਮੁੱਲ ਭਰੋ (ਸੱਜੇ ਪਾਸੇ ਦੇ ਪਲੇਸਹੋਲਡਰਾਂ ਨੂੰ ਬਦਲੋ `=`) ਜਿਵੇਂ ਅਗਲੇ ਭਾਗ ਵਿੱਚ ਦੱਸਿਆ ਗਿਆ ਹੈ।

4. (ਵਿਕਲਪ) ਜੇ ਤੁਸੀਂ GitHub Codespaces ਵਰਤਦੇ ਹੋ, ਤਾਂ ਤੁਹਾਡੇ ਕੋਲ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਨੂੰ _Codespaces ਰਾਜ਼ਾਂ_ ਵਜੋਂ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਨਾਲ ਜੋੜ ਕੇ ਸੰਭਾਲਣ ਦਾ ਵਿਕਲਪ ਹੈ। ਇਸ ਹਾਲਤ ਵਿੱਚ, ਤੁਹਾਨੂੰ ਸਥਾਨਕ .env ਫਾਈਲ ਸੈੱਟ ਅੱਪ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ ਹੋਵੇਗੀ। **ਹਾਲਾਂਕਿ, ਧਿਆਨ ਦਿਓ ਕਿ ਇਹ ਵਿਕਲਪ ਸਿਰਫ਼ GitHub Codespaces ਵਰਤਣ 'ਤੇ ਹੀ ਕੰਮ ਕਰਦਾ ਹੈ.** ਜੇ ਤੁਸੀਂ ਇਸ ਦੀ ਬਜਾਏ Docker Desktop ਵਰਤਦੇ ਹੋ, ਤਾਂ ਤੁਹਾਨੂੰ ਫਿਰ ਵੀ .env ਫਾਈਲ ਸੈੱਟ ਅੱਪ ਕਰਨੀ ਪਵੇਗੀ।

## ਭਰੋ `.env` ਫਾਈਲ

ਆਓ ਵੇਰੀਏਬਲਾਂ ਦੇ ਨਾਂਵਾਂ ਨੂੰ ਝੱਟ ਦੇਖੀਏ ਤਾਂ ਜੋ ਸਮਝ ਸਕੀਏ ਕਿ ਉਹ ਕੀ ਦਰਸਾਉਂਦੇ ਹਨ:

| ਵੇਰੀਏਬਲ  | ਵੇਰਵਾ  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | ਇਹ ਤੁਹਾਡੇ ਪ੍ਰੋਫਾਈਲ ਵਿੱਚ ਸੈੱਟ ਕੀਤਾ ਗਿਆ ਯੂਜ਼ਰ ਐਕਸੈੱਸ ਟੋਕਨ ਹੈ |
| OPENAI_API_KEY | ਇਹ ਗੈਰ-Azure OpenAI ਐਂਡਪੌਇੰਟਾਂ ਲਈ ਸੇਵਾ ਵਰਤਣ ਦੀ ਅਧਿਕਾਰਕ ਕੁੰਜੀ ਹੈ |
| OPENAI_IMAGE_MODEL | ਸਿੱਧੀ OpenAI ਸਕ੍ਰਿਪਟ ਲਈ ਵਿਕਲਪੀ ਚਿੱਤਰ ਸਨੈਪਸ਼ਾਟ ਓਵਰਰਾਈਡ; ਇਸ ਦੇ ਜੀਵਨ-ਚੱਕਰ ਦੀ Azure ਤੋਂ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਸਮੀਖਿਆ ਕਰੋ |
| AZURE_OPENAI_API_KEY | ਇਹ ਉਸ ਸੇਵਾ ਨੂੰ ਵਰਤਣ ਦੀ ਅਧਿਕਾਰਕ ਕੁੰਜੀ ਹੈ |
| AZURE_OPENAI_ENDPOINT | ਇਹ Azure OpenAI ਸਰੋਤ ਲਈ ਡਿਪਲੌਇ ਕੀਤਾ ਗਿਆ ਐਂਡਪੌਇੰਟ ਹੈ |
| AZURE_OPENAI_DEPLOYMENT | ਇਹ _ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ_ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਐਂਡਪੌਇੰਟ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | ਇਹ _ਟੈਕਸਟ ਐਮਬੈਡਿੰਗ_ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਐਂਡਪੌਇੰਟ |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | ਇਹ ਵੱਖਰਾ _ਚਿੱਤਰ ਜਨਰੇਸ਼ਨ_ ਡਿਪਲੌਇਮੈਂਟ ਨਾਂ ਹੈ, ਜੋ ਪਾਠ 09 ਵਿੱਚ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ |
| AZURE_INFERENCE_ENDPOINT | ਇਹ ਤੁਹਾਡੇ Microsoft Foundry ਸਰੋਤ ਦਾ ਬੇਸ ਐਂਡਪੌਇੰਟ ਹੈ (ਉਦਾਹਰਨ ਲਈ `https://<resource-name>.services.ai.azure.com`), Microsoft Foundry Models ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਨਮੂਨੇ ਇਸ ਨਾਲ `/openai/v1/` ਜੋੜਦੇ ਹਨ |
| AZURE_INFERENCE_CREDENTIAL | ਕੁੰਜੀ-ਅਧਾਰਿਤ Microsoft Foundry ਨਮੂਨਿਆਂ ਲਈ ਸਰੋਤ API ਕੁੰਜੀ, ਸਿਰਫ਼ ਉੱਥੇ ਜਿੱਥੇ ਇਜਾਜ਼ਤ ਹੋਵੇ |
| AZURE_INFERENCE_AUTH | ਸਿਰਫ਼ ਇਕੱਲਾ Lesson 06 Python ਨਮੂਨਾ ਇਹ ਵਿਕਲਪੀ ਸਵਿੱਚ ਪੜ੍ਹਦਾ ਹੈ: `key` (ਡਿਫਾਲਟ) ਜਾਂ `entra`। ਇਹ ਹੋਰ ਨੋਟਬੁੱਕਾਂ ਜਾਂ ਐਪਾਂ ਨੂੰ ਨਹੀਂ ਬਦਲਦਾ। |
| AZURE_INFERENCE_CHAT_MODEL | ਤਾਪਮਾਨ ਅਭਿਆਸਾਂ ਅਤੇ ਇਕੱਲੀ Lesson 06 ਰੈਸਿਪੀ ਸਕ੍ਰਿਪਟ ਲਈ ਡਿਪਲੌਇਮੈਂਟ ਨਾਂ, ਜੋ `gpt-6-luna` ਰੀਜ਼ਨਿੰਗ ਬੰਦ ਹੋਣ ਨਾਲ |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Lesson 20 ਐਮਬੈਡਿੰਗਾਂ ਲਈ ਡਿਪਲੌਇਮੈਂਟ ਨਾਂ; ਦਸਤਾਵੇਜ਼ਾਂ ਅਤੇ ਪੁੱਛਗਿੱਛਾਂ ਲਈ ਇੱਕੋ ਮਾਡਲ ਵਰਤੋ |
| | |

ਨੋਟ: Azure OpenAI ਡਿਪਲੌਇਮੈਂਟ ਵੇਰੀਏਬਲ ਟੈਕਸਟ, ਐਮਬੈਡਿੰਗਾਂ ਅਤੇ ਚਿੱਤਰ ਮਾਡਲਾਂ ਨੂੰ ਵੱਖਰਾ ਰੱਖਦੇ ਹਨ। ਉਹਨਾਂ ਨੂੰ ਸੈੱਟ ਕਰਦੇ ਸਮੇਂ ਹਰੇਕ ਅਸਾਈਨਮੈਂਟ ਦੇ ਮਾਡਲ ਅਤੇ ਜੀਵਨ-ਚੱਕਰ ਸੰਬੰਧੀ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ; ਟੈਕਸਟ ਡਿਪਲੌਇਮੈਂਟ ਚਿੱਤਰ ਨਹੀਂ ਬਣਾ ਸਕਦੀ।

## Azure OpenAI ਕੌਂਫਿਗਰ ਕਰੋ: Portal ਰਾਹੀਂ

> **ਨੋਟ:** Azure OpenAI Service ਹੁਣ ਇਸ ਦਾ ਹਿੱਸਾ ਹੈ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)। ਸਰੋਤ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਹਾਲੇ ਵੀ Azure Portal ਵਿੱਚ ਦਿਖਾਈ ਦਿੰਦੇ ਹਨ, ਪਰ ਰੋਜ਼ਾਨਾ ਦੇ ਮਾਡਲ ਪ੍ਰਬੰਧਨ ਦੇ ਕੰਮ (ਡਿਪਲੌਇਮੈਂਟਾਂ, ਪਲੇਗ੍ਰਾਊਂਡ, ਨਿਗਰਾਨੀ) ਹੁਣ ਪੁਰਾਣੇ ਵੱਖਰੇ "Azure OpenAI Studio" ਦੀ ਬਜਾਏ Foundry portal ਵਿੱਚ ਹੁੰਦੇ ਹਨ।

Azure OpenAI ਐਂਡਪੌਇੰਟ ਅਤੇ ਕੁੰਜੀ ਦੇ ਮੁੱਲ [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) ਵਿੱਚ ਮਿਲਣਗੇ, ਇਸ ਲਈ ਆਓ ਉੱਥੋਂ ਸ਼ੁਰੂ ਕਰੀਏ।

1. ਜਾਓ [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. 'ਤੇ ਕਲਿੱਕ ਕਰੋ **Keys and Endpoint** ਵਿਕਲਪ 'ਤੇ, ਜੋ ਸਾਈਡਬਾਰ ਵਿੱਚ ਹੈ (ਖੱਬੇ ਪਾਸੇ ਦੇ ਮੀਨੂ ਵਿੱਚ).
1. ਕਲਿੱਕ ਕਰੋ **Show Keys** — ਤੁਹਾਨੂੰ ਇਹ ਦਿਖਾਈ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ: KEY 1, KEY 2 ਅਤੇ Endpoint।
1. ਇਸ ਲਈ KEY 1 ਦਾ ਮੁੱਲ ਵਰਤੋ AZURE_OPENAI_API_KEY
1. ਇਸ ਲਈ Endpoint ਦਾ ਮੁੱਲ ਵਰਤੋ AZURE_OPENAI_ENDPOINT

ਅੱਗੇ, ਸਾਨੂੰ ਡਿਪਲੌਇ ਕੀਤੇ ਖਾਸ ਮਾਡਲਾਂ ਦੇ ਐਂਡਪੌਇੰਟ ਚਾਹੀਦੇ ਹਨ।

1. ਕਲਿੱਕ ਕਰੋ **Model deployments** ਵਿਕਲਪ 'ਤੇ (ਖੱਬੇ ਪਾਸੇ ਦੇ ਮੀਨੂ ਵਿੱਚ) Azure OpenAI ਸਰੋਤ ਲਈ।
1. ਅਗਲੇ ਪੰਨੇ 'ਤੇ ਕਲਿੱਕ ਕਰੋ **Go to Microsoft Foundry portal** (ਜਾਂ **Manage Deployments**, ਤੁਹਾਡੇ ਸਰੋਤ ਦੀ ਕਿਸਮ ਦੇ ਅਨੁਸਾਰ)

ਇਸ ਨਾਲ ਤੁਸੀਂ Microsoft Foundry portal 'ਤੇ ਪਹੁੰਚੋਗੇ, ਜਿੱਥੇ ਹੇਠਾਂ ਦੱਸੇ ਅਨੁਸਾਰ ਬਾਕੀ ਮੁੱਲ ਲੱਭਾਂਗੇ।

## Azure OpenAI ਕੌਂਫਿਗਰ ਕਰੋ: Microsoft Foundry portal ਰਾਹੀਂ

1. ਇੱਥੇ ਜਾਓ [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **ਆਪਣੇ ਸਰੋਤ ਤੋਂ** ਜਿਵੇਂ ਉੱਪਰ ਦੱਸਿਆ ਗਿਆ ਹੈ।
1. ਕਲਿੱਕ ਕਰੋ **Deployments** ਟੈਬ 'ਤੇ (ਖੱਬੇ ਪਾਸੇ ਦੀ ਸਾਈਡਬਾਰ ਵਿੱਚ) ਮੌਜੂਦਾ ਡਿਪਲੌਇ ਕੀਤੇ ਮਾਡਲ ਦੇਖਣ ਲਈ।
1. ਜੇ ਤੁਹਾਡਾ ਮਨਚਾਹਾ ਮਾਡਲ ਡਿਪਲੌਇ ਨਹੀਂ ਹੈ, ਤਾਂ ਵਰਤੋ **Deploy model** ਇਸ ਨੂੰ ਇੱਥੋਂ ਡਿਪਲੌਇ ਕਰਨ ਲਈ [ਮਾਡਲ ਕੈਟਾਲਾਗ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. ਤੁਹਾਨੂੰ ਇੱਕ _ਟੈਕਸਟ-ਜਨਰੇਸ਼ਨ_ ਮਾਡਲ ਦੀ ਲੋੜ ਹੋਵੇਗੀ—ਵਰਤੋ **gpt-6-luna**, ਵਰਜਨ **2026-09-22**, ਉੱਪਰ ਦਿੱਤੀਆਂ ਜੀਵਨ-ਚੱਕਰ ਜਾਂਚਾਂ ਪੂਰੀਆਂ ਕਰਨ ਤੋਂ ਬਾਅਦ।
1. ਤੁਹਾਨੂੰ ਇੱਕ _ਟੈਕਸਟ-ਐਮਬੈਡਿੰਗ_ ਮਾਡਲ ਦੀ ਲੋੜ ਹੋਵੇਗੀ—ਅਸੀਂ ਸਿਫ਼ਾਰਸ਼ ਕਰਦੇ ਹਾਂ **text-embedding-3-small**

ਹੁਣ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਨੂੰ ਵਰਤੀ ਗਈ _ਡਿਪਲੌਇਮੈਂਟ ਦੇ ਨਾਂ_ ਅਨੁਸਾਰ ਅੱਪਡੇਟ ਕਰੋ। ਆਮ ਤੌਰ 'ਤੇ ਇਹ ਮਾਡਲ ਦੇ ਨਾਂ ਵਰਗਾ ਹੀ ਹੁੰਦਾ ਹੈ, ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ ਇਸ ਨੂੰ ਖਾਸ ਤੌਰ 'ਤੇ ਨਾ ਬਦਲਿਆ ਹੋਵੇ। ਇਸ ਲਈ, ਉਦਾਹਰਨ ਵਜੋਂ, ਤੁਹਾਡੇ ਕੋਲ ਇਹ ਹੋ ਸਕਦਾ ਹੈ:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env ਫਾਈਲ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਕਰਨ ਤੋਂ ਬਾਅਦ ਉਸਨੂੰ ਸੰਭਾਲਣਾ ਨਾ ਭੁੱਲੋ**. ਹੁਣ ਤੁਸੀਂ ਫਾਈਲ ਬੰਦ ਕਰਕੇ ਨੋਟਬੁੱਕ ਚਲਾਉਣ ਦੀਆਂ ਹਦਾਇਤਾਂ 'ਤੇ ਵਾਪਸ ਜਾ ਸਕਦੇ ਹੋ।

## OpenAI ਕੌਂਫਿਗਰ ਕਰੋ: Profile ਰਾਹੀਂ

ਤੁਹਾਡੀ OpenAI API ਕੁੰਜੀ ਤੁਹਾਡੇ [OpenAI ਖਾਤੇ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)ਵਿੱਚ ਮਿਲੇਗੀ। ਜੇ ਤੁਹਾਡੇ ਕੋਲ ਖਾਤਾ ਨਹੀਂ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਸਾਈਨ ਅੱਪ ਕਰਕੇ API ਕੁੰਜੀ ਬਣਾ ਸਕਦੇ ਹੋ। ਕੁੰਜੀ ਮਿਲਣ ਤੋਂ ਬਾਅਦ, ਇਸ ਦੀ ਵਰਤੋਂ `OPENAI_API_KEY` ਵੇਰੀਏਬਲ ਨੂੰ `.env` ਫਾਈਲ ਵਿੱਚ ਭਰਨ ਲਈ ਕਰ ਸਕਦੇ ਹੋ।

## Hugging Face ਕੌਂਫਿਗਰ ਕਰੋ: Profile ਰਾਹੀਂ

ਤੁਹਾਡਾ Hugging Face ਟੋਕਨ ਤੁਹਾਡੇ ਪ੍ਰੋਫਾਈਲ ਵਿੱਚ [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)ਹੇਠਾਂ ਮਿਲੇਗਾ। ਇਸਨੂੰ ਜਨਤਕ ਤੌਰ 'ਤੇ ਪੋਸਟ ਜਾਂ ਸਾਂਝਾ ਨਾ ਕਰੋ। ਇਸ ਦੀ ਬਜਾਏ, ਇਸ ਪ੍ਰੋਜੈਕਟ ਲਈ ਨਵਾਂ ਟੋਕਨ ਬਣਾਓ ਅਤੇ ਉਸਨੂੰ `.env` ਵੇਰੀਏਬਲ ਦੇ ਹੇਠਾਂ `HUGGING_FACE_API_KEY` ਫਾਈਲ ਵਿੱਚ ਕਾਪੀ ਕਰੋ। _ਨੋਟ:_ ਤਕਨੀਕੀ ਤੌਰ 'ਤੇ ਇਹ API ਕੁੰਜੀ ਨਹੀਂ ਹੈ, ਪਰ ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ ਵਰਤੀ ਜਾਂਦੀ ਹੈ, ਇਸ ਲਈ ਇਕਸਾਰਤਾ ਵਾਸਤੇ ਅਸੀਂ ਇਹ ਨਾਮਕਰਨ ਰਵਾਇਤ ਕਾਇਮ ਰੱਖ ਰਹੇ ਹਾਂ।

## Microsoft Foundry Models ਕੌਂਫਿਗਰ ਕਰੋ: Portal ਰਾਹੀਂ

> **ਨੋਟ:** Microsoft Foundry Models ਵਿੱਚ ਕਈ ਪ੍ਰਦਾਤਾਵਾਂ ਵਾਲਾ ਮਾਡਲ ਕੈਟਾਲਾਗ ਹੈ। ਇਸ ਦੀ ਵਰਤੋਂ ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ ਮੁਫ਼ਤ ਨਹੀਂ ਹੁੰਦੀ: ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਬਿਲਿੰਗ, ਮਾਡਲ ਦੀਆਂ ਕੀਮਤਾਂ ਅਤੇ ਕੋਟੇ ਜਾਂਚੋ। ਕੋਰਸ ਦੇ ਮੌਜੂਦਾ ਨਮੂਨੇ ਸਰੋਤ ਦੇ `/openai/v1/` ਐਂਡਪੌਇੰਟ ਰਾਹੀਂ ਮਿਆਰੀ OpenAI SDK ਵਰਤਦੇ ਹਨ।

1. ਜਾਓ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ਅਤੇ ਬਣਾਓ (ਜਾਂ ਖੋਲ੍ਹੋ) ਇੱਕ Foundry ਪ੍ਰੋਜੈਕਟ।
1. ਬ੍ਰਾਊਜ਼ ਕਰੋ [ਮਾਡਲ ਕੈਟਾਲਾਗ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ਅਤੇ ਡਿਪਲੌਇ ਕਰੋ `gpt-6-luna` ਵਰਜਨ ਨੂੰ `2026-09-22` ਕਿਸੇ ਸਮਰਥਿਤ ਖੇਤਰ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਕਿਸਮ ਵਿੱਚ।
1. ਕਾਪੀ ਕਰੋ **ਸਰੋਤ ਦਾ ਬੇਸ URL** ਇਸ ਲਈ `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, ਇਹਨਾਂ ਤੋਂ ਬਿਨਾਂ `/models` ਜਾਂ `/api/projects/...`.
1. ਕੁੰਜੀ-ਅਧਾਰਿਤ ਨਮੂਨੇ ਲਈ, ਸਰੋਤ ਦੀ ਕੁੰਜੀ ਤਦ ਹੀ ਪ੍ਰਾਪਤ ਕਰੋ ਜੇ ਤੁਹਾਡੀ ਸੰਸਥਾ ਸਥਾਨਕ/ਕੁੰਜੀ ਪ੍ਰਮਾਣੀਕਰਨ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦੀ ਹੈ, ਅਤੇ ਸੈੱਟ ਕਰੋ `AZURE_INFERENCE_CREDENTIAL`। ਜੇ ਕੁੰਜੀਆਂ ਬੰਦ ਹਨ, ਤਾਂ ਸਰੋਤ ਦੀਆਂ ਸੁਰੱਖਿਆ ਸੈਟਿੰਗਾਂ ਬਦਲਣ ਦੀ ਬਜਾਏ ਹੇਠਾਂ ਦਿੱਤਾ ਬਿਨਾਂ-ਕੁੰਜੀ ਵਾਲਾ ਨਮੂਨਾ ਵਰਤੋ। ਨਮੂਨੇ ਇਸ ਨੂੰ ਜੋੜਦੇ ਹਨ `/openai/v1/`; ਹਰੇਕ ਮਾਡਲ ਲਈ ਹਾਲੇ ਵੀ ਆਪਣੀ ਡਿਪਲੌਇਮੈਂਟ ਅਤੇ ਅਨੁਕੂਲਤਾ ਜਾਂਚ ਲੋੜੀਂਦੀ ਹੈ।

### ਪਾਠ 06: ਬਿਨਾਂ-ਕੁੰਜੀ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ

ਇਹ [ਇਕੱਲਾ ਰੈਸਿਪੀ ਨਮੂਨਾ](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
ਸਮਰਥਨ ਕਰਦਾ ਹੈ **Microsoft Entra ID**, ਜੋ ਸੰਭਾਲੀ ਹੋਈ ਮਾਡਲ ਕੁੰਜੀ ਦੀ ਬਜਾਏ ਤੁਹਾਡੀ ਸਾਈਨ-ਇਨ ਪਛਾਣ ਵਰਤਦਾ ਹੈ। ਇਸ ਨਾਲ ਰੈਸਿਪੀ ਅਭਿਆਸ ਉਸ ਸਰੋਤ 'ਤੇ ਵੀ ਜਾਰੀ ਰਹਿੰਦਾ ਹੈ ਜਿੱਥੇ ਕੁੰਜੀਆਂ
ਬੰਦ ਹਨ। ਹੋਰ
ਨਮੂਨਿਆਂ ਲਈ ਹਾਲੇ ਵੀ ਉਹਨਾਂ ਦੀਆਂ ਦੱਸੀਆਂ ਕੁੰਜੀਆਂ ਲੋੜੀਂਦੀਆਂ ਹਨ; `githubmodels-*` ਇਹ ਸਵਿੱਚ ਉਹਨਾਂ ਨੂੰ ਚੁੱਪਚਾਪ ਮਾਈਗਰੇਟ ਨਹੀਂ ਕਰਦਾ।
ਮਾਡਲ ਵਰਤਣ ਦੀ ਇਜਾਜ਼ਤ ਵਾਲੀ ਪਛਾਣ ਵਰਤੋ, ਜਿਵੇਂ ਕਿ

Cognitive Services **OpenAI User
ਸੰਬੰਧਿਤ ਸਰੋਤ ਦੇ ਦਾਇਰੇ 'ਤੇ, ਅਤੇ ਪਾਲਣਾ ਕਰੋ** ਬਿਨਾਂ-ਕੁੰਜੀ ਬੇਨਤੀ ਦੀ ਉਦਾਹਰਨ
[।](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
ਸਾਈਨ ਇਨ ਕਰੋ `az login` ਜੇ ਲੋੜ ਹੋਵੇ ਤਾਂ ਅਤੇ ਆਪਣੀ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਚੁਣੋ। ਪ੍ਰਸ਼ਾਸਕ
ਕਿਸੇ ਵੀ ਗੁੰਮ ਐਕਸੈੱਸ ਦਾ ਪ੍ਰਬੰਧ ਕਰੇ; ਇਹ ਨਮੂਨਾ ਰੋਲ, ਸਰੋਤ ਜਾਂ
ਡਿਪਲੌਇਮੈਂਟਾਂ ਨਹੀਂ ਬਣਾਉਂਦਾ।

ਰਿਪੋਜ਼ਟਰੀ ਦੀ ਅਣਡਿੱਠੀ ਕੀਤੀ ਜਾਣ ਵਾਲੀ `.env`ਵਿੱਚ ਇਹ ਸੈੱਟ ਕਰੋ:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

ਪਹਿਲਾ ਮੁੱਲ ਪ੍ਰਮਾਣੀਕਰਨ ਦੀ ਚੋਣ ਕਰਦਾ ਹੈ। ਦੂਜਾ ਸਰੋਤ ਦਾ ਪਤਾ ਹੈ,
ਪ੍ਰੋਜੈਕਟ ਦਾ ਪਤਾ ਨਹੀਂ। ਤੀਜਾ ਇੱਕ **ਮੌਜੂਦਾ ਡਿਪਲੌਇਮੈਂਟ ਨਾਂ**, ਹੈ, ਜੋ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ
ਕੈਟਾਲਾਗ ਮਾਡਲ ਦੇ ਨਾਂ ਤੋਂ। `AZURE_INFERENCE_CREDENTIAL` Entra ਮੋਡ ਵਿੱਚ ਅਣਡਿੱਠਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।

ਸਥਾਨਕ ਸੈੱਟਅੱਪ ਗਾਈਡ ਵਿੱਚ ਦੱਸਿਆ ਗਿਆ ਵੱਖਰਾ Lesson 06 Python ਵਾਤਾਵਰਣ ਬਣਾਓ
ਅਤੇ ਫਿਰ ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ ਇਹ ਕਮਾਂਡਾਂ ਚਲਾਓ:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

ਨਮੂਨਾ ਵਰਤਦਾ ਹੈ `AzureCliCredential` ਅਤੇ
`https://cognitiveservices.azure.com/.default` ਦਾਇਰੇ ਲਈ ਰੀਫ੍ਰੈਸ਼ ਹੋ ਸਕਣ ਵਾਲਾ ਟੋਕਨ ਪ੍ਰਦਾਤਾ। ਇਹ ਇੱਕ ਬਿਲਯੋਗ
ਸੀਮਿਤ ਆਉਟਪੁੱਟ ਬਜਟ ਵਾਲੀ Responses ਬੇਨਤੀ ਕਰਦਾ ਹੈ। ਮੌਜੂਦਾ ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਕੁੰਜੀ ਸੈੱਟਅੱਪ ਵਰਤਦੇ ਸਮੇਂ ਕੁੰਜੀ-ਅਧਾਰਿਤ ਡਿਫਾਲਟ ਹੀ ਰੱਖੋ।
ਅਵੈਧ ਪ੍ਰਮਾਣੀਕਰਨ ਚੋਣਾਂ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਅਸਫਲ ਹੁੰਦੀਆਂ ਹਨ, ਕਿਸੇ ਹੋਰ ਪਛਾਣ 'ਤੇ ਵਾਪਸ ਨਹੀਂ ਜਾਂਦੀਆਂ।
ਪਾਠ 17: ਬਿਨਾਂ-ਕੁੰਜੀ ਏਜੰਟ ਸੈੱਟਅੱਪ

### ਪਾਠ 17

[ਵਰਤਦਾ ਹੈ](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ਪ੍ਰੋਜੈਕਟ **ਐਂਡਪੌਇੰਟ
ਉੱਪਰ ਦਿੱਤੇ ਸਰੋਤ ਦੇ ਬੇਸ URL ਦੀ ਬਜਾਏ। ਇਸ ਲਈ Python 3.12+**, ਜਾਂ .NET 8 (SDK
, ਇੱਕ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਅਤੇ)Foundry User **ਰੋਲ ਵਾਲੀ Entra ਪਛਾਣ ਲੋੜੀਂਦੀ ਹੈ** ਪਹਿਲਾਂ ਵਾਲੇ
(Azure AI User **ਦੀ ਥਾਂ**) ਢੁੱਕਵੇਂ ਦਾਇਰੇ 'ਤੇ। ਸਰੋਤ
ਡਿਪਲੌਇਮੈਂਟ ਬਣਾਉਣ ਲਈ ਵਾਧੂ ਇਜਾਜ਼ਤਾਂ ਚਾਹੀਦੀਆਂ ਹਨ।/ਪਾਲਣਾ ਕਰੋ
Foundry ਸਰੋਤ ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ ਗਾਈਡ [।](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

ਚਲਾਓ `az login`, ਆਪਣੀ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਚੁਣੋ, ਫਿਰ Lesson 17 ਦਾ
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ਕਾਪੀ ਕਰੋ `.env` ਉਸ ਪਾਠ ਦੀ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Agent Framework ਨੂੰ ਪੂਰੇ ਕੋਰਸ ਦੇ ਵਾਤਾਵਰਣ ਵਿੱਚ ਜੋੜਨ ਦੀ ਬਜਾਏ ਪਾਠ ਦੀਆਂ ਨਿਰਧਾਰਤ ਲੋੜਾਂ ਇੰਸਟਾਲ ਕਰੋ। ਉਦਾਹਰਨਾਂ ਵਰਤਦੀਆਂ ਹਨ
Python ਵਿੱਚ ਅਤੇ `AzureCliCredential` .NET ਵਿੱਚ। ਡਿਪਲੌਇ ਕੀਤੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ, ਪ੍ਰਬੰਧਿਤ
`DefaultAzureCredential` ਪਛਾਣ ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਕੌਂਫਿਗਰ ਕਰੋ। ਕਿਸੇ ਮਾਡਲ API ਕੁੰਜੀ ਜਾਂ GitHub ਪ੍ਰਮਾਣ-ਪੱਤਰ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।
ਆਫ਼ਲਾਈਨ

## ਸਥਾਨਕ ਪ੍ਰਦਾਤਾ / ਡਿਵਾਈਸ 'ਤੇ ਅਨੁਮਾਨ ਲਗਾਉਣ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਮਾਡਲ ਪ੍ਰੌਂਪਟ ਨੂੰ ਕਲਾਉਡ ਸਰੋਤ ਨੂੰ ਭੇਜਣ ਦੀ ਬਜਾਏ ਤੁਹਾਡੇ ਕੰਪਿਊਟਰ 'ਤੇ

ਪ੍ਰੋਸੈਸ ਕਰਦਾ ਹੈ। ਇਹ ਛੋਟੇ
ਭਾਸ਼ਾ ਮਾਡਲਾਂ ਨੂੰ ਅਜ਼ਮਾਉਣ ਲਈ ਲਾਭਦਾਇਕ ਹੋ ਸਕਦਾ ਹੈ, ਪਰ ਸਥਾਨਕ ਰਨਟਾਈਮ ਇੰਸਟਾਲ ਕਰਨ ਨਾਲ ਕੋਰਸ ਦੀ ਹਰ
ਅਸਾਈਨਮੈਂਟ ਉਸ ਦੇ ਅਨੁਕੂਲ ਨਹੀਂ ਹੋ ਜਾਂਦੀ।
ਸ਼ੁਰੂ ਕਰੋ

Lesson 19 ਦੇ ਟੈਕਸਟ ਡਾਇਗਨੌਸਟਿਕ [ਨਾਲ](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
ਆਪਣੀ ਮੂਲ ਮਸ਼ੀਨ 'ਤੇ। Foundry Local ਨੂੰ ਮਾਡਲ ਅਤੇ ਐਗਜ਼ਿਕਿਊਸ਼ਨ-ਪ੍ਰਦਾਤਾ ਡਾਊਨਲੋਡ ਕਰਨ ਲਈ ਸ਼ੁਰੂ ਵਿੱਚ ਇੰਟਰਨੈੱਟ ਐਕਸੈੱਸ ਚਾਹੀਦਾ ਹੈ। ਇਸ ਦਾ
CLI [ਅਤੇ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
REST API [ਹਾਲੇ ਵੀ ਪ੍ਰੀਵਿਊ ਵਿੱਚ ਹਨ; ਛੇ ਮਹੀਨਿਆਂ ਦੀ ਸਹਾਇਤਾ ਮਿਆਦ ਤੈਅ ਨਹੀਂ ਕੀਤੀ ਗਈ।](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
ਕੋਰਸ ਦਾ ਉਦੇਸ਼

| ਇਸ ਸਮੀਖਿਆ ਵਿੱਚ Foundry Local ਦੀ ਸਥਿਤੀ | ਮੁੱਢਲਾ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਅਤੇ ਇੱਕ ਸਧਾਰਨ ਪ੍ਰੌਂਪਟ |
| --- | --- |
| ਕੈਸ਼ ਕੀਤੇ Phi ਟੈਕਸਟ ਡਾਇਗਨੌਸਟਿਕ ਨੇ CLI ਅਤੇ OpenAI Chat Completions ਰਾਹੀਂ ਸਫਲਤਾ ਨਾਲ ਕੰਮ ਕੀਤਾ; ਇਹ ਸਿਰਫ਼ ਵਿਕਲਪੀ ਪ੍ਰੀਵਿਊ ਰਾਹ ਹੈ। | ਪਾਠ 04 |
| ਵਿੱਚ ਤਾਪਮਾਨ ਦੀ ਤੁਲਨਾ/06 | ਇੱਕੋ ਸਥਾਨਕ ਜਵਾਬ ਨਾ ਤਾਂ ਤੁਲਨਾਤਮਕ ਅਭਿਆਸ ਹੈ ਅਤੇ ਨਾ ਹੀ ਮਾਡਲ-ਗੁਣਵੱਤਾ ਦੀ ਪੁਸ਼ਟੀ। ਕਲਾਉਡ GPT-6 ਸੈਂਪਲਿੰਗ ਰਾਹ ਵੱਖਰਾ ਹੈ। |
| ਪਾਠ 07/08/15/20 | ਵਿੱਚ ਐਮਬੈਡਿੰਗਾਂ ਅਤੇ RAG |
| ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਪ੍ਰਮਾਣਿਤ ਨਹੀਂ। ਅਸਲ ਐਮਬੈਡਿੰਗ ਮਾਡਲ ਜਾਂਚੋ ਅਤੇ ਸਾਰੇ ਸੰਭਾਲੇ ਵੈਕਟਰ ਮੁੜ ਬਣਾਓ; ਸਿਰਫ਼ ਟੈਕਸਟ-ਜਨਰੇਸ਼ਨ ਦਾ ਸਮਰਥਨ ਕਾਫ਼ੀ ਨਹੀਂ ਹੈ।/ਚਿੱਤਰ ਜਨਰੇਸ਼ਨ | ਪਾਠ 09 ਵਿੱਚ ਸੰਪਾਦਨ |
| ਕੋਈ ਸਮਕੱਖ ਸਥਾਨਕ ਚਿੱਤਰ-ਜਨਰੇਸ਼ਨ ਲੈਬ ਪ੍ਰਮਾਣਿਤ ਨਹੀਂ ਹੈ। ਵਿਜ਼ਨ ਮਾਡਲ ਵਿੱਚ ਚਿੱਤਰ ਇਨਪੁੱਟ ਦੇਣਾ, ਚਿੱਤਰ ਆਉਟਪੁੱਟ ਦੇਣ ਦੇ ਬਰਾਬਰ ਨਹੀਂ ਹੈ।/17 | ਪਾਠ 11 `supportsToolCalling` ਵਿੱਚ ਫੰਕਸ਼ਨ ਟੂਲ ਅਤੇ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ `mistral-nemo-12b-instruct-generic-cpu:1` ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਪ੍ਰਮਾਣਿਤ ਨਹੀਂ। ਕੈਟਾਲਾਗ ਦਾ |
| ਫਲੈਗ ਇਹ ਸਾਬਤ ਨਹੀਂ ਕਰਦਾ ਕਿ ਟੂਲ ਕਾਲਾਂ ਕੰਮ ਕਰਦੀਆਂ ਹਨ। ਇਸ ਸਮੀਖਿਆ ਵਿੱਚ, | ਵਿੱਚ ਉਹ ਫਲੈਗ ਸੀ, ਪਰ ਬੇਨਤੀ ਵਿੱਚ ਫੰਕਸ਼ਨ ਟੂਲ ਦੇਣ 'ਤੇ Foundry Local ਨੇ ਸਰਵਰ ਗਲਤੀ ਦਿੱਤੀ। ਕੋਈ ਸਥਾਨਕ ਟੂਲ ਲੂਪ, ਹੋਸਟ ਕੀਤੀ ਸੇਵਾ ਜਾਂ ਸਥਿਤੀ-ਪ੍ਰਬੰਧਨ ਜਾਂਚ ਸਫਲ ਨਹੀਂ ਹੋਈ। |
| ਪਾਠ 18 ਵਿੱਚ SFT | ਸਥਾਨਕ ਟੈਕਸਟ ਡਾਇਗਨੌਸਟਿਕ ਵਿੱਚ ਸ਼ਾਮਲ ਨਹੀਂ ਹੈ; ਟ੍ਰੇਨਿੰਗ ਦੀ ਥਾਂ ਅਨੁਮਾਨ ਲਗਾਉਣ ਦੀ ਪ੍ਰਕਿਰਿਆ ਨਾ ਵਰਤੋ। `mistral-nemo-12b-instruct-generic-cpu:1` ਪਾਠ 20 ਵਿੱਚ Mistral ਜਨਰੇਸ਼ਨ (ਡਾਊਨਲੋਡ ਕੀਤੇ) ਰੂਪਾਂਤਰ ਨੇ/ਲਗਭਗ 7 GB |
| ਇੱਕ ਛੋਟੇ ਪ੍ਰੌਂਪਟ ਅਤੇ ਇੱਕ ਸਪੈਨਿਸ਼ ਅਨੁਵਾਦ ਦਾ ਜਵਾਬ ਦਿੱਤਾ। ਇਸ ਦੀ ਫੰਕਸ਼ਨ-ਟੂਲ ਬੇਨਤੀ ਅਸਫਲ ਰਹੀ। ਇਹ ਜਾਂਚਾਂ Large/Small ਤੁਲਨਾ ਜਾਂ RAG ਅਭਿਆਸ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰ ਸਕਦੀਆਂ। | Meta ਟੂਲ/ਪਾਠ 21 ਵਿੱਚ ਵਿਜ਼ਨ |

[ਜਾਂਚੇ ਗਏ ਸਥਾਨਕ ਕੈਟਾਲਾਗ ਵਿੱਚ ਕੋਈ Meta](https://ollama.com/?WT.mc_id=academic-105485-koreyst) Llama ਐਂਟਰੀ ਨਹੀਂ ਮਿਲੀ। Foundry Local ਦਾ ਕੋਈ ਬਦਲ ਦਾਅਵਾ ਨਹੀਂ ਕੀਤਾ ਜਾ ਰਿਹਾ।
Ollama
ਇੱਕ ਵੱਖਰਾ ਸਥਾਨਕ ਰਨਟਾਈਮ ਹੈ, ਜਿਸ ਬਾਰੇ ਪਾਠ 19 ਵਿੱਚ ਚਰਚਾ ਕੀਤੀ ਗਈ ਹੈ। ਇਸ ਦੇ ਮਾਡਲ ਸਮਰਥਨ ਅਤੇ ਜੀਵਨ-ਚੱਕਰ ਦੀਆਂ ਆਪਣੀਆਂ ਜਾਂਚਾਂ ਲੋੜੀਂਦੀਆਂ ਹਨ; ਰੋਕੇ ਗਏ Foundry ਲੈਬਾਂ ਲਈ ਇਹ ਆਪਣੇ ਆਪ ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਬਦਲ ਨਹੀਂ ਹੈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->