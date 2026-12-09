# Building Wit di Meta Family Models 

## Introduction 

Dis lesson go cover: 

- Explore di two main Meta family models - Llama 3.1 and Llama 3.2, plus di currently available alternatives wey dem dey use for di code samples (Llama 3.3 and Llama 4) 
- Understand di use-cases and scenarios for each model 
- Code sample to show di unique features of each model 


## Di Meta Family of Models 

For dis lesson, we go explore 2 models from di Meta family or "Llama Herd" - Llama 3.1 and Llama 3.2. Di runnable code examples use Llama 3.3 and Llama 4, wey be currently available alternatives for di Microsoft Foundry Models catalog.

Dem models get different variants and dem dey available for di [Microsoft Foundry Models catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Note:** GitHub Models don retire for di end of July 2026. Here na more details on how to use [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) to prototype wit AI models.

> **Note:** Di specific model versions wey dis lesson dem originally write am for (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) don retire from di Microsoft Foundry Models catalog. Di code examples wey dey below dey use `Llama-3.3-70B-Instruct` and `Llama-4-Scout-17B-16E-Instruct` as currently available alternatives for Microsoft Foundry Models catalog, so dem still dey run today.

Model Variants (as originally cover for dis lesson): 
- Llama 3.1 - 70B Instruct (retired) 
- Llama 3.1 - 405B Instruct (retired) 
- Llama 3.2 - 11B Vision Instruct (retired) 
- Llama 3.2 - 90B Vision Instruct (retired) 

Currently available alternatives wey dem dey use for di code examples: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Note: Di Llama 3 variants wey dem discuss for above na only for historical context and dem no dey available again for Microsoft Foundry Models.*

## Llama 3.1 

Llama 3.1 get 405 Billion Parameters, e fit inside di open source LLM category. 

Di model na upgrade to di earlier Llama 3 release by offering: 

- Bigger context window - 128k tokens compared to 8k tokens 
- Bigger Max Output Tokens - 4096 compared to 2048 
- Better Multilingual Support - because increase for training tokens 

Dis ones make Llama 3.1 fit handle more complex use cases when you dey build GenAI applications like: 
- Native Function Calling - di ability to call external tools and functions outside di LLM workflow
- Better RAG Performance - because of di higher context window 
- Synthetic Data Generation - di ability to create correct data for tasks like fine-tuning 

### Native Function Calling 

Llama 3.1 don fine-tune make e dey more effective for to make function or tool calls. E get two built-in tools wey di model fit identify say e need to use dem based on di prompt from di user. Dis tools na: 

- **Brave Search** - Fit use am to get up-to-date information like weather by perform web search 
- **Wolfram Alpha** - Fit use am for more complex mathematical calculations so you no go need write your own functions. 

You fit create your own custom tools wey di LLM fit call too. 

For di code example wey dey below: 

- We define di available tools (brave_search, wolfram_alpha) for di system prompt. 
- Send user prompt wey dey ask about weather for some city. 
- Di LLM go respond wit tool call to di Brave Search tool wey go look like dis `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Note: Dis example na just to make di tool call, if you want get di results, you go need create free account for Brave API page and define di function itself.*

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

Even though e still be LLM, one limitation for Llama 3.1 na say e no get multimodality. Dat one mean say e no fit use different types of input like images as prompts and give responses. Dis ability na one of di main features of Llama 3.2. Di features still include: 

- Multimodality - e fit evaluate both text and image prompts 
- Small to Medium size variations (11B and 90B) - dis one give flexible deployment options, 
- Text-only variations (1B and 3B) - dis one make di model fit deploy for edge / mobile devices and e get low latency 

Di multimodal support na big step for di world of open source models. Di code example wey dey below take both image and text prompt to get analysis of di image. Because Llama 3.2 90B Vision Instruct don retire, di example dey use `Llama-4-Scout-17B-16E-Instruct`, a currently available native multimodal alternative. 


### Multimodal Support (Llama 3.2 concept; example dey use `Llama-4-Scout-17B-16E-Instruct`)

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

## Learning no stop for here, continue di journey

After you finish dis lesson, check our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue to level up your Generative AI knowledge!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->