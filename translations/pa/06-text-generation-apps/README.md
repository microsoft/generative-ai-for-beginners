# ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣਾ

[![ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣਾ](../../../translated_images/pa/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(ਇਸ ਪਾਠ ਦਾ ਵੀਡੀਓ ਦੇਖਣ ਲਈ ਉੱਪਰ ਦਿੱਤੀ ਤਸਵੀਰ 'ਤੇ ਕਲਿੱਕ ਕਰੋ)_

ਹੁਣ ਤੱਕ ਤੁਸੀਂ ਇਸ ਪਾਠਕ੍ਰਮ ਰਾਹੀਂ ਦੇਖਿਆ ਹੈ ਕਿ ਪ੍ਰੌਂਪਟ ਵਰਗੇ ਮੁੱਖ ਸੰਕਲਪ ਹਨ ਅਤੇ "ਪ੍ਰੌਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ" ਨਾਂ ਦਾ ਇੱਕ ਪੂਰਾ ਵਿਸ਼ਾ ਵੀ ਹੈ। ChatGPT, Office 365, Microsoft Power Platform ਅਤੇ ਹੋਰ ਕਈ ਸਾਧਨ ਤੁਹਾਨੂੰ ਕੋਈ ਕੰਮ ਕਰਨ ਲਈ ਪ੍ਰੌਂਪਟ ਵਰਤਣ ਦੀ ਸਹੂਲਤ ਦਿੰਦੇ ਹਨ।

ਕਿਸੇ ਐਪ ਵਿੱਚ ਅਜਿਹਾ ਤਜਰਬਾ ਸ਼ਾਮਲ ਕਰਨ ਲਈ, ਤੁਹਾਨੂੰ ਪ੍ਰੌਂਪਟ, ਕੰਪਲੀਸ਼ਨ ਵਰਗੇ ਸੰਕਲਪ ਸਮਝਣੇ ਅਤੇ ਕੰਮ ਕਰਨ ਲਈ ਕੋਈ ਲਾਇਬ੍ਰੇਰੀ ਚੁਣਨੀ ਪਵੇਗੀ। ਇਸੇ ਬਾਰੇ ਤੁਸੀਂ ਇਸ ਅਧਿਆਇ ਵਿੱਚ ਸਿੱਖੋਗੇ।

## ਜਾਣ-ਪਛਾਣ

ਇਸ ਅਧਿਆਇ ਵਿੱਚ, ਤੁਸੀਂ:

- openai ਲਾਇਬ੍ਰੇਰੀ ਅਤੇ ਇਸਦੇ ਮੁੱਖ ਸੰਕਲਪਾਂ ਬਾਰੇ ਸਿੱਖੋਗੇ।
- openai ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਬਣਾਓਗੇ।
- ਸਮਝੋਗੇ ਕਿ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਬਣਾਉਣ ਲਈ ਪ੍ਰੌਂਪਟ, ਤਾਪਮਾਨ ਅਤੇ ਟੋਕਨ ਵਰਗੇ ਸੰਕਲਪਾਂ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰਨੀ ਹੈ।

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- ਸਮਝਾ ਸਕੋਗੇ ਕਿ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਕੀ ਹੁੰਦੀ ਹੈ।
- openai ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਬਣਾਓਗੇ।
- ਵੱਖ-ਵੱਖ ਨਤੀਜੇ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਆਪਣੀ ਐਪ ਨੂੰ ਘੱਟ ਜਾਂ ਵੱਧ ਟੋਕਨ ਵਰਤਣ ਅਤੇ ਤਾਪਮਾਨ ਬਦਲਣ ਲਈ ਕੌਂਫਿਗਰ ਕਰੋਗੇ।

## ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਕੀ ਹੁੰਦੀ ਹੈ?

ਆਮ ਤੌਰ 'ਤੇ ਜਦੋਂ ਤੁਸੀਂ ਕੋਈ ਐਪ ਬਣਾਉਂਦੇ ਹੋ, ਤਾਂ ਉਸਦਾ ਕਿਸੇ ਤਰ੍ਹਾਂ ਦਾ ਇੰਟਰਫੇਸ ਹੁੰਦਾ ਹੈ, ਜਿਵੇਂ ਕਿ ਹੇਠਾਂ ਦਿੱਤਾ ਗਿਆ ਹੈ:

- ਕਮਾਂਡ-ਅਧਾਰਿਤ। ਕੰਸੋਲ ਐਪਾਂ ਆਮ ਐਪਾਂ ਹੁੰਦੀਆਂ ਹਨ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਤੁਸੀਂ ਕੋਈ ਕਮਾਂਡ ਲਿਖਦੇ ਹੋ ਅਤੇ ਇਹ ਕੋਈ ਕੰਮ ਕਰਦੀਆਂ ਹਨ। ਉਦਾਹਰਨ ਲਈ, `git` ਇੱਕ ਕਮਾਂਡ-ਅਧਾਰਿਤ ਐਪ ਹੈ।
- ਯੂਜ਼ਰ ਇੰਟਰਫੇਸ (UI)। ਕੁਝ ਐਪਾਂ ਵਿੱਚ ਗ੍ਰਾਫ਼ਿਕਲ ਯੂਜ਼ਰ ਇੰਟਰਫੇਸ ਹੁੰਦੇ ਹਨ (GUIs) ਜਿੱਥੇ ਤੁਸੀਂ ਬਟਨਾਂ 'ਤੇ ਕਲਿੱਕ ਕਰਦੇ ਹੋ, ਟੈਕਸਟ ਦਾਖ਼ਲ ਕਰਦੇ ਹੋ, ਵਿਕਲਪ ਚੁਣਦੇ ਹੋ ਅਤੇ ਹੋਰ ਕੰਮ ਕਰਦੇ ਹੋ।

### ਕੰਸੋਲ ਅਤੇ UI ਐਪਾਂ ਦੀਆਂ ਸੀਮਾਵਾਂ

ਇਸਦੀ ਤੁਲਨਾ ਉਸ ਕਮਾਂਡ-ਅਧਾਰਿਤ ਐਪ ਨਾਲ ਕਰੋ ਜਿਸ ਵਿੱਚ ਤੁਸੀਂ ਕਮਾਂਡ ਲਿਖਦੇ ਹੋ:

- **ਇਹ ਸੀਮਿਤ ਹੈ**. ਤੁਸੀਂ ਕੋਈ ਵੀ ਕਮਾਂਡ ਨਹੀਂ ਲਿਖ ਸਕਦੇ, ਸਿਰਫ਼ ਉਹੀ ਜੋ ਐਪ ਵੱਲੋਂ ਸਮਰਥਿਤ ਹਨ।
- **ਭਾਸ਼ਾ-ਵਿਸ਼ੇਸ਼**. ਕੁਝ ਐਪਾਂ ਕਈ ਭਾਸ਼ਾਵਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦੀਆਂ ਹਨ, ਪਰ ਮੂਲ ਰੂਪ ਵਿੱਚ ਐਪ ਕਿਸੇ ਖ਼ਾਸ ਭਾਸ਼ਾ ਲਈ ਬਣਾਈ ਜਾਂਦੀ ਹੈ, ਭਾਵੇਂ ਤੁਸੀਂ ਇਸ ਵਿੱਚ ਹੋਰ ਭਾਸ਼ਾਵਾਂ ਦਾ ਸਮਰਥਨ ਜੋੜ ਸਕਦੇ ਹੋ।

### ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪਾਂ ਦੇ ਫ਼ਾਇਦੇ

ਤਾਂ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਇਸ ਤੋਂ ਕਿਵੇਂ ਵੱਖਰੀ ਹੁੰਦੀ ਹੈ?

ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਵਿੱਚ ਤੁਹਾਨੂੰ ਵਧੇਰੇ ਲਚਕ ਮਿਲਦੀ ਹੈ; ਤੁਸੀਂ ਕਮਾਂਡਾਂ ਦੇ ਕਿਸੇ ਨਿਸ਼ਚਿਤ ਸਮੂਹ ਜਾਂ ਖ਼ਾਸ ਇਨਪੁੱਟ ਭਾਸ਼ਾ ਤੱਕ ਸੀਮਿਤ ਨਹੀਂ ਹੁੰਦੇ। ਇਸ ਦੀ ਬਜਾਏ, ਤੁਸੀਂ ਐਪ ਨਾਲ ਗੱਲਬਾਤ ਕਰਨ ਲਈ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਵਰਤ ਸਕਦੇ ਹੋ। ਇੱਕ ਹੋਰ ਫ਼ਾਇਦਾ ਇਹ ਹੈ ਕਿ ਤੁਸੀਂ ਪਹਿਲਾਂ ਤੋਂ ਹੀ ਜਾਣਕਾਰੀ ਦੇ ਵਿਸ਼ਾਲ ਭੰਡਾਰ 'ਤੇ ਸਿਖਲਾਈ ਪ੍ਰਾਪਤ ਡੇਟਾ ਸਰੋਤ ਨਾਲ ਗੱਲਬਾਤ ਕਰ ਰਹੇ ਹੁੰਦੇ ਹੋ, ਜਦਕਿ ਰਵਾਇਤੀ ਐਪ ਵਿੱਚ ਜਾਣਕਾਰੀ ਡੇਟਾਬੇਸ ਵਿੱਚ ਮੌਜੂਦ ਸਮੱਗਰੀ ਤੱਕ ਸੀਮਿਤ ਹੋ ਸਕਦੀ ਹੈ।

### ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਨਾਲ ਮੈਂ ਕੀ ਬਣਾ ਸਕਦਾ ਹਾਂ?

ਤੁਸੀਂ ਬਹੁਤ ਸਾਰੀਆਂ ਚੀਜ਼ਾਂ ਬਣਾ ਸਕਦੇ ਹੋ। ਉਦਾਹਰਨ ਲਈ:

- **ਚੈਟਬੋਟ**. ਤੁਹਾਡੀ ਕੰਪਨੀ ਅਤੇ ਇਸਦੇ ਉਤਪਾਦਾਂ ਵਰਗੇ ਵਿਸ਼ਿਆਂ ਬਾਰੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਚੈਟਬੋਟ ਵਧੀਆ ਚੋਣ ਹੋ ਸਕਦਾ ਹੈ।
- **ਸਹਾਇਕ**. LLM ਟੈਕਸਟ ਦਾ ਸਾਰ ਬਣਾਉਣ, ਟੈਕਸਟ ਤੋਂ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ, ਰੈਜ਼ਿਊਮੇ ਵਰਗਾ ਟੈਕਸਟ ਤਿਆਰ ਕਰਨ ਅਤੇ ਹੋਰ ਕੰਮਾਂ ਲਈ ਬਹੁਤ ਵਧੀਆ ਹਨ।
- **ਕੋਡ ਸਹਾਇਕ**. ਤੁਹਾਡੇ ਵੱਲੋਂ ਵਰਤੇ ਜਾਣ ਵਾਲੇ ਭਾਸ਼ਾ ਮਾਡਲ ਦੇ ਆਧਾਰ 'ਤੇ, ਤੁਸੀਂ ਕੋਡ ਸਹਾਇਕ ਬਣਾ ਸਕਦੇ ਹੋ ਜੋ ਕੋਡ ਲਿਖਣ ਵਿੱਚ ਤੁਹਾਡੀ ਮਦਦ ਕਰਦਾ ਹੈ। ਉਦਾਹਰਨ ਲਈ, ਤੁਸੀਂ ਕੋਡ ਲਿਖਣ ਵਿੱਚ ਮਦਦ ਲਈ GitHub Copilot ਵਰਗੇ ਉਤਪਾਦ ਦੇ ਨਾਲ ChatGPT ਵੀ ਵਰਤ ਸਕਦੇ ਹੋ।

## ਮੈਂ ਸ਼ੁਰੂਆਤ ਕਿਵੇਂ ਕਰਾਂ?

ਤੁਹਾਨੂੰ LLM ਨਾਲ ਜੁੜਨ ਦਾ ਤਰੀਕਾ ਲੱਭਣ ਦੀ ਲੋੜ ਹੈ, ਜਿਸ ਲਈ ਆਮ ਤੌਰ 'ਤੇ ਹੇਠਾਂ ਦਿੱਤੇ ਦੋ ਤਰੀਕਿਆਂ ਵਿੱਚੋਂ ਇੱਕ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ:

- API ਵਰਤੋ। ਇੱਥੇ ਤੁਸੀਂ ਆਪਣੇ ਪ੍ਰੌਂਪਟ ਨਾਲ ਵੈੱਬ ਬੇਨਤੀਆਂ ਤਿਆਰ ਕਰਦੇ ਹੋ ਅਤੇ ਜਵਾਬ ਵਿੱਚ ਤਿਆਰ ਕੀਤਾ ਟੈਕਸਟ ਪ੍ਰਾਪਤ ਕਰਦੇ ਹੋ।
- ਲਾਇਬ੍ਰੇਰੀ ਵਰਤੋ। ਲਾਇਬ੍ਰੇਰੀਆਂ API ਕਾਲਾਂ ਨੂੰ ਸਮੇਟ ਕੇ ਉਹਨਾਂ ਦੀ ਵਰਤੋਂ ਆਸਾਨ ਬਣਾਉਂਦੀਆਂ ਹਨ।

Microsoft Foundry ਲਈ, ਡਿਪਲੌਇ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ [ਪ੍ਰਦਾਤਾ ਅਤੇ ਜੀਵਨ-ਚੱਕਰ ਸੈੱਟਅੱਪ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
ਦੀ ਪਾਲਣਾ ਕਰੋ। [ਇਕੱਲਾ Python ਰੈਸਿਪੀ ਨਮੂਨਾ](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
ਜਾਂ ਤਾਂ ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਸਰੋਤ ਕੁੰਜੀ ਜਾਂ [ਕੁੰਜੀ-ਰਹਿਤ Microsoft Entra ID ਪ੍ਰਮਾਣੀਕਰਨ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ। ਪ੍ਰਮਾਣੀਕਰਨ ਦੀ ਇਹ ਚੋਣ ਸਿਰਫ਼ ਇਸ ਸਕ੍ਰਿਪਟ 'ਤੇ ਲਾਗੂ ਹੁੰਦੀ ਹੈ; ਨੋਟਬੁੱਕਾਂ ਅਤੇ
TypeScript ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚ ਦਿੱਤਾ ਕੁੰਜੀ-ਅਧਾਰਿਤ ਸੈੱਟਅੱਪ ਹੀ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।

## ਲਾਇਬ੍ਰੇਰੀਆਂ/SDK

LLM ਨਾਲ ਕੰਮ ਕਰਨ ਲਈ ਕੁਝ ਜਾਣੀਆਂ-ਪਛਾਣੀਆਂ ਲਾਇਬ੍ਰੇਰੀਆਂ ਹਨ, ਜਿਵੇਂ ਕਿ:

- **openai**, ਇਹ ਲਾਇਬ੍ਰੇਰੀ ਤੁਹਾਡੇ ਮਾਡਲ ਨਾਲ ਜੁੜਨਾ ਅਤੇ ਉਸਨੂੰ ਪ੍ਰੌਂਪਟ ਭੇਜਣਾ ਆਸਾਨ ਬਣਾਉਂਦੀ ਹੈ।

ਇਸ ਤੋਂ ਬਾਅਦ ਉੱਚ ਪੱਧਰ 'ਤੇ ਕੰਮ ਕਰਨ ਵਾਲੀਆਂ ਲਾਇਬ੍ਰੇਰੀਆਂ ਹਨ, ਜਿਵੇਂ ਕਿ:

- **Langchain**. Langchain ਮਸ਼ਹੂਰ ਹੈ ਅਤੇ Python ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ।
- **Semantic Kernel**. Semantic Kernel Microsoft ਦੀ ਇੱਕ ਲਾਇਬ੍ਰੇਰੀ ਹੈ ਜੋ C#, Python ਅਤੇ Java ਭਾਸ਼ਾਵਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦੀ ਹੈ।

## openai ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਪਹਿਲੀ ਐਪ

ਆਓ ਵੇਖੀਏ ਕਿ ਅਸੀਂ ਆਪਣੀ ਪਹਿਲੀ ਐਪ ਕਿਵੇਂ ਬਣਾ ਸਕਦੇ ਹਾਂ, ਸਾਨੂੰ ਕਿਹੜੀਆਂ ਲਾਇਬ੍ਰੇਰੀਆਂ ਦੀ ਲੋੜ ਹੈ, ਕਿੰਨੀ ਮਿਹਨਤ ਲੱਗਦੀ ਹੈ ਅਤੇ ਹੋਰ ਗੱਲਾਂ।

### openai ਇੰਸਟਾਲ ਕਰੋ

OpenAI ਜਾਂ Azure OpenAI ਨਾਲ ਕੰਮ ਕਰਨ ਲਈ ਬਹੁਤ ਸਾਰੀਆਂ ਲਾਇਬ੍ਰੇਰੀਆਂ ਉਪਲਬਧ ਹਨ। C#, Python, JavaScript, Java ਅਤੇ ਹੋਰ ਪ੍ਰੋਗਰਾਮਿੰਗ ਭਾਸ਼ਾਵਾਂ ਦੀ ਵੀ ਵਰਤੋਂ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ। ਅਸੀਂ `openai` Python ਲਾਇਬ੍ਰੇਰੀ ਚੁਣੀ ਹੈ, ਇਸ ਲਈ ਅਸੀਂ ਇਸਨੂੰ ਇੰਸਟਾਲ ਕਰਨ ਲਈ `pip` ਦੀ ਵਰਤੋਂ ਕਰਾਂਗੇ।

```bash
pip install openai
```

### ਇੱਕ ਸਰੋਤ ਬਣਾਓ

ਤੁਹਾਨੂੰ ਹੇਠਾਂ ਦਿੱਤੇ ਕਦਮ ਪੂਰੇ ਕਰਨ ਦੀ ਲੋੜ ਹੈ:

- Azure 'ਤੇ ਖਾਤਾ ਬਣਾਓ [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI ਤੱਕ ਪਹੁੰਚ ਪ੍ਰਾਪਤ ਕਰੋ। ਇੱਥੇ ਜਾਓ [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ਅਤੇ ਪਹੁੰਚ ਲਈ ਬੇਨਤੀ ਕਰੋ।

  > [!NOTE]
  > ਇਹ ਲਿਖੇ ਜਾਣ ਸਮੇਂ, ਤੁਹਾਨੂੰ Azure OpenAI ਤੱਕ ਪਹੁੰਚ ਲਈ ਅਰਜ਼ੀ ਦੇਣੀ ਪੈਂਦੀ ਹੈ।

- Python ਇੰਸਟਾਲ ਕਰੋ <https://www.python.org/>
- Azure OpenAI Service ਸਰੋਤ ਬਣਾਇਆ ਹੋਵੇ। ਸਰੋਤ ਬਣਾਉਣ ਦਾ ਤਰੀਕਾ ਜਾਣਨ ਲਈ ਇਹ ਗਾਈਡ ਵੇਖੋ [ਸਰੋਤ ਬਣਾਓ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API ਕੁੰਜੀ ਅਤੇ ਐਂਡਪੌਇੰਟ ਲੱਭੋ

ਇਸ ਮੌਕੇ 'ਤੇ, ਤੁਹਾਨੂੰ ਆਪਣੀ `openai` ਲਾਇਬ੍ਰੇਰੀ ਨੂੰ ਦੱਸਣਾ ਪਵੇਗਾ ਕਿ ਕਿਹੜੀ API ਕੁੰਜੀ ਵਰਤਣੀ ਹੈ। ਆਪਣੀ API ਕੁੰਜੀ ਲੱਭਣ ਲਈ, ਆਪਣੇ Azure OpenAI ਸਰੋਤ ਦੇ "Keys and Endpoint" ਭਾਗ 'ਤੇ ਜਾਓ ਅਤੇ "Key 1" ਮੁੱਲ ਕਾਪੀ ਕਰੋ।

![Azure Portal ਵਿੱਚ Keys and Endpoint ਸਰੋਤ ਪੈਨ](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

ਹੁਣ ਜਦੋਂ ਤੁਸੀਂ ਇਹ ਜਾਣਕਾਰੀ ਕਾਪੀ ਕਰ ਲਈ ਹੈ, ਆਓ ਲਾਇਬ੍ਰੇਰੀਆਂ ਨੂੰ ਇਸਦੀ ਵਰਤੋਂ ਕਰਨ ਲਈ ਸੈੱਟ ਕਰੀਏ।

> [!NOTE]
> ਆਪਣੀ API ਕੁੰਜੀ ਨੂੰ ਕੋਡ ਤੋਂ ਵੱਖ ਰੱਖਣਾ ਚੰਗਾ ਰਹਿੰਦਾ ਹੈ। ਤੁਸੀਂ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਇਹ ਕਰ ਸਕਦੇ ਹੋ।
>
> - ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਸੈੱਟ ਕਰੋ `OPENAI_API_KEY` ਨੂੰ ਆਪਣੀ API ਕੁੰਜੀ ਦੇ ਮੁੱਲ 'ਤੇ ਸੈੱਟ ਕਰੋ।
>   `export OPENAI_API_KEY='sk-...'`

### Azure ਸੰਰਚਨਾ ਸੈੱਟਅੱਪ

ਜੇਕਰ ਤੁਸੀਂ Azure OpenAI ਵਰਤ ਰਹੇ ਹੋ (ਜੋ ਹੁਣ Microsoft Foundry ਦਾ ਹਿੱਸਾ ਹੈ), ਤਾਂ ਸੰਰਚਨਾ ਸੈੱਟ ਕਰਨ ਦਾ ਤਰੀਕਾ ਇਹ ਹੈ। ਅਸੀਂ ਮਿਆਰੀ `OpenAI` ਕਲਾਇੰਟ ਵਰਤਦੇ ਹਾਂ, ਜੋ Azure OpenAI `/openai/v1/` ਐਂਡਪੌਇੰਟ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦਾ ਹੈ। ਇਹ Responses API ਨਾਲ ਕੰਮ ਕਰਦਾ ਹੈ ਅਤੇ ਇਸਨੂੰ ਕਿਸੇ `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

ਉੱਪਰ ਅਸੀਂ ਹੇਠ ਲਿਖੀਆਂ ਚੀਜ਼ਾਂ ਸੈੱਟ ਕਰ ਰਹੇ ਹਾਂ:

- `api_key`, ਇਹ ਤੁਹਾਡੀ API ਕੁੰਜੀ ਹੈ ਜੋ Azure Portal ਜਾਂ Microsoft Foundry portal ਵਿੱਚ ਮਿਲਦੀ ਹੈ।
- `base_url`, ਇਹ ਤੁਹਾਡੇ Foundry ਸਰੋਤ ਦਾ ਐਂਡਪੌਇੰਟ ਹੈ, ਜਿਸਦੇ ਅੰਤ ਵਿੱਚ `/openai/v1/` ਜੋੜਿਆ ਗਿਆ ਹੈ। ਸਥਿਰ v1 ਐਂਡਪੌਇੰਟ OpenAI ਅਤੇ Azure OpenAI ਦੋਵਾਂ ਨਾਲ ਕੰਮ ਕਰਦਾ ਹੈ ਅਤੇ ਇਸਨੂੰ ਕਿਸੇ `api_version` ਪ੍ਰਬੰਧਨ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ।

> [!NOTE] > `os.environ` ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਪੜ੍ਹਦਾ ਹੈ। ਤੁਸੀਂ ਇਸਦੀ ਵਰਤੋਂ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਪੜ੍ਹਨ ਲਈ ਕਰ ਸਕਦੇ ਹੋ, ਜਿਵੇਂ `AZURE_OPENAI_API_KEY` ਅਤੇ `AZURE_OPENAI_ENDPOINT`. ਇਹ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਆਪਣੇ ਟਰਮੀਨਲ ਵਿੱਚ ਜਾਂ ਕਿਸੇ ਲਾਇਬ੍ਰੇਰੀ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਸੈੱਟ ਕਰੋ, ਜਿਵੇਂ `dotenv`.

## ਟੈਕਸਟ ਤਿਆਰ ਕਰੋ

ਟੈਕਸਟ ਤਿਆਰ ਕਰਨ ਲਈ Responses API ਦੀ ਵਰਤੋਂ ਇਸ ਰਾਹੀਂ ਕਰੋ `responses.create` ਵਿਧੀ। ਇੱਥੇ ਇੱਕ ਉਦਾਹਰਨ ਹੈ:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

ਉਪਰੋਕਤ ਕੋਡ ਵਿੱਚ, ਅਸੀਂ ਇੱਕ ਜਵਾਬ ਬਣਾਉਂਦੇ ਹਾਂ ਅਤੇ ਉਸ ਮਾਡਲ ਨੂੰ ਦਿੰਦੇ ਹਾਂ ਜਿਸਦੀ ਅਸੀਂ ਵਰਤੋਂ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹਾਂ, ਨਾਲ ਹੀ ਪ੍ਰੌਂਪਟ ਵੀ ਦਿੰਦੇ ਹਾਂ। ਫਿਰ ਅਸੀਂ ਤਿਆਰ ਕੀਤਾ ਟੈਕਸਟ ਇਸ ਰਾਹੀਂ ਪ੍ਰਿੰਟ ਕਰਦੇ ਹਾਂ `response.output_text`.

### ਕਈ-ਵਾਰੀ ਦੀਆਂ ਗੱਲਬਾਤਾਂ

Responses API ਇੱਕ ਵਾਰੀ ਦੇ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਅਤੇ ਕਈ-ਵਾਰੀ ਵਾਲੇ ਚੈਟਬੋਟਾਂ, ਦੋਵਾਂ ਲਈ ਢੁੱਕਵੀਂ ਹੈ—ਤੁਸੀਂ ਗੱਲਬਾਤ ਬਣਾਉਣ ਲਈ ਸੁਨੇਹਿਆਂ ਦੀ ਇੱਕ ਸੂਚੀ ਦਿੰਦੇ ਹੋ `input` ਵਿੱਚ:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

ਇਸ ਕਾਰਜ-ਸਮਰੱਥਾ ਬਾਰੇ ਹੋਰ ਜਾਣਕਾਰੀ ਆਉਣ ਵਾਲੇ ਅਧਿਆਇ ਵਿੱਚ ਦਿੱਤੀ ਜਾਵੇਗੀ।

## ਅਭਿਆਸ - ਆਪਣੀ ਪਹਿਲੀ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ

ਹੁਣ ਜਦੋਂ ਅਸੀਂ openai ਨੂੰ ਸੈੱਟ ਅੱਪ ਅਤੇ ਕੌਂਫਿਗਰ ਕਰਨਾ ਸਿੱਖ ਲਿਆ ਹੈ, ਤਾਂ ਆਪਣੀ ਪਹਿਲੀ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਐਪ ਬਣਾਉਣ ਦਾ ਸਮਾਂ ਹੈ। ਆਪਣੀ ਐਪ ਬਣਾਉਣ ਲਈ, ਇਹ ਕਦਮ ਅਪਣਾਓ:

1. ਇੱਕ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਬਣਾਓ ਅਤੇ openai ਇੰਸਟਾਲ ਕਰੋ:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > ਜੇ ਤੁਸੀਂ Windows ਵਰਤ ਰਹੇ ਹੋ, ਤਾਂ ਇਹ ਟਾਈਪ ਕਰੋ `venv\Scripts\activate` ਦੀ ਥਾਂ `source venv/bin/activate`.

   > [!NOTE]
   > ਇੱਥੇ ਜਾ ਕੇ ਆਪਣੀ Azure OpenAI ਕੁੰਜੀ ਲੱਭੋ [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) ਅਤੇ ਖੋਜੋ `Open AI` ਅਤੇ ਚੁਣੋ `Open AI resource` ਅਤੇ ਫਿਰ ਚੁਣੋ `Keys and Endpoint` ਅਤੇ ਕਾਪੀ ਕਰੋ `Key 1` ਮੁੱਲ।

1. ਇੱਕ _app.py_ ਫ਼ਾਈਲ ਬਣਾਓ ਅਤੇ ਇਸ ਵਿੱਚ ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਡ ਪਾਓ:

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
   > ਜੇ ਤੁਸੀਂ ਸਧਾਰਨ OpenAI ਵਰਤ ਰਹੇ ਹੋ (Azure ਨਹੀਂ), ਤਾਂ ਵਰਤੋ `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ਨਹੀਂ `base_url`) ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਨਾਮ ਦੀ ਥਾਂ ਇਸ ਵਰਗਾ ਮਾਡਲ ਨਾਮ ਦਿਓ `gpt-6-luna` । [ਪ੍ਰਦਾਤਾ-ਵਿਸ਼ੇਸ਼ ਜੀਵਨ-ਚੱਕਰ ਸਮੀਖਿਆ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure ਅਤੇ ਸਿੱਧੇ OpenAI ਦੇ ਸਮਾਂ-ਸਾਰਣੀਆਂ ਵੱਖਰੀਆਂ ਹਨ।

   ਤੁਹਾਨੂੰ ਹੇਠਾਂ ਦਿੱਤੇ ਵਰਗਾ ਆਉਟਪੁੱਟ ਦਿਖਾਈ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## ਵੱਖ-ਵੱਖ ਕੰਮਾਂ ਲਈ ਵੱਖ-ਵੱਖ ਕਿਸਮਾਂ ਦੇ ਪ੍ਰੌਂਪਟ

ਹੁਣ ਤੁਸੀਂ ਦੇਖ ਲਿਆ ਹੈ ਕਿ ਪ੍ਰੌਂਪਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਟੈਕਸਟ ਕਿਵੇਂ ਤਿਆਰ ਕਰਨਾ ਹੈ। ਤੁਹਾਡੇ ਕੋਲ ਇੱਕ ਚੱਲਦਾ ਹੋਇਆ ਪ੍ਰੋਗਰਾਮ ਵੀ ਹੈ, ਜਿਸਨੂੰ ਤੁਸੀਂ ਵੱਖ-ਵੱਖ ਕਿਸਮਾਂ ਦਾ ਟੈਕਸਟ ਤਿਆਰ ਕਰਨ ਲਈ ਸੋਧ ਅਤੇ ਬਦਲ ਸਕਦੇ ਹੋ।

ਪ੍ਰੌਂਪਟ ਹਰ ਤਰ੍ਹਾਂ ਦੇ ਕੰਮਾਂ ਲਈ ਵਰਤੇ ਜਾ ਸਕਦੇ ਹਨ। ਉਦਾਹਰਨ ਲਈ:

- **ਕਿਸੇ ਕਿਸਮ ਦਾ ਟੈਕਸਟ ਤਿਆਰ ਕਰੋ**. ਉਦਾਹਰਨ ਲਈ, ਤੁਸੀਂ ਕਵਿਤਾ, ਕੁਇਜ਼ ਲਈ ਸਵਾਲ ਆਦਿ ਤਿਆਰ ਕਰ ਸਕਦੇ ਹੋ।
- **ਜਾਣਕਾਰੀ ਲੱਭੋ**. ਤੁਸੀਂ ਹੇਠਾਂ ਦਿੱਤੀ ਉਦਾਹਰਨ ਵਰਗੀਆਂ ਜਾਣਕਾਰੀਆਂ ਲੱਭਣ ਲਈ ਪ੍ਰੌਂਪਟ ਵਰਤ ਸਕਦੇ ਹੋ: ‘ਵੈੱਬ ਡਿਵੈਲਪਮੈਂਟ ਵਿੱਚ CORS ਦਾ ਕੀ ਅਰਥ ਹੈ?’
- **ਕੋਡ ਤਿਆਰ ਕਰੋ**. ਤੁਸੀਂ ਕੋਡ ਤਿਆਰ ਕਰਨ ਲਈ ਪ੍ਰੌਂਪਟ ਵਰਤ ਸਕਦੇ ਹੋ, ਉਦਾਹਰਨ ਲਈ ਈਮੇਲਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਵਰਤੇ ਜਾਣ ਵਾਲੇ ਨਿਯਮਤ ਅਭਿਵਿਅੰਜਨ ਤਿਆਰ ਕਰਨਾ, ਜਾਂ ਕਿਉਂ ਨਾ ਇੱਕ ਪੂਰਾ ਪ੍ਰੋਗਰਾਮ, ਜਿਵੇਂ ਕੋਈ ਵੈੱਬ ਐਪ, ਤਿਆਰ ਕੀਤਾ ਜਾਵੇ?

## ਇੱਕ ਹੋਰ ਵਿਹਾਰਕ ਵਰਤੋਂ: ਰੈਸਿਪੀ ਜਨਰੇਟਰ

ਕਲਪਨਾ ਕਰੋ ਕਿ ਤੁਹਾਡੇ ਘਰ ਵਿੱਚ ਕੁਝ ਸਮੱਗਰੀ ਮੌਜੂਦ ਹੈ ਅਤੇ ਤੁਸੀਂ ਕੁਝ ਪਕਾਉਣਾ ਚਾਹੁੰਦੇ ਹੋ। ਇਸ ਲਈ ਤੁਹਾਨੂੰ ਇੱਕ ਰੈਸਿਪੀ ਦੀ ਲੋੜ ਹੈ। ਰੈਸਿਪੀਆਂ ਲੱਭਣ ਦਾ ਇੱਕ ਤਰੀਕਾ ਖੋਜ ਇੰਜਣ ਵਰਤਣਾ ਹੈ, ਜਾਂ ਤੁਸੀਂ ਇਸ ਕੰਮ ਲਈ LLM ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦੇ ਹੋ।

ਤੁਸੀਂ ਇਸ ਤਰ੍ਹਾਂ ਦਾ ਪ੍ਰੌਂਪਟ ਲਿਖ ਸਕਦੇ ਹੋ:

> “ਹੇਠ ਲਿਖੀਆਂ ਸਮੱਗਰੀਆਂ ਨਾਲ ਬਣਨ ਵਾਲੇ ਪਕਵਾਨ ਦੀਆਂ 5 ਰੈਸਿਪੀਆਂ ਦਿਖਾਓ: ਚਿਕਨ, ਆਲੂ ਅਤੇ ਗਾਜਰ। ਹਰ ਰੈਸਿਪੀ ਲਈ, ਵਰਤੀਆਂ ਗਈਆਂ ਸਾਰੀਆਂ ਸਮੱਗਰੀਆਂ ਦੀ ਸੂਚੀ ਦਿਓ।”

ਉਪਰੋਕਤ ਪ੍ਰੌਂਪਟ ਦੇ ਜਵਾਬ ਵਿੱਚ, ਤੁਹਾਨੂੰ ਇਸ ਵਰਗਾ ਜਵਾਬ ਮਿਲ ਸਕਦਾ ਹੈ:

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

ਇਹ ਨਤੀਜਾ ਵਧੀਆ ਹੈ; ਹੁਣ ਮੈਨੂੰ ਪਤਾ ਹੈ ਕਿ ਕੀ ਪਕਾਉਣਾ ਹੈ। ਇਸ ਮੌਕੇ ‘ਤੇ, ਹੇਠ ਲਿਖੇ ਸੁਧਾਰ ਲਾਭਦਾਇਕ ਹੋ ਸਕਦੇ ਹਨ:

- ਉਹ ਸਮੱਗਰੀਆਂ ਹਟਾਉਣਾ ਜੋ ਮੈਨੂੰ ਪਸੰਦ ਨਹੀਂ ਜਾਂ ਜਿਨ੍ਹਾਂ ਤੋਂ ਮੈਨੂੰ ਐਲਰਜੀ ਹੈ।
- ਖਰੀਦਦਾਰੀ ਦੀ ਸੂਚੀ ਤਿਆਰ ਕਰਨਾ, ਜੇ ਮੇਰੇ ਘਰ ਵਿੱਚ ਸਾਰੀਆਂ ਸਮੱਗਰੀਆਂ ਮੌਜੂਦ ਨਾ ਹੋਣ।

ਉਪਰੋਕਤ ਮਾਮਲਿਆਂ ਲਈ, ਆਓ ਇੱਕ ਹੋਰ ਪ੍ਰੌਂਪਟ ਜੋੜੀਏ:

> “ਕਿਰਪਾ ਕਰਕੇ ਲਸਣ ਵਾਲੀਆਂ ਰੈਸਿਪੀਆਂ ਹਟਾ ਦਿਓ, ਕਿਉਂਕਿ ਮੈਨੂੰ ਇਸ ਤੋਂ ਐਲਰਜੀ ਹੈ, ਅਤੇ ਇਸਦੀ ਥਾਂ ਕੋਈ ਹੋਰ ਚੀਜ਼ ਵਰਤੋ। ਨਾਲ ਹੀ, ਰੈਸਿਪੀਆਂ ਲਈ ਖਰੀਦਦਾਰੀ ਦੀ ਸੂਚੀ ਵੀ ਤਿਆਰ ਕਰੋ, ਇਹ ਧਿਆਨ ਵਿੱਚ ਰੱਖਦਿਆਂ ਕਿ ਮੇਰੇ ਘਰ ਵਿੱਚ ਚਿਕਨ, ਆਲੂ ਅਤੇ ਗਾਜਰ ਪਹਿਲਾਂ ਹੀ ਹਨ।”

ਹੁਣ ਤੁਹਾਡੇ ਕੋਲ ਇੱਕ ਨਵਾਂ ਨਤੀਜਾ ਹੈ, ਅਰਥਾਤ:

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

ਇਹ ਤੁਹਾਡੀਆਂ ਪੰਜ ਰੈਸਿਪੀਆਂ ਹਨ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਲਸਣ ਦਾ ਜ਼ਿਕਰ ਨਹੀਂ ਹੈ, ਅਤੇ ਤੁਹਾਡੇ ਕੋਲ ਇਹ ਧਿਆਨ ਵਿੱਚ ਰੱਖ ਕੇ ਖਰੀਦਦਾਰੀ ਦੀ ਸੂਚੀ ਵੀ ਹੈ ਕਿ ਤੁਹਾਡੇ ਘਰ ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ ਕੀ ਕੁਝ ਮੌਜੂਦ ਹੈ।

## ਅਭਿਆਸ - ਰੈਸਿਪੀ ਜਨਰੇਟਰ ਬਣਾਓ

ਹੁਣ ਜਦੋਂ ਅਸੀਂ ਇੱਕ ਸਥਿਤੀ ਅਜ਼ਮਾ ਕੇ ਦੇਖ ਲਈ ਹੈ, ਤਾਂ ਆਓ ਉਸ ਦਿਖਾਈ ਗਈ ਸਥਿਤੀ ਦੇ ਅਨੁਸਾਰ ਕੋਡ ਲਿਖੀਏ। ਅਜਿਹਾ ਕਰਨ ਲਈ, ਇਹ ਕਦਮ ਅਪਣਾਓ:

1. ਮੌਜੂਦਾ _app.py_ ਫ਼ਾਈਲ ਨੂੰ ਸ਼ੁਰੂਆਤੀ ਬਿੰਦੂ ਵਜੋਂ ਵਰਤੋ
1. ਲੱਭੋ `prompt` ਵੇਰੀਏਬਲ ਅਤੇ ਇਸਦਾ ਕੋਡ ਹੇਠਾਂ ਦਿੱਤੇ ਅਨੁਸਾਰ ਬਦਲੋ:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   ਜੇ ਤੁਸੀਂ ਹੁਣ ਕੋਡ ਚਲਾਉਂਦੇ ਹੋ, ਤਾਂ ਤੁਹਾਨੂੰ ਇਸ ਵਰਗਾ ਆਉਟਪੁੱਟ ਦਿਖਾਈ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ਧਿਆਨ ਦਿਓ, ਤੁਹਾਡਾ LLM ਨਿਰਧਾਰਤ ਨਤੀਜੇ ਨਹੀਂ ਦਿੰਦਾ, ਇਸ ਲਈ ਹਰ ਵਾਰ ਪ੍ਰੋਗਰਾਮ ਚਲਾਉਣ ‘ਤੇ ਤੁਹਾਨੂੰ ਵੱਖਰੇ ਨਤੀਜੇ ਮਿਲ ਸਕਦੇ ਹਨ।

   ਵਧੀਆ, ਆਓ ਵੇਖੀਏ ਕਿ ਅਸੀਂ ਚੀਜ਼ਾਂ ਨੂੰ ਕਿਵੇਂ ਸੁਧਾਰ ਸਕਦੇ ਹਾਂ। ਸੁਧਾਰ ਲਈ, ਅਸੀਂ ਯਕੀਨੀ ਬਣਾਉਣਾ ਚਾਹੁੰਦੇ ਹਾਂ ਕਿ ਕੋਡ ਲਚਕੀਲਾ ਹੋਵੇ, ਤਾਂ ਜੋ ਸਮੱਗਰੀਆਂ ਅਤੇ ਰੈਸਿਪੀਆਂ ਦੀ ਗਿਣਤੀ ਬਦਲੀ ਅਤੇ ਸੁਧਾਰੀ ਜਾ ਸਕੇ।

1. ਆਓ ਕੋਡ ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਬਦਲੀਏ:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   ਟੈਸਟ ਲਈ ਕੋਡ ਚਲਾਉਣ ‘ਤੇ, ਨਤੀਜਾ ਇਸ ਤਰ੍ਹਾਂ ਦਿਖਾਈ ਦੇ ਸਕਦਾ ਹੈ:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### ਫਿਲਟਰ ਅਤੇ ਖਰੀਦਦਾਰੀ ਸੂਚੀ ਜੋੜ ਕੇ ਸੁਧਾਰ ਕਰੋ

ਹੁਣ ਸਾਡੇ ਕੋਲ ਇੱਕ ਚੱਲਦੀ ਐਪ ਹੈ ਜੋ ਰੈਸਿਪੀਆਂ ਤਿਆਰ ਕਰ ਸਕਦੀ ਹੈ ਅਤੇ ਲਚਕੀਲੀ ਹੈ, ਕਿਉਂਕਿ ਇਹ ਵਰਤੋਂਕਾਰ ਦੇ ਇਨਪੁੱਟ ‘ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ—ਰੈਸਿਪੀਆਂ ਦੀ ਗਿਣਤੀ ਅਤੇ ਵਰਤੀਆਂ ਜਾਣ ਵਾਲੀਆਂ ਸਮੱਗਰੀਆਂ, ਦੋਵਾਂ ਲਈ।

ਇਸਨੂੰ ਹੋਰ ਸੁਧਾਰਨ ਲਈ, ਅਸੀਂ ਹੇਠ ਲਿਖੀਆਂ ਚੀਜ਼ਾਂ ਜੋੜਨਾ ਚਾਹੁੰਦੇ ਹਾਂ:

- **ਸਮੱਗਰੀਆਂ ਨੂੰ ਫਿਲਟਰ ਕਰਕੇ ਹਟਾਓ**. ਅਸੀਂ ਉਹ ਸਮੱਗਰੀਆਂ ਫਿਲਟਰ ਕਰਕੇ ਹਟਾਉਣ ਦੇ ਯੋਗ ਹੋਣਾ ਚਾਹੁੰਦੇ ਹਾਂ ਜੋ ਸਾਨੂੰ ਪਸੰਦ ਨਹੀਂ ਜਾਂ ਜਿਨ੍ਹਾਂ ਤੋਂ ਸਾਨੂੰ ਐਲਰਜੀ ਹੈ। ਇਹ ਬਦਲਾਅ ਕਰਨ ਲਈ, ਅਸੀਂ ਆਪਣੇ ਮੌਜੂਦਾ ਪ੍ਰੌਂਪਟ ਨੂੰ ਸੋਧ ਸਕਦੇ ਹਾਂ ਅਤੇ ਇਸਦੇ ਅੰਤ ਵਿੱਚ ਇਸ ਤਰ੍ਹਾਂ ਫਿਲਟਰ ਸ਼ਰਤ ਜੋੜ ਸਕਦੇ ਹਾਂ:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  ਉਪਰੋਕਤ ਵਿੱਚ, ਅਸੀਂ ਜੋੜਦੇ ਹਾਂ `{filter}` ਪ੍ਰੌਂਪਟ ਦੇ ਅੰਤ ਵਿੱਚ ਅਤੇ ਵਰਤੋਂਕਾਰ ਤੋਂ ਫਿਲਟਰ ਮੁੱਲ ਵੀ ਲੈਂਦੇ ਹਾਂ।

  ਹੁਣ ਪ੍ਰੋਗਰਾਮ ਚਲਾਉਣ ਲਈ ਦਿੱਤਾ ਗਿਆ ਇਨਪੁੱਟ ਇਸ ਤਰ੍ਹਾਂ ਹੋ ਸਕਦਾ ਹੈ:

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

  ਜਿਵੇਂ ਤੁਸੀਂ ਵੇਖ ਸਕਦੇ ਹੋ, ਦੁੱਧ ਵਾਲੀਆਂ ਸਾਰੀਆਂ ਰੈਸਿਪੀਆਂ ਫਿਲਟਰ ਕਰਕੇ ਹਟਾ ਦਿੱਤੀਆਂ ਗਈਆਂ ਹਨ। ਪਰ ਜੇ ਤੁਹਾਨੂੰ ਲੈਕਟੋਜ਼ ਹਜ਼ਮ ਕਰਨ ਵਿੱਚ ਮੁਸ਼ਕਲ ਹੁੰਦੀ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਪਨੀਰ ਵਾਲੀਆਂ ਰੈਸਿਪੀਆਂ ਵੀ ਫਿਲਟਰ ਕਰਕੇ ਹਟਾਉਣਾ ਚਾਹ ਸਕਦੇ ਹੋ, ਇਸ ਲਈ ਸਪਸ਼ਟ ਹੋਣਾ ਜ਼ਰੂਰੀ ਹੈ।

- **ਖਰੀਦਦਾਰੀ ਦੀ ਸੂਚੀ ਤਿਆਰ ਕਰੋ**. ਅਸੀਂ ਇਹ ਧਿਆਨ ਵਿੱਚ ਰੱਖਦਿਆਂ ਖਰੀਦਦਾਰੀ ਦੀ ਸੂਚੀ ਤਿਆਰ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹਾਂ ਕਿ ਸਾਡੇ ਘਰ ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ ਕੀ ਮੌਜੂਦ ਹੈ।

  ਇਸ ਕਾਰਜ-ਸਮਰੱਥਾ ਲਈ, ਅਸੀਂ ਜਾਂ ਤਾਂ ਸਭ ਕੁਝ ਇੱਕੋ ਪ੍ਰੌਂਪਟ ਵਿੱਚ ਹੱਲ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰ ਸਕਦੇ ਹਾਂ ਜਾਂ ਇਸਨੂੰ ਦੋ ਪ੍ਰੌਂਪਟਾਂ ਵਿੱਚ ਵੰਡ ਸਕਦੇ ਹਾਂ। ਆਓ ਦੂਜਾ ਤਰੀਕਾ ਅਜ਼ਮਾਈਏ। ਇੱਥੇ ਅਸੀਂ ਇੱਕ ਹੋਰ ਪ੍ਰੌਂਪਟ ਜੋੜਨ ਦਾ ਸੁਝਾਅ ਦੇ ਰਹੇ ਹਾਂ, ਪਰ ਇਸ ਤਰੀਕੇ ਨੂੰ ਕੰਮ ਕਰਨ ਲਈ, ਸਾਨੂੰ ਪਹਿਲੇ ਪ੍ਰੌਂਪਟ ਦਾ ਨਤੀਜਾ ਦੂਜੇ ਪ੍ਰੌਂਪਟ ਵਿੱਚ ਸੰਦਰਭ ਵਜੋਂ ਜੋੜਨਾ ਪਵੇਗਾ।

  ਕੋਡ ਵਿੱਚ ਉਹ ਹਿੱਸਾ ਲੱਭੋ ਜੋ ਪਹਿਲੇ ਪ੍ਰੌਂਪਟ ਦਾ ਨਤੀਜਾ ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ ਅਤੇ ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਡ ਜੋੜੋ:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  ਹੇਠ ਲਿਖੀਆਂ ਗੱਲਾਂ ਧਿਆਨ ਵਿੱਚ ਰੱਖੋ:

  1. ਅਸੀਂ ਪਹਿਲੇ ਪ੍ਰੋਂਪਟ ਤੋਂ ਨਤੀਜਾ ਨਵੇਂ ਪ੍ਰੋਂਪਟ ਵਿੱਚ ਜੋੜ ਕੇ ਇੱਕ ਨਵਾਂ ਪ੍ਰੋਂਪਟ ਬਣਾ ਰਹੇ ਹਾਂ:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. ਅਸੀਂ ਇੱਕ ਨਵੀਂ ਬੇਨਤੀ ਕਰਦੇ ਹਾਂ, ਪਰ ਪਹਿਲੇ ਪ੍ਰੋਂਪਟ ਵਿੱਚ ਮੰਗੇ ਟੋਕਨਾਂ ਦੀ ਗਿਣਤੀ ਨੂੰ ਵੀ ਧਿਆਨ ਵਿੱਚ ਰੱਖਦੇ ਹੋਏ, ਇਸ ਵਾਰ ਅਸੀਂ ਕਹਿੰਦੇ ਹਾਂ `max_output_tokens` 1200 ਹੈ।

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     ਇਸ ਕੋਡ ਨੂੰ ਅਜ਼ਮਾਉਣ ਤੋਂ ਬਾਅਦ, ਹੁਣ ਸਾਨੂੰ ਹੇਠਾਂ ਦਿੱਤਾ ਨਤੀਜਾ ਮਿਲਦਾ ਹੈ:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## ਆਪਣਾ ਸੈੱਟਅੱਪ ਬਿਹਤਰ ਬਣਾਓ

ਹੁਣ ਤੱਕ ਸਾਡੇ ਕੋਲ ਚੱਲਣ ਵਾਲਾ ਕੋਡ ਹੈ, ਪਰ ਚੀਜ਼ਾਂ ਨੂੰ ਹੋਰ ਬਿਹਤਰ ਬਣਾਉਣ ਲਈ ਸਾਨੂੰ ਕੁਝ ਸੁਧਾਰ ਕਰਨੇ ਚਾਹੀਦੇ ਹਨ। ਸਾਨੂੰ ਇਹ ਕੰਮ ਕਰਨੇ ਚਾਹੀਦੇ ਹਨ:

- **ਰਾਜ਼ਾਂ ਨੂੰ ਕੋਡ ਤੋਂ ਵੱਖ ਰੱਖੋ**, ਜਿਵੇਂ ਕਿ API key। ਰਾਜ਼ ਕੋਡ ਵਿੱਚ ਨਹੀਂ ਹੋਣੇ ਚਾਹੀਦੇ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਕਿਸੇ ਸੁਰੱਖਿਅਤ ਥਾਂ ’ਤੇ ਸੰਭਾਲਣਾ ਚਾਹੀਦਾ ਹੈ। ਰਾਜ਼ਾਂ ਨੂੰ ਕੋਡ ਤੋਂ ਵੱਖ ਕਰਨ ਲਈ, ਅਸੀਂ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਅਤੇ ਅਜਿਹੀਆਂ ਲਾਇਬ੍ਰੇਰੀਆਂ ਵਰਤ ਸਕਦੇ ਹਾਂ `python-dotenv` ਉਨ੍ਹਾਂ ਨੂੰ ਇੱਕ ਫ਼ਾਈਲ ਤੋਂ ਲੋਡ ਕਰਨ ਲਈ। ਕੋਡ ਵਿੱਚ ਇਹ ਇਸ ਤਰ੍ਹਾਂ ਦਿਖਾਈ ਦੇਵੇਗਾ:

  1. ਇੱਕ `.env` ਫ਼ਾਈਲ ਬਣਾਓ ਜਿਸ ਵਿੱਚ ਇਹ ਸਮੱਗਰੀ ਹੋਵੇ:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > ਧਿਆਨ ਦਿਓ, Microsoft Foundry ਵਿੱਚ Azure OpenAI ਲਈ, ਇਸ ਦੀ ਬਜਾਏ ਤੁਹਾਨੂੰ ਹੇਠਾਂ ਦਿੱਤੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਸੈੱਟ ਕਰਨੇ ਪੈਣਗੇ:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     ਕੋਡ ਵਿੱਚ, ਤੁਸੀਂ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਇਸ ਤਰ੍ਹਾਂ ਲੋਡ ਕਰੋਗੇ:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **ਟੋਕਨ ਦੀ ਲੰਬਾਈ ਬਾਰੇ ਕੁਝ ਗੱਲਾਂ**. ਸਾਨੂੰ ਇਹ ਵਿਚਾਰਨਾ ਚਾਹੀਦਾ ਹੈ ਕਿ ਆਪਣੀ ਮਨਚਾਹੀ ਲਿਖਤ ਬਣਾਉਣ ਲਈ ਸਾਨੂੰ ਕਿੰਨੇ ਟੋਕਨਾਂ ਦੀ ਲੋੜ ਹੈ। ਟੋਕਨਾਂ ਲਈ ਪੈਸੇ ਲੱਗਦੇ ਹਨ, ਇਸ ਲਈ ਜਿੱਥੇ ਸੰਭਵ ਹੋਵੇ, ਸਾਨੂੰ ਵਰਤੇ ਜਾਣ ਵਾਲੇ ਟੋਕਨਾਂ ਦੀ ਗਿਣਤੀ ਘੱਟ ਰੱਖਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ। ਮਿਸਾਲ ਵਜੋਂ, ਕੀ ਅਸੀਂ ਪ੍ਰੋਂਪਟ ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਲਿਖ ਸਕਦੇ ਹਾਂ ਕਿ ਘੱਟ ਟੋਕਨ ਵਰਤਣੇ ਪੈਣ?

  ਵਰਤੇ ਜਾਣ ਵਾਲੇ ਟੋਕਨਾਂ ਨੂੰ ਬਦਲਣ ਲਈ, ਤੁਸੀਂ ਇਹ ਪੈਰਾਮੀਟਰ ਵਰਤ ਸਕਦੇ ਹੋ `max_output_tokens` । ਮਿਸਾਲ ਵਜੋਂ, ਜੇ ਤੁਸੀਂ 100 ਟੋਕਨ ਵਰਤਣਾ ਚਾਹੁੰਦੇ ਹੋ, ਤਾਂ ਤੁਸੀਂ ਇਸ ਤਰ੍ਹਾਂ ਕਰੋਗੇ:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **ਟੈਂਪਰੇਚਰ ਨਾਲ ਪ੍ਰਯੋਗ ਕਰਨਾ**. ਹੁਣ ਤੱਕ ਅਸੀਂ ਟੈਂਪਰੇਚਰ ਦਾ ਜ਼ਿਕਰ ਨਹੀਂ ਕੀਤਾ, ਪਰ ਇਹ ਇਸ ਗੱਲ ਲਈ ਮਹੱਤਵਪੂਰਨ ਹੈ ਕਿ ਸਾਡਾ ਪ੍ਰੋਗਰਾਮ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ। ਟੈਂਪਰੇਚਰ ਦਾ ਮੁੱਲ ਜਿੰਨਾ ਵੱਧ ਹੋਵੇਗਾ, ਨਤੀਜਾ ਉੱਨਾ ਹੀ ਬੇਤਰਤੀਬ ਹੋਵੇਗਾ। ਇਸ ਦੇ ਉਲਟ, ਟੈਂਪਰੇਚਰ ਦਾ ਮੁੱਲ ਜਿੰਨਾ ਘੱਟ ਹੋਵੇਗਾ, ਨਤੀਜਾ ਉੱਨਾ ਹੀ ਅਨੁਮਾਨਯੋਗ ਹੋਵੇਗਾ। ਸੋਚੋ ਕਿ ਤੁਸੀਂ ਆਪਣੇ ਨਤੀਜੇ ਵਿੱਚ ਵੱਖਰਾਪਣ ਚਾਹੁੰਦੇ ਹੋ ਜਾਂ ਨਹੀਂ।

  ਟੈਂਪਰੇਚਰ ਬਦਲਣ ਲਈ, ਤੁਸੀਂ ਇਹ ਪੈਰਾਮੀਟਰ ਵਰਤ ਸਕਦੇ ਹੋ `temperature` । ਮਿਸਾਲ ਵਜੋਂ, ਜੇ ਤੁਸੀਂ 0.5 ਦਾ ਟੈਂਪਰੇਚਰ ਵਰਤਣਾ ਚਾਹੁੰਦੇ ਹੋ, ਤਾਂ ਤੁਸੀਂ ਇਸ ਤਰ੍ਹਾਂ ਕਰੋਗੇ:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > ਧਿਆਨ ਦਿਓ, ਮੁੱਲ ਜਿੰਨਾ 1.0 ਦੇ ਨੇੜੇ ਹੋਵੇਗਾ, ਨਤੀਜਾ ਉੱਨਾ ਹੀ ਵੱਖਰਾ ਹੋਵੇਗਾ।

- **ਸੈਂਪਲਿੰਗ ਮਾਡਲ ਅਤੇ ਰੀਜ਼ਨਿੰਗ ਸੈਟਿੰਗ ’ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ**. ਇਨ੍ਹਾਂ ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਵਰਤਿਆ ਗਿਆ ਹੈ `gpt-6-luna` ਜਿਸ ਵਿੱਚ ਰੀਜ਼ਨਿੰਗ ਬੰਦ ਹੈ। `githubmodels-*` ਟੈਂਪਰੇਚਰ ਨੋਟਬੁੱਕਾਂ ਅਤੇ JavaScript ਉਦਾਹਰਨ ਵਿੱਚ Chat Completions ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ, ਇਸ ਲਈ ਉਹ ਸੈੱਟ ਕਰਦੀਆਂ ਹਨ `reasoning_effort="none"` ਅਤੇ `max_completion_tokens` ਇਸ ਦੀ ਬਜਾਏ। ਟੈਂਪਰੇਚਰਾਂ ਦੀ ਤੁਲਨਾ ਕਰਦੇ ਸਮੇਂ ਇਹ ਸੈਟਿੰਗ ਰੱਖੋ। ਪੁਰਾਣੇ ਨਮੂਨਿਆਂ `gpt-5-mini` ਵਿੱਚ ਇਹ ਸੈਂਪਲਿੰਗ ਕੰਟਰੋਲ ਸਮਰਥਿਤ ਨਹੀਂ ਸਨ, ਅਤੇ ਪਹਿਲਾਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੋਸਟ ਕੀਤਾ Llama ਮਾਡਲ ਸਾਡੀ ਸਮੀਖਿਆ ਦੀ ਆਖ਼ਰੀ ਮਿਤੀ ਤੋਂ ਪਹਿਲਾਂ ਰਿਟਾਇਰ ਹੋ ਜਾਂਦਾ ਹੈ। ਰੀਜ਼ਨਿੰਗ ਚਾਲੂ ਵਾਲੇ ਮਾਡਲ ਲਈ ਇਹ ਵਰਤੋ:
  - **ਪ੍ਰੋਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ** - ਸਪਸ਼ਟ ਹਦਾਇਤਾਂ, ਉਦਾਹਰਨਾਂ ਅਤੇ ਸੰਰਚਿਤ ਨਤੀਜੇ (ਪਾਠ ਵੇਖੋ [04 - ਪ੍ਰੋਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) ਉਹ ਕੰਮ ਕਰਦੇ ਹਨ ਜੋ ਪਹਿਲਾਂ ਸੈਂਪਲਿੰਗ ਨਿਯੰਤਰਣ ਕਰਦੇ ਸਨ।
  - **ਰੀਜ਼ਨਿੰਗ ਕੰਟਰੋਲ** - ਰੀਜ਼ਨਿੰਗ ਯਤਨ ਵਰਗੇ ਪੈਰਾਮੀਟਰ/ਰੀਜ਼ਨਿੰਗ ਦੀ ਡੂੰਘਾਈ ਅਤੇ ਜਵਾਬ ਦੇ ਸਮੇਂ ਤੇ ਲਾਗਤ ਵਿਚਕਾਰ ਸੰਤੁਲਨ ਬਣਾਉਂਦੇ ਹਨ।

  ਇਹ ਵੇਖੋ [GPT-6 ਪੈਰਾਮੀਟਰ ਬਾਰੇ ਮਾਰਗਦਰਸ਼ਨ](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) ਅਤੇ [Azure ਦੀ ਰੀਜ਼ਨਿੰਗ ਲਈ ਸਹਾਇਤਾ](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) ਮਾਡਲ ਬਦਲਣ ਤੋਂ ਪਹਿਲਾਂ। ਰੀਜ਼ਨਿੰਗ ਸਮਰੱਥਾ ਵਾਲਾ ਮਾਡਲ ਆਪਣੇ ਆਪ ਸੈਂਪਲਿੰਗ ਕੰਟਰੋਲ ਸਵੀਕਾਰ ਨਹੀਂ ਕਰਦਾ। ਟੋਕਨਾਂ ਦੀ ਛੋਟੀ ਹੱਦ ਵਿੱਚ ਰੀਜ਼ਨਿੰਗ ਟੋਕਨ ਵੀ ਸ਼ਾਮਲ ਹੁੰਦੇ ਹਨ, ਇਸ ਲਈ ਇਨ੍ਹਾਂ ਛੋਟੇ ਅਭਿਆਸਾਂ ਵਿੱਚ ਦਿਖਾਈ ਦੇਣ ਵਾਲੇ ਨਤੀਜੇ ਲਈ ਥਾਂ ਛੱਡਣ ਵਾਸਤੇ ਰੀਜ਼ਨਿੰਗ ਬੰਦ ਰੱਖੀ ਜਾਂਦੀ ਹੈ।

## ਅਸਾਈਨਮੈਂਟ

ਇਸ ਅਸਾਈਨਮੈਂਟ ਲਈ, ਤੁਸੀਂ ਚੁਣ ਸਕਦੇ ਹੋ ਕਿ ਕੀ ਬਣਾਉਣਾ ਹੈ।

ਇੱਥੇ ਕੁਝ ਸੁਝਾਅ ਹਨ:

- ਵਿਅੰਜਨ ਬਣਾਉਣ ਵਾਲੀ ਐਪ ਨੂੰ ਹੋਰ ਬਿਹਤਰ ਬਣਾਉਣ ਲਈ ਇਸ ਵਿੱਚ ਸੁਧਾਰ ਕਰੋ। ਟੈਂਪਰੇਚਰ ਦੇ ਮੁੱਲਾਂ ਅਤੇ ਪ੍ਰੋਂਪਟਾਂ ਨਾਲ ਪ੍ਰਯੋਗ ਕਰਕੇ ਵੇਖੋ ਕਿ ਤੁਸੀਂ ਕੀ ਬਣਾ ਸਕਦੇ ਹੋ।
- ਇੱਕ "ਸਟੱਡੀ ਬੱਡੀ" ਬਣਾਓ। ਇਹ ਐਪ ਕਿਸੇ ਵਿਸ਼ੇ ਬਾਰੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦੇ ਸਕੇ, ਮਿਸਾਲ ਵਜੋਂ Python ਬਾਰੇ। ਤੁਸੀਂ "Python ਵਿੱਚ ਕੋਈ ਖ਼ਾਸ ਵਿਸ਼ਾ ਕੀ ਹੈ?" ਵਰਗੇ ਪ੍ਰੋਂਪਟ ਦੇ ਸਕਦੇ ਹੋ ਜਾਂ ਕਿਸੇ ਖ਼ਾਸ ਵਿਸ਼ੇ ਬਾਰੇ ਕੋਡ ਦਿਖਾਉਣ ਲਈ ਕਹਿ ਸਕਦੇ ਹੋ।
- ਇਤਿਹਾਸ ਬੋਟ ਬਣਾਓ, ਇਤਿਹਾਸ ਨੂੰ ਜੀਵੰਤ ਕਰੋ। ਬੋਟ ਨੂੰ ਕਿਸੇ ਖ਼ਾਸ ਇਤਿਹਾਸਕ ਪਾਤਰ ਦੀ ਭੂਮਿਕਾ ਨਿਭਾਉਣ ਲਈ ਕਹੋ ਅਤੇ ਉਸ ਦੇ ਜੀਵਨ ਤੇ ਸਮੇਂ ਬਾਰੇ ਸਵਾਲ ਪੁੱਛੋ।

## ਹੱਲ

### ਸਟੱਡੀ ਬੱਡੀ

ਹੇਠਾਂ ਸ਼ੁਰੂਆਤੀ ਪ੍ਰੋਂਪਟ ਦਿੱਤਾ ਗਿਆ ਹੈ। ਵੇਖੋ ਕਿ ਤੁਸੀਂ ਇਸ ਨੂੰ ਕਿਵੇਂ ਵਰਤ ਸਕਦੇ ਹੋ ਅਤੇ ਆਪਣੀ ਪਸੰਦ ਅਨੁਸਾਰ ਬਦਲ ਸਕਦੇ ਹੋ।

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### ਇਤਿਹਾਸ ਬੋਟ

ਇੱਥੇ ਕੁਝ ਪ੍ਰੋਂਪਟ ਹਨ ਜੋ ਤੁਸੀਂ ਵਰਤ ਸਕਦੇ ਹੋ:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## ਗਿਆਨ ਦੀ ਜਾਂਚ

ਟੈਂਪਰੇਚਰ ਦੀ ਧਾਰਨਾ ਕੀ ਕਰਦੀ ਹੈ?

1. ਇਹ ਨਿਯੰਤਰਿਤ ਕਰਦੀ ਹੈ ਕਿ ਨਤੀਜਾ ਕਿੰਨਾ ਬੇਤਰਤੀਬ ਹੋਵੇ।
1. ਇਹ ਨਿਯੰਤਰਿਤ ਕਰਦੀ ਹੈ ਕਿ ਜਵਾਬ ਕਿੰਨਾ ਵੱਡਾ ਹੋਵੇ।
1. ਇਹ ਨਿਯੰਤਰਿਤ ਕਰਦੀ ਹੈ ਕਿ ਕਿੰਨੇ ਟੋਕਨ ਵਰਤੇ ਜਾਣ।

## 🚀 ਚੁਣੌਤੀ

ਅਸਾਈਨਮੈਂਟ ’ਤੇ ਕੰਮ ਕਰਦੇ ਸਮੇਂ, ਟੈਂਪਰੇਚਰ ਵੱਖ-ਵੱਖ ਕਰਕੇ ਵੇਖੋ; ਇਸ ਨੂੰ 0, 0.5 ਅਤੇ 1 ’ਤੇ ਸੈੱਟ ਕਰੋ। ਯਾਦ ਰੱਖੋ ਕਿ 0 ’ਤੇ ਸਭ ਤੋਂ ਘੱਟ ਅਤੇ 1 ’ਤੇ ਸਭ ਤੋਂ ਵੱਧ ਵੱਖਰਾਪਣ ਹੁੰਦਾ ਹੈ। ਤੁਹਾਡੀ ਐਪ ਲਈ ਕਿਹੜਾ ਮੁੱਲ ਸਭ ਤੋਂ ਵਧੀਆ ਹੈ?

## ਸ਼ਾਨਦਾਰ ਕੰਮ! ਆਪਣੀ ਸਿੱਖਿਆ ਜਾਰੀ ਰੱਖੋ

ਇਹ ਪਾਠ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਸਾਡਾ ਇਹ ਸੰਗ੍ਰਹਿ ਵੇਖੋ [ਜਨਰੇਟਿਵ AI ਸਿੱਖਣ ਦਾ ਸੰਗ੍ਰਹਿ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ਤਾਂ ਜੋ ਜਨਰੇਟਿਵ AI ਬਾਰੇ ਆਪਣੇ ਗਿਆਨ ਨੂੰ ਹੋਰ ਨਿਖਾਰ ਸਕੋ!

ਪਾਠ 7 ’ਤੇ ਜਾਓ, ਜਿੱਥੇ ਅਸੀਂ ਵੇਖਾਂਗੇ ਕਿ ਕਿਵੇਂ [ਚੈਟ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣੀਆਂ ਹਨ](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->