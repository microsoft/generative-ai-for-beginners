# ការបង្កើតជាមួយម៉ូដែលត្រកូល Meta 

## សេចក្តីណែនាំ 

មេរៀននេះនឹងគ្របដណ្តប់លើ៖ 

- ស្វែងយល់អំពីម៉ូដែលសំខាន់ពីររបស់ត្រកូល Meta គឺ Llama 3.1 និង Llama 3.2 ព្រមទាំងជម្រើសដែលមាននាពេលបច្ចុប្បន្ន ដែលត្រូវបានប្រើក្នុងឧទាហរណ៍កូដ (Llama 3.3 និង Llama 4) 
- ស្វែងយល់ពីករណីប្រើប្រាស់ និងសេណារីយ៉ូសម្រាប់ម៉ូដែលនីមួយៗ 
- ឧទាហរណ៍កូដបង្ហាញលក្ខណៈពិសេសរបស់ម៉ូដែលនីមួយៗ 


## ត្រកូលម៉ូដែល Meta 

ក្នុងមេរៀននេះ យើងនឹងស្វែងយល់អំពីម៉ូដែលចំនួន 2 ពីត្រកូល Meta ឬ «Llama Herd» គឺ Llama 3.1 និង Llama 3.2។ ឧទាហរណ៍កូដដែលមានស្រាប់ប្រើការផ្តល់ជូន Llama 3.3 និង Llama 4 ដែលបង្ហោះលើសេវាកម្ម ប៉ុន្តែឧទាហរណ៍ទាំងនេះនៅតែត្រូវបានរារាំងសម្រាប់រយៈពេលសិក្សា 6 ខែដែលបានរៀបរាប់ខាងក្រោម។

ម៉ូដែលទាំងនេះមានច្រើនប្រភេទ ហើយអាចរកបានក្នុងកាតាឡុក [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **ចំណាំ:** GitHub Models ត្រូវបានដកចេញនៅចុងខែកក្កដា ឆ្នាំ 2026។ នេះជាព័ត៌មានលម្អិតបន្ថែមអំពីការប្រើប្រាស់ [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ដើម្បីបង្កើតគំរូសាកល្បងជាមួយម៉ូដែល AI។

> **ឧបសគ្គអំពីវដ្តជីវិត (បានពិនិត្យនៅថ្ងៃទី 11 ខែធ្នូ ឆ្នាំ 2026):** ដែលបង្ហោះលើសេវាកម្ម `Llama-3.3-70B-Instruct` និង `Llama-4-Scout-17B-16E-Instruct` ការផ្តល់ជូនដែលប្រើខាងក្រោមនឹងត្រូវបញ្ចប់នៅ **ថ្ងៃទី 3 ខែកុម្ភៈ ឆ្នាំ 2027**, មុន **ថ្ងៃទី 11 ខែមិថុនា ឆ្នាំ 2027** ជាកាលបរិច្ឆេទកំណត់។ ជម្រើសបង្កើតរបស់ពួកវានៅតែមិនផ្លាស់ប្តូរ ពីព្រោះមិនទាន់មានការផ្ទៀងផ្ទាត់ជំនួសពី Meta ដែលសមស្រប និងមានរយៈពេលគាំទ្រតាមតម្រូវការនៅឡើយ។ សូមមើល [ការពិនិត្យវដ្តជីវិតរបស់អ្នកផ្តល់សេវា](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)។ នេះមិនមានន័យថាទម្ងន់ Llama ដែលអាចទាញយកបានត្រូវបានដកចេញទេ ហើយក៏មិនមានន័យថាអ្នកបោះពុម្ពផ្សាយផ្សេងទៀតជាជម្រើសជំនួសសមមូលសម្រាប់មេរៀន Meta នេះដែរ។

ដើម្បីដោះស្រាយការរារាំងនៅក្នុងមន្ទីរពិសោធន៍លើសេវាកម្ម អ្នកថែទាំត្រូវជ្រើសរើសវិធីបង្ហោះដោយអ្នកផ្តល់សេវាដដែល ដែលមានឯកសារបញ្ជាក់អំពីវដ្តជីវិត៖ ការដាក់ពង្រាយលើធនធានគ្រប់គ្រងដែលបានអនុម័ត ឬបរិស្ថានដំណើរការក្នុងមូលដ្ឋានដែលមានការគាំទ្រដាច់ដោយឡែក។ សូមបញ្ជាក់អាជ្ញាបណ្ណ Llama តម្រូវការឧបករណ៍បង្កើនល្បឿន ឬផ្នែករឹងក្នុងមូលដ្ឋាន តម្លៃ និងឥរិយាបថហៅឧបករណ៍ និងបញ្ចូលរូបភាពដែលប្រើខាងក្រោម មុនពេលកែប្រែកូដ។ នៅក្នុងកាលវិភាគដែលបានពិនិត្យ មិនមានការជំនួសណាមួយត្រូវបានរាយសម្រាប់ការផ្តល់ជូនដែលបង្ហោះលើសេវាកម្មទាំងនេះទេ។ កុំប្តូរទៅអ្នកបោះពុម្ពផ្សាយផ្សេង ឬសន្មតថាការទាញយកទម្ងន់បញ្ជាក់ថាមន្ទីរពិសោធន៍លើសេវាកម្មនៅតែដំណើរការបាន។

គ្មាន Meta/ធាតុ Llama ណាមួយត្រូវបានរកឃើញនៅក្នុងកាតាឡុក Foundry Local ដែលបានពិនិត្យសម្រាប់
ការពិនិត្យនេះទេ។ មិនមានការអះអាងថាមានជម្រើសជំនួស Foundry Local ឬមន្ទីរពិសោធន៍ឧបករណ៍ក្នុងមូលដ្ឋានដែលដំណើរការបានសម្រាប់/ការមើលឃើញទេ។
សូមមើល [តារាងភាពឆបគ្នាក្នុងមូលដ្ឋាន](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

ប្រភេទម៉ូដែល (ដូចដែលបានគ្របដណ្តប់ដំបូងក្នុងមេរៀននេះ): 
- Llama 3.1 - 70B Instruct (លែងមានហើយ) 
- Llama 3.1 - 405B Instruct (លែងមានហើយ) 
- Llama 3.2 - 11B Vision Instruct (លែងមានហើយ) 
- Llama 3.2 - 90B Vision Instruct (លែងមានហើយ) 

ជម្រើសដែលមាននាពេលបច្ចុប្បន្ន និងត្រូវបានប្រើក្នុងឧទាហរណ៍កូដ៖ 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*ចំណាំ៖ ប្រភេទ Llama 3 ដែលបានពិភាក្សាខាងលើ ត្រូវបានរក្សាទុកសម្រាប់បរិបទប្រវត្តិសាស្ត្រ ហើយលែងមាននៅក្នុង Microsoft Foundry Models ទៀតហើយ.*

## Llama 3.1 

ជាមួយប៉ារ៉ាម៉ែត្រ 405 ពាន់លាន Llama 3.1 ស្ថិតក្នុងប្រភេទ LLM ប្រភពបើកចំហ។ 

ម៉ូដែលនេះគឺជាការធ្វើឱ្យប្រសើរឡើងពីកំណែមុន Llama 3 ដោយផ្តល់ជូន៖ 

- បង្អួចបរិបទធំជាងមុន - 128k tokens ប្រៀបនឹង 8k tokens 
- ចំនួន Max Output Tokens ខ្ពស់ជាងមុន - 4096 ប្រៀបនឹង 2048 
- ការគាំទ្រភាសាច្រើនកាន់តែប្រសើរ - ដោយសារការបង្កើនចំនួន tokens សម្រាប់ការបណ្តុះបណ្តាល 

លក្ខណៈទាំងនេះអាចឱ្យ Llama 3.1 ដោះស្រាយករណីប្រើប្រាស់ស្មុគស្មាញជាងមុន នៅពេលបង្កើតកម្មវិធី GenAI រួមមាន៖ 
- ការហៅមុខងារដោយផ្ទាល់ - សមត្ថភាពហៅឧបករណ៍ និងមុខងារខាងក្រៅដែលនៅក្រៅលំហូរការងាររបស់ LLM
- ដំណើរការ RAG កាន់តែប្រសើរ - ដោយសារបង្អួចបរិបទធំជាងមុន 
- ការបង្កើតទិន្នន័យសំយោគ - សមត្ថភាពបង្កើតទិន្នន័យមានប្រសិទ្ធភាពសម្រាប់កិច្ចការដូចជាការកែសម្រួលបន្ថែម (fine-tuning) 

### ការហៅមុខងារដោយផ្ទាល់ 

Llama 3.1 ត្រូវបានកែសម្រួលបន្ថែម ដើម្បីឱ្យកាន់តែមានប្រសិទ្ធភាពក្នុងការហៅមុខងារ ឬឧបករណ៍។ វាក៏មានឧបករណ៍ស្រាប់ចំនួនពីរ ដែលម៉ូដែលអាចកំណត់ថាត្រូវប្រើផ្អែកលើសំណើរបស់អ្នកប្រើប្រាស់។ ឧបករណ៍ទាំងនេះគឺ៖ 

- **Brave Search** - អាចប្រើដើម្បីទទួលបានព័ត៌មានទាន់សម័យ ដូចជាអាកាសធាតុ តាមរយៈការស្វែងរកតាមគេហទំព័រ 
- **Wolfram Alpha** - អាចប្រើសម្រាប់ការគណនាគណិតវិទ្យាដែលស្មុគស្មាញជាង ដូច្នេះមិនចាំបាច់សរសេរមុខងារដោយខ្លួនឯងទេ។ 

អ្នកក៏អាចបង្កើតឧបករណ៍ផ្ទាល់ខ្លួនដែល LLM អាចហៅប្រើបានផងដែរ។ 

ក្នុងឧទាហរណ៍កូដខាងក្រោម៖ 

- យើងកំណត់ឧបករណ៍ដែលអាចប្រើបាន (brave_search, wolfram_alpha) នៅក្នុងសេចក្តីណែនាំប្រព័ន្ធ។ 
- ផ្ញើសំណើពីអ្នកប្រើប្រាស់ដែលសួរអំពីអាកាសធាតុនៅក្នុងទីក្រុងណាមួយ។ 
- LLM នឹងឆ្លើយតបដោយការហៅឧបករណ៍ Brave Search ដែលនឹងមានរូបរាងដូចនេះ `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*ចំណាំ៖ ឧទាហរណ៍នេះគ្រាន់តែហៅឧបករណ៍ប៉ុណ្ណោះ។ ប្រសិនបើអ្នកចង់ទទួលបានលទ្ធផល អ្នកត្រូវបង្កើតគណនីឥតគិតថ្លៃនៅលើទំព័រ Brave API ហើយកំណត់មុខងារនោះដោយខ្លួនឯង។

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

ទោះបីជា Llama 3.1 ជា LLM ក៏ដោយ ក៏វាមានកម្រិតមួយគឺខ្វះសមត្ថភាពពហុមធ្យោបាយ។ មានន័យថា វាមិនអាចប្រើប្រភេទបញ្ចូលផ្សេងៗ ដូចជារូបភាពជាសំណើ ហើយផ្តល់ចម្លើយតបបានទេ។ សមត្ថភាពនេះគឺជាលក្ខណៈសំខាន់មួយរបស់ Llama 3.2។ លក្ខណៈទាំងនេះក៏រួមមាន៖ 

- ពហុមធ្យោបាយ - អាចវាយតម្លៃទាំងសំណើជាអត្ថបទ និងជារូបភាព 
- មានជម្រើសទំហំតូចដល់មធ្យម (11B និង 90B) - នេះផ្តល់ជម្រើសដាក់ឱ្យប្រើប្រាស់ដែលបត់បែនបាន 
- ជម្រើសប្រើតែអត្ថបទ (1B និង 3B) - នេះអនុញ្ញាតឱ្យដាក់ឱ្យប្រើប្រាស់ម៉ូដែលនៅលើឧបករណ៍ចុងគែម / ឧបករណ៍ចល័ត និងផ្តល់ភាពយឺតយ៉ាវទាប 

ការគាំទ្រពហុមធ្យោបាយនេះគឺជាជំហានដ៏សំខាន់មួយក្នុងពិភពម៉ូដែលប្រភពបើកចំហ។ ឧទាហរណ៍កូដខាងក្រោមប្រើទាំងរូបភាព និងសំណើជាអត្ថបទ ដើម្បីវិភាគរូបភាព។ ដោយសារ Llama 3.2 90B Vision Instruct ត្រូវបានដកចេញ ឧទាហរណ៍នេះប្រើ `Llama-4-Scout-17B-16E-Instruct`ជាជម្រើសពហុមធ្យោបាយដើមដែលមាននាពេលបច្ចុប្បន្ន។ 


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

## ការសិក្សាមិនបញ្ចប់នៅទីនេះទេ សូមបន្តដំណើរ

បន្ទាប់ពីបញ្ចប់មេរៀននេះ សូមមើល [បណ្ដុំមេរៀនសិក្សា Generative AI របស់យើង](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ដើម្បីបន្តបង្កើនចំណេះដឹងរបស់អ្នកអំពី Generative AI!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->