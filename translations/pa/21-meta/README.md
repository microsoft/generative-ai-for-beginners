# Meta ਫੈਮਿਲੀ ਮਾਡਲਾਂ ਨਾਲ ਨਿਰਮਾਣ 

## ਜਾਣ-ਪਛਾਣ 

ਇਸ ਪਾਠ ਵਿੱਚ ਇਹ ਵਿਸ਼ੇ ਸ਼ਾਮਲ ਹੋਣਗੇ: 

- ਦੋ ਮੁੱਖ Meta ਫੈਮਿਲੀ ਮਾਡਲਾਂ—Llama 3.1 ਅਤੇ Llama 3.2—ਦੀ ਪੜਚੋਲ, ਨਾਲ ਹੀ ਕੋਡ ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਵਰਤੇ ਗਏ ਮੌਜੂਦਾ ਉਪਲਬਧ ਵਿਕਲਪ (Llama 3.3 ਅਤੇ Llama 4) 
- ਹਰੇਕ ਮਾਡਲ ਦੇ ਵਰਤੋਂ-ਮਾਮਲਿਆਂ ਅਤੇ ਦ੍ਰਿਸ਼ਾਂ ਨੂੰ ਸਮਝਣਾ 
- ਹਰੇਕ ਮਾਡਲ ਦੀਆਂ ਵਿਲੱਖਣ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦਿਖਾਉਣ ਲਈ ਕੋਡ ਉਦਾਹਰਨ 


## Meta ਮਾਡਲ ਪਰਿਵਾਰ 

ਇਸ ਪਾਠ ਵਿੱਚ, ਅਸੀਂ Meta ਪਰਿਵਾਰ ਜਾਂ “Llama Herd” ਦੇ 2 ਮਾਡਲਾਂ—Llama 3.1 ਅਤੇ Llama 3.2—ਦੀ ਪੜਚੋਲ ਕਰਾਂਗੇ। ਮੌਜੂਦਾ ਕੋਡ ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਹੋਸਟ ਕੀਤੀਆਂ Llama 3.3 ਅਤੇ Llama 4 ਪੇਸ਼ਕਸ਼ਾਂ ਵਰਤੀਆਂ ਗਈਆਂ ਹਨ, ਪਰ ਹੇਠਾਂ ਦੱਸੇ ਛੇ ਮਹੀਨਿਆਂ ਦੇ ਸਿੱਖਣ-ਅਰਸੇ ਦੌਰਾਨ ਇਹ ਉਪਲਬਧ ਨਹੀਂ ਰਹਿਣਗੀਆਂ।

ਇਹ ਮਾਡਲ ਵੱਖ-ਵੱਖ ਰੂਪਾਂ ਵਿੱਚ ਉਪਲਬਧ ਹਨ ਅਤੇ ਇੱਥੇ ਮਿਲਦੇ ਹਨ: [Microsoft Foundry Models ਕੈਟਾਲਾਗ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **ਨੋਟ:** GitHub Models ਜੁਲਾਈ 2026 ਦੇ ਅੰਤ ਵਿੱਚ ਬੰਦ ਕਰ ਦਿੱਤਾ ਗਿਆ ਸੀ। ਵਰਤੋਂ ਬਾਰੇ ਹੋਰ ਵੇਰਵੇ ਇੱਥੇ ਹਨ: [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) AI ਮਾਡਲਾਂ ਨਾਲ ਪ੍ਰੋਟੋਟਾਈਪ ਬਣਾਉਣ ਲਈ।

> **ਜੀਵਨ-ਚੱਕਰ ਸੰਬੰਧੀ ਰੁਕਾਵਟ (11 ਦਸੰਬਰ 2026 ਨੂੰ ਜਾਂਚਿਆ ਗਿਆ):** ਹੇਠਾਂ ਵਰਤੀਆਂ ਗਈਆਂ ਹੋਸਟ ਕੀਤੀਆਂ `Llama-3.3-70B-Instruct` ਅਤੇ `Llama-4-Scout-17B-16E-Instruct` ਪੇਸ਼ਕਸ਼ਾਂ ਦੀ ਮਿਆਦ ਖ਼ਤਮ ਹੋ ਰਹੀ ਹੈ **3 ਫ਼ਰਵਰੀ 2027**, ਦੀ ਮਿਤੀ ਤੋਂ ਪਹਿਲਾਂ **11 ਜੂਨ 2027** ਦੀ ਆਖ਼ਰੀ ਮਿਤੀ। ਲੋੜੀਂਦੀ ਮਿਆਦ ਲਈ ਕਿਸੇ ਅਨੁਕੂਲ Meta ਬਦਲ ਦੀ ਪੁਸ਼ਟੀ ਨਾ ਹੋਣ ਕਰਕੇ, ਇਹਨਾਂ ਦੀ ਜਨਰੇਸ਼ਨ ਚੋਣਾਂ ਵਿੱਚ ਕੋਈ ਤਬਦੀਲੀ ਨਹੀਂ ਕੀਤੀ ਗਈ। ਵੇਖੋ [ਪ੍ਰਦਾਤਾ ਦੇ ਜੀਵਨ-ਚੱਕਰ ਦੀ ਸਮੀਖਿਆ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)। ਇਸ ਨਾਲ ਡਾਊਨਲੋਡ ਕੀਤੇ ਜਾ ਸਕਣ ਵਾਲੇ Llama ਵਜ਼ਨ ਬੰਦ ਨਹੀਂ ਹੁੰਦੇ ਅਤੇ ਨਾ ਹੀ ਇਸ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਕੋਈ ਹੋਰ ਪ੍ਰਕਾਸ਼ਕ ਇਸ Meta ਪਾਠ ਲਈ ਬਰਾਬਰ ਦਾ ਬਦਲ ਹੈ।

ਹੋਸਟ ਕੀਤੀ ਲੈਬ ਨੂੰ ਮੁੜ ਚਾਲੂ ਕਰਨ ਲਈ, ਕਿਸੇ ਰੱਖ-ਰਖਾਅਕਰਤਾ ਨੂੰ ਦਸਤਾਵੇਜ਼ੀ ਜੀਵਨ-ਚੱਕਰ ਵਾਲਾ ਉਸੇ ਪ੍ਰਕਾਸ਼ਕ ਦਾ ਹੋਸਟਿੰਗ ਰਸਤਾ ਚੁਣਨਾ ਹੋਵੇਗਾ: ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਪ੍ਰਬੰਧਿਤ-ਕੰਪਿਊਟ ਡਿਪਲੌਇਮੈਂਟ ਜਾਂ ਵੱਖਰੇ ਤੌਰ ’ਤੇ ਸਮਰਥਿਤ ਸਥਾਨਕ ਰਨਟਾਈਮ। ਕੋਡ ਬਦਲਣ ਤੋਂ ਪਹਿਲਾਂ ਹੇਠਾਂ ਵਰਤੇ ਗਏ Llama ਲਾਇਸੈਂਸ, ਐਕਸਲਰੇਟਰ ਜਾਂ ਸਥਾਨਕ ਹਾਰਡਵੇਅਰ ਦੀਆਂ ਲੋੜਾਂ, ਲਾਗਤ, ਅਤੇ ਟੂਲ-ਕਾਲਿੰਗ ਤੇ ਚਿੱਤਰ-ਇਨਪੁੱਟ ਵਿਹਾਰ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ। ਜਾਂਚੇ ਗਏ ਸ਼ਡਿਊਲ ਵਿੱਚ ਇਹਨਾਂ ਹੋਸਟ ਕੀਤੀਆਂ ਪੇਸ਼ਕਸ਼ਾਂ ਲਈ ਕੋਈ ਬਦਲ ਦਰਜ ਨਹੀਂ ਹੈ; ਕਿਸੇ ਹੋਰ ਪ੍ਰਕਾਸ਼ਕ ਵੱਲ ਨਾ ਬਦਲੋ ਅਤੇ ਇਹ ਨਾ ਮੰਨੋ ਕਿ ਵਜ਼ਨ ਡਾਊਨਲੋਡ ਕਰਨ ਨਾਲ ਹੋਸਟ ਕੀਤੀ ਲੈਬ ਹਾਲੇ ਵੀ ਕੰਮ ਕਰਦੀ ਹੈ।

ਕੋਈ Meta/Llama ਐਂਟਰੀ ਇਸ ਸਮੀਖਿਆ ਲਈ ਜਾਂਚੇ ਗਏ Foundry Local ਕੈਟਾਲਾਗ ਵਿੱਚ ਨਹੀਂ ਮਿਲੀ।
ਸਮੀਖਿਆ। Foundry Local ਦਾ ਕੋਈ ਬਦਲ ਜਾਂ ਕਾਰਜਸ਼ੀਲ ਸਥਾਨਕ ਟੂਲ/ਵਿਜ਼ਨ ਲੈਬ ਦਾ ਦਾਅਵਾ ਨਹੀਂ ਕੀਤਾ ਗਿਆ ਹੈ।
ਵੇਖੋ [ਸਥਾਨਕ ਅਨੁਕੂਲਤਾ ਮੈਟ੍ਰਿਕਸ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

ਮਾਡਲ ਦੇ ਰੂਪ (ਜਿਵੇਂ ਇਸ ਪਾਠ ਵਿੱਚ ਮੂਲ ਰੂਪ ਵਿੱਚ ਸ਼ਾਮਲ ਕੀਤੇ ਗਏ ਸਨ): 
- Llama 3.1 - 70B Instruct (ਬੰਦ) 
- Llama 3.1 - 405B Instruct (ਬੰਦ) 
- Llama 3.2 - 11B Vision Instruct (ਬੰਦ) 
- Llama 3.2 - 90B Vision Instruct (ਬੰਦ) 

ਕੋਡ ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਵਰਤੇ ਗਏ ਮੌਜੂਦਾ ਉਪਲਬਧ ਵਿਕਲਪ: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*ਨੋਟ: ਉੱਪਰ ਚਰਚਿਤ Llama 3 ਦੇ ਰੂਪ ਇਤਿਹਾਸਕ ਸੰਦਰਭ ਲਈ ਰੱਖੇ ਗਏ ਹਨ ਅਤੇ ਹੁਣ Microsoft Foundry Models ਵਿੱਚ ਉਪਲਬਧ ਨਹੀਂ ਹਨ.*

## Llama 3.1 

405 ਬਿਲੀਅਨ ਪੈਰਾਮੀਟਰਾਂ ਵਾਲਾ Llama 3.1 ਓਪਨ-ਸੋਰਸ LLM ਸ਼੍ਰੇਣੀ ਵਿੱਚ ਆਉਂਦਾ ਹੈ। 

ਇਹ ਮਾਡਲ ਪਹਿਲਾਂ ਜਾਰੀ ਕੀਤੇ Llama 3 ਦਾ ਅੱਪਗ੍ਰੇਡ ਹੈ, ਜਿਸ ਵਿੱਚ ਇਹ ਸੁਧਾਰ ਹਨ: 

- ਵੱਡੀ ਸੰਦਰਭ ਵਿੰਡੋ—8k ਟੋਕਨਾਂ ਦੇ ਮੁਕਾਬਲੇ 128k ਟੋਕਨ 
- ਵੱਧ ਤੋਂ ਵੱਧ ਆਉਟਪੁੱਟ ਟੋਕਨਾਂ ਦੀ ਵੱਡੀ ਗਿਣਤੀ—2048 ਦੇ ਮੁਕਾਬਲੇ 4096 
- ਬਿਹਤਰ ਬਹੁਭਾਸ਼ੀ ਸਹਾਇਤਾ—ਸਿਖਲਾਈ ਟੋਕਨਾਂ ਵਿੱਚ ਵਾਧੇ ਕਾਰਨ 

ਇਹ ਸੁਧਾਰ GenAI ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਂਦੇ ਸਮੇਂ Llama 3.1 ਨੂੰ ਹੋਰ ਗੁੰਝਲਦਾਰ ਵਰਤੋਂ-ਮਾਮਲਿਆਂ ਨੂੰ ਸੰਭਾਲਣ ਦੇ ਯੋਗ ਬਣਾਉਂਦੇ ਹਨ, ਜਿਵੇਂ ਕਿ: 
- ਮੂਲ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ—LLM ਵਰਕਫ਼ਲੋ ਤੋਂ ਬਾਹਰਲੇ ਬਾਹਰੀ ਟੂਲਾਂ ਅਤੇ ਫੰਕਸ਼ਨਾਂ ਨੂੰ ਕਾਲ ਕਰਨ ਦੀ ਸਮਰੱਥਾ
- ਬਿਹਤਰ RAG ਕਾਰਗੁਜ਼ਾਰੀ—ਵੱਡੀ ਸੰਦਰਭ ਵਿੰਡੋ ਕਾਰਨ 
- ਸਿੰਥੈਟਿਕ ਡਾਟਾ ਜਨਰੇਸ਼ਨ—ਫਾਈਨ-ਟਿਊਨਿੰਗ ਵਰਗੇ ਕੰਮਾਂ ਲਈ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਡਾਟਾ ਬਣਾਉਣ ਦੀ ਸਮਰੱਥਾ 

### ਮੂਲ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ 

Llama 3.1 ਨੂੰ ਫੰਕਸ਼ਨ ਜਾਂ ਟੂਲ ਕਾਲ ਕਰਨ ਵਿੱਚ ਵਧੇਰੇ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਬਣਾਉਣ ਲਈ ਫਾਈਨ-ਟਿਊਨ ਕੀਤਾ ਗਿਆ ਹੈ। ਇਸ ਵਿੱਚ ਦੋ ਬਿਲਟ-ਇਨ ਟੂਲ ਵੀ ਹਨ, ਜਿਨ੍ਹਾਂ ਨੂੰ ਮਾਡਲ ਵਰਤੋਂਕਾਰ ਦੇ ਪ੍ਰੌਂਪਟ ਦੇ ਆਧਾਰ ’ਤੇ ਲੋੜੀਂਦਾ ਸਮਝ ਸਕਦਾ ਹੈ। ਇਹ ਟੂਲ ਹਨ: 

- **Brave Search** - ਵੈੱਬ ਖੋਜ ਕਰਕੇ ਮੌਸਮ ਵਰਗੀ ਅੱਪ-ਟੂ-ਡੇਟ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ 
- **Wolfram Alpha** - ਆਪਣੀਆਂ ਫੰਕਸ਼ਨਾਂ ਲਿਖਣ ਦੀ ਲੋੜ ਤੋਂ ਬਿਨਾਂ ਹੋਰ ਗੁੰਝਲਦਾਰ ਗਣਿਤੀ ਗਿਣਤੀਆਂ ਲਈ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ। 

ਤੁਸੀਂ ਆਪਣੇ ਕਸਟਮ ਟੂਲ ਵੀ ਬਣਾ ਸਕਦੇ ਹੋ, ਜਿਨ੍ਹਾਂ ਨੂੰ LLM ਕਾਲ ਕਰ ਸਕਦਾ ਹੈ। 

ਹੇਠਾਂ ਦਿੱਤੀ ਕੋਡ ਉਦਾਹਰਨ ਵਿੱਚ: 

- ਅਸੀਂ ਉਪਲਬਧ ਟੂਲ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੇ ਹਾਂ (brave_search, wolfram_alpha) ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਵਿੱਚ। 
- ਇੱਕ ਵਰਤੋਂਕਾਰ ਪ੍ਰੌਂਪਟ ਭੇਜੋ, ਜਿਸ ਵਿੱਚ ਕਿਸੇ ਖ਼ਾਸ ਸ਼ਹਿਰ ਦੇ ਮੌਸਮ ਬਾਰੇ ਪੁੱਛਿਆ ਗਿਆ ਹੋਵੇ। 
- LLM, Brave Search ਟੂਲ ਨੂੰ ਕਾਲ ਕਰੇਗਾ; ਜਵਾਬ ਇਸ ਤਰ੍ਹਾਂ ਦਾ ਹੋਵੇਗਾ `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*ਨੋਟ: ਇਹ ਉਦਾਹਰਨ ਸਿਰਫ਼ ਟੂਲ ਕਾਲ ਕਰਦੀ ਹੈ। ਜੇ ਤੁਸੀਂ ਨਤੀਜੇ ਪ੍ਰਾਪਤ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ, ਤਾਂ ਤੁਹਾਨੂੰ Brave API ਪੰਨੇ ’ਤੇ ਮੁਫ਼ਤ ਖਾਤਾ ਬਣਾਉਣਾ ਅਤੇ ਫੰਕਸ਼ਨ ਨੂੰ ਖ਼ੁਦ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨਾ ਪਵੇਗਾ।

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

LLM ਹੋਣ ਦੇ ਬਾਵਜੂਦ, Llama 3.1 ਦੀ ਇੱਕ ਸੀਮਾ ਇਸ ਦੀ ਬਹੁ-ਮਾਧਿਅਮ ਸਮਰੱਥਾ ਦੀ ਘਾਟ ਹੈ। ਅਰਥਾਤ, ਪ੍ਰੌਂਪਟ ਵਜੋਂ ਚਿੱਤਰਾਂ ਵਰਗੇ ਵੱਖ-ਵੱਖ ਕਿਸਮਾਂ ਦੇ ਇਨਪੁੱਟ ਵਰਤਣ ਅਤੇ ਜਵਾਬ ਦੇਣ ਦੀ ਅਸਮਰੱਥਾ। ਇਹ ਸਮਰੱਥਾ Llama 3.2 ਦੀਆਂ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਵਿੱਚੋਂ ਇੱਕ ਹੈ। ਇਹਨਾਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਵਿੱਚ ਇਹ ਵੀ ਸ਼ਾਮਲ ਹਨ: 

- ਬਹੁ-ਮਾਧਿਅਮ ਸਮਰੱਥਾ—ਟੈਕਸਟ ਅਤੇ ਚਿੱਤਰ, ਦੋਹਾਂ ਤਰ੍ਹਾਂ ਦੇ ਪ੍ਰੌਂਪਟਾਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨ ਦੀ ਸਮਰੱਥਾ 
- ਛੋਟੇ ਤੋਂ ਦਰਮਿਆਨੇ ਆਕਾਰ ਦੇ ਰੂਪ (11B ਅਤੇ 90B) - ਇਹ ਲਚਕੀਲੇ ਡਿਪਲੌਇਮੈਂਟ ਵਿਕਲਪ ਦਿੰਦਾ ਹੈ, 
- ਸਿਰਫ਼-ਟੈਕਸਟ ਵਾਲੇ ਰੂਪ (1B ਅਤੇ 3B) - ਇਸ ਨਾਲ ਮਾਡਲ ਨੂੰ ਐਜ ਉੱਤੇ ਡਿਪਲੌਇ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ / ਮੋਬਾਈਲ ਡਿਵਾਈਸਾਂ ਉੱਤੇ, ਅਤੇ ਘੱਟ ਲੇਟੈਂਸੀ ਮਿਲਦੀ ਹੈ 

ਬਹੁ-ਮਾਧਿਅਮ ਸਹਾਇਤਾ ਓਪਨ-ਸੋਰਸ ਮਾਡਲਾਂ ਦੀ ਦੁਨੀਆ ਵਿੱਚ ਇੱਕ ਵੱਡਾ ਕਦਮ ਹੈ। ਹੇਠਾਂ ਦਿੱਤੀ ਕੋਡ ਉਦਾਹਰਨ ਚਿੱਤਰ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਚਿੱਤਰ ਅਤੇ ਟੈਕਸਟ ਪ੍ਰੌਂਪਟ ਦੋਵੇਂ ਲੈਂਦੀ ਹੈ। ਕਿਉਂਕਿ Llama 3.2 90B Vision Instruct ਬੰਦ ਕਰ ਦਿੱਤਾ ਗਿਆ ਹੈ, ਇਸ ਉਦਾਹਰਨ ਵਿੱਚ ਵਰਤਿਆ ਗਿਆ ਹੈ `Llama-4-Scout-17B-16E-Instruct`, ਜੋ ਇਸ ਵੇਲੇ ਮੂਲ ਰੂਪ ਵਿੱਚ ਬਹੁ-ਮਾਧਿਅਮ ਸਮਰੱਥਾ ਵਾਲਾ ਉਪਲਬਧ ਵਿਕਲਪ ਹੈ। 


### ਬਹੁ-ਮਾਧਿਅਮ ਸਹਾਇਤਾ (Llama 3.2 ਦੀ ਧਾਰਨਾ; ਉਦਾਹਰਨ ਵਿੱਚ ਵਰਤਿਆ ਗਿਆ ਹੈ `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## ਸਿੱਖਣਾ ਇੱਥੇ ਨਹੀਂ ਰੁਕਦਾ, ਆਪਣਾ ਸਫ਼ਰ ਜਾਰੀ ਰੱਖੋ

ਇਹ ਪਾਠ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਸਾਡਾ ਇਹ ਸੰਗ੍ਰਹਿ ਵੇਖੋ: [ਜਨਰੇਟਿਵ AI ਸਿੱਖਣ ਦਾ ਸੰਗ੍ਰਹਿ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ਆਪਣੇ ਜਨਰੇਟਿਵ AI ਗਿਆਨ ਨੂੰ ਹੋਰ ਨਿਖਾਰਨ ਲਈ!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->