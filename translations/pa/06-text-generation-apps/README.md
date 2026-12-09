# ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣਾ

[![ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣਾ](../../../translated_images/pa/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(ਇਸ ਪਾਠ ਦੀ ਵੀਡੀਓ ਦੇਖਣ ਲਈ ਉੱਪਰ ਦਿੱਤੀ ਤਸਵੀਰ 'ਤੇ ਕਲਿੱਕ ਕਰੋ)_

ਇਸ ਪਾਠਕ੍ਰਮ ਵਿੱਚ ਤੁਸੀਂ ਹੁਣ ਤੱਕ ਦੇਖਿਆ ਹੈ ਕਿ ਪ੍ਰੌਮਪਟ ਵਰਗੀਆਂ ਬੁਨਿਆਦੀ ਧਾਰਨਾਵਾਂ ਅਤੇ ਇੱਥੋਂ ਤੱਕ ਕਿ "ਪ੍ਰੌਮਪਟ ਇੰਜੀਨੀਅਰਿੰਗ" ਨਾਮ ਦਾ ਪੂਰਾ ਵਿਸ਼ਾ ਵੀ ਹੈ। ChatGPT, Office 365, Microsoft Power Platform ਅਤੇ ਹੋਰ ਕਈ ਟੂਲ ਤੁਹਾਨੂੰ ਕੰਮ ਪੂਰੇ ਕਰਨ ਲਈ ਪ੍ਰੌਮਪਟ ਵਰਤਣ ਦੀ ਸਹੂਲਤ ਦਿੰਦੇ ਹਨ।

ਕਿਸੇ ਐਪ ਵਿੱਚ ਅਜਿਹਾ ਅਨੁਭਵ ਜੋੜਨ ਲਈ ਤੁਹਾਨੂੰ ਪ੍ਰੌਮਪਟ ਅਤੇ ਕੰਪਲੀਸ਼ਨ ਵਰਗੀਆਂ ਧਾਰਨਾਵਾਂ ਸਮਝਣ ਅਤੇ ਕੰਮ ਕਰਨ ਲਈ ਇੱਕ ਲਾਇਬ੍ਰੇਰੀ ਚੁਣਨ ਦੀ ਲੋੜ ਹੈ। ਇਸ ਅਧਿਆਇ ਵਿੱਚ ਤੁਸੀਂ ਇਹੀ ਸਿੱਖੋਗੇ।

## ਜਾਣ-ਪਛਾਣ

ਇਸ ਅਧਿਆਇ ਵਿੱਚ ਤੁਸੀਂ:

- openai ਲਾਇਬ੍ਰੇਰੀ ਅਤੇ ਇਸ ਦੀਆਂ ਬੁਨਿਆਦੀ ਧਾਰਨਾਵਾਂ ਬਾਰੇ ਸਿੱਖੋਗੇ।
- openai ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਇੱਕ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਬਣਾਓਗੇ।
- ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਬਣਾਉਣ ਲਈ ਪ੍ਰੌਮਪਟ, ਟੈਂਪਰੇਚਰ ਅਤੇ ਟੋਕਨ ਵਰਗੀਆਂ ਧਾਰਨਾਵਾਂ ਦੀ ਵਰਤੋਂ ਸਮਝੋਗੇ।

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ ਤੁਸੀਂ:

- ਸਮਝਾ ਸਕੋਗੇ ਕਿ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਕੀ ਹੁੰਦੀ ਹੈ।
- openai ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਬਣਾ ਸਕੋਗੇ।
- ਵੱਖ-ਵੱਖ ਨਤੀਜਿਆਂ ਲਈ ਆਪਣੀ ਐਪ ਨੂੰ ਵੱਧ ਜਾਂ ਘੱਟ ਟੋਕਨ ਵਰਤਣ ਵਾਸਤੇ ਸੰਰਚਿਤ ਕਰ ਸਕੋਗੇ ਅਤੇ ਟੈਂਪਰੇਚਰ ਵੀ ਬਦਲ ਸਕੋਗੇ।

## ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਕੀ ਹੈ?

ਆਮ ਤੌਰ 'ਤੇ ਜਦੋਂ ਤੁਸੀਂ ਕੋਈ ਐਪ ਬਣਾਉਂਦੇ ਹੋ, ਤਾਂ ਉਸ ਵਿੱਚ ਹੇਠਾਂ ਦਿੱਤਿਆਂ ਵਰਗਾ ਕੋਈ ਇੰਟਰਫੇਸ ਹੁੰਦਾ ਹੈ:

- ਕਮਾਂਡ-ਆਧਾਰਿਤ। ਕੰਸੋਲ ਐਪਾਂ ਅਜਿਹੀਆਂ ਆਮ ਐਪਾਂ ਹਨ ਜਿੱਥੇ ਤੁਸੀਂ ਕਮਾਂਡ ਟਾਈਪ ਕਰਦੇ ਹੋ ਅਤੇ ਉਹ ਕੰਮ ਪੂਰਾ ਕਰਦੀਆਂ ਹਨ। ਉਦਾਹਰਨ ਲਈ, `git` ਇੱਕ ਕਮਾਂਡ-ਆਧਾਰਿਤ ਐਪ ਹੈ।
- ਯੂਜ਼ਰ ਇੰਟਰਫੇਸ (UI)। ਕੁਝ ਐਪਾਂ ਵਿੱਚ ਗ੍ਰਾਫਿਕਲ ਯੂਜ਼ਰ ਇੰਟਰਫੇਸ ਹੁੰਦੇ ਹਨ (GUIs) ਜਿੱਥੇ ਤੁਸੀਂ ਬਟਨਾਂ 'ਤੇ ਕਲਿੱਕ ਕਰਦੇ ਹੋ, ਟੈਕਸਟ ਦਰਜ ਕਰਦੇ ਹੋ, ਵਿਕਲਪ ਚੁਣਦੇ ਹੋ ਅਤੇ ਹੋਰ ਕੰਮ ਕਰਦੇ ਹੋ।

### ਕੰਸੋਲ ਅਤੇ UI ਐਪਾਂ ਸੀਮਤ ਹੁੰਦੀਆਂ ਹਨ

ਇਸ ਦੀ ਤੁਲਨਾ ਉਸ ਕਮਾਂਡ-ਆਧਾਰਿਤ ਐਪ ਨਾਲ ਕਰੋ ਜਿੱਥੇ ਤੁਸੀਂ ਕਮਾਂਡ ਟਾਈਪ ਕਰਦੇ ਹੋ:

- **ਇਹ ਸੀਮਤ ਹੈ**. ਤੁਸੀਂ ਕੋਈ ਵੀ ਕਮਾਂਡ ਟਾਈਪ ਨਹੀਂ ਕਰ ਸਕਦੇ, ਸਿਰਫ਼ ਉਹੀ ਜੋ ਐਪ ਸਮਰਥਿਤ ਕਰਦੀ ਹੈ।
- **ਭਾਸ਼ਾ-ਵਿਸ਼ੇਸ਼**. ਕੁਝ ਐਪਾਂ ਕਈ ਭਾਸ਼ਾਵਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦੀਆਂ ਹਨ, ਪਰ ਮੂਲ ਰੂਪ ਵਿੱਚ ਐਪ ਕਿਸੇ ਖਾਸ ਭਾਸ਼ਾ ਲਈ ਬਣਾਈ ਜਾਂਦੀ ਹੈ, ਭਾਵੇਂ ਤੁਸੀਂ ਹੋਰ ਭਾਸ਼ਾਵਾਂ ਦਾ ਸਮਰਥਨ ਜੋੜ ਸਕਦੇ ਹੋ।

### ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪਾਂ ਦੇ ਫਾਇਦੇ

ਤਾਂ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਕਿਵੇਂ ਵੱਖਰੀ ਹੈ?

ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਵਿੱਚ ਤੁਹਾਡੇ ਕੋਲ ਵਧੇਰੇ ਲਚਕ ਹੁੰਦੀ ਹੈ; ਤੁਸੀਂ ਕਮਾਂਡਾਂ ਦੇ ਕਿਸੇ ਸਮੂਹ ਜਾਂ ਕਿਸੇ ਖਾਸ ਇਨਪੁਟ ਭਾਸ਼ਾ ਤੱਕ ਸੀਮਤ ਨਹੀਂ ਹੁੰਦੇ। ਇਸ ਦੀ ਬਜਾਏ, ਤੁਸੀਂ ਐਪ ਨਾਲ ਗੱਲਬਾਤ ਕਰਨ ਲਈ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਵਰਤ ਸਕਦੇ ਹੋ। ਇੱਕ ਹੋਰ ਫਾਇਦਾ ਇਹ ਹੈ ਕਿ ਤੁਸੀਂ ਅਜਿਹੇ ਡਾਟਾ ਸਰੋਤ ਨਾਲ ਗੱਲਬਾਤ ਕਰ ਰਹੇ ਹੁੰਦੇ ਹੋ ਜਿਸ ਨੂੰ ਜਾਣਕਾਰੀ ਦੇ ਵਿਸ਼ਾਲ ਭੰਡਾਰ 'ਤੇ ਸਿਖਲਾਈ ਦਿੱਤੀ ਗਈ ਹੈ, ਜਦਕਿ ਰਵਾਇਤੀ ਐਪ ਡਾਟਾਬੇਸ ਵਿੱਚ ਮੌਜੂਦ ਜਾਣਕਾਰੀ ਤੱਕ ਸੀਮਤ ਹੋ ਸਕਦੀ ਹੈ।

### ਮੈਂ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਨਾਲ ਕੀ ਬਣਾ ਸਕਦਾ ਹਾਂ?

ਤੁਸੀਂ ਬਹੁਤ ਸਾਰੀਆਂ ਚੀਜ਼ਾਂ ਬਣਾ ਸਕਦੇ ਹੋ। ਉਦਾਹਰਨ ਲਈ:

- **ਇੱਕ ਚੈਟਬੋਟ**. ਤੁਹਾਡੀ ਕੰਪਨੀ ਅਤੇ ਇਸ ਦੇ ਉਤਪਾਦਾਂ ਵਰਗੇ ਵਿਸ਼ਿਆਂ ਬਾਰੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਚੈਟਬੋਟ ਇੱਕ ਵਧੀਆ ਵਿਕਲਪ ਹੋ ਸਕਦਾ ਹੈ।
- **ਸਹਾਇਕ**. LLMs ਟੈਕਸਟ ਦਾ ਸਾਰ ਬਣਾਉਣ, ਉਸ ਤੋਂ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ, ਰੈਜ਼ਿਊਮੇ ਵਰਗਾ ਟੈਕਸਟ ਬਣਾਉਣ ਅਤੇ ਹੋਰ ਕੰਮਾਂ ਵਿੱਚ ਬਹੁਤ ਵਧੀਆ ਹਨ।
- **ਕੋਡ ਸਹਾਇਕ**. ਤੁਹਾਡੇ ਵਰਤੇ ਜਾਣ ਵਾਲੇ ਭਾਸ਼ਾ ਮਾਡਲ ਦੇ ਆਧਾਰ 'ਤੇ, ਤੁਸੀਂ ਕੋਡ ਲਿਖਣ ਵਿੱਚ ਮਦਦ ਕਰਨ ਵਾਲਾ ਕੋਡ ਸਹਾਇਕ ਬਣਾ ਸਕਦੇ ਹੋ। ਉਦਾਹਰਨ ਲਈ, ਤੁਸੀਂ ਕੋਡ ਲਿਖਣ ਵਿੱਚ ਮਦਦ ਲਈ GitHub Copilot ਦੇ ਨਾਲ-ਨਾਲ ChatGPT ਵਰਗੇ ਉਤਪਾਦ ਵੀ ਵਰਤ ਸਕਦੇ ਹੋ।

## ਮੈਂ ਸ਼ੁਰੂਆਤ ਕਿਵੇਂ ਕਰ ਸਕਦਾ ਹਾਂ?

ਤੁਹਾਨੂੰ LLM ਨਾਲ ਏਕੀਕਰਨ ਕਰਨ ਦਾ ਤਰੀਕਾ ਲੱਭਣਾ ਪਵੇਗਾ, ਜਿਸ ਲਈ ਆਮ ਤੌਰ 'ਤੇ ਹੇਠਾਂ ਦਿੱਤੇ ਦੋ ਤਰੀਕੇ ਹੁੰਦੇ ਹਨ:

- API ਵਰਤੋ। ਇਸ ਵਿੱਚ ਤੁਸੀਂ ਆਪਣੇ ਪ੍ਰੌਮਪਟ ਨਾਲ ਵੈੱਬ ਬੇਨਤੀਆਂ ਬਣਾਉਂਦੇ ਹੋ ਅਤੇ ਜਵਾਬ ਵਿੱਚ ਤਿਆਰ ਕੀਤਾ ਟੈਕਸਟ ਪ੍ਰਾਪਤ ਕਰਦੇ ਹੋ।
- ਲਾਇਬ੍ਰੇਰੀ ਵਰਤੋ। ਲਾਇਬ੍ਰੇਰੀਆਂ API ਕਾਲਾਂ ਨੂੰ ਸਮੇਟਣ ਅਤੇ ਉਹਨਾਂ ਦੀ ਵਰਤੋਂ ਆਸਾਨ ਬਣਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰਦੀਆਂ ਹਨ।

## ਲਾਇਬ੍ਰੇਰੀਆਂ/SDKs

LLMs ਨਾਲ ਕੰਮ ਕਰਨ ਲਈ ਕੁਝ ਮਸ਼ਹੂਰ ਲਾਇਬ੍ਰੇਰੀਆਂ ਹਨ, ਜਿਵੇਂ ਕਿ:

- **openai**, ਇਹ ਲਾਇਬ੍ਰੇਰੀ ਤੁਹਾਡੇ ਮਾਡਲ ਨਾਲ ਜੁੜਨਾ ਅਤੇ ਪ੍ਰੌਮਪਟ ਭੇਜਣਾ ਆਸਾਨ ਬਣਾਉਂਦੀ ਹੈ।

ਫਿਰ ਕੁਝ ਲਾਇਬ੍ਰੇਰੀਆਂ ਉੱਚ ਪੱਧਰ 'ਤੇ ਕੰਮ ਕਰਦੀਆਂ ਹਨ, ਜਿਵੇਂ ਕਿ:

- **Langchain**. Langchain ਮਸ਼ਹੂਰ ਹੈ ਅਤੇ Python ਦਾ ਸਮਰਥਨ ਕਰਦੀ ਹੈ।
- **Semantic Kernel**. Semantic Kernel, Microsoft ਦੀ ਇੱਕ ਲਾਇਬ੍ਰੇਰੀ ਹੈ ਜੋ C#, Python ਅਤੇ Java ਭਾਸ਼ਾਵਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦੀ ਹੈ।

## openai ਦੀ ਵਰਤੋਂ ਨਾਲ ਪਹਿਲੀ ਐਪ

ਆਓ ਦੇਖੀਏ ਕਿ ਅਸੀਂ ਆਪਣੀ ਪਹਿਲੀ ਐਪ ਕਿਵੇਂ ਬਣਾ ਸਕਦੇ ਹਾਂ, ਸਾਨੂੰ ਕਿਹੜੀਆਂ ਲਾਇਬ੍ਰੇਰੀਆਂ ਦੀ ਲੋੜ ਹੈ, ਕਿੰਨਾ ਕੰਮ ਕਰਨਾ ਪਵੇਗਾ ਅਤੇ ਹੋਰ ਕੀ ਲੋੜੀਂਦਾ ਹੈ।

### openai ਇੰਸਟਾਲ ਕਰੋ

OpenAI ਜਾਂ Azure OpenAI ਨਾਲ ਗੱਲਬਾਤ ਕਰਨ ਲਈ ਬਹੁਤ ਸਾਰੀਆਂ ਲਾਇਬ੍ਰੇਰੀਆਂ ਉਪਲਬਧ ਹਨ। C#, Python, JavaScript, Java ਅਤੇ ਹੋਰ ਕਈ ਪ੍ਰੋਗਰਾਮਿੰਗ ਭਾਸ਼ਾਵਾਂ ਵੀ ਵਰਤੀਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ। ਅਸੀਂ `openai` Python ਲਾਇਬ੍ਰੇਰੀ ਵਰਤਣ ਦੀ ਚੋਣ ਕੀਤੀ ਹੈ, ਇਸ ਲਈ ਅਸੀਂ `pip` ਨਾਲ ਇਸ ਨੂੰ ਇੰਸਟਾਲ ਕਰਾਂਗੇ।

```bash
pip install openai
```

### ਇੱਕ ਰਿਸੋਰਸ ਬਣਾਓ

ਤੁਹਾਨੂੰ ਹੇਠਾਂ ਦਿੱਤੇ ਕਦਮ ਪੂਰੇ ਕਰਨੇ ਪੈਣਗੇ:

- Azure 'ਤੇ ਇੱਕ ਖਾਤਾ ਬਣਾਓ [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI ਤੱਕ ਪਹੁੰਚ ਪ੍ਰਾਪਤ ਕਰੋ। ਇੱਥੇ ਜਾਓ [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ਅਤੇ ਪਹੁੰਚ ਲਈ ਬੇਨਤੀ ਕਰੋ।

  > [!NOTE]
  > ਇਹ ਲਿਖਣ ਸਮੇਂ, ਤੁਹਾਨੂੰ Azure OpenAI ਤੱਕ ਪਹੁੰਚ ਲਈ ਅਰਜ਼ੀ ਦੇਣੀ ਪੈਂਦੀ ਹੈ।

- Python ਇੰਸਟਾਲ ਕਰੋ <https://www.python.org/>
- ਇੱਕ Azure OpenAI Service ਰਿਸੋਰਸ ਬਣਾਇਆ ਹੋਵੇ। ਇਸ ਗਾਈਡ ਵਿੱਚ ਦੇਖੋ ਕਿ ਕਿਵੇਂ [ਇੱਕ ਰਿਸੋਰਸ ਬਣਾਉਣਾ ਹੈ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API ਕੁੰਜੀ ਅਤੇ ਐਂਡਪੁਆਇੰਟ ਲੱਭੋ

ਹੁਣ ਤੁਹਾਨੂੰ ਆਪਣੀ `openai` ਲਾਇਬ੍ਰੇਰੀ ਨੂੰ ਦੱਸਣਾ ਪਵੇਗਾ ਕਿ ਕਿਹੜੀ API ਕੁੰਜੀ ਵਰਤਣੀ ਹੈ। ਆਪਣੀ API ਕੁੰਜੀ ਲੱਭਣ ਲਈ, ਆਪਣੇ Azure OpenAI ਰਿਸੋਰਸ ਦੇ "Keys and Endpoint" ਭਾਗ ਵਿੱਚ ਜਾਓ ਅਤੇ "Key 1" ਦਾ ਮੁੱਲ ਕਾਪੀ ਕਰੋ।

![Azure Portal ਵਿੱਚ Keys and Endpoint ਰਿਸੋਰਸ ਬਲੇਡ](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

ਹੁਣ ਜਦੋਂ ਤੁਸੀਂ ਇਹ ਜਾਣਕਾਰੀ ਕਾਪੀ ਕਰ ਲਈ ਹੈ, ਆਓ ਲਾਇਬ੍ਰੇਰੀਆਂ ਨੂੰ ਇਸ ਦੀ ਵਰਤੋਂ ਕਰਨ ਲਈ ਕਹੀਏ।

> [!NOTE]
> ਆਪਣੀ API ਕੁੰਜੀ ਨੂੰ ਕੋਡ ਤੋਂ ਵੱਖ ਰੱਖਣਾ ਚੰਗਾ ਹੈ। ਤੁਸੀਂ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਵਰਤ ਕੇ ਅਜਿਹਾ ਕਰ ਸਕਦੇ ਹੋ।
>
> - ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ `OPENAI_API_KEY` ਨੂੰ ਆਪਣੀ API ਕੁੰਜੀ ਦੇ ਬਰਾਬਰ ਸੈੱਟ ਕਰੋ।
>   `export OPENAI_API_KEY='sk-...'`

### Azure ਸੰਰਚਨਾ ਸੈੱਟ ਕਰੋ

ਜੇ ਤੁਸੀਂ Azure OpenAI ਵਰਤ ਰਹੇ ਹੋ (ਹੁਣ Microsoft Foundry ਦਾ ਹਿੱਸਾ), ਤਾਂ ਸੰਰਚਨਾ ਇਸ ਤਰ੍ਹਾਂ ਸੈੱਟ ਕਰੋ। ਅਸੀਂ ਮਿਆਰੀ `OpenAI` ਕਲਾਇੰਟ ਨੂੰ Azure OpenAI ਦੇ `/openai/v1/` ਐਂਡਪੁਆਇੰਟ ਵੱਲ ਸੈੱਟ ਕਰਦੇ ਹਾਂ, ਜੋ Responses API ਨਾਲ ਕੰਮ ਕਰਦਾ ਹੈ ਅਤੇ ਇਸ ਨੂੰ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

ਉੱਪਰ ਅਸੀਂ ਹੇਠ ਲਿਖੀਆਂ ਚੀਜ਼ਾਂ ਸੈੱਟ ਕਰ ਰਹੇ ਹਾਂ:

- `api_key`, ਇਹ ਤੁਹਾਡੀ API ਕੁੰਜੀ ਹੈ ਜੋ Azure Portal ਜਾਂ Microsoft Foundry ਪੋਰਟਲ ਵਿੱਚ ਮਿਲਦੀ ਹੈ।
- `base_url`, ਇਹ ਤੁਹਾਡੇ Foundry ਰਿਸੋਰਸ ਦਾ ਐਂਡਪੁਆਇੰਟ ਹੈ ਜਿਸ ਦੇ ਅੰਤ ਵਿੱਚ `/openai/v1/` ਜੋੜਿਆ ਗਿਆ ਹੈ। ਸਥਿਰ v1 ਐਂਡਪੁਆਇੰਟ OpenAI ਅਤੇ Azure OpenAI ਦੋਵਾਂ ਨਾਲ ਕੰਮ ਕਰਦਾ ਹੈ ਅਤੇ ਇਸ ਨੂੰ `api_version` ਦੇ ਪ੍ਰਬੰਧਨ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ।

> [!NOTE] > `os.environ` ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਪੜ੍ਹਦਾ ਹੈ। ਤੁਸੀਂ ਇਸ ਨੂੰ `AZURE_OPENAI_API_KEY` ਅਤੇ `AZURE_OPENAI_ENDPOINT`ਵਰਗੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਪੜ੍ਹਨ ਲਈ ਵਰਤ ਸਕਦੇ ਹੋ। ਇਹਨਾਂ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਨੂੰ ਆਪਣੇ ਟਰਮੀਨਲ ਵਿੱਚ ਜਾਂ ਕਿਸੇ ਲਾਇਬ੍ਰੇਰੀ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਸੈੱਟ ਕਰੋ, ਜਿਵੇਂ ਕਿ `dotenv`.

## ਟੈਕਸਟ ਤਿਆਰ ਕਰੋ

ਟੈਕਸਟ ਤਿਆਰ ਕਰਨ ਲਈ Responses API ਨੂੰ `responses.create` ਮੈਥਡ ਰਾਹੀਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਇੱਥੇ ਇੱਕ ਉਦਾਹਰਨ ਹੈ:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

ਉੱਪਰ ਦਿੱਤੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ ਇੱਕ ਰਿਸਪਾਂਸ ਬਣਾਉਂਦੇ ਹਾਂ ਅਤੇ ਉਸ ਵਿੱਚ ਵਰਤਣ ਲਈ ਮਾਡਲ ਅਤੇ ਪ੍ਰੌਮਪਟ ਦਿੰਦੇ ਹਾਂ। ਫਿਰ ਅਸੀਂ ਤਿਆਰ ਹੋਇਆ ਟੈਕਸਟ ਇਸ ਰਾਹੀਂ ਪ੍ਰਿੰਟ ਕਰਦੇ ਹਾਂ `response.output_text`.

### ਬਹੁ-ਵਾਰੀ ਗੱਲਬਾਤ

Responses API ਇੱਕ ਵਾਰੀ ਟੈਕਸਟ ਬਣਾਉਣ ਅਤੇ ਬਹੁ-ਵਾਰੀ ਚੈਟਬੋਟਾਂ ਦੋਵਾਂ ਲਈ ਢੁਕਵਾਂ ਹੈ - ਗੱਲਬਾਤ ਬਣਾਉਣ ਲਈ ਤੁਸੀਂ ਸੁਨੇਹਿਆਂ ਦੀ ਸੂਚੀ `input` ਵਿੱਚ ਦਿੰਦੇ ਹੋ:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

ਇਸ ਕਾਰਜਸ਼ੀਲਤਾ ਬਾਰੇ ਹੋਰ ਜਾਣਕਾਰੀ ਅਗਲੇ ਅਧਿਆਇ ਵਿੱਚ ਦਿੱਤੀ ਜਾਵੇਗੀ।

## ਅਭਿਆਸ - ਤੁਹਾਡੀ ਪਹਿਲੀ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ

ਹੁਣ ਜਦੋਂ ਅਸੀਂ openai ਸੈੱਟ ਅੱਪ ਅਤੇ ਸੰਰਚਿਤ ਕਰਨਾ ਸਿੱਖ ਲਿਆ ਹੈ, ਤਾਂ ਆਪਣੀ ਪਹਿਲੀ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਬਣਾਉਣ ਦਾ ਸਮਾਂ ਹੈ। ਆਪਣੀ ਐਪ ਬਣਾਉਣ ਲਈ ਇਹ ਕਦਮ ਅਪਣਾਓ:

1. ਇੱਕ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਬਣਾਓ ਅਤੇ openai ਇੰਸਟਾਲ ਕਰੋ:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > ਜੇ ਤੁਸੀਂ Windows ਵਰਤ ਰਹੇ ਹੋ, ਤਾਂ `venv\Scripts\activate` ਦੀ ਬਜਾਏ ਇਹ ਟਾਈਪ ਕਰੋ `source venv/bin/activate`.

   > [!NOTE]
   > ਆਪਣੀ Azure OpenAI ਕੁੰਜੀ ਲੱਭਣ ਲਈ ਇੱਥੇ ਜਾਓ [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) ਅਤੇ ਇਸ ਨੂੰ ਲੱਭੋ `Open AI` ਫਿਰ ਇਸ ਨੂੰ ਚੁਣੋ `Open AI resource` ਅਤੇ ਫਿਰ ਚੁਣੋ `Keys and Endpoint` ਅਤੇ ਕਾਪੀ ਕਰੋ `Key 1` ਦਾ ਮੁੱਲ।

1. ਇੱਕ _app.py_ ਫਾਈਲ ਬਣਾਓ ਅਤੇ ਇਸ ਵਿੱਚ ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਡ ਪਾਓ:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > ਜੇ ਤੁਸੀਂ ਸਿਰਫ਼ OpenAI ਵਰਤ ਰਹੇ ਹੋ (Azure ਨਹੀਂ), ਤਾਂ ਵਰਤੋ `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ਬਿਨਾਂ `base_url`) ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਨਾਮ ਦੀ ਬਜਾਏ ਇਸ ਵਰਗਾ ਮਾਡਲ ਨਾਮ ਦਿਓ `gpt-5-mini` ।

   ਤੁਹਾਨੂੰ ਹੇਠਾਂ ਦਿੱਤੇ ਵਰਗਾ ਨਤੀਜਾ ਦਿਖਾਈ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## ਵੱਖ-ਵੱਖ ਕੰਮਾਂ ਲਈ ਵੱਖ-ਵੱਖ ਕਿਸਮਾਂ ਦੇ ਪ੍ਰੌਮਪਟ

ਹੁਣ ਤੁਸੀਂ ਦੇਖ ਲਿਆ ਹੈ ਕਿ ਪ੍ਰੌਮਪਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਟੈਕਸਟ ਕਿਵੇਂ ਤਿਆਰ ਕਰਨਾ ਹੈ। ਤੁਹਾਡੇ ਕੋਲ ਇੱਕ ਚੱਲਦਾ ਹੋਇਆ ਪ੍ਰੋਗਰਾਮ ਵੀ ਹੈ ਜਿਸ ਨੂੰ ਤੁਸੀਂ ਵੱਖ-ਵੱਖ ਕਿਸਮਾਂ ਦਾ ਟੈਕਸਟ ਤਿਆਰ ਕਰਨ ਲਈ ਸੋਧ ਸਕਦੇ ਹੋ।

ਪ੍ਰੌਮਪਟ ਹਰ ਤਰ੍ਹਾਂ ਦੇ ਕੰਮਾਂ ਲਈ ਵਰਤੇ ਜਾ ਸਕਦੇ ਹਨ। ਉਦਾਹਰਨ ਲਈ:

- **ਕਿਸੇ ਕਿਸਮ ਦਾ ਟੈਕਸਟ ਤਿਆਰ ਕਰੋ**. ਉਦਾਹਰਨ ਲਈ, ਤੁਸੀਂ ਕਵਿਤਾ, ਕੁਇਜ਼ ਲਈ ਸਵਾਲ ਆਦਿ ਤਿਆਰ ਕਰ ਸਕਦੇ ਹੋ।
- **ਜਾਣਕਾਰੀ ਲੱਭੋ**. ਤੁਸੀਂ ਜਾਣਕਾਰੀ ਲੱਭਣ ਲਈ ਪ੍ਰੌਮਪਟ ਵਰਤ ਸਕਦੇ ਹੋ, ਜਿਵੇਂ ਕਿ 'ਵੈੱਬ ਡਿਵੈਲਪਮੈਂਟ ਵਿੱਚ CORS ਦਾ ਕੀ ਮਤਲਬ ਹੈ?'।
- **ਕੋਡ ਤਿਆਰ ਕਰੋ**. ਤੁਸੀਂ ਕੋਡ ਤਿਆਰ ਕਰਨ ਲਈ ਪ੍ਰੌਮਪਟ ਵਰਤ ਸਕਦੇ ਹੋ, ਉਦਾਹਰਨ ਲਈ ਈਮੇਲਾਂ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ ਰੈਗੂਲਰ ਐਕਸਪ੍ਰੈਸ਼ਨ ਬਣਾਉਣਾ ਜਾਂ ਪੂਰਾ ਪ੍ਰੋਗਰਾਮ, ਜਿਵੇਂ ਕਿ ਵੈੱਬ ਐਪ, ਬਣਾਉਣਾ।

## ਇੱਕ ਹੋਰ ਵਿਹਾਰਕ ਵਰਤੋਂ: ਰੈਸਪੀ ਜਨਰੇਟਰ

ਕਲਪਨਾ ਕਰੋ ਕਿ ਤੁਹਾਡੇ ਘਰ ਵਿੱਚ ਸਮੱਗਰੀ ਹੈ ਅਤੇ ਤੁਸੀਂ ਕੁਝ ਪਕਾਉਣਾ ਚਾਹੁੰਦੇ ਹੋ। ਇਸ ਲਈ ਤੁਹਾਨੂੰ ਇੱਕ ਰੈਸਪੀ ਦੀ ਲੋੜ ਹੈ। ਰੈਸਪੀਆਂ ਲੱਭਣ ਲਈ ਤੁਸੀਂ ਸਰਚ ਇੰਜਣ ਜਾਂ LLM ਵਰਤ ਸਕਦੇ ਹੋ।

ਤੁਸੀਂ ਇਸ ਤਰ੍ਹਾਂ ਪ੍ਰੌਮਪਟ ਲਿਖ ਸਕਦੇ ਹੋ:

> "ਮੈਨੂੰ ਹੇਠਾਂ ਦਿੱਤੀ ਸਮੱਗਰੀ ਨਾਲ ਬਣਨ ਵਾਲੇ ਪਕਵਾਨ ਦੀਆਂ 5 ਰੈਸਪੀਆਂ ਦਿਖਾਓ: ਚਿਕਨ, ਆਲੂ ਅਤੇ ਗਾਜਰ। ਹਰ ਰੈਸਪੀ ਲਈ ਵਰਤੀ ਗਈ ਸਾਰੀ ਸਮੱਗਰੀ ਦੀ ਸੂਚੀ ਦਿਓ"

ਉੱਪਰ ਦਿੱਤੇ ਪ੍ਰੌਮਪਟ ਲਈ ਤੁਹਾਨੂੰ ਇਸ ਵਰਗਾ ਜਵਾਬ ਮਿਲ ਸਕਦਾ ਹੈ:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

ਇਹ ਨਤੀਜਾ ਵਧੀਆ ਹੈ, ਮੈਨੂੰ ਪਤਾ ਹੈ ਕਿ ਕੀ ਪਕਾਉਣਾ ਹੈ। ਹੁਣ ਇਹ ਸੁਧਾਰ ਲਾਭਦਾਇਕ ਹੋ ਸਕਦੇ ਹਨ:

- ਉਹ ਸਮੱਗਰੀ ਹਟਾਉਣਾ ਜੋ ਮੈਨੂੰ ਪਸੰਦ ਨਹੀਂ ਹੈ ਜਾਂ ਜਿਸ ਤੋਂ ਮੈਨੂੰ ਐਲਰਜੀ ਹੈ।
- ਜੇ ਮੇਰੇ ਕੋਲ ਘਰ ਵਿੱਚ ਸਾਰੀ ਸਮੱਗਰੀ ਨਹੀਂ ਹੈ, ਤਾਂ ਖਰੀਦਦਾਰੀ ਦੀ ਸੂਚੀ ਬਣਾਉਣਾ।

ਉੱਪਰ ਦਿੱਤੀਆਂ ਸਥਿਤੀਆਂ ਲਈ, ਆਓ ਇੱਕ ਹੋਰ ਪ੍ਰੌਮਪਟ ਜੋੜੀਏ:

> "ਕਿਰਪਾ ਕਰਕੇ ਲਸਣ ਵਾਲੀਆਂ ਰੈਸਪੀਆਂ ਹਟਾਓ ਕਿਉਂਕਿ ਮੈਨੂੰ ਇਸ ਤੋਂ ਐਲਰਜੀ ਹੈ ਅਤੇ ਇਸ ਦੀ ਥਾਂ ਕੁਝ ਹੋਰ ਵਰਤੋ। ਨਾਲ ਹੀ, ਰੈਸਪੀਆਂ ਲਈ ਖਰੀਦਦਾਰੀ ਦੀ ਸੂਚੀ ਬਣਾਓ, ਇਹ ਧਿਆਨ ਵਿੱਚ ਰੱਖਦਿਆਂ ਕਿ ਮੇਰੇ ਘਰ ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ ਚਿਕਨ, ਆਲੂ ਅਤੇ ਗਾਜਰ ਹਨ।"

ਹੁਣ ਤੁਹਾਡੇ ਕੋਲ ਇੱਕ ਨਵਾਂ ਨਤੀਜਾ ਹੈ, ਯਾਨੀ:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

ਇਹ ਤੁਹਾਡੀਆਂ ਪੰਜ ਰੈਸਪੀਆਂ ਹਨ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਲਸਣ ਦਾ ਜ਼ਿਕਰ ਨਹੀਂ ਹੈ, ਅਤੇ ਤੁਹਾਡੇ ਕੋਲ ਘਰ ਵਿੱਚ ਪਹਿਲਾਂ ਤੋਂ ਮੌਜੂਦ ਸਮੱਗਰੀ ਨੂੰ ਧਿਆਨ ਵਿੱਚ ਰੱਖ ਕੇ ਬਣਾਈ ਖਰੀਦਦਾਰੀ ਸੂਚੀ ਵੀ ਹੈ।

## ਅਭਿਆਸ - ਰੈਸਪੀ ਜਨਰੇਟਰ ਬਣਾਓ

ਹੁਣ ਜਦੋਂ ਅਸੀਂ ਇੱਕ ਸਥਿਤੀ ਦੀ ਉਦਾਹਰਨ ਦੇਖ ਲਈ ਹੈ, ਆਓ ਉਸ ਮੁਤਾਬਕ ਕੋਡ ਲਿਖੀਏ। ਇਸ ਲਈ ਇਹ ਕਦਮ ਅਪਣਾਓ:

1. ਮੌਜੂਦਾ _app.py_ ਫਾਈਲ ਨੂੰ ਸ਼ੁਰੂਆਤੀ ਬਿੰਦੂ ਵਜੋਂ ਵਰਤੋ
1. ਇਸ ਵੇਰੀਏਬਲ ਨੂੰ ਲੱਭੋ `prompt` ਅਤੇ ਇਸ ਦਾ ਕੋਡ ਹੇਠਾਂ ਦਿੱਤੇ ਅਨੁਸਾਰ ਬਦਲੋ:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   ਜੇ ਤੁਸੀਂ ਹੁਣ ਕੋਡ ਚਲਾਉਂਦੇ ਹੋ, ਤਾਂ ਤੁਹਾਨੂੰ ਇਸ ਵਰਗਾ ਨਤੀਜਾ ਦਿਖਾਈ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ਨੋਟ: ਤੁਹਾਡਾ LLM ਗੈਰ-ਨਿਰਧਾਰਤ ਹੈ, ਇਸ ਲਈ ਹਰ ਵਾਰ ਪ੍ਰੋਗਰਾਮ ਚਲਾਉਣ 'ਤੇ ਤੁਹਾਨੂੰ ਵੱਖਰੇ ਨਤੀਜੇ ਮਿਲ ਸਕਦੇ ਹਨ।

   ਵਧੀਆ, ਆਓ ਦੇਖੀਏ ਕਿ ਅਸੀਂ ਸੁਧਾਰ ਕਿਵੇਂ ਕਰ ਸਕਦੇ ਹਾਂ। ਇਸ ਲਈ ਅਸੀਂ ਯਕੀਨੀ ਬਣਾਉਣਾ ਚਾਹੁੰਦੇ ਹਾਂ ਕਿ ਕੋਡ ਲਚਕਦਾਰ ਹੋਵੇ, ਤਾਂ ਜੋ ਸਮੱਗਰੀ ਅਤੇ ਰੈਸਪੀਆਂ ਦੀ ਗਿਣਤੀ ਵਿੱਚ ਸੁਧਾਰ ਅਤੇ ਬਦਲਾਅ ਕੀਤੇ ਜਾ ਸਕਣ।

1. ਆਓ ਕੋਡ ਨੂੰ ਹੇਠਾਂ ਦਿੱਤੇ ਤਰੀਕੇ ਨਾਲ ਬਦਲੀਏ:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   ਕੋਡ ਨੂੰ ਜਾਂਚ ਲਈ ਚਲਾਉਣ ਦਾ ਨਤੀਜਾ ਇਸ ਤਰ੍ਹਾਂ ਦਿਖਾਈ ਦੇ ਸਕਦਾ ਹੈ:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### ਫਿਲਟਰ ਅਤੇ ਖਰੀਦਦਾਰੀ ਸੂਚੀ ਜੋੜ ਕੇ ਸੁਧਾਰ ਕਰੋ

ਹੁਣ ਸਾਡੇ ਕੋਲ ਰੈਸਪੀਆਂ ਬਣਾਉਣ ਦੇ ਸਮਰੱਥ ਇੱਕ ਚੱਲਦੀ ਐਪ ਹੈ ਅਤੇ ਇਹ ਲਚਕਦਾਰ ਹੈ ਕਿਉਂਕਿ ਇਹ ਰੈਸਪੀਆਂ ਦੀ ਗਿਣਤੀ ਅਤੇ ਵਰਤੀ ਜਾਣ ਵਾਲੀ ਸਮੱਗਰੀ, ਦੋਵਾਂ ਲਈ ਵਰਤੋਂਕਾਰ ਦੇ ਇਨਪੁਟ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ।

ਇਸ ਨੂੰ ਹੋਰ ਬਿਹਤਰ ਬਣਾਉਣ ਲਈ ਅਸੀਂ ਹੇਠ ਲਿਖੀਆਂ ਚੀਜ਼ਾਂ ਜੋੜਨਾ ਚਾਹੁੰਦੇ ਹਾਂ:

- **ਸਮੱਗਰੀ ਫਿਲਟਰ ਕਰੋ**. ਅਸੀਂ ਉਹ ਸਮੱਗਰੀ ਹਟਾਉਣ ਦੇ ਯੋਗ ਹੋਣਾ ਚਾਹੁੰਦੇ ਹਾਂ ਜੋ ਸਾਨੂੰ ਪਸੰਦ ਨਹੀਂ ਹੈ ਜਾਂ ਜਿਸ ਤੋਂ ਸਾਨੂੰ ਐਲਰਜੀ ਹੈ। ਇਹ ਬਦਲਾਅ ਕਰਨ ਲਈ ਅਸੀਂ ਆਪਣੇ ਮੌਜੂਦਾ ਪ੍ਰੌਮਪਟ ਨੂੰ ਸੋਧ ਕੇ ਇਸ ਦੇ ਅੰਤ ਵਿੱਚ ਫਿਲਟਰ ਦੀ ਸ਼ਰਤ ਇਸ ਤਰ੍ਹਾਂ ਜੋੜ ਸਕਦੇ ਹਾਂ:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  ਉੱਪਰ ਅਸੀਂ `{filter}` ਨੂੰ ਪ੍ਰੌਮਪਟ ਦੇ ਅੰਤ ਵਿੱਚ ਜੋੜਦੇ ਹਾਂ ਅਤੇ ਵਰਤੋਂਕਾਰ ਤੋਂ ਫਿਲਟਰ ਦਾ ਮੁੱਲ ਵੀ ਲੈਂਦੇ ਹਾਂ।

  ਹੁਣ ਪ੍ਰੋਗਰਾਮ ਚਲਾਉਣ ਵੇਲੇ ਇੱਕ ਉਦਾਹਰਨ ਇਨਪੁਟ ਇਸ ਤਰ੍ਹਾਂ ਹੋ ਸਕਦਾ ਹੈ:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  ਜਿਵੇਂ ਤੁਸੀਂ ਦੇਖ ਸਕਦੇ ਹੋ, ਦੁੱਧ ਵਾਲੀਆਂ ਸਾਰੀਆਂ ਰੈਸਪੀਆਂ ਹਟਾ ਦਿੱਤੀਆਂ ਗਈਆਂ ਹਨ। ਪਰ ਜੇ ਤੁਹਾਨੂੰ ਲੈਕਟੋਜ਼ ਅਸਹਿਣਸ਼ੀਲਤਾ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਪਨੀਰ ਵਾਲੀਆਂ ਰੈਸਪੀਆਂ ਵੀ ਹਟਾਉਣਾ ਚਾਹ ਸਕਦੇ ਹੋ, ਇਸ ਲਈ ਸਪੱਸ਼ਟ ਹੋਣ ਦੀ ਲੋੜ ਹੈ।

- **ਖਰੀਦਦਾਰੀ ਦੀ ਸੂਚੀ ਬਣਾਓ**. ਅਸੀਂ ਘਰ ਵਿੱਚ ਪਹਿਲਾਂ ਤੋਂ ਮੌਜੂਦ ਸਮੱਗਰੀ ਨੂੰ ਧਿਆਨ ਵਿੱਚ ਰੱਖਦੇ ਹੋਏ ਖਰੀਦਦਾਰੀ ਦੀ ਸੂਚੀ ਬਣਾਉਣਾ ਚਾਹੁੰਦੇ ਹਾਂ।

  ਇਸ ਕਾਰਜਸ਼ੀਲਤਾ ਲਈ ਅਸੀਂ ਜਾਂ ਤਾਂ ਸਭ ਕੁਝ ਇੱਕ ਪ੍ਰੌਮਪਟ ਵਿੱਚ ਹੱਲ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰ ਸਕਦੇ ਹਾਂ ਜਾਂ ਇਸ ਨੂੰ ਦੋ ਪ੍ਰੌਮਪਟਾਂ ਵਿੱਚ ਵੰਡ ਸਕਦੇ ਹਾਂ। ਆਓ ਦੂਜਾ ਤਰੀਕਾ ਅਜ਼ਮਾਈਏ। ਇੱਥੇ ਅਸੀਂ ਇੱਕ ਹੋਰ ਪ੍ਰੌਮਪਟ ਜੋੜਨ ਦਾ ਸੁਝਾਅ ਦੇ ਰਹੇ ਹਾਂ, ਪਰ ਇਸ ਨੂੰ ਕੰਮ ਕਰਨ ਲਈ ਸਾਨੂੰ ਪਹਿਲੇ ਪ੍ਰੌਮਪਟ ਦਾ ਨਤੀਜਾ ਦੂਜੇ ਪ੍ਰੌਮਪਟ ਵਿੱਚ ਸੰਦਰਭ ਵਜੋਂ ਜੋੜਨਾ ਪਵੇਗਾ।

  ਕੋਡ ਵਿੱਚ ਉਹ ਹਿੱਸਾ ਲੱਭੋ ਜੋ ਪਹਿਲੇ ਪ੍ਰੌਮਪਟ ਦਾ ਨਤੀਜਾ ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ ਅਤੇ ਉਸ ਦੇ ਹੇਠਾਂ ਹੇਠ ਲਿਖਿਆ ਕੋਡ ਜੋੜੋ:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  ਹੇਠ ਲਿਖੀਆਂ ਗੱਲਾਂ ਧਿਆਨ ਵਿੱਚ ਰੱਖੋ:

  1. ਅਸੀਂ ਪਹਿਲੇ ਪ੍ਰੌਮਪਟ ਦਾ ਨਤੀਜਾ ਨਵੇਂ ਪ੍ਰੌਮਪਟ ਵਿੱਚ ਜੋੜ ਕੇ ਇੱਕ ਨਵਾਂ ਪ੍ਰੌਮਪਟ ਬਣਾ ਰਹੇ ਹਾਂ:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. ਅਸੀਂ ਨਵੀਂ ਬੇਨਤੀ ਕਰਦੇ ਹਾਂ, ਪਰ ਪਹਿਲੇ ਪ੍ਰੌਮਪਟ ਵਿੱਚ ਮੰਗੇ ਟੋਕਨਾਂ ਦੀ ਗਿਣਤੀ ਨੂੰ ਵੀ ਧਿਆਨ ਵਿੱਚ ਰੱਖਦੇ ਹਾਂ, ਇਸ ਲਈ ਇਸ ਵਾਰ ਅਸੀਂ ਕਹਿੰਦੇ ਹਾਂ ਕਿ `max_output_tokens` 1200 ਹੈ।

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     ਇਸ ਕੋਡ ਨੂੰ ਚਲਾ ਕੇ ਹੁਣ ਸਾਨੂੰ ਹੇਠਾਂ ਦਿੱਤਾ ਨਤੀਜਾ ਮਿਲਦਾ ਹੈ:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## ਆਪਣੇ ਸੈੱਟਅੱਪ ਵਿੱਚ ਸੁਧਾਰ ਕਰੋ

ਹੁਣ ਤੱਕ ਸਾਡੇ ਕੋਲ ਅਜਿਹਾ ਕੋਡ ਹੈ ਜੋ ਕੰਮ ਕਰਦਾ ਹੈ, ਪਰ ਚੀਜ਼ਾਂ ਨੂੰ ਹੋਰ ਬਿਹਤਰ ਬਣਾਉਣ ਲਈ ਸਾਨੂੰ ਕੁਝ ਤਬਦੀਲੀਆਂ ਕਰਨੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ। ਸਾਨੂੰ ਇਹ ਕੰਮ ਕਰਨੇ ਚਾਹੀਦੇ ਹਨ:

- **ਸੀਕ੍ਰਿਟਾਂ ਨੂੰ ਕੋਡ ਤੋਂ ਵੱਖ ਰੱਖੋ**, ਜਿਵੇਂ ਕਿ API key। ਸੀਕ੍ਰਿਟਾਂ ਕੋਡ ਵਿੱਚ ਨਹੀਂ ਹੋਣੀਆਂ ਚਾਹੀਦੀਆਂ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਕਿਸੇ ਸੁਰੱਖਿਅਤ ਥਾਂ 'ਤੇ ਰੱਖਣਾ ਚਾਹੀਦਾ ਹੈ। ਸੀਕ੍ਰਿਟਾਂ ਨੂੰ ਕੋਡ ਤੋਂ ਵੱਖ ਰੱਖਣ ਲਈ, ਅਸੀਂ ਵਾਤਾਵਰਨ ਵੇਰੀਏਬਲ ਅਤੇ `python-dotenv` ਵਰਗੀਆਂ ਲਾਇਬ੍ਰੇਰੀਆਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਉਹਨਾਂ ਨੂੰ ਇੱਕ ਫ਼ਾਈਲ ਤੋਂ ਲੋਡ ਕਰ ਸਕਦੇ ਹਾਂ। ਕੋਡ ਵਿੱਚ ਇਹ ਇਸ ਤਰ੍ਹਾਂ ਦਿਖਾਈ ਦੇਵੇਗਾ:

  1. ਇੱਕ `.env` ਫ਼ਾਈਲ ਬਣਾਓ ਜਿਸ ਵਿੱਚ ਇਹ ਸਮੱਗਰੀ ਹੋਵੇ:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > ਧਿਆਨ ਦਿਓ, Microsoft Foundry ਵਿੱਚ Azure OpenAI ਲਈ, ਤੁਹਾਨੂੰ ਇਸ ਦੀ ਬਜਾਏ ਹੇਠਾਂ ਦਿੱਤੇ ਵਾਤਾਵਰਨ ਵੇਰੀਏਬਲ ਸੈੱਟ ਕਰਨੇ ਪੈਣਗੇ:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     ਕੋਡ ਵਿੱਚ, ਤੁਸੀਂ ਵਾਤਾਵਰਨ ਵੇਰੀਏਬਲ ਇਸ ਤਰ੍ਹਾਂ ਲੋਡ ਕਰੋਗੇ:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **ਟੋਕਨ ਦੀ ਲੰਬਾਈ ਬਾਰੇ ਇੱਕ ਗੱਲ**. ਸਾਨੂੰ ਵਿਚਾਰ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ ਕਿ ਮਨਚਾਹਾ ਟੈਕਸਟ ਬਣਾਉਣ ਲਈ ਸਾਨੂੰ ਕਿੰਨੇ ਟੋਕਨਾਂ ਦੀ ਲੋੜ ਹੈ। ਟੋਕਨਾਂ ਦੀ ਕੀਮਤ ਹੁੰਦੀ ਹੈ, ਇਸ ਲਈ ਜਿੱਥੇ ਸੰਭਵ ਹੋਵੇ, ਸਾਨੂੰ ਵਰਤੇ ਜਾਣ ਵਾਲੇ ਟੋਕਨਾਂ ਦੀ ਗਿਣਤੀ ਘੱਟ ਰੱਖਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ। ਮਿਸਾਲ ਵਜੋਂ, ਕੀ ਅਸੀਂ ਪ੍ਰੌਂਪਟ ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਲਿਖ ਸਕਦੇ ਹਾਂ ਕਿ ਘੱਟ ਟੋਕਨ ਵਰਤੇ ਜਾਣ?

  ਵਰਤੇ ਜਾਣ ਵਾਲੇ ਟੋਕਨਾਂ ਦੀ ਗਿਣਤੀ ਬਦਲਣ ਲਈ, ਤੁਸੀਂ `max_output_tokens` ਪੈਰਾਮੀਟਰ ਵਰਤ ਸਕਦੇ ਹੋ। ਮਿਸਾਲ ਵਜੋਂ, ਜੇ ਤੁਸੀਂ 100 ਟੋਕਨ ਵਰਤਣਾ ਚਾਹੁੰਦੇ ਹੋ, ਤਾਂ ਤੁਸੀਂ ਇਹ ਕਰੋਗੇ:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **ਟੈਂਪਰੇਚਰ ਨਾਲ ਪ੍ਰਯੋਗ ਕਰਨਾ**. ਟੈਂਪਰੇਚਰ ਬਾਰੇ ਅਸੀਂ ਹੁਣ ਤੱਕ ਗੱਲ ਨਹੀਂ ਕੀਤੀ, ਪਰ ਇਹ ਸਾਡੇ ਪ੍ਰੋਗਰਾਮ ਦੇ ਪ੍ਰਦਰਸ਼ਨ ਨੂੰ ਸਮਝਣ ਲਈ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਸੰਦਰਭ ਹੈ। ਟੈਂਪਰੇਚਰ ਦਾ ਮੁੱਲ ਜਿੰਨਾ ਵੱਧ ਹੋਵੇਗਾ, ਆਉਟਪੁੱਟ ਓਨਾ ਹੀ ਬੇਤਰਤੀਬ ਹੋਵੇਗਾ। ਇਸ ਦੇ ਉਲਟ, ਟੈਂਪਰੇਚਰ ਦਾ ਮੁੱਲ ਜਿੰਨਾ ਘੱਟ ਹੋਵੇਗਾ, ਆਉਟਪੁੱਟ ਓਨਾ ਹੀ ਅਨੁਮਾਨਯੋਗ ਹੋਵੇਗਾ। ਸੋਚੋ ਕਿ ਤੁਸੀਂ ਆਪਣੇ ਆਉਟਪੁੱਟ ਵਿੱਚ ਵੱਖਰਾਪਣ ਚਾਹੁੰਦੇ ਹੋ ਜਾਂ ਨਹੀਂ।

  ਟੈਂਪਰੇਚਰ ਬਦਲਣ ਲਈ, ਤੁਸੀਂ `temperature` ਪੈਰਾਮੀਟਰ ਵਰਤ ਸਕਦੇ ਹੋ। ਮਿਸਾਲ ਵਜੋਂ, ਜੇ ਤੁਸੀਂ 0.5 ਟੈਂਪਰੇਚਰ ਵਰਤਣਾ ਚਾਹੁੰਦੇ ਹੋ, ਤਾਂ ਤੁਸੀਂ ਇਹ ਕਰੋਗੇ:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > ਧਿਆਨ ਦਿਓ, ਮੁੱਲ ਜਿੰਨਾ 1.0 ਦੇ ਨੇੜੇ ਹੋਵੇਗਾ, ਆਉਟਪੁੱਟ ਵਿੱਚ ਓਨਾ ਹੀ ਵੱਧ ਵੱਖਰਾਪਣ ਹੋਵੇਗਾ।

- **ਤਰਕ ਕਰਨ ਵਾਲੇ ਮਾਡਲ `temperature`**. ਇਹ 2026 ਦਾ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਬਦਲਾਅ ਹੈ। Microsoft Foundry ਵਿੱਚ ਮੌਜੂਦਾ, ਬੰਦ ਨਾ ਕੀਤੇ ਗਏ ਮਾਡਲ **ਤਰਕ ਕਰਨ ਵਾਲੇ ਮਾਡਲ** (GPT-5 ਪਰਿਵਾਰ ਅਤੇ o-series) ਹਨ—ਅਤੇ ਇਹ **ਸਮਰਥਨ ਨਹੀਂ ਕਰਦੇ `temperature` ਜਾਂ `top_p`** (ਅਤੇ ਨਾ ਹੀ `max_tokens`; ਇਸ ਦੀ ਬਜਾਏ ਵਰਤੋ `max_output_tokens`)। ਜੇ ਤੁਸੀਂ `temperature` ਨੂੰ `gpt-5-mini` ਭੇਜੋਗੇ, ਤਾਂ ਤੁਹਾਨੂੰ “ਪੈਰਾਮੀਟਰ ਸਮਰਥਿਤ ਨਹੀਂ” ਵਾਲੀ ਗ਼ਲਤੀ ਮਿਲੇਗੀ। ਇਸ ਲਈ, ਉੱਪਰ ਦਿੱਤੀ ਟੈਂਪਰੇਚਰ ਦੀ ਮਿਸਾਲ ਅਜ਼ਮਾਉਣ ਲਈ, ਇਸਨੂੰ ਅਜਿਹੇ ਮਾਡਲ ਵੱਲ ਭੇਜੋ ਜੋ ਹਾਲੇ ਵੀ ਸੈਂਪਲਿੰਗ ਕੰਟਰੋਲਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੋਵੇ—ਮਿਸਾਲ ਵਜੋਂ, ਕੋਈ ਓਪਨ **Llama** ਮਾਡਲ, ਜਿਵੇਂ `Llama-3.3-70B-Instruct` ਤੋਂ [Microsoft Foundry ਮਾਡਲ ਕੈਟਾਲੌਗ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)ਵਾਲਾ, ਜਿਸਨੂੰ Foundry Models / Azure AI Inference ਐਂਡਪੌਇੰਟ (ਦੇ ਉਸੇ ਤਰੀਕੇ ਨਾਲ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ ਜਿਸ ਤਰ੍ਹਾਂ `githubmodels-*` ਨਮੂਨਿਆਂ)ਨੂੰ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। GPT-5 ਵਰਗੇ ਤਰਕ ਕਰਨ ਵਾਲੇ ਮਾਡਲਾਂ ਲਈ, ਤੁਸੀਂ ਆਉਟਪੁੱਟ ਨੂੰ ਵੱਖਰੇ ਤਰੀਕੇ ਨਾਲ ਦਿਸ਼ਾ ਦਿੰਦੇ ਹੋ:
  - **ਪ੍ਰੌਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ** — ਸਪਸ਼ਟ ਹਦਾਇਤਾਂ, ਉਦਾਹਰਨਾਂ ਅਤੇ ਸੰਰਚਿਤ ਆਉਟਪੁੱਟ (ਪਾਠ ਵੇਖੋ [04 - ਪ੍ਰੌਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) ਉਹ ਕੰਮ ਕਰਦੇ ਹਨ ਜੋ ਪਹਿਲਾਂ ਸੈਂਪਲਿੰਗ ਕੰਟਰੋਲ ਕਰਦੇ ਸਨ।
  - **ਤਰਕ ਕੰਟਰੋਲ** — ਤਰਕ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਵਰਗੇ ਪੈਰਾਮੀਟਰ/ਵੇਰਵੇਦਾਰੀ, ਤਰਕ ਦੀ ਡੂੰਘਾਈ ਅਤੇ ਲੇਟੈਂਸੀ ਤੇ ਲਾਗਤ ਵਿਚਕਾਰ ਸੰਤੁਲਨ ਬਣਾਉਂਦੀ ਹੈ।

  ਸੰਖੇਪ ਵਿੱਚ: `temperature`/`top_p` ਕਈ ਮਾਡਲਾਂ ਉੱਤੇ ਹਾਲੇ ਵੀ ਕੰਮ ਕਰਦੇ ਹਨ (Llama, Mistral, Phi ਅਤੇ GPT-4.x ਪਰਿਵਾਰ—ਹਾਲਾਂਕਿ GPT-4.x ਨੂੰ ਬੰਦ ਕੀਤਾ ਜਾ ਰਿਹਾ ਹੈ); ਪਰ ਤਰਕ ਕਰਨ ਵਾਲੇ ਮਾਡਲਾਂ, ਜਿਵੇਂ GPT-5, ਲਈ ਰੁਝਾਨ ਪ੍ਰੌਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ ਅਤੇ ਤਰਕ ਕੰਟਰੋਲਾਂ ਵੱਲ ਹੈ।

## ਅਸਾਈਨਮੈਂਟ

ਇਸ ਅਸਾਈਨਮੈਂਟ ਲਈ, ਤੁਸੀਂ ਚੁਣ ਸਕਦੇ ਹੋ ਕਿ ਕੀ ਬਣਾਉਣਾ ਹੈ।

ਇੱਥੇ ਕੁਝ ਸੁਝਾਅ ਹਨ:

- ਰੇਸਿਪੀ ਜਨਰੇਟਰ ਐਪ ਨੂੰ ਹੋਰ ਬਿਹਤਰ ਬਣਾਉਣ ਲਈ ਇਸ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਕਰੋ। ਟੈਂਪਰੇਚਰ ਦੇ ਮੁੱਲਾਂ ਅਤੇ ਪ੍ਰੌਂਪਟਾਂ ਨਾਲ ਪ੍ਰਯੋਗ ਕਰੋ ਅਤੇ ਦੇਖੋ ਕਿ ਤੁਸੀਂ ਕੀ ਬਣਾ ਸਕਦੇ ਹੋ।
- ਇੱਕ “ਸਟੱਡੀ ਬੱਡੀ” ਬਣਾਓ। ਇਹ ਐਪ ਕਿਸੇ ਵਿਸ਼ੇ ਬਾਰੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦੇ ਸਕੇ, ਮਿਸਾਲ ਵਜੋਂ Python। ਤੁਸੀਂ “Python ਵਿੱਚ ਕੋਈ ਖ਼ਾਸ ਵਿਸ਼ਾ ਕੀ ਹੈ?” ਵਰਗੇ ਪ੍ਰੌਂਪਟ ਦੇ ਸਕਦੇ ਹੋ, ਜਾਂ “ਮੈਨੂੰ ਕਿਸੇ ਖ਼ਾਸ ਵਿਸ਼ੇ ਦਾ ਕੋਡ ਦਿਖਾਓ” ਵਰਗਾ ਪ੍ਰੌਂਪਟ ਦੇ ਸਕਦੇ ਹੋ।
- ਇਤਿਹਾਸ ਬੋਟ—ਇਤਿਹਾਸ ਨੂੰ ਜੀਵੰਤ ਬਣਾਓ। ਬੋਟ ਨੂੰ ਕਿਸੇ ਖ਼ਾਸ ਇਤਿਹਾਸਕ ਪਾਤਰ ਦੀ ਭੂਮਿਕਾ ਨਿਭਾਉਣ ਲਈ ਕਹੋ ਅਤੇ ਉਸ ਦੀ ਜ਼ਿੰਦਗੀ ਤੇ ਸਮੇਂ ਬਾਰੇ ਸਵਾਲ ਪੁੱਛੋ।

## ਹੱਲ

### ਸਟੱਡੀ ਬੱਡੀ

ਹੇਠਾਂ ਇੱਕ ਸ਼ੁਰੂਆਤੀ ਪ੍ਰੌਂਪਟ ਦਿੱਤਾ ਗਿਆ ਹੈ। ਦੇਖੋ ਕਿ ਤੁਸੀਂ ਇਸਨੂੰ ਕਿਵੇਂ ਵਰਤ ਸਕਦੇ ਹੋ ਅਤੇ ਆਪਣੀ ਪਸੰਦ ਮੁਤਾਬਕ ਬਦਲ ਸਕਦੇ ਹੋ।

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### ਇਤਿਹਾਸ ਬੋਟ

ਇੱਥੇ ਕੁਝ ਪ੍ਰੌਂਪਟ ਹਨ ਜੋ ਤੁਸੀਂ ਵਰਤ ਸਕਦੇ ਹੋ:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## ਗਿਆਨ ਦੀ ਜਾਂਚ

ਟੈਂਪਰੇਚਰ ਦੀ ਧਾਰਨਾ ਕੀ ਕਰਦੀ ਹੈ?

1. ਇਹ ਨਿਯੰਤਰਿਤ ਕਰਦੀ ਹੈ ਕਿ ਆਉਟਪੁੱਟ ਕਿੰਨਾ ਬੇਤਰਤੀਬ ਹੁੰਦਾ ਹੈ।
1. ਇਹ ਨਿਯੰਤਰਿਤ ਕਰਦੀ ਹੈ ਕਿ ਜਵਾਬ ਕਿੰਨਾ ਵੱਡਾ ਹੁੰਦਾ ਹੈ।
1. ਇਹ ਨਿਯੰਤਰਿਤ ਕਰਦੀ ਹੈ ਕਿ ਕਿੰਨੇ ਟੋਕਨ ਵਰਤੇ ਜਾਂਦੇ ਹਨ।

## 🚀 ਚੁਣੌਤੀ

ਅਸਾਈਨਮੈਂਟ ਕਰਦੇ ਸਮੇਂ, ਟੈਂਪਰੇਚਰ ਬਦਲ ਕੇ ਦੇਖੋ; ਇਸਨੂੰ 0, 0.5 ਅਤੇ 1 'ਤੇ ਸੈੱਟ ਕਰੋ। ਯਾਦ ਰੱਖੋ ਕਿ 0 'ਤੇ ਸਭ ਤੋਂ ਘੱਟ ਅਤੇ 1 'ਤੇ ਸਭ ਤੋਂ ਵੱਧ ਵੱਖਰਾਪਣ ਹੁੰਦਾ ਹੈ। ਤੁਹਾਡੀ ਐਪ ਲਈ ਕਿਹੜਾ ਮੁੱਲ ਸਭ ਤੋਂ ਵਧੀਆ ਕੰਮ ਕਰਦਾ ਹੈ?

## ਸ਼ਾਨਦਾਰ ਕੰਮ! ਆਪਣੀ ਸਿੱਖਿਆ ਜਾਰੀ ਰੱਖੋ

ਇਹ ਪਾਠ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਸਾਡਾ [Generative AI ਸਿੱਖਣ ਦਾ ਸੰਗ੍ਰਹਿ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ਵੇਖੋ ਅਤੇ Generative AI ਬਾਰੇ ਆਪਣਾ ਗਿਆਨ ਹੋਰ ਵਧਾਓ!

ਪਾਠ 7 'ਤੇ ਜਾਓ, ਜਿੱਥੇ ਅਸੀਂ ਵੇਖਾਂਗੇ ਕਿ ਕਿਵੇਂ [ਚੈਟ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਈਆਂ ਜਾਂਦੀਆਂ ਹਨ](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->