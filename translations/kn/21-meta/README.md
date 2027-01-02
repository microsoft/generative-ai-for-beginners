# Meta ಕುಟುಂಬದ ಮಾದರಿಗಳೊಂದಿಗೆ ನಿರ್ಮಾಣ 

## ಪರಿಚಯ 

ಈ ಪಾಠದಲ್ಲಿ ಒಳಗೊಂಡಿರುವ ವಿಷಯಗಳು: 

- ಎರಡು ಪ್ರಮುಖ Meta ಕುಟುಂಬದ ಮಾದರಿಗಳಾದ Llama 3.1 ಮತ್ತು Llama 3.2, ಹಾಗೆಯೇ ಕೋಡ್ ಉದಾಹರಣೆಗಳಲ್ಲಿ ಬಳಸಿರುವ ಪ್ರಸ್ತುತ ಲಭ್ಯವಿರುವ ಪರ್ಯಾಯಗಳನ್ನು ಅನ್ವೇಷಿಸುವುದು (Llama 3.3 ಮತ್ತು Llama 4) 
- ಪ್ರತಿ ಮಾದರಿಯ ಬಳಕೆಯ ಸಂದರ್ಭಗಳು ಮತ್ತು ಸನ್ನಿವೇಶಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು 
- ಪ್ರತಿ ಮಾದರಿಯ ವಿಶಿಷ್ಟ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ತೋರಿಸುವ ಕೋಡ್ ಉದಾಹರಣೆ 


## Meta ಮಾದರಿಗಳ ಕುಟುಂಬ 

ಈ ಪಾಠದಲ್ಲಿ, Meta ಕುಟುಂಬದ ಅಥವಾ "Llama Herd"ನ ಎರಡು ಮಾದರಿಗಳಾದ Llama 3.1 ಮತ್ತು Llama 3.2 ಅನ್ನು ಅನ್ವೇಷಿಸುತ್ತೇವೆ. ಈಗಿರುವ ಕೋಡ್ ಉದಾಹರಣೆಗಳು ಹೋಸ್ಟ್ ಮಾಡಲಾದ Llama 3.3 ಮತ್ತು Llama 4 ಕೊಡುಗೆಗಳನ್ನು ಬಳಸುತ್ತವೆ; ಆದರೆ ಕೆಳಗೆ ವಿವರಿಸಿರುವ ಆರು ತಿಂಗಳ ಕಲಿಕಾ ಅವಧಿಯವರೆಗೆ ಅವುಗಳನ್ನು ಬಳಸಲಾಗುವುದಿಲ್ಲ.

ಈ ಮಾದರಿಗಳು ವಿವಿಧ ರೂಪಾಂತರಗಳಲ್ಲಿ ಬರುತ್ತವೆ ಮತ್ತು ಇಲ್ಲಿ ಲಭ್ಯವಿವೆ [Microsoft Foundry Models ಕ್ಯಾಟಲಾಗ್](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **ಗಮನಿಸಿ:** GitHub Models ಅನ್ನು 2026ರ ಜುಲೈ ಅಂತ್ಯದಲ್ಲಿ ಸ್ಥಗಿತಗೊಳಿಸಲಾಯಿತು. ಬಳಸುವ ಕುರಿತು ಹೆಚ್ಚಿನ ವಿವರಗಳು ಇಲ್ಲಿವೆ [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) AI ಮಾದರಿಗಳೊಂದಿಗೆ ಮೂಲಮಾದರಿ ರಚಿಸಲು.

> **ಜೀವನಚಕ್ರದ ಅಡಚಣೆ (2026ರ ಡಿಸೆಂಬರ್ 11ರಂದು ಪರಿಶೀಲಿಸಲಾಗಿದೆ):** ಕೆಳಗೆ ಬಳಸಿರುವ ಹೋಸ್ಟ್ ಮಾಡಲಾದ `Llama-3.3-70B-Instruct` ಮತ್ತು `Llama-4-Scout-17B-16E-Instruct` ಕೊಡುಗೆಗಳ ಬೆಂಬಲ ಕೊನೆಗೊಳ್ಳುವ ದಿನ **2027ರ ಫೆಬ್ರವರಿ 3**, ಇದಕ್ಕಿಂತ ಮುಂಚೆ **2027ರ ಜೂನ್ 11ರ** ಗಡುವು. ಅಗತ್ಯವಾದ ಅವಧಿಯವರೆಗೆ ಹೊಂದಿಕೆಯಾಗುವ Meta ಪರ್ಯಾಯವನ್ನು ಪರಿಶೀಲಿಸದ ಕಾರಣ, ಅವುಗಳ ತಲೆಮಾರಿನ ಆಯ್ಕೆಗಳು ಬದಲಾಗದೆ ಉಳಿದಿವೆ. ನೋಡಿ [ಒದಗಿಸುವವರ ಜೀವನಚಕ್ರ ಪರಿಶೀಲನೆ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). ಇದರಿಂದ ಡೌನ್‌ಲೋಡ್ ಮಾಡಬಹುದಾದ Llama ತೂಕಗಳ ಬೆಂಬಲ ಕೊನೆಗೊಳ್ಳುವುದಿಲ್ಲ; ಅಥವಾ ಮತ್ತೊಬ್ಬ ಪ್ರಕಾಶಕರು ಈ Meta ಪಾಠಕ್ಕೆ ಸಮಾನವಾದ ಪರ್ಯಾಯರಾಗುತ್ತಾರೆ ಎಂದರ್ಥವೂ ಅಲ್ಲ.

ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಪ್ರಯೋಗಾಲಯವನ್ನು ಮತ್ತೆ ಕಾರ್ಯಗತಗೊಳಿಸಲು, ನಿರ್ವಹಣಾಕಾರರು ದಾಖಲಿತ ಜೀವನಚಕ್ರವಿರುವ ಅದೇ ಪ್ರಕಾಶಕರ ಹೋಸ್ಟಿಂಗ್ ಮಾರ್ಗವನ್ನು ಆಯ್ಕೆ ಮಾಡಬೇಕು: ಅನುಮೋದಿತ ನಿರ್ವಹಿತ-ಕಂಪ್ಯೂಟ್ ನಿಯೋಜನೆ ಅಥವಾ ಪ್ರತ್ಯೇಕವಾಗಿ ಬೆಂಬಲಿತ ಸ್ಥಳೀಯ ರನ್‌ಟೈಮ್. ಕೋಡ್ ಬದಲಾಯಿಸುವ ಮೊದಲು Llama ಪರವಾನಗಿ, ಆಕ್ಸಿಲರೇಟರ್ ಅಥವಾ ಸ್ಥಳೀಯ ಹಾರ್ಡ್‌ವೇರ್ ಅವಶ್ಯಕತೆಗಳು, ವೆಚ್ಚ, ಮತ್ತು ಕೆಳಗೆ ಬಳಸಿರುವ ಟೂಲ್-ಕಾಲಿಂಗ್ ಹಾಗೂ ಚಿತ್ರ-ಇನ್‌ಪುಟ್ ನಡವಳಿಕೆಗಳನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ. ಪರಿಶೀಲಿಸಿದ ವೇಳಾಪಟ್ಟಿಯಲ್ಲಿ ಈ ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಕೊಡುಗೆಗಳಿಗೆ ಯಾವುದೇ ಪರ್ಯಾಯವನ್ನು ಪಟ್ಟಿ ಮಾಡಿಲ್ಲ; ಮತ್ತೊಬ್ಬ ಪ್ರಕಾಶಕರಿಗೆ ಬದಲಾಯಿಸಬೇಡಿ ಅಥವಾ ತೂಕಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿದರೆ ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಪ್ರಯೋಗಾಲಯ ಇನ್ನೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂದು ಭಾವಿಸಬೇಡಿ.

ಯಾವುದೇ Meta/ಈ ಪರಿಶೀಲನೆಗಾಗಿ ಪರಿಶೀಲಿಸಿದ Foundry Local ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ Llama ನಮೂದು ಕಂಡುಬಂದಿಲ್ಲ
ಪರಿಶೀಲನೆ. ಯಾವುದೇ Foundry Local ಪರ್ಯಾಯ ಅಥವಾ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಸ್ಥಳೀಯ ಟೂಲ್/ವಿಷನ್ ಪ್ರಯೋಗಾಲಯವಿದೆ ಎಂದು ಹೇಳಲಾಗುವುದಿಲ್ಲ.
ನೋಡಿ [ಸ್ಥಳೀಯ ಹೊಂದಾಣಿಕೆ ಮ್ಯಾಟ್ರಿಕ್ಸ್](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

ಮಾದರಿ ರೂಪಾಂತರಗಳು (ಈ ಪಾಠದಲ್ಲಿ ಮೂಲತಃ ಒಳಗೊಂಡಂತೆ): 
- Llama 3.1 - 70B Instruct (ಸ್ಥಗಿತಗೊಳಿಸಲಾಗಿದೆ) 
- Llama 3.1 - 405B Instruct (ಸ್ಥಗಿತಗೊಳಿಸಲಾಗಿದೆ) 
- Llama 3.2 - 11B Vision Instruct (ಸ್ಥಗಿತಗೊಳಿಸಲಾಗಿದೆ) 
- Llama 3.2 - 90B Vision Instruct (ಸ್ಥಗಿತಗೊಳಿಸಲಾಗಿದೆ) 

ಕೋಡ್ ಉದಾಹರಣೆಗಳಲ್ಲಿ ಬಳಸಿರುವ ಪ್ರಸ್ತುತ ಲಭ್ಯವಿರುವ ಪರ್ಯಾಯಗಳು: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*ಗಮನಿಸಿ: ಮೇಲೆ ಚರ್ಚಿಸಿದ Llama 3 ರೂಪಾಂತರಗಳನ್ನು ಐತಿಹಾಸಿಕ ಸಂದರ್ಭಕ್ಕಾಗಿ ಉಳಿಸಲಾಗಿದೆ; ಅವು ಇನ್ನು ಮುಂದೆ Microsoft Foundry Models‌ನಲ್ಲಿ ಲಭ್ಯವಿಲ್ಲ.*

## Llama 3.1 

405 ಬಿಲಿಯನ್ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಹೊಂದಿರುವ Llama 3.1, ಓಪನ್ ಸೋರ್ಸ್ LLM ವರ್ಗಕ್ಕೆ ಸೇರುತ್ತದೆ. 

ಹಿಂದಿನ Llama 3 ಬಿಡುಗಡೆಯನ್ನು ಈ ಕೆಳಗಿನ ಸುಧಾರಣೆಗಳೊಂದಿಗೆ ಈ ಮಾದರಿ ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡುತ್ತದೆ: 

- ದೊಡ್ಡ ಸಂದರ್ಭ ವಿಂಡೋ - 8k ಟೋಕನ್‌ಗಳಿಗೆ ಹೋಲಿಸಿದರೆ 128k ಟೋಕನ್‌ಗಳು 
- ಹೆಚ್ಚಿನ ಗರಿಷ್ಠ ಔಟ್‌ಪುಟ್ ಟೋಕನ್‌ಗಳು - 2048ಕ್ಕೆ ಹೋಲಿಸಿದರೆ 4096 
- ಉತ್ತಮ ಬಹುಭಾಷಾ ಬೆಂಬಲ - ತರಬೇತಿ ಟೋಕನ್‌ಗಳ ಹೆಚ್ಚಳದಿಂದಾಗಿ 

ಇವು GenAI ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವಾಗ Llama 3.1ಗೆ ಇನ್ನಷ್ಟು ಸಂಕೀರ್ಣ ಬಳಕೆಯ ಸಂದರ್ಭಗಳನ್ನು ನಿರ್ವಹಿಸಲು ನೆರವಾಗುತ್ತವೆ. ಅವುಗಳಲ್ಲಿ: 
- ಸ್ಥಳೀಯ ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ - LLM ಕಾರ್ಯಪ್ರವಾಹದ ಹೊರಗಿನ ಬಾಹ್ಯ ಟೂಲ್‌ಗಳು ಮತ್ತು ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಕರೆಯುವ ಸಾಮರ್ಥ್ಯ
- ಉತ್ತಮ RAG ಕಾರ್ಯಕ್ಷಮತೆ - ಹೆಚ್ಚಿನ ಸಂದರ್ಭ ವಿಂಡೋದಿಂದಾಗಿ 
- ಸಿಂಥೆಟಿಕ್ ಡೇಟಾ ಉತ್ಪಾದನೆ - ಫೈನ್-ಟ್ಯೂನಿಂಗ್‌ನಂತಹ ಕಾರ್ಯಗಳಿಗೆ ಪರಿಣಾಮಕಾರಿ ಡೇಟಾವನ್ನು ರಚಿಸುವ ಸಾಮರ್ಥ್ಯ 

### ಸ್ಥಳೀಯ ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ 

ಫಂಕ್ಷನ್ ಅಥವಾ ಟೂಲ್ ಕರೆಗಳನ್ನು ಹೆಚ್ಚು ಪರಿಣಾಮಕಾರಿಯಾಗಿ ಮಾಡಲು Llama 3.1 ಅನ್ನು ಫೈನ್-ಟ್ಯೂನ್ ಮಾಡಲಾಗಿದೆ. ಬಳಕೆದಾರರ ಪ್ರಾಂಪ್ಟ್ ಆಧರಿಸಿ ಬಳಸಬೇಕೆಂದು ಮಾದರಿ ಗುರುತಿಸಬಹುದಾದ ಎರಡು ಅಂತರ್ನಿರ್ಮಿತ ಟೂಲ್‌ಗಳೂ ಇದರಲ್ಲಿವೆ. ಆ ಟೂಲ್‌ಗಳು: 

- **Brave Search** - ವೆಬ್ ಹುಡುಕಾಟ ನಡೆಸುವ ಮೂಲಕ ಹವಾಮಾನದಂತಹ ನವೀಕೃತ ಮಾಹಿತಿಯನ್ನು ಪಡೆಯಲು ಬಳಸಬಹುದು 
- **Wolfram Alpha** - ಸ್ವಂತ ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಬರೆಯುವ ಅಗತ್ಯವಿಲ್ಲದೆ, ಹೆಚ್ಚು ಸಂಕೀರ್ಣವಾದ ಗಣಿತ ಲೆಕ್ಕಾಚಾರಗಳಿಗೆ ಬಳಸಬಹುದು. 

LLM ಕರೆಯಬಹುದಾದ ನಿಮ್ಮದೇ ಕಸ್ಟಮ್ ಟೂಲ್‌ಗಳನ್ನು ಸಹ ರಚಿಸಬಹುದು. 

ಕೆಳಗಿನ ಕೋಡ್ ಉದಾಹರಣೆಯಲ್ಲಿ: 

- ಲಭ್ಯವಿರುವ ಟೂಲ್‌ಗಳನ್ನು ನಾವು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತೇವೆ (brave_search, wolfram_alpha) ಸಿಸ್ಟಂ ಪ್ರಾಂಪ್ಟ್‌ನಲ್ಲಿ. 
- ನಿರ್ದಿಷ್ಟ ನಗರದ ಹವಾಮಾನದ ಬಗ್ಗೆ ಕೇಳುವ ಬಳಕೆದಾರರ ಪ್ರಾಂಪ್ಟ್ ಕಳುಹಿಸಿ. 
- LLM Brave Search ಟೂಲ್‌ಗೆ ಟೂಲ್ ಕರೆ ಮೂಲಕ ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತದೆ; ಅದು ಹೀಗಿರುತ್ತದೆ `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*ಗಮನಿಸಿ: ಈ ಉದಾಹರಣೆಯು ಟೂಲ್ ಕರೆಯನ್ನು ಮಾತ್ರ ಮಾಡುತ್ತದೆ. ಫಲಿತಾಂಶಗಳನ್ನು ಪಡೆಯಲು, Brave API ಪುಟದಲ್ಲಿ ಉಚಿತ ಖಾತೆಯನ್ನು ರಚಿಸಿ, ಫಂಕ್ಷನ್ ಅನ್ನು ಸ್ವತಃ ವ್ಯಾಖ್ಯಾನಿಸಬೇಕು.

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

LLM ಆಗಿದ್ದರೂ, Llama 3.1ರ ಒಂದು ಮಿತಿಯೆಂದರೆ ಬಹುಮಾಧ್ಯಮ ಸಾಮರ್ಥ್ಯದ ಕೊರತೆ. ಅಂದರೆ, ಚಿತ್ರಗಳಂತಹ ವಿವಿಧ ಬಗೆಯ ಇನ್‌ಪುಟ್‌ಗಳನ್ನು ಪ್ರಾಂಪ್ಟ್‌ಗಳಾಗಿ ಬಳಸಲು ಮತ್ತು ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ನೀಡಲು ಸಾಧ್ಯವಿಲ್ಲ. ಈ ಸಾಮರ್ಥ್ಯ Llama 3.2ರ ಪ್ರಮುಖ ವೈಶಿಷ್ಟ್ಯಗಳಲ್ಲಿ ಒಂದಾಗಿದೆ. ಇವುಗಳಲ್ಲದೆ ಈ ವೈಶಿಷ್ಟ್ಯಗಳೂ ಇವೆ: 

- ಬಹುಮಾಧ್ಯಮ ಸಾಮರ್ಥ್ಯ - ಪಠ್ಯ ಮತ್ತು ಚಿತ್ರ ಎರಡರ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಮೌಲ್ಯಮಾಪನ ಮಾಡುವ ಸಾಮರ್ಥ್ಯ 
- ಸಣ್ಣದಿಂದ ಮಧ್ಯಮ ಗಾತ್ರದ ರೂಪಾಂತರಗಳು (11B ಮತ್ತು 90B) - ಇದು ಹೊಂದಿಕೊಳ್ಳುವ ನಿಯೋಜನೆ ಆಯ್ಕೆಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ, 
- ಪಠ್ಯ-ಮಾತ್ರ ರೂಪಾಂತರಗಳು (1B ಮತ್ತು 3B) - ಇದರಿಂದ ಮಾದರಿಯನ್ನು ಎಡ್ಜ್ ಸಾಧನಗಳಲ್ಲಿ ನಿಯೋಜಿಸಬಹುದು / ಮೊಬೈಲ್ ಸಾಧನಗಳಲ್ಲಿ ಕಡಿಮೆ ವಿಳಂಬವನ್ನು ಒದಗಿಸುತ್ತದೆ 

ಬಹುಮಾಧ್ಯಮ ಬೆಂಬಲವು ಓಪನ್ ಸೋರ್ಸ್ ಮಾದರಿಗಳ ಲೋಕದಲ್ಲಿ ಮಹತ್ವದ ಹೆಜ್ಜೆಯಾಗಿದೆ. ಕೆಳಗಿನ ಕೋಡ್ ಉದಾಹರಣೆಯು ಚಿತ್ರದ ವಿಶ್ಲೇಷಣೆ ಪಡೆಯಲು ಚಿತ್ರ ಮತ್ತು ಪಠ್ಯ ಪ್ರಾಂಪ್ಟ್ ಎರಡನ್ನೂ ಬಳಸುತ್ತದೆ. Llama 3.2 90B Vision Instruct ಅನ್ನು ಸ್ಥಗಿತಗೊಳಿಸಿರುವುದರಿಂದ, ಈ ಉದಾಹರಣೆಯಲ್ಲಿ ಬಳಸಿರುವುದು `Llama-4-Scout-17B-16E-Instruct`, ಪ್ರಸ್ತುತ ಲಭ್ಯವಿರುವ ಸ್ಥಳೀಯ ಬಹುಮಾಧ್ಯಮ ಪರ್ಯಾಯ. 


### ಬಹುಮಾಧ್ಯಮ ಬೆಂಬಲ (Llama 3.2 ಪರಿಕಲ್ಪನೆ; ಉದಾಹರಣೆಯಲ್ಲಿ ಬಳಸಿರುವುದು `Llama-4-Scout-17B-16E-Instruct`)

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

## ಕಲಿಕೆ ಇಲ್ಲಿಗೆ ಮುಗಿಯುವುದಿಲ್ಲ; ನಿಮ್ಮ ಪ್ರಯಾಣವನ್ನು ಮುಂದುವರಿಸಿ

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನಮ್ಮ [Generative AI Learning ಸಂಗ್ರಹವನ್ನು](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ನಿಮ್ಮ Generative AI ಜ್ಞಾನವನ್ನು ಮತ್ತಷ್ಟು ಬೆಳೆಸಿಕೊಳ್ಳಲು ನೋಡಿ!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->