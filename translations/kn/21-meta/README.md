# Meta ಕುಟುಂಬದ ಮಾದರಿಗಳೊಂದಿಗೆ ನಿರ್ಮಾಣ 

## ಪರಿಚಯ 

ಈ ಪಾಠದಲ್ಲಿ ಇವುಗಳನ್ನು ಒಳಗೊಳ್ಳಲಾಗುತ್ತದೆ: 

- Meta ಕುಟುಂಬದ ಎರಡು ಮುಖ್ಯ ಮಾದರಿಗಳಾದ Llama 3.1 ಮತ್ತು Llama 3.2, ಜೊತೆಗೆ ಕೋಡ್ ಮಾದರಿಗಳಲ್ಲಿ ಬಳಸಲಾದ ಪ್ರಸ್ತುತ ಲಭ್ಯವಿರುವ ಪರ್ಯಾಯಗಳಾದ Llama 3.3 ಮತ್ತು Llama 4 ಅನ್ನು ಅನ್ವೇಷಿಸುವುದು 
- ಪ್ರತಿ ಮಾದರಿಯ ಬಳಕೆಯ ಸಂದರ್ಭಗಳು ಮತ್ತು ಸನ್ನಿವೇಶಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು 
- ಪ್ರತಿ ಮಾದರಿಯ ವಿಶಿಷ್ಟ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ತೋರಿಸುವ ಕೋಡ್ ಮಾದರಿ 


## Meta ಕುಟುಂಬದ ಮಾದರಿಗಳು 

ಈ ಪಾಠದಲ್ಲಿ, ನಾವು Meta ಕುಟುಂಬದ ಅಥವಾ "Llama Herd"ನ 2 ಮಾದರಿಗಳಾದ Llama 3.1 ಮತ್ತು Llama 3.2 ಅನ್ನು ಅನ್ವೇಷಿಸುತ್ತೇವೆ. ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಕೋಡ್ ಉದಾಹರಣೆಗಳು Llama 3.3 ಮತ್ತು Llama 4 ಅನ್ನು ಬಳಸುತ್ತವೆ; ಇವು ಪ್ರಸ್ತುತ Microsoft Foundry Models ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಲಭ್ಯವಿರುವ ಪರ್ಯಾಯಗಳಾಗಿವೆ.

ಈ ಮಾದರಿಗಳು ವಿವಿಧ ರೂಪಾಂತರಗಳಲ್ಲಿ ಬರುತ್ತವೆ ಮತ್ತು [Microsoft Foundry Models ಕ್ಯಾಟಲಾಗ್](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)ನಲ್ಲಿ ಲಭ್ಯವಿವೆ.

> **ಸೂಚನೆ:** GitHub Models ಅನ್ನು ಜುಲೈ 2026ರ ಕೊನೆಯಲ್ಲಿ ನಿವೃತ್ತಿಗೊಳಿಸಲಾಯಿತು. AI ಮಾದರಿಗಳೊಂದಿಗೆ ಮೂಲಮಾದರಿಗಳನ್ನು ನಿರ್ಮಿಸಲು [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ಬಳಸುವ ಕುರಿತು ಹೆಚ್ಚಿನ ವಿವರಗಳು ಇಲ್ಲಿವೆ.

> **ಸೂಚನೆ:** ಈ ಪಾಠವನ್ನು ಮೂಲತಃ ಬರೆಯಲಾಗಿದ್ದ ನಿರ್ದಿಷ್ಟ ಮಾದರಿ ಆವೃತ್ತಿಗಳಾದ (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) ಅನ್ನು ನಂತರ Microsoft Foundry Models ಕ್ಯಾಟಲಾಗ್‌ನಿಂದ ನಿವೃತ್ತಿಗೊಳಿಸಲಾಗಿದೆ. ಕೆಳಗಿನ ಕೋಡ್ ಉದಾಹರಣೆಗಳು Microsoft Foundry Models ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಪ್ರಸ್ತುತ ಲಭ್ಯವಿರುವ ಪರ್ಯಾಯಗಳಾಗಿ `Llama-3.3-70B-Instruct` ಮತ್ತು `Llama-4-Scout-17B-16E-Instruct` ಅನ್ನು ಬಳಸುತ್ತವೆ; ಆದ್ದರಿಂದ ಅವು ಇಂದಿಗೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ.

ಮಾದರಿ ರೂಪಾಂತರಗಳು (ಈ ಪಾಠದಲ್ಲಿ ಮೂಲತಃ ಒಳಗೊಂಡಂತೆ): 
- Llama 3.1 - 70B Instruct (ನಿವೃತ್ತಿಗೊಳಿಸಲಾಗಿದೆ) 
- Llama 3.1 - 405B Instruct (ನಿವೃತ್ತಿಗೊಳಿಸಲಾಗಿದೆ) 
- Llama 3.2 - 11B Vision Instruct (ನಿವೃತ್ತಿಗೊಳಿಸಲಾಗಿದೆ) 
- Llama 3.2 - 90B Vision Instruct (ನಿವೃತ್ತಿಗೊಳಿಸಲಾಗಿದೆ) 

ಕೋಡ್ ಉದಾಹರಣೆಗಳಲ್ಲಿ ಬಳಸಲಾದ ಪ್ರಸ್ತುತ ಲಭ್ಯವಿರುವ ಪರ್ಯಾಯಗಳು: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*ಸೂಚನೆ: ಮೇಲೆ ಚರ್ಚಿಸಲಾದ Llama 3 ರೂಪಾಂತರಗಳನ್ನು ಐತಿಹಾಸಿಕ ಸಂದರ್ಭಕ್ಕಾಗಿ ಉಳಿಸಿಕೊಳ್ಳಲಾಗಿದೆ ಮತ್ತು Microsoft Foundry Modelsನಲ್ಲಿ ಇನ್ನು ಮುಂದೆ ಲಭ್ಯವಿಲ್ಲ.*

## Llama 3.1 

405 ಬಿಲಿಯನ್ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಹೊಂದಿರುವ Llama 3.1 ಮುಕ್ತ ಮೂಲ LLM ವರ್ಗಕ್ಕೆ ಸೇರುತ್ತದೆ. 

ಹಿಂದಿನ Llama 3 ಬಿಡುಗಡೆಯನ್ನು ಈ ಕೆಳಗಿನವುಗಳನ್ನು ಒದಗಿಸುವ ಮೂಲಕ ಈ ಮಾದರಿ ಸುಧಾರಿಸುತ್ತದೆ: 

- ದೊಡ್ಡ ಸಂದರ್ಭ ವಿಂಡೋ - 8k ಟೋಕನ್‌ಗಳಿಗೆ ಹೋಲಿಸಿದರೆ 128k ಟೋಕನ್‌ಗಳು 
- ಹೆಚ್ಚಿನ ಗರಿಷ್ಠ ಔಟ್‌ಪುಟ್ ಟೋಕನ್‌ಗಳು - 2048ಕ್ಕೆ ಹೋಲಿಸಿದರೆ 4096 
- ಉತ್ತಮ ಬಹುಭಾಷಾ ಬೆಂಬಲ - ತರಬೇತಿ ಟೋಕನ್‌ಗಳ ಹೆಚ್ಚಳದಿಂದಾಗಿ 

ಇವು GenAI ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವಾಗ Llama 3.1 ಹೆಚ್ಚು ಸಂಕೀರ್ಣ ಬಳಕೆಯ ಸಂದರ್ಭಗಳನ್ನು ನಿರ್ವಹಿಸಲು ನೆರವಾಗುತ್ತವೆ; ಅವುಗಳಲ್ಲಿ ಇವು ಸೇರಿವೆ: 
- ಸ್ಥಳೀಯ ಫಂಕ್ಷನ್ ಕರೆ ಮಾಡುವಿಕೆ - LLM ಕಾರ್ಯಪ್ರವಾಹದ ಹೊರಗಿನ ಬಾಹ್ಯ ಪರಿಕರಗಳು ಮತ್ತು ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಕರೆಯುವ ಸಾಮರ್ಥ್ಯ
- ಉತ್ತಮ RAG ಕಾರ್ಯಕ್ಷಮತೆ - ಹೆಚ್ಚಿನ ಸಂದರ್ಭ ವಿಂಡೋದಿಂದಾಗಿ 
- ಕೃತಕ ಡೇಟಾ ರಚನೆ - ಫೈನ್-ಟ್ಯೂನಿಂಗ್‌ನಂತಹ ಕಾರ್ಯಗಳಿಗಾಗಿ ಪರಿಣಾಮಕಾರಿ ಡೇಟಾವನ್ನು ರಚಿಸುವ ಸಾಮರ್ಥ್ಯ 

### ಸ್ಥಳೀಯ ಫಂಕ್ಷನ್ ಕರೆ ಮಾಡುವಿಕೆ 

ಫಂಕ್ಷನ್ ಅಥವಾ ಪರಿಕರ ಕರೆಗಳನ್ನು ಹೆಚ್ಚು ಪರಿಣಾಮಕಾರಿಯಾಗಿ ಮಾಡುವಂತೆ Llama 3.1 ಅನ್ನು ಫೈನ್-ಟ್ಯೂನ್ ಮಾಡಲಾಗಿದೆ. ಬಳಕೆದಾರರ ಪ್ರಾಂಪ್ಟ್ ಆಧರಿಸಿ ಬಳಸಬೇಕಾದವು ಎಂದು ಮಾದರಿ ಗುರುತಿಸಬಹುದಾದ ಎರಡು ಅಂತರ್ನಿರ್ಮಿತ ಪರಿಕರಗಳೂ ಇದರಲ್ಲಿವೆ. ಈ ಪರಿಕರಗಳು: 

- **Brave Search** - ವೆಬ್ ಹುಡುಕಾಟ ಮಾಡುವ ಮೂಲಕ ಹವಾಮಾನದಂತಹ ನವೀಕೃತ ಮಾಹಿತಿಯನ್ನು ಪಡೆಯಲು ಇದನ್ನು ಬಳಸಬಹುದು 
- **Wolfram Alpha** - ಹೆಚ್ಚು ಸಂಕೀರ್ಣ ಗಣಿತೀಯ ಲೆಕ್ಕಾಚಾರಗಳಿಗೆ ಇದನ್ನು ಬಳಸಬಹುದು; ಇದರಿಂದ ನಿಮ್ಮದೇ ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಬರೆಯುವ ಅಗತ್ಯವಿಲ್ಲ. 

LLM ಕರೆಯಬಹುದಾದ ನಿಮ್ಮದೇ ಕಸ್ಟಮ್ ಪರಿಕರಗಳನ್ನು ಸಹ ನೀವು ರಚಿಸಬಹುದು. 

ಕೆಳಗಿನ ಕೋಡ್ ಉದಾಹರಣೆಯಲ್ಲಿ: 

- ಸಿಸ್ಟಂ ಪ್ರಾಂಪ್ಟ್‌ನಲ್ಲಿ ಲಭ್ಯವಿರುವ ಪರಿಕರಗಳನ್ನು (brave_search, wolfram_alpha) ನಾವು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತೇವೆ. 
- ನಿರ್ದಿಷ್ಟ ನಗರದ ಹವಾಮಾನದ ಕುರಿತು ಕೇಳುವ ಬಳಕೆದಾರರ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಕಳುಹಿಸುತ್ತೇವೆ. 
- LLM Brave Search ಪರಿಕರಕ್ಕೆ ಪರಿಕರ ಕರೆಯೊಂದಿಗೆ ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತದೆ; ಅದು ಈ ರೀತಿ ಕಾಣುತ್ತದೆ `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*ಸೂಚನೆ: ಈ ಉದಾಹರಣೆಯು ಪರಿಕರ ಕರೆಯನ್ನು ಮಾತ್ರ ಮಾಡುತ್ತದೆ; ಫಲಿತಾಂಶಗಳನ್ನು ಪಡೆಯಲು ಬಯಸಿದರೆ, ನೀವು Brave API ಪುಟದಲ್ಲಿ ಉಚಿತ ಖಾತೆಯನ್ನು ರಚಿಸಿ, ಫಂಕ್ಷನ್ ಅನ್ನು ನೀವೇ ವ್ಯಾಖ್ಯಾನಿಸಬೇಕು.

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

LLM ಆಗಿದ್ದರೂ, Llama 3.1ರ ಒಂದು ಮಿತಿಯೆಂದರೆ ಬಹುಮಾದ್ಯಮ ಸಾಮರ್ಥ್ಯದ ಕೊರತೆ. ಅಂದರೆ, ಪ್ರಾಂಪ್ಟ್‌ಗಳಾಗಿ ಚಿತ್ರಗಳಂತಹ ವಿವಿಧ ರೀತಿಯ ಇನ್‌ಪುಟ್‌ಗಳನ್ನು ಬಳಸಲು ಮತ್ತು ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ನೀಡಲು ಸಾಧ್ಯವಾಗದಿರುವುದು. ಈ ಸಾಮರ್ಥ್ಯವು Llama 3.2ರ ಪ್ರಮುಖ ವೈಶಿಷ್ಟ್ಯಗಳಲ್ಲಿ ಒಂದಾಗಿದೆ. ಈ ವೈಶಿಷ್ಟ್ಯಗಳಲ್ಲಿ ಇವುಗಳೂ ಸೇರಿವೆ: 

- ಬಹುಮಾದ್ಯಮ ಸಾಮರ್ಥ್ಯ - ಪಠ್ಯ ಮತ್ತು ಚಿತ್ರ ಎರಡೂ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಮೌಲ್ಯಮಾಪನ ಮಾಡುವ ಸಾಮರ್ಥ್ಯ 
- ಸಣ್ಣದಿಂದ ಮಧ್ಯಮ ಗಾತ್ರದ ರೂಪಾಂತರಗಳು (11B ಮತ್ತು 90B) - ಇದು ಹೊಂದಿಕೊಳ್ಳುವ ನಿಯೋಜನಾ ಆಯ್ಕೆಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ, 
- ಪಠ್ಯ-ಮಾತ್ರ ರೂಪಾಂತರಗಳು (1B ಮತ್ತು 3B) - ಇದು ಮಾದರಿಯನ್ನು ಎಡ್ಜ್ / ಮೊಬೈಲ್ ಸಾಧನಗಳಲ್ಲಿ ನಿಯೋಜಿಸಲು ಅನುವು ಮಾಡಿಕೊಡುತ್ತದೆ ಮತ್ತು ಕಡಿಮೆ ಲೇಟೆನ್ಸಿಯನ್ನು ಒದಗಿಸುತ್ತದೆ 

ಬಹುಮಾದ್ಯಮ ಬೆಂಬಲವು ಮುಕ್ತ ಮೂಲ ಮಾದರಿಗಳ ಜಗತ್ತಿನಲ್ಲಿ ಒಂದು ದೊಡ್ಡ ಹೆಜ್ಜೆಯಾಗಿದೆ. ಕೆಳಗಿನ ಕೋಡ್ ಉದಾಹರಣೆಯು ಚಿತ್ರದ ವಿಶ್ಲೇಷಣೆ ಪಡೆಯಲು ಚಿತ್ರ ಮತ್ತು ಪಠ್ಯ ಪ್ರಾಂಪ್ಟ್ ಎರಡನ್ನೂ ಬಳಸುತ್ತದೆ. Llama 3.2 90B Vision Instruct ಅನ್ನು ನಿವೃತ್ತಿಗೊಳಿಸಿರುವುದರಿಂದ, ಉದಾಹರಣೆಯಲ್ಲಿ ಪ್ರಸ್ತುತ ಲಭ್ಯವಿರುವ ಸ್ಥಳೀಯ ಬಹುಮಾದ್ಯಮ ಪರ್ಯಾಯವಾದ `Llama-4-Scout-17B-16E-Instruct` ಅನ್ನು ಬಳಸಲಾಗಿದೆ. 


### ಬಹುಮಾದ್ಯಮ ಬೆಂಬಲ (Llama 3.2 ಪರಿಕಲ್ಪನೆ; ಉದಾಹರಣೆಯಲ್ಲಿ `Llama-4-Scout-17B-16E-Instruct` ಬಳಸಲಾಗಿದೆ)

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

## ಕಲಿಕೆ ಇಲ್ಲಿಗೆ ನಿಲ್ಲುವುದಿಲ್ಲ, ನಿಮ್ಮ ಪ್ರಯಾಣವನ್ನು ಮುಂದುವರಿಸಿ

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನಿಮ್ಮ ಜನರೇಟಿವ್ AI ಜ್ಞಾನವನ್ನು ಇನ್ನಷ್ಟು ಹೆಚ್ಚಿಸಿಕೊಳ್ಳಲು ನಮ್ಮ [ಜನರೇಟಿವ್ AI ಕಲಿಕಾ ಸಂಗ್ರಹ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)ವನ್ನು ನೋಡಿ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->