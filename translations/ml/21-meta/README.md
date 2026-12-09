# മെറ്റാ കുടുംബ മോഡലുകൾ ഉപയോഗിച്ച് നിർമ്മിക്കൽ 

## ആമുഖം 

ഈ പാഠത്തിൽ ഉൾപ്പെടുന്നത്: 

- മെറ്റാ കുടുംബത്തിലെ രണ്ട് പ്രധാന മോഡലുകളായ Llama 3.1, Llama 3.2 എന്നിവയും കോഡ് മാതൃകകളിൽ ഉപയോഗിച്ചിരിക്കുന്ന നിലവിൽ ലഭ്യമായ ബദലുകളായ Llama 3.3, Llama 4 എന്നിവയും പരിശോധിക്കൽ 
- ഓരോ മോഡലിന്റെയും ഉപയോഗസാഹചര്യങ്ങളും പ്രയോഗരീതികളും മനസ്സിലാക്കൽ 
- ഓരോ മോഡലിന്റെയും സവിശേഷ സവിശേഷതകൾ കാണിക്കുന്ന കോഡ് മാതൃക 


## മെറ്റാ മോഡൽ കുടുംബം 

ഈ പാഠത്തിൽ, മെറ്റാ കുടുംബത്തിൽ നിന്നുള്ള അല്ലെങ്കിൽ "Llama Herd" എന്നറിയപ്പെടുന്ന രണ്ട് മോഡലുകളായ Llama 3.1, Llama 3.2 എന്നിവ പരിശോധിക്കും. പ്രവർത്തിപ്പിക്കാവുന്ന കോഡ് ഉദാഹരണങ്ങളിൽ Microsoft Foundry Models കാറ്റലോഗിൽ നിലവിൽ ലഭ്യമായ ബദലുകളായ Llama 3.3, Llama 4 എന്നിവയാണ് ഉപയോഗിക്കുന്നത്.

ഈ മോഡലുകൾ വ്യത്യസ്ത വകഭേദങ്ങളായി ലഭ്യമാണ്; അവ [Microsoft Foundry Models കാറ്റലോഗിൽ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ലഭ്യമാണ്.

> **കുറിപ്പ്:** GitHub Models 2026 ജൂലൈ അവസാനത്തോടെ പ്രവർത്തനം നിർത്തി. AI മോഡലുകൾ ഉപയോഗിച്ച് പ്രോട്ടോടൈപ്പ് ചെയ്യാൻ [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ഉപയോഗിക്കുന്നതിനെക്കുറിച്ചുള്ള കൂടുതൽ വിവരങ്ങൾ ഇവിടെയുണ്ട്.

> **കുറിപ്പ്:** ഈ പാഠം ആദ്യം എഴുതിയിരുന്ന നിർദ്ദിഷ്ട മോഡൽ പതിപ്പുകൾ (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) പിന്നീട് Microsoft Foundry Models കാറ്റലോഗിൽ നിന്ന് പിൻവലിച്ചു. താഴെയുള്ള കോഡ് ഉദാഹരണങ്ങൾ Microsoft Foundry Models കാറ്റലോഗിൽ നിലവിൽ ലഭ്യമായ ബദലുകളായി `Llama-3.3-70B-Instruct`, `Llama-4-Scout-17B-16E-Instruct` എന്നിവ ഉപയോഗിക്കുന്നു; അതിനാൽ അവ ഇന്നും പ്രവർത്തിക്കും.

മോഡൽ വകഭേദങ്ങൾ (ഈ പാഠത്തിൽ ആദ്യം ഉൾപ്പെടുത്തിയിരുന്നതുപോലെ): 
- Llama 3.1 - 70B Instruct (പിൻവലിച്ചു) 
- Llama 3.1 - 405B Instruct (പിൻവലിച്ചു) 
- Llama 3.2 - 11B Vision Instruct (പിൻവലിച്ചു) 
- Llama 3.2 - 90B Vision Instruct (പിൻവലിച്ചു) 

കോഡ് ഉദാഹരണങ്ങളിൽ ഉപയോഗിക്കുന്ന നിലവിൽ ലഭ്യമായ ബദലുകൾ: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*കുറിപ്പ്: മുകളിൽ ചർച്ച ചെയ്ത Llama 3 വകഭേദങ്ങൾ ചരിത്രപരമായ പശ്ചാത്തലത്തിനായി നിലനിർത്തിയിട്ടുള്ളതാണ്; Microsoft Foundry Models-ൽ ഇനി ലഭ്യമല്ല.*

## Llama 3.1 

405 ബില്യൺ പാരാമീറ്ററുകളുള്ള Llama 3.1 ഓപ്പൺ സോഴ്‌സ് LLM വിഭാഗത്തിൽപ്പെടുന്നു. 

മുൻ പതിപ്പായ Llama 3-നെ അപേക്ഷിച്ച് താഴെപ്പറയുന്ന മെച്ചപ്പെടുത്തലുകൾ നൽകുന്നതിലൂടെ ഈ മോഡൽ അതിനെ നവീകരിക്കുന്നു: 

- കൂടുതൽ വലിയ കോൺടെക്സ്റ്റ് വിൻഡോ - 8k ടോക്കണുകളെ അപേക്ഷിച്ച് 128k ടോക്കണുകൾ 
- പരമാവധി ഔട്ട്‌പുട്ട് ടോക്കണുകളുടെ എണ്ണം കൂടുതൽ - 2048-നെ അപേക്ഷിച്ച് 4096 
- മെച്ചപ്പെട്ട ബഹുഭാഷാ പിന്തുണ - പരിശീലന ടോക്കണുകളുടെ വർധനവിന്റെ ഫലമായി 

ഇവ GenAI ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കുമ്പോൾ കൂടുതൽ സങ്കീർണ്ണമായ ഉപയോഗസാഹചര്യങ്ങൾ കൈകാര്യം ചെയ്യാൻ Llama 3.1-നെ പ്രാപ്തമാക്കുന്നു; അവയിൽ ഉൾപ്പെടുന്നവ: 
- നേറ്റീവ് ഫങ്ഷൻ കോളിംഗ് - LLM പ്രവർത്തനക്രമത്തിന് പുറത്തുള്ള ബാഹ്യ ടൂളുകളെയും ഫങ്ഷനുകളെയും വിളിക്കാനുള്ള കഴിവ്
- മെച്ചപ്പെട്ട RAG പ്രകടനം - കൂടുതൽ ഉയർന്ന കോൺടെക്സ്റ്റ് വിൻഡോയുടെ ഫലമായി 
- സിന്തറ്റിക് ഡാറ്റ സൃഷ്ടിക്കൽ - ഫൈൻ-ട്യൂണിംഗ് പോലുള്ള ജോലികൾക്കായി ഫലപ്രദമായ ഡാറ്റ സൃഷ്ടിക്കാനുള്ള കഴിവ് 

### നേറ്റീവ് ഫങ്ഷൻ കോളിംഗ് 

ഫങ്ഷൻ അല്ലെങ്കിൽ ടൂൾ കോളുകൾ നടത്തുന്നതിൽ കൂടുതൽ ഫലപ്രദമാകാൻ Llama 3.1-നെ ഫൈൻ-ട്യൂൺ ചെയ്തിട്ടുണ്ട്. ഉപയോക്താവിന്റെ പ്രോംപ്റ്റിന്റെ അടിസ്ഥാനത്തിൽ ഉപയോഗിക്കേണ്ടതുണ്ടെന്ന് മോഡലിന് തിരിച്ചറിയാൻ കഴിയുന്ന രണ്ട് ബിൽറ്റ്-ഇൻ ടൂളുകളും ഇതിലുണ്ട്. ഈ ടൂളുകൾ ഇവയാണ്: 

- **Brave Search** - വെബ് തിരയൽ നടത്തി കാലാവസ്ഥ പോലുള്ള ഏറ്റവും പുതിയ വിവരങ്ങൾ ലഭിക്കാൻ ഉപയോഗിക്കാം 
- **Wolfram Alpha** - കൂടുതൽ സങ്കീർണ്ണമായ ഗണിത കണക്കുകൂട്ടലുകൾക്കായി ഉപയോഗിക്കാം; അതിനാൽ സ്വന്തം ഫങ്ഷനുകൾ എഴുതേണ്ടതില്ല. 

LLM-ന് വിളിക്കാവുന്ന സ്വന്തം കസ്റ്റം ടൂളുകളും നിങ്ങൾക്ക് സൃഷ്ടിക്കാം. 

താഴെയുള്ള കോഡ് ഉദാഹരണത്തിൽ: 

- ലഭ്യമായ ടൂളുകൾ (brave_search, wolfram_alpha) സിസ്റ്റം പ്രോംപ്റ്റിൽ നിർവചിക്കുന്നു. 
- ഒരു നിശ്ചിത നഗരത്തിലെ കാലാവസ്ഥയെക്കുറിച്ച് ചോദിക്കുന്ന ഉപയോക്തൃ പ്രോംപ്റ്റ് അയയ്ക്കുന്നു. 
- LLM Brave Search ടൂളിലേക്ക് ഒരു ടൂൾ കോൾ മറുപടിയായി നൽകും; അത് ഇതുപോലെയിരിക്കും `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*കുറിപ്പ്: ഈ ഉദാഹരണം ടൂൾ കോൾ മാത്രം നടത്തുന്നു. ഫലങ്ങൾ ലഭിക്കണമെങ്കിൽ Brave API പേജിൽ സൗജന്യ അക്കൗണ്ട് സൃഷ്ടിച്ച് ഫങ്ഷൻ തന്നെ നിർവചിക്കേണ്ടതുണ്ട്.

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

LLM ആണെങ്കിലും, Llama 3.1-ന്റെ ഒരു പരിമിതി അതിന് മൾട്ടിമോഡാലിറ്റി ഇല്ലെന്നതാണ്. അതായത്, പ്രോംപ്റ്റുകളായി ചിത്രങ്ങൾ പോലുള്ള വിവിധ തരം ഇൻപുട്ടുകൾ ഉപയോഗിക്കാനും മറുപടികൾ നൽകാനുമുള്ള കഴിവില്ല. ഈ കഴിവാണ് Llama 3.2-ന്റെ പ്രധാന സവിശേഷതകളിലൊന്ന്. ഈ സവിശേഷതകളിൽ ഉൾപ്പെടുന്നവ: 

- മൾട്ടിമോഡാലിറ്റി - ടെക്സ്റ്റ്, ഇമേജ് പ്രോംപ്റ്റുകൾ രണ്ടും വിലയിരുത്താനുള്ള കഴിവ് 
- ചെറുതും ഇടത്തരവുമായ വലുപ്പത്തിലുള്ള വകഭേദങ്ങൾ (11B, 90B) - ഇത് വിന്യാസത്തിന് കൂടുതൽ വഴക്കമുള്ള തിരഞ്ഞെടുപ്പുകൾ നൽകുന്നു, 
- ടെക്സ്റ്റ് മാത്രമുള്ള വകഭേദങ്ങൾ (1B, 3B) - ഇത് മോഡലിനെ എഡ്ജ് / മൊബൈൽ ഉപകരണങ്ങളിൽ വിന്യസിക്കാൻ അനുവദിക്കുകയും കുറഞ്ഞ ലേറ്റൻസി നൽകുകയും ചെയ്യുന്നു 

മൾട്ടിമോഡൽ പിന്തുണ ഓപ്പൺ സോഴ്‌സ് മോഡലുകളുടെ ലോകത്ത് വലിയൊരു മുന്നേറ്റമാണ്. താഴെയുള്ള കോഡ് ഉദാഹരണം ഒരു ചിത്രത്തിന്റെ വിശകലനം ലഭിക്കാൻ ചിത്രവും ടെക്സ്റ്റ് പ്രോംപ്റ്റും ഉപയോഗിക്കുന്നു. Llama 3.2 90B Vision Instruct പിൻവലിച്ചതിനാൽ, ഈ ഉദാഹരണം നിലവിൽ ലഭ്യമായ നേറ്റീവ് മൾട്ടിമോഡൽ ബദലായ `Llama-4-Scout-17B-16E-Instruct` ഉപയോഗിക്കുന്നു. 


### മൾട്ടിമോഡൽ പിന്തുണ (Llama 3.2 ആശയം; ഉദാഹരണത്തിൽ `Llama-4-Scout-17B-16E-Instruct` ഉപയോഗിക്കുന്നു)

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

## പഠനം ഇവിടെ അവസാനിക്കുന്നില്ല, യാത്ര തുടരുക

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം, നിങ്ങളുടെ ജനറേറ്റീവ് AI അറിവ് കൂടുതൽ മെച്ചപ്പെടുത്തുന്നത് തുടരാൻ ഞങ്ങളുടെ [ജനറേറ്റീവ് AI പഠന ശേഖരം](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) പരിശോധിക്കുക!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->