# Meta കുടുംബ മോഡലുകൾ ഉപയോഗിച്ച് നിർമ്മിക്കൽ 

## ആമുഖം 

ഈ പാഠത്തിൽ ഉൾപ്പെടുന്നവ: 

- രണ്ട് പ്രധാന Meta കുടുംബ മോഡലുകളായ Llama 3.1, Llama 3.2 എന്നിവയും കോഡ് ഉദാഹരണങ്ങളിൽ ഉപയോഗിച്ചിരിക്കുന്ന നിലവിൽ ലഭ്യമായ മറ്റ് മോഡലുകളും പരിശോധിക്കുന്നു (Llama 3.3, Llama 4) 
- ഓരോ മോഡലിന്റെയും ഉപയോഗസാഹചര്യങ്ങളും സാഹചര്യങ്ങളും മനസ്സിലാക്കുന്നു 
- ഓരോ മോഡലിന്റെയും സവിശേഷതകൾ കാണിക്കുന്ന കോഡ് ഉദാഹരണം 


## Meta മോഡൽ കുടുംബം 

ഈ പാഠത്തിൽ, Meta കുടുംബത്തിലെ അഥവാ "Llama Herd"-ലെ 2 മോഡലുകളായ Llama 3.1, Llama 3.2 എന്നിവ പരിശോധിക്കും. നിലവിലുള്ള കോഡ് ഉദാഹരണങ്ങളിൽ ഹോസ്റ്റ് ചെയ്ത Llama 3.3, Llama 4 ഓഫറുകളാണ് ഉപയോഗിക്കുന്നത്. എന്നാൽ താഴെ വിവരിച്ചിരിക്കുന്ന ആറുമാസത്തെ പഠന കാലയളവിൽ അവ തടസ്സപ്പെട്ട നിലയിൽ തുടരും.

ഈ മോഡലുകൾ വിവിധ വകഭേദങ്ങളിൽ ലഭ്യമാണ്; അവ [Microsoft Foundry Models കാറ്റലോഗിൽ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **കുറിപ്പ്:** GitHub Models 2026 ജൂലൈ അവസാനത്തോടെ പിൻവലിച്ചു. ഉപയോഗിക്കുന്നതിനെക്കുറിച്ചുള്ള കൂടുതൽ വിവരങ്ങൾ ഇവിടെ കാണാം: [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) AI മോഡലുകൾ ഉപയോഗിച്ച് പ്രോട്ടോടൈപ്പ് ചെയ്യാൻ.

> **ലൈഫ്‌സൈക്കിൾ തടസ്സം (2026 ഡിസംബർ 11-ന് പരിശോധിച്ചത്):** താഴെ ഉപയോഗിച്ചിരിക്കുന്ന ഹോസ്റ്റ് ചെയ്ത `Llama-3.3-70B-Instruct` ഉം `Llama-4-Scout-17B-16E-Instruct` ഓഫറുകളും 2027 ഫെബ്രുവരി 3-ന് പിൻവലിക്കും **2027 ഫെബ്രുവരി 3**, അതിന് **2027 ജൂൺ 11** അവസാന തീയതിക്ക് മുമ്പ്. അനുയോജ്യമായ കാലാവധിയുള്ള Meta പകരമോഡലൊന്നും സ്ഥിരീകരിച്ചിട്ടില്ലാത്തതിനാൽ, അവയുടെ ജനറേഷൻ തിരഞ്ഞെടുപ്പുകളിൽ മാറ്റമില്ല. കാണുക: [ദാതാവിന്റെ ലൈഫ്‌സൈക്കിൾ അവലോകനം](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). ഇതുകൊണ്ട് ഡൗൺലോഡ് ചെയ്യാവുന്ന Llama വെയ്റ്റുകൾ പിൻവലിക്കപ്പെടുന്നില്ല; മറ്റൊരു പ്രസാധകന്റെ മോഡൽ ഈ Meta പാഠത്തിന് തുല്യമായ പകരമാണെന്നും അർത്ഥമില്ല.

ഹോസ്റ്റ് ചെയ്ത ലാബ് വീണ്ടും പ്രവർത്തനക്ഷമമാക്കാൻ, രേഖപ്പെടുത്തിയ ലൈഫ്‌സൈക്കിളുള്ള, അതേ പ്രസാധകന്റെ ഹോസ്റ്റിംഗ് മാർഗം ഒരു പരിപാലകൻ തിരഞ്ഞെടുക്കണം: അംഗീകരിച്ച മാനേജ്ഡ്-കമ്പ്യൂട്ട് വിന്യാസമോ പ്രത്യേകം പിന്തുണയ്ക്കുന്ന ലോക്കൽ റൺടൈമോ. കോഡ് മാറ്റുന്നതിന് മുമ്പ്, Llama ലൈസൻസ്, ആക്സിലറേറ്റർ അല്ലെങ്കിൽ ലോക്കൽ ഹാർഡ്‌വെയർ ആവശ്യകതകൾ, ചെലവ്, താഴെ ഉപയോഗിച്ചിരിക്കുന്ന ടൂൾ-കോളിംഗ്, ഇമേജ്-ഇൻപുട്ട് പെരുമാറ്റങ്ങൾ എന്നിവ സ്ഥിരീകരിക്കുക. പരിശോധിച്ച ഷെഡ്യൂളിൽ ഈ ഹോസ്റ്റ് ചെയ്ത ഓഫറുകൾക്കായി പകരമൊന്നും പട്ടികപ്പെടുത്തിയിട്ടില്ല; മറ്റൊരു പ്രസാധകന്റെ മോഡലിലേക്ക് മാറുകയോ വെയ്റ്റുകൾ ഡൗൺലോഡ് ചെയ്താൽ ഹോസ്റ്റ് ചെയ്ത ലാബ് ഇപ്പോഴും പ്രവർത്തിക്കുമെന്ന് കരുതുകയോ ചെയ്യരുത്.

Meta/Llama എൻട്രിയൊന്നും ഈ അവലോകനത്തിനായി പരിശോധിച്ച Foundry Local കാറ്റലോഗിൽ ലഭിച്ചില്ല.
ഈ അവലോകനത്തിൽ Foundry Local പകരമോഡലോ പ്രവർത്തിക്കുന്ന ലോക്കൽ ടൂൾ/വിഷൻ ലാബോ ഉണ്ടെന്ന് അവകാശപ്പെടുന്നില്ല.
കാണുക: [ലോക്കൽ അനുയോജ്യതാ മാട്രിക്സ്](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

മോഡൽ വകഭേദങ്ങൾ (ഈ പാഠത്തിൽ ആദ്യം ഉൾപ്പെടുത്തിയിരുന്നതുപോലെ): 
- Llama 3.1 - 70B Instruct (പിൻവലിച്ചു) 
- Llama 3.1 - 405B Instruct (പിൻവലിച്ചു) 
- Llama 3.2 - 11B Vision Instruct (പിൻവലിച്ചു) 
- Llama 3.2 - 90B Vision Instruct (പിൻവലിച്ചു) 

കോഡ് ഉദാഹരണങ്ങളിൽ ഉപയോഗിച്ചിരിക്കുന്ന നിലവിൽ ലഭ്യമായ പകരമോഡലുകൾ: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*കുറിപ്പ്: മുകളിൽ ചർച്ച ചെയ്ത Llama 3 വകഭേദങ്ങൾ ചരിത്രപരമായ പശ്ചാത്തലത്തിനായി നിലനിർത്തിയവയാണ്; Microsoft Foundry Models-ൽ ഇനി ലഭ്യമല്ല.*

## Llama 3.1 

405 ബില്യൺ പാരാമീറ്ററുകളുള്ള Llama 3.1 ഓപ്പൺ സോഴ്‌സ് LLM വിഭാഗത്തിൽപ്പെടുന്നു. 

മുമ്പത്തെ Llama 3 പതിപ്പിനെ അപേക്ഷിച്ച് ഈ മോഡലിൽ നൽകിയിരിക്കുന്ന മെച്ചപ്പെടുത്തലുകൾ: 

- വലിയ കോൺടെക്സ്റ്റ് വിൻഡോ - 8k ടോക്കണുകൾക്കു പകരം 128k ടോക്കണുകൾ 
- കൂടുതൽ പരമാവധി ഔട്ട്പുട്ട് ടോക്കണുകൾ - 2048-നു പകരം 4096 
- മെച്ചപ്പെട്ട ബഹുഭാഷാ പിന്തുണ - പരിശീലന ടോക്കണുകൾ വർധിപ്പിച്ചതിനാൽ 

ജനറേറ്റീവ് AI ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കുമ്പോൾ കൂടുതൽ സങ്കീർണ്ണമായ ഉപയോഗസാഹചര്യങ്ങൾ കൈകാര്യം ചെയ്യാൻ Llama 3.1-നെ ഇവ സഹായിക്കുന്നു; അവയിൽ ഉൾപ്പെടുന്നവ: 
- നേറ്റീവ് ഫംഗ്ഷൻ കോളിംഗ് - LLM വർക്ക്ഫ്ലോയ്ക്ക് പുറത്തുള്ള ബാഹ്യ ടൂളുകളെയും ഫംഗ്ഷനുകളെയും വിളിക്കാനുള്ള കഴിവ്
- മെച്ചപ്പെട്ട RAG പ്രകടനം - കൂടുതൽ വലിയ കോൺടെക്സ്റ്റ് വിൻഡോ കാരണം 
- സിന്തറ്റിക് ഡാറ്റ ജനറേഷൻ - ഫൈൻ-ട്യൂണിംഗ് പോലുള്ള ജോലികൾക്കായി ഫലപ്രദമായ ഡാറ്റ സൃഷ്ടിക്കാനുള്ള കഴിവ് 

### നേറ്റീവ് ഫംഗ്ഷൻ കോളിംഗ് 

ഫംഗ്ഷൻ അല്ലെങ്കിൽ ടൂൾ കോളുകൾ കൂടുതൽ ഫലപ്രദമായി നടത്തുന്നതിനായി Llama 3.1 ഫൈൻ-ട്യൂൺ ചെയ്തിട്ടുണ്ട്. ഉപയോക്താവിന്റെ പ്രോംപ്റ്റിനെ അടിസ്ഥാനമാക്കി ഉപയോഗിക്കേണ്ടതുണ്ടെന്ന് മോഡലിന് തിരിച്ചറിയാൻ കഴിയുന്ന രണ്ട് ബിൽറ്റ്-ഇൻ ടൂളുകളും ഇതിലുണ്ട്. അവ: 

- **Brave Search** - വെബ് തിരയൽ നടത്തി കാലാവസ്ഥ പോലുള്ള ഏറ്റവും പുതിയ വിവരങ്ങൾ ലഭിക്കാൻ ഇത് ഉപയോഗിക്കാം 
- **Wolfram Alpha** - സ്വന്തം ഫംഗ്ഷനുകൾ എഴുതേണ്ടതില്ലാതെ കൂടുതൽ സങ്കീർണ്ണമായ ഗണിത കണക്കുകൂട്ടലുകൾക്കായി ഇത് ഉപയോഗിക്കാം. 

LLM-ന് വിളിക്കാൻ കഴിയുന്ന നിങ്ങളുടെ സ്വന്തം കസ്റ്റം ടൂളുകളും സൃഷ്ടിക്കാം. 

താഴെയുള്ള കോഡ് ഉദാഹരണത്തിൽ: 

- ലഭ്യമായ ടൂളുകൾ നിർവചിക്കുന്നു (brave_search, wolfram_alpha) സിസ്റ്റം പ്രോംപ്റ്റിൽ. 
- ഒരു നിശ്ചിത നഗരത്തിലെ കാലാവസ്ഥയെക്കുറിച്ച് ചോദിക്കുന്ന ഉപയോക്തൃ പ്രോംപ്റ്റ് അയയ്ക്കുക. 
- LLM, Brave Search ടൂളിലേക്കുള്ള ടൂൾ കോൾ ഉപയോഗിച്ച് മറുപടി നൽകും; അത് ഇങ്ങനെയായിരിക്കും `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*കുറിപ്പ്: ഈ ഉദാഹരണം ടൂൾ കോൾ മാത്രം നടത്തുന്നു. ഫലങ്ങൾ ലഭിക്കണമെങ്കിൽ Brave API പേജിൽ സൗജന്യ അക്കൗണ്ട് സൃഷ്ടിച്ച് ഫംഗ്ഷൻ തന്നെ നിർവചിക്കണം.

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

LLM ആയിരുന്നാലും, മൾട്ടിമോഡാലിറ്റി ഇല്ലാത്തതാണ് Llama 3.1-ന്റെ ഒരു പരിമിതി. അതായത്, പ്രോംപ്റ്റുകളായി ചിത്രങ്ങൾ പോലുള്ള വ്യത്യസ്ത ഇൻപുട്ട് തരങ്ങൾ ഉപയോഗിക്കാനും മറുപടികൾ നൽകാനും കഴിയില്ല. Llama 3.2-ന്റെ പ്രധാന സവിശേഷതകളിലൊന്നാണ് ഈ കഴിവ്. ഇതിന്റെ സവിശേഷതകളിൽ ഉൾപ്പെടുന്നവ: 

- മൾട്ടിമോഡാലിറ്റി - ടെക്സ്റ്റ്, ഇമേജ് പ്രോംപ്റ്റുകൾ രണ്ടും വിലയിരുത്താനുള്ള കഴിവ് 
- ചെറുതും ഇടത്തരവുമായ വലുപ്പത്തിലുള്ള വകഭേദങ്ങൾ (11B, 90B) - ഇത് വിന്യാസത്തിനുള്ള വഴക്കമുള്ള ഓപ്ഷനുകൾ നൽകുന്നു, 
- ടെക്സ്റ്റ് മാത്രമുള്ള വകഭേദങ്ങൾ (1B, 3B) - ഇതിലൂടെ മോഡൽ എഡ്ജ് ഉപകരണങ്ങളിൽ വിന്യസിക്കാം / മൊബൈൽ ഉപകരണങ്ങളിൽ കുറഞ്ഞ ലേറ്റൻസിയും ലഭിക്കുന്നു 

മൾട്ടിമോഡൽ പിന്തുണ ഓപ്പൺ സോഴ്‌സ് മോഡലുകളുടെ ലോകത്ത് വലിയ മുന്നേറ്റമാണ്. താഴെയുള്ള കോഡ് ഉദാഹരണം ഒരു ചിത്രവും ടെക്സ്റ്റ് പ്രോംപ്റ്റും ഉപയോഗിച്ച് ചിത്രത്തെ വിശകലനം ചെയ്യുന്നു. Llama 3.2 90B Vision Instruct പിൻവലിച്ചതിനാൽ, ഉദാഹരണത്തിൽ ഉപയോഗിക്കുന്നത് `Llama-4-Scout-17B-16E-Instruct`, നിലവിൽ ലഭ്യമായ, സ്വാഭാവികമായും മൾട്ടിമോഡൽ ആയ ഒരു പകരമോഡലാണ്. 


### മൾട്ടിമോഡൽ പിന്തുണ (Llama 3.2 എന്ന ആശയം; ഉദാഹരണത്തിൽ ഉപയോഗിക്കുന്നത് `Llama-4-Scout-17B-16E-Instruct`)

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

## പഠനം ഇവിടെ അവസാനിക്കുന്നില്ല; യാത്ര തുടരൂ

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം, ഞങ്ങളുടെ [ജനറേറ്റീവ് AI പഠന ശേഖരം](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) പരിശോധിച്ച് നിങ്ങളുടെ ജനറേറ്റീവ് AI അറിവ് തുടർന്നും മെച്ചപ്പെടുത്തൂ!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->