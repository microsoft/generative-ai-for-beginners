# ਮੈਟਾ ਪਰਿਵਾਰ ਕੁੱਲ ਮਾਡਲਾਂ ਨਾਲ ਬਣਾਉਣਾ

## ਪਰਿਚਯ

ਇਹ ਪਾਠ ਕਵਰ ਕਰੇਗਾ:

- ਮੈਟਾ ਪਰਿਵਾਰ ਦੇ ਦੋ ਮੁੱਖ ਮਾਡਲਾਂ—Llama 3.1 ਅਤੇ Llama 3.2—ਦੀ ਪੜਚੋਲ, ਨਾਲ ਹੀ ਕੋਡ ਨਮੂਨਿਆਂ ਵਿੱਚ ਵਰਤੇ ਗਏ ਮੌਜੂਦਾ ਉਪਲਬਧ ਵਿਕਲਪ (Llama 3.3 ਅਤੇ Llama 4)
- ਹਰੇਕ ਮਾਡਲ ਦੇ ਵਰਤੋਂ ਦੇ ਮਾਮਲਿਆਂ ਅਤੇ ਦ੍ਰਿਸ਼ਾਂ ਨੂੰ ਸਮਝਣਾ
- ਹਰੇਕ ਮਾਡਲ ਦੀਆਂ ਵਿਲੱਖਣ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦਿਖਾਉਣ ਲਈ ਕੋਡ ਨਮੂਨਾ 


## ਮੈਟਾ ਪਰਿਵਾਰ ਦੇ ਮਾਡਲ

ਇਸ ਪਾਠ ਵਿੱਚ, ਅਸੀਂ Meta ਪਰਿਵਾਰ ਜਾਂ “Llama Herd” ਦੇ 2 ਮਾਡਲਾਂ ਦੀ ਪੜਚੋਲ ਕਰਾਂਗੇ - Llama 3.1 ਅਤੇ Llama 3.2। ਚਲਾਏ ਜਾ ਸਕਣ ਵਾਲੇ ਕੋਡ ਉਦਾਹਰਨਾਂ ਵਿੱਚ Llama 3.3 ਅਤੇ Llama 4 ਵਰਤੇ ਗਏ ਹਨ, ਜੋ ਇਸ ਸਮੇਂ Microsoft Foundry Models ਕੈਟਾਲਾਗ ਵਿੱਚ ਉਪਲਬਧ ਵਿਕਲਪ ਹਨ।

ਇਹ ਮਾਡਲ ਵੱਖ-ਵੱਖ ਰੂਪਾਂ ਵਿੱਚ ਹੁੰਦੇ ਹਨ ਅਤੇ [Microsoft Foundry Models catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ਵਿੱਚ ਉਪਲਬਧ ਹਨ।

> **ਨੋਟ:** GitHub ਮਾਡਲ ਜੁਲਾਈ 2026 ਦੇ ਅੰਤ ਵਿੱਚ ਬੰਦ ਕਰ ਦਿੱਤੇ ਗਏ ਸਨ। AI ਮਾਡਲਾਂ ਨਾਲ ਪ੍ਰੋਟੋਟਾਈਪ ਬਣਾਉਣ ਲਈ [Microsoft Foundry ਮਾਡਲਾਂ](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ਦੀ ਵਰਤੋਂ ਕਰਨ ਬਾਰੇ ਹੋਰ ਜਾਣਕਾਰੀ ਇੱਥੇ ਹੈ।

> **ਨੋਟ:** ਇਸ ਪਾਠ ਲਈ ਮੂਲ ਰੂਪ ਵਿੱਚ ਵਰਤੇ ਗਏ ਖਾਸ ਮਾਡਲ ਸੰਸਕਰਣ (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) ਨੂੰ ਹੁਣ Microsoft Foundry Models ਕੈਟਾਲਾਗ ਤੋਂ ਹਟਾ ਦਿੱਤਾ ਗਿਆ ਹੈ। ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕੋਡ ਉਦਾਹਰਨਾਂ Microsoft Foundry Models ਕੈਟਾਲਾਗ ਵਿੱਚ ਇਸ ਵੇਲੇ ਉਪਲਬਧ ਵਿਕਲਪਾਂ ਵਜੋਂ `Llama-3.3-70B-Instruct` ਅਤੇ `Llama-4-Scout-17B-16E-Instruct` ਦੀ ਵਰਤੋਂ ਕਰਦੀਆਂ ਹਨ, ਇਸ ਲਈ ਇਹ ਅੱਜ ਵੀ ਚੱਲਦੀਆਂ ਹਨ।

ਮਾਡਲਾਂ ਦੇ ਵੱਖ-ਵੱਖ ਰੂਪ (ਜਿਵੇਂ ਕਿ ਇਸ ਪਾਠ ਵਿੱਚ ਮੂਲ ਤੌਰ 'ਤੇ ਸ਼ਾਮਲ ਕੀਤੇ ਗਏ ਸਨ): 
- Llama 3.1 - 70B Instruct (ਸੇਵਾਮੁਕਤ) 
- Llama 3.1 - 405B Instruct (ਸੇਵਾਮੁਕਤ) 
- Llama 3.2 - 11B Vision Instruct (ਸੇਵਾਮੁਕਤ) 
- Llama 3.2 - 90B Vision Instruct (ਸੇਵਾਮੁਕਤ) 

ਕੋਡ ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਇਸ ਵੇਲੇ ਵਰਤੇ ਜਾਂਦੇ ਉਪਲਬਧ ਵਿਕਲਪ: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*ਨੋਟ: ਉੱਪਰ ਚਰਚਿਤ Llama 3 ਰੂਪ ਇਤਿਹਾਸਕ ਸੰਦਰਭ ਲਈ ਰੱਖੇ ਗਏ ਹਨ ਅਤੇ ਹੁਣ Microsoft Foundry Models ਵਿੱਚ ਉਪਲਬਧ ਨਹੀਂ ਹਨ।*

## ਲੰਮਾ 3.1

405 ਬਿਲੀਅਨ ਪੈਰਾਮੀਟਰਾਂ ਦੇ ਨਾਲ, ਲੰਮਾ 3.1 ਖੁੱਲ੍ਹੇ ਸਰੋਤ LLM ਸ਼੍ਰੇਣੀ ਵਿੱਚ ਆਉਂਦਾ ਹੈ।

ਇਹ ਮਾਡਲ ਪਹਿਲਾਂ ਜਾਰੀ ਕੀਤੇ ਲੰਮਾ 3 ਵਿੱਚ ਸਰਾੰਮ ਤੋਂ ਅੱਪਗਰੇਡ ਹੈ:

- ਵੱਡਾ ਸੰਦਰਭ ਵਿੰਡੋ - 128k ਟੋਕਨ ਮੁਕਾਬਲੇ 8k ਟੋਕਨ
- ਵੱਡਾ ਅਧਿਕਤਮ ਆਉਟਪੁੱਟ ਟੋਕਨ - 4096 ਮੁਕਾਬਲੇ 2048
- ਵਧੀਆ ਬਹੁਭਾਸ਼ੀ ਸਮਰਥਨ - ਟ੍ਰੇਨਿੰਗ ਟੋਕਨਾਂ ਵਿੱਚ ਵਾਧੇ ਕਾਰਨ

ਇਹ ਲੰਮਾ 3.1 ਨੂੰ ਜਨਰੇਟਿਵ AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ ਵੇਲੇ ਹੋਰ ਜਟਿਲ ਵਰਤੋਂ ਦੇ ਕੇਸਾਂ ਨੂੰ ਸੰਭਾਲਣ ਯੋਗ ਬਣਾਉਂਦੇ ਹਨ, ਜਿਵੇਂ:
- ਮੂਲ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ - ਬਾਹਰੀ ਟੂਲਾਂ ਅਤੇ ਫੰਕਸ਼ਨਾਂ ਨੂੰ LLM ਵਰਕਫਲੋ ਤੋਂ ਬਾਹਰ ਕਾਲ ਕਰਨ ਦੀ ਸਮਰਥਾ
- ਵਧੀਆ RAG ਪ੍ਰਦਰਸ਼ਨ - ਵੱਡੇ ਸੰਦਰਭ ਵਿੰਡੋ ਕਾਰਨ
- ਸਿੰਥੇਟਿਕ ਡਾਟਾ ਪੈਦਾਵਾਰ - ਜਿਵੇਂ ਸੁਧਾਰ ਲਈ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਡਾਟਾ ਬਣਾਉਣ ਦੀ ਸਮਰਥਾ

### ਮੂਲ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ

ਲੰਮਾ 3.1 ਨੂੰ ਫੰਕਸ਼ਨ ਜਾਂ ਟੂਲ ਕਾਲਾਂ ਨੂੰ ਬਿਹਤਰ ਤਰੀਕੇ ਨਾਲ ਕਰਨ ਲਈ ਸੁਧਾਰਿਆ ਗਿਆ ਹੈ। ਇਹਦੇ ਵਿੱਚ ਦੋ ਅੰਦਰੂਨੀ ਟੂਲ ਹਨ ਜੋ ਮਾਡਲ ਵਰਤੋਂਕਾਰ ਦੀ ਪ੍ਰੰਪਟ ਨੂੰ ਦੇਖ ਕੇ ਵਰਤੋਂ ਲਈ ਪਹਚਾਣ ਸਕਦਾ ਹੈ। ਇਹ ਟੂਲ ਹਨ:

- **Brave Search** - ਵੈੱਬ ਖੋਜ ਕਰਕੇ ਤਾਜ਼ਾ ਜਾਣਕਾਰੀ ਜਿਵੇਂ ਮੌਸਮ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ
- **Wolfram Alpha** - ਕੁਝ ਹੋਰ ਜਟਿਲ ਗਣਿਤੀ ਗਣਨਾਵਾਂ ਲਈ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ, ਇਸ ਲਈ ਆਪਣੀਆਂ ਫੰਕਸ਼ਨਾਂ ਨੂੰ ਲਿਖਣ ਦੀ ਜ਼ਰੂਰਤ ਨਹੀਂ ਹੁੰਦੀ।

ਤੁਸੀਂ ਆਪਣੇ ਖ਼ਾਸ ਟੂਲ ਵੀ ਬਣਾ ਸਕਦੇ ਹੋ ਜੋ LLM ਕਾਲ ਕਰ ਸਕਦਾ ਹੈ।

ਹੇਠਾਂ ਦਿੱਤੇ ਕੋਡ ਉਦਾਹਰਨ ਵਿੱਚ:

- ਅਸੀਂ ਪ੍ਰਣਾਲੀ ਪ੍ਰੰਪਟ ਵਿੱਚ ਉਪਲਬਧ ਟੂਲ (brave_search, wolfram_alpha) ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੇ ਹਾਂ।
- ਵਰਤੋਂਕਾਰ ਤੋਂ ਮੌਸਮ ਬਾਰੇ ਪ੍ਰੰਪਟ ਭੇਜਦੇ ਹਾਂ ਜੋ ਕਿਸੇ ਵਿਸ਼ੇਸ਼ ਸ਼ਹਿਰ ਲਈ ਹੁੰਦੀ ਹੈ।
- LLM ਇੱਕ Brave Search ਟੂਲ ਨੂੰ ਕਾਲ ਨਾਲ ਜਵਾਬ ਦੇਵੇਗਾ ਜਿਸਦਾ ਰੂਪ ਇਹ ਹੋਵੇਗਾ `<|python_tag|>brave_search.call(query="Stockholm weather")`

*ਨੋਟ: ਇਹ ਉਦਾਹਰਨ ਸਿਰਫ ਟੂਲ ਕਾਲ ਕਰਦੀ ਹੈ, ਜੇਕਰ ਤੁਸੀਂ ਨਤੀਜੇ ਪ੍ਰਾਪਤ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ, ਤਾਂ ਤੁਹਾਨੂੰ Brave API ਪੇਜ 'ਤੇ ਮੁਫ਼ਤ ਖਾਤਾ ਬਣਾਉਣਾ ਪਵੇਗਾ ਅਤੇ ਫੰਕਸ਼ਨ ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨਾ ਪਵੇਗਾ।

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

## ਲੰਮਾ 3.2

ਇੱਕ LLM ਹੋਣ ਦੇ ਬਾਵਜੂਦ, ਲੰਮਾ 3.1 ਦੀ ਇੱਕ ਸੀਮਾ ਹੈ ਇਸ ਦੀ ਬਹੁ-ਮੋਡਾਲਿਟੀ ਦੀ ਘਾਟ। ਜਿਸਦਾ ਅਰਥ ਹੈ ਕਿ ਇਹ ਭਿੰਨ ਪ੍ਰਕਾਰ ਦੇ ਇਨਪੁਟ ਜਿਵੇਂ ਚਿੱਤਰਾਂ ਨੂੰ ਪ੍ਰੰਪਟ ਵਜੋਂ ਵਰਤ ਕੇ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰਥ ਹੈ। ਇਹ ਸਮਰਥਾ ਲੰਮਾ 3.2 ਦੀ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਵਿੱਚੋਂ ਇੱਕ ਹੈ। ਇਹ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਇਹਨਾਂ ਵਿੱਚ ਸ਼ਾਮਿਲ ਹਨ:

- ਬਹੁ-ਮੋਡਾਲਿਟੀ - ਇਨਪੁਟ ਵਜੋਂ ਦੋਹਾਂ ਟੈਕਸਟ ਅਤੇ ਚਿੱਤਰ ਪ੍ਰੰਪਟਾਂ ਨੂੰ ਮੂਲਾਂਕਣ ਕਰਨ ਦੀ ਸਮਰਥਾ
- ਛੋਟੇ ਤੋ ਮੱਧਮਾਕਾਰ (11B ਅਤੇ 90B) ਵਿਰੀਅਸ਼ਨ - ਇਹ ਲਚਕੀਲੇ ਤਰੀਕੇ ਨਾਲ ਤਾਇਨਾਤ ਕਰਨ ਦੇ ਵਿਕਲਪ ਦਿੰਦਾ ਹੈ,
- ਸਿਰਫ ਟੈਕਸਟ (1B ਅਤੇ 3B) ਵਿਰੀਅਸ਼ਨ - ਇਹ ਮਾਡਲ ਨੂੰ ਐਜ ਜਾਂ ਮੋਬਾਈਲ ਡਿਵਾਈਸਾਂ 'ਤੇ ਤਾਇਨਾਤ ਕਰਨ ਦੀ ਆਗਿਆ ਦਿੰਦਾ ਹੈ ਅਤੇ ਘੱਟ ਲੇਟੈਂਸੀ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ

ਬਹੁ-ਮਾਧਿਅਮੀ ਸਹਾਇਤਾ ਖੁੱਲ੍ਹੇ ਸਰੋਤ ਮਾਡਲਾਂ ਦੀ ਦੁਨੀਆ ਵਿੱਚ ਇੱਕ ਵੱਡਾ ਕਦਮ ਹੈ। ਹੇਠਾਂ ਦਿੱਤੀ ਕੋਡ ਉਦਾਹਰਨ ਚਿੱਤਰ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਇੱਕ ਚਿੱਤਰ ਅਤੇ ਟੈਕਸਟ ਪ੍ਰੌਂਪਟ ਦੋਵਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ। ਕਿਉਂਕਿ Llama 3.2 90B Vision Instruct ਨੂੰ ਰਿਟਾਇਰ ਕਰ ਦਿੱਤਾ ਗਿਆ ਹੈ, ਇਸ ਲਈ ਉਦਾਹਰਨ `Llama-4-Scout-17B-16E-Instruct` ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ, ਜੋ ਇਸ ਵੇਲੇ ਉਪਲਬਧ ਇੱਕ ਮੂਲ ਰੂਪ ਵਿੱਚ ਬਹੁ-ਮਾਧਿਅਮੀ ਵਿਕਲਪ ਹੈ। 


### ਬਹੁ-ਮਾਧਿਅਮ ਸਹਾਇਤਾ (Llama 3.2 ਸੰਕਲਪ; ਉਦਾਹਰਨ `Llama-4-Scout-17B-16E-Instruct` ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ)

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

## ਸਿੱਖਣਾ ਇਹਥੇ ਨਹੀਂ ਰੁਕਦਾ, ਯਾਤਰਾ ਜਾਰੀ ਰੱਖੋ

ਇਸ ਪਾਠ ਨੂੰ ਪੂਰਾ ਕਰਨ ਦੇ ਬਾਅਦ, ਸਾਡੇ [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ਨੂੰ ਵੇਖੋ ਤਾਂ ਜੋ ਆਪਣੀ ਜਨਰੇਟਿਵ AI ਗਿਆਨ ਵਿੱਚ ਵਾਧਾ ਕਰਦੇ ਰਹੋ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->