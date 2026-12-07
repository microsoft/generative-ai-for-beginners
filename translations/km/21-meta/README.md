# ការបង្កើតជាមួយម៉ូដែលត្រកូល Meta 

## សេចក្តីផ្តើម 

មេរៀននេះនឹងគ្របដណ្តប់លើ៖ 

- ស្វែងយល់អំពីម៉ូដែលសំខាន់ពីរនៃត្រកូល Meta គឺ Llama 3.1 និង Llama 3.2 ព្រមទាំងជម្រើសដែលមានប្រើក្នុងឧទាហរណ៍កូដនាពេលបច្ចុប្បន្ន (Llama 3.3 និង Llama 4) 
- ស្វែងយល់អំពីករណីប្រើប្រាស់ និងសេណារីយ៉ូសម្រាប់ម៉ូដែលនីមួយៗ 
- ឧទាហរណ៍កូដដើម្បីបង្ហាញពីលក្ខណៈពិសេសរៀងៗខ្លួនរបស់ម៉ូដែលនីមួយៗ 


## ត្រកូលម៉ូដែល Meta 

ក្នុងមេរៀននេះ យើងនឹងស្វែងយល់អំពីម៉ូដែលចំនួន 2 ពីត្រកូល Meta ឬ «Llama Herd» គឺ Llama 3.1 និង Llama 3.2។ ឧទាហរណ៍កូដដែលអាចដំណើរការបានប្រើ Llama 3.3 និង Llama 4 ដែលបច្ចុប្បន្នជាជម្រើសដែលមាននៅក្នុងកាតាឡុក Microsoft Foundry Models។

ម៉ូដែលទាំងនេះមានច្រើនប្រភេទ ហើយមាននៅក្នុង [កាតាឡុក Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)។

> **ចំណាំ៖** GitHub Models ត្រូវបានបញ្ឈប់នៅចុងខែកក្កដា ឆ្នាំ 2026។ ស្វែងយល់បន្ថែមអំពីការប្រើប្រាស់ [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ដើម្បីបង្កើតគំរូសាកល្បងជាមួយម៉ូដែល AI។

> **ចំណាំ៖** កំណែម៉ូដែលជាក់លាក់ដែលមេរៀននេះត្រូវបានសរសេរឡើងដំបូង (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) ត្រូវបានដកចេញពីកាតាឡុក Microsoft Foundry Models ហើយ។ ឧទាហរណ៍កូដខាងក្រោមប្រើ `Llama-3.3-70B-Instruct` និង `Llama-4-Scout-17B-16E-Instruct` ជាជម្រើសដែលមាននៅក្នុងកាតាឡុក Microsoft Foundry Models នាពេលបច្ចុប្បន្ន ដូច្នេះវានៅតែអាចដំណើរការបាន។

ប្រភេទម៉ូដែល (ដូចដែលបានរៀបរាប់ដំបូងក្នុងមេរៀននេះ)៖ 
- Llama 3.1 - 70B Instruct (ត្រូវបានដកចេញ) 
- Llama 3.1 - 405B Instruct (ត្រូវបានដកចេញ) 
- Llama 3.2 - 11B Vision Instruct (ត្រូវបានដកចេញ) 
- Llama 3.2 - 90B Vision Instruct (ត្រូវបានដកចេញ) 

ជម្រើសដែលមាននាពេលបច្ចុប្បន្ន និងត្រូវបានប្រើក្នុងឧទាហរណ៍កូដ៖ 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*ចំណាំ៖ ម៉ូដែល Llama 3 ដែលបានពិភាក្សាខាងលើ ត្រូវបានរក្សាទុកសម្រាប់ជាបរិបទប្រវត្តិសាស្ត្រ ហើយលែងមាននៅក្នុង Microsoft Foundry Models ទៀតហើយ។*

## Llama 3.1 

ដោយមានប៉ារ៉ាម៉ែត្រ 405 ពាន់លាន Llama 3.1 ស្ថិតក្នុងប្រភេទម៉ូដែល LLM ប្រភពបើកចំហ។ 

ម៉ូដែលនេះជាកំណែធ្វើឱ្យប្រសើរឡើងពីការចេញផ្សាយមុន Llama 3 ដោយផ្តល់ជូននូវ៖ 

- បង្អួចបរិបទធំជាងមុន - 128k ថូខឹន ធៀបនឹង 8k ថូខឹន 
- ថូខឹនលទ្ធផលអតិបរមាច្រើនជាងមុន - 4096 ធៀបនឹង 2048 
- ការគាំទ្រពហុភាសាកាន់តែប្រសើរ - ដោយសារការកើនឡើងនៃថូខឹនហ្វឹកហាត់ 

លក្ខណៈទាំងនេះអនុញ្ញាតឱ្យ Llama 3.1 ដោះស្រាយករណីប្រើប្រាស់ដែលស្មុគស្មាញជាងមុន នៅពេលបង្កើតកម្មវិធី GenAI រួមមាន៖ 
- ការហៅមុខងារដោយផ្ទាល់ - សមត្ថភាពក្នុងការហៅឧបករណ៍ និងមុខងារខាងក្រៅដែលស្ថិតនៅក្រៅលំហូរការងាររបស់ LLM
- ដំណើរការ RAG កាន់តែប្រសើរ - ដោយសារបង្អួចបរិបទធំជាងមុន 
- ការបង្កើតទិន្នន័យសំយោគ - សមត្ថភាពក្នុងការបង្កើតទិន្នន័យមានប្រសិទ្ធភាពសម្រាប់កិច្ចការដូចជាការកែសម្រួលបន្ថែម 

### ការហៅមុខងារដោយផ្ទាល់ 

Llama 3.1 ត្រូវបានកែសម្រួលបន្ថែម ដើម្បីឱ្យកាន់តែមានប្រសិទ្ធភាពក្នុងការហៅមុខងារ ឬឧបករណ៍។ វាក៏មានឧបករណ៍ដែលបានបង្កើតមកជាមួយចំនួនពីរ ដែលម៉ូដែលអាចកំណត់ថាត្រូវប្រើដោយផ្អែកលើប្រអប់បញ្ចូលពីអ្នកប្រើប្រាស់។ ឧបករណ៍ទាំងនេះគឺ៖ 

- **Brave Search** - អាចប្រើដើម្បីទទួលបានព័ត៌មានថ្មីៗ ដូចជាអាកាសធាតុ តាមរយៈការស្វែងរកតាមគេហទំព័រ 
- **Wolfram Alpha** - អាចប្រើសម្រាប់ការគណនាគណិតវិទ្យាស្មុគស្មាញ ដូច្នេះមិនចាំបាច់សរសេរមុខងារផ្ទាល់ខ្លួនទេ។ 

អ្នកក៏អាចបង្កើតឧបករណ៍ផ្ទាល់ខ្លួនដែល LLM អាចហៅប្រើបានដែរ។ 

ក្នុងឧទាហរណ៍កូដខាងក្រោម៖ 

- យើងកំណត់ឧបករណ៍ដែលមាន (brave_search, wolfram_alpha) នៅក្នុងប្រអប់បញ្ចូលប្រព័ន្ធ។ 
- ផ្ញើប្រអប់បញ្ចូលពីអ្នកប្រើប្រាស់ដែលសួរអំពីអាកាសធាតុនៅក្នុងទីក្រុងណាមួយ។ 
- LLM នឹងឆ្លើយតបដោយហៅឧបករណ៍ Brave Search ដែលនឹងមានទម្រង់ដូចនេះ `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*ចំណាំ៖ ឧទាហរណ៍នេះគ្រាន់តែហៅឧបករណ៍ប៉ុណ្ណោះ។ ប្រសិនបើអ្នកចង់ទទួលបានលទ្ធផល អ្នកត្រូវបង្កើតគណនីឥតគិតថ្លៃនៅទំព័រ Brave API ហើយកំណត់មុខងារដោយខ្លួនឯង។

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

ទោះបីជា LLM ក៏ដោយ កម្រិតកំណត់មួយរបស់ Llama 3.1 គឺខ្វះសមត្ថភាពពហុមធ្យោបាយ។ មានន័យថា វាមិនអាចប្រើប្រភេទបញ្ចូលផ្សេងៗ ដូចជារូបភាព ជាប្រអប់បញ្ចូល ហើយផ្តល់ចម្លើយតបបានទេ។ សមត្ថភាពនេះគឺជាលក្ខណៈពិសេសចម្បងមួយរបស់ Llama 3.2។ លក្ខណៈពិសេសទាំងនេះក៏រួមមាន៖ 

- ពហុមធ្យោបាយ - មានសមត្ថភាពវាយតម្លៃទាំងប្រអប់បញ្ចូលជាអត្ថបទ និងរូបភាព 
- ជម្រើសទំហំតូចដល់មធ្យម (11B និង 90B) - ផ្តល់ជម្រើសដាក់ឱ្យប្រើប្រាស់ដែលបត់បែនបាន 
- ជម្រើសប្រើតែអត្ថបទ (1B និង 3B) - អនុញ្ញាតឱ្យដាក់ឱ្យប្រើប្រាស់ម៉ូដែលលើឧបករណ៍ edge / ទូរស័ព្ទចល័ត និងផ្តល់ភាពយឺតយ៉ាវទាប 

ការគាំទ្រពហុមធ្យោបាយនេះ គឺជាជំហានដ៏សំខាន់មួយក្នុងពិភពម៉ូដែលប្រភពបើកចំហ។ ឧទាហរណ៍កូដខាងក្រោមប្រើទាំងរូបភាព និងប្រអប់បញ្ចូលជាអត្ថបទ ដើម្បីទទួលបានការវិភាគរូបភាព។ ដោយសារ Llama 3.2 90B Vision Instruct ត្រូវបានដកចេញ ឧទាហរណ៍នេះប្រើ `Llama-4-Scout-17B-16E-Instruct` ដែលជាជម្រើសពហុមធ្យោបាយដើមដែលមាននាពេលបច្ចុប្បន្ន។ 


### ការគាំទ្រពហុមធ្យោបាយ (គំនិតរបស់ Llama 3.2; ឧទាហរណ៍ប្រើ `Llama-4-Scout-17B-16E-Instruct`)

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

## ការរៀនមិនបញ្ចប់ត្រឹមនេះទេ សូមបន្តដំណើរទៅមុខ

បន្ទាប់ពីបញ្ចប់មេរៀននេះ សូមមើល [បណ្តុំមេរៀនអំពី Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) របស់យើង ដើម្បីបន្តបង្កើនចំណេះដឹងរបស់អ្នកអំពី Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->