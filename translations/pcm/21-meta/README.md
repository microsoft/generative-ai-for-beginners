# Build wit di Meta Family Models 

## Introduction 

Dis lesson go cover: 

- Exploring di two main Meta family models - Llama 3.1 and Llama 3.2, plus di alternatives wey dey available now wey dem use for di code samples (Llama 3.3 and Llama 4) 
- Understanding di use-cases and situations for each model 
- Code sample to show di special features of each model 


## Di Meta Family of Models 

For dis lesson, we go explore 2 models from di Meta family or "Llama Herd" - Llama 3.1 and Llama 3.2. Di code examples wey dey already use hosted Llama 3.3 and Llama 4 offers, but dem still dey blocked for di six-month learning period wey dem describe below.

Dis models get different versions and you fit find dem for di [Microsoft Foundry Models catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Note:** GitHub Models retire for end of July 2026. Here get more details about how to use [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) to try out AI models.

> **Lifecycle blocker (checked 11 December 2026):** Di hosted `Llama-3.3-70B-Instruct` and `Llama-4-Scout-17B-16E-Instruct` offers wey dem use below go retire **3 February 2027**, before di **11 June 2027** cutoff. Di generation choices no change because dem never confirm any compatible Meta replacement wey meet di required time period. See di [provider lifecycle review](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Dis no mean say downloadable Llama weights don retire, or say another publisher na equivalent replacement for dis Meta lesson.

To unblock di hosted lab, one maintainer need to choose hosting method from di same publisher wey get documented lifecycle: either approved managed-compute deployment or separate local runtime wey get support. Confirm di Llama licence, accelerator or local hardware requirements, cost, and di tool-calling and image-input behavior wey dem use below before you change di code. Di schedule wey dem check no list any replacement for dis hosted offers; no switch to another publisher or assume say downloading weights prove say di hosted lab still dey work.

No Meta/Llama entry show for di Foundry Local catalog wey dem check for dis
review. No Foundry Local replacement or working local tool/vision lab dey claimed.
See di [local compatibility matrix](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Model Variants (as dem originally cover am for dis lesson): 
- Llama 3.1 - 70B Instruct (retired) 
- Llama 3.1 - 405B Instruct (retired) 
- Llama 3.2 - 11B Vision Instruct (retired) 
- Llama 3.2 - 90B Vision Instruct (retired) 

Alternatives wey dey available now wey dem use for di code examples: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Note: Dem keep di Llama 3 versions wey we talk about above for historical context, but dem no dey available again for Microsoft Foundry Models.*

## Llama 3.1 

Wit 405 Billion Parameters, Llama 3.1 dey inside di open source LLM category. 

Di model na upgrade to di earlier Llama 3 release because e get: 

- Bigger context window - 128k tokens instead of 8k tokens 
- Bigger Max Output Tokens - 4096 instead of 2048 
- Better Multilingual Support - because dem increase di training tokens 

Dis things help Llama 3.1 handle more complex use cases wen dem dey build GenAI applications, including: 
- Native Function Calling - di ability to call external tools and functions outside di LLM workflow
- Better RAG Performance - because di context window bigger 
- Synthetic Data Generation - di ability to create useful data for tasks like fine-tuning 

### Native Function Calling 

Dem fine-tune Llama 3.1 so e fit make function or tool calls better. E also get two built-in tools wey di model fit identify say e need to use based on di user prompt. Dis tools na: 

- **Brave Search** - You fit use am to get current information like weather by doing web search 
- **Wolfram Alpha** - You fit use am for more complex maths calculations, so you no need to write your own functions. 

You fit still create your own custom tools wey di LLM fit call. 

For di code example below: 

- We define di tools wey dey available (brave_search, wolfram_alpha) for di system prompt. 
- Send user prompt wey ask about di weather for one particular city. 
- Di LLM go respond wit tool call to di Brave Search tool, wey go look like dis `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Note: Dis example only make di tool call. If you wan get di results, you go need create free account for di Brave API page and define di function itself.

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

Even though e be LLM, one limitation of Llama 3.1 na say e no get multimodality. Dat mean e no fit use different types of input, like images, as prompts and give responses. Dis ability na one of di main features of Llama 3.2. Di features also include: 

- Multimodality - e fit assess both text and image prompts 
- Small to Medium size versions (11B and 90B) - dis dey provide flexible deployment options, 
- Text-only versions (1B and 3B) - dis allow dem deploy di model for edge / mobile devices and e dey provide low latency 

Di multimodal support na big step for di world of open source models. Di code example below use both image and text prompt to get analysis of di image. Since dem don retire Llama 3.2 90B Vision Instruct, di example use `Llama-4-Scout-17B-16E-Instruct`, one alternative wey dey available now and get native multimodal support. 


### Multimodal Support (Llama 3.2 concept; example use `Llama-4-Scout-17B-16E-Instruct`)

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

## Learning no stop here; continue di journey

After you finish dis lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue to improve your Generative AI knowledge!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->