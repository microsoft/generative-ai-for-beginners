# ការបង្កើតកម្មវិធីបង្កើតអត្ថបទ

[![ការបង្កើតកម្មវិធីបង្កើតអត្ថបទ](../../../translated_images/km/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(ចុចរូបភាពខាងលើ ដើម្បីមើលវីដេអូនៃមេរៀននេះ)_

រហូតមកដល់ពេលនេះ តាមរយៈកម្មវិធីសិក្សានេះ អ្នកបានឃើញថាមានគោលគំនិតស្នូលដូចជា prompt និងសូម្បីតែវិស័យទាំងមូលមួយហៅថា "វិស្វកម្ម prompt"។ ឧបករណ៍ជាច្រើនដែលអ្នកអាចប្រើប្រាស់ដូចជា ChatGPT, Office 365, Microsoft Power Platform និងឧបករណ៍ផ្សេងៗទៀត គាំទ្រការប្រើ prompt ដើម្បីសម្រេចកិច្ចការណាមួយ។

ដើម្បីបន្ថែមបទពិសោធន៍បែបនេះទៅក្នុងកម្មវិធីមួយ អ្នកត្រូវយល់ដឹងពីគោលគំនិតដូចជា prompt, completion និងជ្រើសរើសបណ្ណាល័យមួយដើម្បីប្រើប្រាស់។ នេះជាអ្វីដែលអ្នកនឹងរៀននៅក្នុងជំពូកនេះ។

## សេចក្តីណែនាំ

នៅក្នុងជំពូកនេះ អ្នកនឹង៖

- សិក្សាអំពីបណ្ណាល័យ openai និងគោលគំនិតស្នូលរបស់វា។
- បង្កើតកម្មវិធីបង្កើតអត្ថបទដោយប្រើ openai។
- យល់ពីរបៀបប្រើគោលគំនិតដូចជា prompt, temperature និង tokens ដើម្បីបង្កើតកម្មវិធីបង្កើតអត្ថបទ។

## គោលដៅសិក្សា

នៅចុងបញ្ចប់នៃមេរៀននេះ អ្នកនឹងអាច៖

- ពន្យល់ថាកម្មវិធីបង្កើតអត្ថបទជាអ្វី។
- បង្កើតកម្មវិធីបង្កើតអត្ថបទដោយប្រើ openai។
- កំណត់រចនាសម្ព័ន្ធកម្មវិធីរបស់អ្នកឱ្យប្រើ tokens ច្រើនឬតិច ហើយក៏ផ្លាស់ប្តូរ temperature ដើម្បីទទួលបានលទ្ធផលខុសៗគ្នា។

## តើកម្មវិធីបង្កើតអត្ថបទជាអ្វី?

ជាធម្មតា នៅពេលអ្នកបង្កើតកម្មវិធី វាមានចំណុចប្រទាក់មួយចំនួនដូចខាងក្រោម៖

- ផ្អែកលើពាក្យបញ្ជា។ កម្មវិធីកុងសូលគឺជាកម្មវិធីធម្មតាដែលអ្នកវាយពាក្យបញ្ជា ហើយវាអនុវត្តកិច្ចការមួយ។ ឧទាហរណ៍ `git` គឺជាកម្មវិធីផ្អែកលើពាក្យបញ្ជា។
- ចំណុចប្រទាក់អ្នកប្រើ (UI)។ កម្មវិធីខ្លះមានចំណុចប្រទាក់អ្នកប្រើក្រាហ្វិក (GUIs) ដែលអ្នកចុចប៊ូតុង បញ្ចូលអត្ថបទ ជ្រើសរើសជម្រើស និងអ្វីៗជាច្រើនទៀត។

### កម្មវិធីកុងសូល និង UI មានដែនកំណត់

ប្រៀបធៀបវាជាមួយកម្មវិធីផ្អែកលើពាក្យបញ្ជា ដែលអ្នកវាយពាក្យបញ្ជា៖

- **វាមានដែនកំណត់**។ អ្នកមិនអាចវាយពាក្យបញ្ជាណាមួយក៏បានទេ មានតែពាក្យបញ្ជាដែលកម្មវិធីគាំទ្រប៉ុណ្ណោះ។
- **ជាក់លាក់តាមភាសា**។ កម្មវិធីខ្លះគាំទ្រភាសាច្រើន ប៉ុន្តែតាមលំនាំដើម កម្មវិធីត្រូវបានបង្កើតឡើងសម្រាប់ភាសាជាក់លាក់មួយ ទោះបីជាអ្នកអាចបន្ថែមការគាំទ្រភាសាផ្សេងទៀតក៏ដោយ។

### អត្ថប្រយោជន៍នៃកម្មវិធីបង្កើតអត្ថបទ

ដូច្នេះ តើកម្មវិធីបង្កើតអត្ថបទខុសគ្នាយ៉ាងដូចម្តេច?

នៅក្នុងកម្មវិធីបង្កើតអត្ថបទ អ្នកមានភាពបត់បែនច្រើនជាងមុន ដោយមិនត្រូវបានកំណត់ត្រឹមសំណុំពាក្យបញ្ជា ឬភាសាបញ្ចូលជាក់លាក់ណាមួយទេ។ ផ្ទុយទៅវិញ អ្នកអាចប្រើភាសាធម្មជាតិដើម្បីទាក់ទងជាមួយកម្មវិធី។ អត្ថប្រយោជន៍មួយទៀតគឺថា អ្នកកំពុងទាក់ទងជាមួយប្រភពទិន្នន័យដែលបានបណ្តុះបណ្តាលលើសំណុំទិន្នន័យព័ត៌មានដ៏ច្រើនសន្ធឹកសន្ធាប់រួចហើយ ខណៈដែលកម្មវិធីបែបប្រពៃណីអាចមានដែនកំណត់ចំពោះអ្វីដែលមាននៅក្នុងមូលដ្ឋានទិន្នន័យ។

### តើខ្ញុំអាចបង្កើតអ្វីខ្លះដោយប្រើកម្មវិធីបង្កើតអត្ថបទ?

មានអ្វីៗជាច្រើនដែលអ្នកអាចបង្កើតបាន។ ឧទាហរណ៍៖

- **Chatbot**។ Chatbot ដែលឆ្លើយសំណួរអំពីប្រធានបទដូចជាក្រុមហ៊ុន និងផលិតផលរបស់អ្នក អាចជាជម្រើសដ៏សមស្របមួយ។
- **ជំនួយការ**។ LLMs ពូកែធ្វើកិច្ចការដូចជាសង្ខេបអត្ថបទ ទាញយកការយល់ដឹងពីអត្ថបទ បង្កើតអត្ថបទដូចជា CV និងអ្វីៗជាច្រើនទៀត។
- **ជំនួយការសរសេរកូដ**។ អាស្រ័យលើម៉ូដែលភាសាដែលអ្នកប្រើ អ្នកអាចបង្កើតជំនួយការសរសេរកូដដែលជួយអ្នកសរសេរកូដ។ ឧទាហរណ៍ អ្នកអាចប្រើផលិតផលដូចជា GitHub Copilot ព្រមទាំង ChatGPT ដើម្បីជួយអ្នកសរសេរកូដ។

## តើខ្ញុំអាចចាប់ផ្តើមដោយរបៀបណា?

ជាការប្រសើរ អ្នកត្រូវស្វែងរកវិធីបញ្ចូល LLM ដែលជាធម្មតារួមមានវិធីសាស្រ្តពីរដូចខាងក្រោម៖

- ប្រើ API។ នៅទីនេះ អ្នកបង្កើតសំណើតាមគេហទំព័រដោយមាន prompt របស់អ្នក ហើយទទួលបានអត្ថបទដែលបានបង្កើតត្រឡប់មកវិញ។
- ប្រើបណ្ណាល័យ។ បណ្ណាល័យជួយរុំការហៅ API ឱ្យកាន់តែងាយស្រួលប្រើ។

## បណ្ណាល័យ/SDKs

មានបណ្ណាល័យល្បីៗមួយចំនួនសម្រាប់ធ្វើការជាមួយ LLMs ដូចជា៖

- **openai** បណ្ណាល័យនេះធ្វើឱ្យការតភ្ជាប់ទៅម៉ូដែលរបស់អ្នក និងផ្ញើ prompt ទៅកាន់វាកាន់តែងាយស្រួល។

បន្ទាប់មក មានបណ្ណាល័យដែលដំណើរការនៅកម្រិតខ្ពស់ជាងនេះដូចជា៖

- **Langchain**។ Langchain មានភាពល្បីល្បាញ ហើយគាំទ្រ Python។
- **Semantic Kernel**។ Semantic Kernel គឺជាបណ្ណាល័យរបស់ Microsoft ដែលគាំទ្រភាសា C#, Python និង Java។

## កម្មវិធីដំបូងដោយប្រើ openai

តោះមើលរបៀបបង្កើតកម្មវិធីដំបូងរបស់យើង តើត្រូវការបណ្ណាល័យអ្វីខ្លះ តើត្រូវការប៉ុន្មាន និងចំណុចផ្សេងៗទៀត។

### ដំឡើង openai

មានបណ្ណាល័យជាច្រើនសម្រាប់ទាក់ទងជាមួយ OpenAI ឬ Azure OpenAI។ អ្នកក៏អាចប្រើភាសាសរសេរកម្មវិធីជាច្រើនបានដែរ ដូចជា C#, Python, JavaScript, Java និងភាសាផ្សេងៗទៀត។ យើងបានជ្រើសរើសប្រើបណ្ណាល័យ Python `openai` ដូច្នេះយើងនឹងប្រើ `pip` ដើម្បីដំឡើងវា។

```bash
pip install openai
```

### បង្កើតធនធាន

អ្នកត្រូវអនុវត្តជំហានដូចខាងក្រោម៖

- បង្កើតគណនីនៅលើ Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- ទទួលបានសិទ្ធិចូលប្រើ Azure OpenAI។ ចូលទៅ [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ហើយស្នើសុំសិទ្ធិចូលប្រើ។

  > [!NOTE]
  > នៅពេលសរសេរនេះ អ្នកត្រូវដាក់ពាក្យស្នើសុំសិទ្ធិចូលប្រើ Azure OpenAI។

- ដំឡើង Python <https://www.python.org/>
- បានបង្កើតធនធាន Azure OpenAI Service រួចហើយ។ សូមមើលសេចក្តីណែនាំនេះដើម្បី [បង្កើតធនធាន](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst)។

### ស្វែងរក API key និង endpoint

នៅចំណុចនេះ អ្នកត្រូវប្រាប់បណ្ណាល័យ `openai` របស់អ្នកថាត្រូវប្រើ API key មួយណា។ ដើម្បីស្វែងរក API key របស់អ្នក សូមចូលទៅកាន់ផ្នែក "Keys and Endpoint" នៃធនធាន Azure OpenAI របស់អ្នក ហើយចម្លងតម្លៃ "Key 1"។

![ផ្ទាំងធនធាន Keys and Endpoint នៅក្នុង Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

ឥឡូវនេះ អ្នកបានចម្លងព័ត៌មាននេះហើយ តោះណែនាំឱ្យបណ្ណាល័យប្រើវា។

> [!NOTE]
> គួរតែបំបែក API key របស់អ្នកចេញពីកូដ។ អ្នកអាចធ្វើដូច្នេះបានដោយប្រើអថេរបរិស្ថាន។
>
> - កំណត់អថេរបរិស្ថាន `OPENAI_API_KEY` ឱ្យស្មើនឹង API key របស់អ្នក។
>   `export OPENAI_API_KEY='sk-...'`

### កំណត់រចនាសម្ព័ន្ធ Azure

ប្រសិនបើអ្នកកំពុងប្រើ Azure OpenAI (ឥឡូវនេះជាផ្នែកមួយនៃ Microsoft Foundry) នេះជារបៀបកំណត់រចនាសម្ព័ន្ធ។ យើងប្រើ client ស្តង់ដារ `OpenAI` ដែលចង្អុលទៅ endpoint `/openai/v1/` របស់ Azure OpenAI វាដំណើរការជាមួយ Responses API ហើយមិនត្រូវការ `api_version` ទេ៖

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

ខាងលើនេះ យើងកំពុងកំណត់ដូចខាងក្រោម៖

- `api_key` គឺជា API key របស់អ្នកដែលរកឃើញនៅក្នុង Azure Portal ឬ Microsoft Foundry portal។
- `base_url` គឺជា endpoint ធនធាន Foundry របស់អ្នកដែលបានបន្ថែម `/openai/v1/` នៅខាងចុង។ endpoint v1 ដែលមានស្ថិរភាពនេះដំណើរការបានទាំង OpenAI និង Azure OpenAI ដោយមិនចាំបាច់គ្រប់គ្រង `api_version` ទេ។

> [!NOTE] > `os.environ` អានអថេរបរិស្ថាន។ អ្នកអាចប្រើវាដើម្បីអានអថេរបរិស្ថានដូចជា `AZURE_OPENAI_API_KEY` និង `AZURE_OPENAI_ENDPOINT`។ កំណត់អថេរបរិស្ថានទាំងនេះនៅក្នុង terminal របស់អ្នក ឬដោយប្រើបណ្ណាល័យដូចជា `dotenv`។

## បង្កើតអត្ថបទ

វិធីបង្កើតអត្ថបទគឺប្រើ Responses API តាមរយៈ method `responses.create`។ នេះជាឧទាហរណ៍៖

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

នៅក្នុងកូដខាងលើ យើងបង្កើត response មួយ ហើយបញ្ចូលម៉ូដែលដែលយើងចង់ប្រើ និង prompt។ បន្ទាប់មកយើងបោះពុម្ពអត្ថបទដែលបានបង្កើតតាមរយៈ `response.output_text`។

### ការសន្ទនាច្រើនវគ្គ

Responses API សមស្របសម្រាប់ទាំងការបង្កើតអត្ថបទមួយវគ្គ និង chatbot ច្រើនវគ្គ ដោយអ្នកផ្តល់បញ្ជីសារនៅក្នុង `input` ដើម្បីបង្កើតការសន្ទនាមួយ៖

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

យើងនឹងសិក្សាបន្ថែមអំពីមុខងារនេះនៅក្នុងជំពូកនាពេលខាងមុខ។

## លំហាត់ - កម្មវិធីបង្កើតអត្ថបទដំបូងរបស់អ្នក

ឥឡូវនេះយើងបានរៀនពីរបៀបដំឡើង និងកំណត់រចនាសម្ព័ន្ធ openai ហើយ ដល់ពេលបង្កើតកម្មវិធីបង្កើតអត្ថបទដំបូងរបស់អ្នកហើយ។ ដើម្បីបង្កើតកម្មវិធីរបស់អ្នក សូមអនុវត្តជំហានទាំងនេះ៖

1. បង្កើតបរិស្ថាននិម្មិត ហើយដំឡើង openai៖

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > ប្រសិនបើអ្នកកំពុងប្រើ Windows សូមវាយ `venv\Scripts\activate` ជំនួសឱ្យ `source venv/bin/activate`។

   > [!NOTE]
   > ស្វែងរក Azure OpenAI key របស់អ្នកដោយចូលទៅ [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) ហើយស្វែងរក `Open AI` រួចជ្រើសរើស `Open AI resource` បន្ទាប់មកជ្រើសរើស `Keys and Endpoint` ហើយចម្លងតម្លៃ `Key 1`។

1. បង្កើតឯកសារ _app.py_ ហើយដាក់កូដខាងក្រោមក្នុងវា៖

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > ប្រសិនបើអ្នកកំពុងប្រើ OpenAI ធម្មតា (មិនមែន Azure) សូមប្រើ `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (គ្មាន `base_url`) ហើយបញ្ចូលឈ្មោះម៉ូដែលដូចជា `gpt-5-mini` ជំនួសឱ្យឈ្មោះ deployment។

   អ្នកគួរតែឃើញលទ្ធផលដូចខាងក្រោម៖

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## ប្រភេទ prompt ផ្សេងៗ សម្រាប់កិច្ចការផ្សេងៗ

ឥឡូវនេះ អ្នកបានឃើញរបៀបបង្កើតអត្ថបទដោយប្រើ prompt ហើយ។ អ្នកថែមទាំងមានកម្មវិធីមួយដែលកំពុងដំណើរការ ហើយអាចកែប្រែ និងផ្លាស់ប្តូរវាដើម្បីបង្កើតអត្ថបទប្រភេទផ្សេងៗបាន។

Prompt អាចប្រើសម្រាប់កិច្ចការគ្រប់ប្រភេទ។ ឧទាហរណ៍៖

- **បង្កើតអត្ថបទប្រភេទណាមួយ**។ ឧទាហរណ៍ អ្នកអាចបង្កើតកំណាព្យ សំណួរសម្រាប់កម្រងសំណួរ និងអ្វីៗជាច្រើនទៀត។
- **ស្វែងរកព័ត៌មាន**។ អ្នកអាចប្រើ prompt ដើម្បីស្វែងរកព័ត៌មានដូចជាសំណួរឧទាហរណ៍នេះ 'តើ CORS មានន័យដូចម្តេចនៅក្នុងការអភិវឌ្ឍគេហទំព័រ?'។
- **បង្កើតកូដ**។ អ្នកអាចប្រើ prompt ដើម្បីបង្កើតកូដ ឧទាហរណ៍ បង្កើតកន្សោមធម្មតាដែលប្រើសម្រាប់ផ្ទៀងផ្ទាត់អ៊ីមែល ឬក៏បង្កើតកម្មវិធីទាំងមូល ដូចជាកម្មវិធីគេហទំព័រមួយ។

## ករណីប្រើប្រាស់ជាក់ស្តែងជាងមុន៖ កម្មវិធីបង្កើតរូបមន្តម្ហូប

ស្រមៃថាអ្នកមានគ្រឿងផ្សំនៅផ្ទះ ហើយចង់ចម្អិនម្ហូបមួយមុខ។ សម្រាប់ការនេះ អ្នកត្រូវការរូបមន្តម្ហូប។ វិធីស្វែងរករូបមន្តគឺប្រើម៉ាស៊ីនស្វែងរក ឬអ្នកអាចប្រើ LLM ដើម្បីធ្វើដូច្នេះ។

អ្នកអាចសរសេរ prompt ដូចនេះ៖

> "បង្ហាញរូបមន្តម្ហូបចំនួន 5 ដែលប្រើគ្រឿងផ្សំដូចខាងក្រោម៖ សាច់មាន់ ដំឡូងបារាំង និងការ៉ុត។ សូមរាយបញ្ជីគ្រឿងផ្សំទាំងអស់ដែលប្រើក្នុងរូបមន្តនីមួយៗ"

ចំពោះ prompt ខាងលើ អ្នកអាចទទួលបានចម្លើយប្រហាក់ប្រហែលនឹង៖

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

លទ្ធផលនេះល្អណាស់ ខ្ញុំដឹងថាត្រូវចម្អិនអ្វីហើយ។ នៅចំណុចនេះ ការកែលម្អដែលអាចមានប្រយោជន៍គឺ៖

- ដកគ្រឿងផ្សំដែលខ្ញុំមិនចូលចិត្ត ឬមានអាលែកស៊ីចេញ។
- បង្កើតបញ្ជីទិញឥវ៉ាន់ ក្នុងករណីខ្ញុំមិនមានគ្រឿងផ្សំទាំងអស់នៅផ្ទះ។

សម្រាប់ករណីខាងលើ តោះបន្ថែម prompt មួយទៀត៖

> "សូមដករូបមន្តដែលមានខ្ទឹមសចេញ ព្រោះខ្ញុំមានអាលែកស៊ី ហើយជំនួសវាដោយអ្វីផ្សេង។ សូមបង្កើតបញ្ជីទិញឥវ៉ាន់សម្រាប់រូបមន្តទាំងនេះផងដែរ ដោយគិតថាខ្ញុំមានសាច់មាន់ ដំឡូងបារាំង និងការ៉ុតនៅផ្ទះរួចហើយ។"

ឥឡូវនេះ អ្នកមានលទ្ធផលថ្មីមួយ ដូចជា៖

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

នោះគឺជារូបមន្តទាំងប្រាំរបស់អ្នក ដែលមិនមានការលើកឡើងពីខ្ទឹមសទេ ហើយអ្នកក៏មានបញ្ជីទិញឥវ៉ាន់ដែលគិតគូរពីអ្វីដែលអ្នកមាននៅផ្ទះរួចហើយដែរ។

## លំហាត់ - បង្កើតកម្មវិធីបង្កើតរូបមន្តម្ហូប

ឥឡូវនេះយើងបានសាកល្បងសេណារីយ៉ូមួយហើយ តោះសរសេរកូដឱ្យត្រូវនឹងសេណារីយ៉ូដែលបានបង្ហាញនេះ។ ដើម្បីធ្វើដូច្នេះ សូមអនុវត្តជំហានទាំងនេះ៖

1. ប្រើឯកសារ _app.py_ ដែលមានស្រាប់ជាចំណុចចាប់ផ្តើម
1. ស្វែងរកអថេរ `prompt` ហើយប្តូរកូដរបស់វាទៅជាកូដខាងក្រោម៖

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   ប្រសិនបើអ្នកដំណើរការកូដឥឡូវនេះ អ្នកគួរតែឃើញលទ្ធផលប្រហាក់ប្រហែលនឹង៖

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ចំណាំ លទ្ធផលពី LLM របស់អ្នកមិនអាចកំណត់ទុកជាមុនបានទេ ដូច្នេះអ្នកអាចទទួលបានលទ្ធផលខុសៗគ្នារាល់ពេលដែលអ្នកដំណើរការកម្មវិធី។

   ល្អណាស់ តោះមើលរបៀបកែលម្អវា។ ដើម្បីកែលម្អ យើងចង់ធ្វើឱ្យប្រាកដថាកូដមានភាពបត់បែន ដូច្នេះអាចកែប្រែ និងផ្លាស់ប្តូរគ្រឿងផ្សំ និងចំនួនរូបមន្តបាន។

1. តោះផ្លាស់ប្តូរកូដតាមរបៀបដូចខាងក្រោម៖

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   ការសាកល្បងដំណើរការកូដនេះ អាចមើលទៅដូចនេះ៖

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### កែលម្អដោយបន្ថែមតម្រង និងបញ្ជីទិញឥវ៉ាន់

ឥឡូវនេះ យើងមានកម្មវិធីដែលដំណើរការបាន ហើយអាចបង្កើតរូបមន្តម្ហូបបាន ព្រមទាំងមានភាពបត់បែន ព្រោះវាពឹងផ្អែកលើការបញ្ចូលពីអ្នកប្រើប្រាស់ ទាំងចំនួនរូបមន្ត និងគ្រឿងផ្សំដែលបានប្រើ។

ដើម្បីកែលម្អវាបន្ថែមទៀត យើងចង់បន្ថែមចំណុចដូចខាងក្រោម៖

- **ត្រងគ្រឿងផ្សំចេញ**។ យើងចង់អាចត្រងគ្រឿងផ្សំដែលយើងមិនចូលចិត្ត ឬមានអាលែកស៊ីចេញបាន។ ដើម្បីធ្វើការផ្លាស់ប្តូរនេះ យើងអាចកែសម្រួល prompt ដែលមានស្រាប់ ហើយបន្ថែមលក្ខខណ្ឌតម្រងនៅចុងបញ្ចប់ដូចនេះ៖

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  ខាងលើនេះ យើងបន្ថែម `{filter}` ទៅចុងបញ្ចប់នៃ prompt ហើយយើងក៏ទទួលតម្លៃតម្រងពីអ្នកប្រើប្រាស់ផងដែរ។

  ឧទាហរណ៍នៃការបញ្ចូលនៅពេលដំណើរការកម្មវិធីឥឡូវនេះ អាចមើលទៅដូចនេះ៖

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  ដូចដែលអ្នកឃើញ រូបមន្តណាដែលមានទឹកដោះគោត្រូវបានត្រងចេញ។ ប៉ុន្តែ ប្រសិនបើអ្នកមិនអាចទទួលទាន lactose បាន អ្នកប្រហែលជាចង់ត្រងរូបមន្តដែលមានឈីសចេញផងដែរ ដូច្នេះចាំបាច់ត្រូវបញ្ជាក់ឱ្យច្បាស់។

- **បង្កើតបញ្ជីទិញឥវ៉ាន់**។ យើងចង់បង្កើតបញ្ជីទិញឥវ៉ាន់ ដោយគិតគូរពីអ្វីដែលយើងមាននៅផ្ទះរួចហើយ។

  សម្រាប់មុខងារនេះ យើងអាចព្យាយាមដោះស្រាយអ្វីៗទាំងអស់ក្នុង prompt តែមួយ ឬបែងចែកវាជា prompt ពីរ។ តោះសាកល្បងវិធីក្រោយ។ នៅទីនេះ យើងស្នើឱ្យបន្ថែម prompt មួយទៀត ប៉ុន្តែដើម្បីឱ្យវាដំណើរការ យើងត្រូវបន្ថែមលទ្ធផលពី prompt មុនជាបរិបទទៅក្នុង prompt ក្រោយ។

ស្វែងរកផ្នែកក្នុងកូដដែលបោះពុម្ពលទ្ធផលពី prompt ដំបូង ហើយបន្ថែមកូដខាងក្រោម៖

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  សូមកត់ចំណាំចំណុចខាងក្រោម៖

  1. យើងកំពុងបង្កើត prompt ថ្មីមួយ ដោយបន្ថែមលទ្ធផលពី prompt ដំបូងទៅក្នុង prompt ថ្មី៖

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. យើងបង្កើតសំណើថ្មីមួយ ប៉ុន្តែក៏គិតគូរពីចំនួន tokens ដែលយើងបានស្នើក្នុង prompt ដំបូងផងដែរ ដូច្នេះលើកនេះយើងកំណត់ `max_output_tokens` ឱ្យស្មើនឹង 1200។

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     នៅពេលសាកល្បងកូដនេះ យើងនឹងទទួលបានលទ្ធផលដូចខាងក្រោម៖

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## កែលម្អការរៀបចំរបស់អ្នក

អ្វីដែលយើងមានរហូតមកដល់ពេលនេះ គឺជាកូដដែលដំណើរការបាន ប៉ុន្តែមានការកែសម្រួលខ្លះៗដែលយើងគួរធ្វើ ដើម្បីធ្វើឱ្យអ្វីៗកាន់តែប្រសើរឡើង។ ចំណុចខ្លះៗដែលយើងគួរធ្វើមាន៖

- **ញែកអាថ៌កំបាំងចេញពីកូដ** ដូចជា API key។ អាថ៌កំបាំងមិនគួរមាននៅក្នុងកូដទេ ហើយគួររក្សាទុកនៅទីតាំងដែលមានសុវត្ថិភាព។ ដើម្បីញែកអាថ៌កំបាំងចេញពីកូដ យើងអាចប្រើអថេរបរិស្ថាន និងបណ្ណាល័យដូចជា `python-dotenv` ដើម្បីផ្ទុកវាពីឯកសារ។ របៀបដែលវាមើលទៅក្នុងកូដគឺដូចនេះ៖

  1. បង្កើតឯកសារ `.env` ដែលមានខ្លឹមសារដូចខាងក្រោម៖

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > ចំណាំថា សម្រាប់ Azure OpenAI នៅក្នុង Microsoft Foundry អ្នកត្រូវកំណត់អថេរបរិស្ថានខាងក្រោមជំនួសវិញ៖

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     នៅក្នុងកូដ អ្នកនឹងផ្ទុកអថេរបរិស្ថានដូចនេះ៖

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **ពាក្យមួយចំនួនអំពីប្រវែងតូខឹន**។ យើងគួរពិចារណាថាតើយើងត្រូវការតូខឹនប៉ុន្មាន ដើម្បីបង្កើតអត្ថបទដែលយើងចង់បាន។ តូខឹនមានតម្លៃ ដូច្នេះនៅពេលអាចធ្វើទៅបាន យើងគួរព្យាយាមប្រើចំនួនតូខឹនឱ្យសន្សំសំចៃ។ ឧទាហរណ៍ តើយើងអាចសរសេរ prompt ឱ្យអាចប្រើតូខឹនតិចជាងមុនបានទេ?

  ដើម្បីផ្លាស់ប្ដូរចំនួនតូខឹនដែលប្រើ អ្នកអាចប្រើប៉ារ៉ាម៉ែត្រ `max_output_tokens`។ ឧទាហរណ៍ ប្រសិនបើអ្នកចង់ប្រើ 100 តូខឹន អ្នកអាចធ្វើដូចនេះ៖

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **ការពិសោធជាមួយសីតុណ្ហភាព**។ សីតុណ្ហភាពគឺជាអ្វីមួយដែលយើងមិនទាន់បាននិយាយដល់រហូតមកដល់ពេលនេះ ប៉ុន្តែវាជាបរិបទសំខាន់សម្រាប់របៀបដែលកម្មវិធីរបស់យើងដំណើរការ។ តម្លៃសីតុណ្ហភាពកាន់តែខ្ពស់ លទ្ធផលនឹងកាន់តែចៃដន្យ។ ផ្ទុយទៅវិញ តម្លៃសីតុណ្ហភាពកាន់តែទាប លទ្ធផលនឹងកាន់តែអាចទស្សន៍ទាយបាន។ សូមពិចារណាថាតើអ្នកចង់ឱ្យលទ្ធផលរបស់អ្នកមានភាពចម្រុះឬអត់។

  ដើម្បីផ្លាស់ប្ដូរសីតុណ្ហភាព អ្នកអាចប្រើប៉ារ៉ាម៉ែត្រ `temperature`។ ឧទាហរណ៍ ប្រសិនបើអ្នកចង់ប្រើសីតុណ្ហភាព 0.5 អ្នកអាចធ្វើដូចនេះ៖

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > ចំណាំថា តម្លៃកាន់តែជិត 1.0 លទ្ធផលកាន់តែមានភាពចម្រុះ។

- **ម៉ូដែលហេតុផលមិនប្រើ `temperature` ទេ**។ នេះជាការផ្លាស់ប្ដូរដ៏សំខាន់នៅឆ្នាំ 2026។ ម៉ូដែលបច្ចុប្បន្នដែលមិនទាន់ត្រូវបានបញ្ឈប់ប្រើប្រាស់នៅលើ Microsoft Foundry គឺជា **ម៉ូដែលហេតុផល** (គ្រួសារ GPT-5 និងស៊េរី o) ហើយវា **មិនគាំទ្រ `temperature` ឬ `top_p` ទេ** (ក៏មិនគាំទ្រ `max_tokens` ដែរ; ប្រើ `max_output_tokens`)។ ប្រសិនបើអ្នកផ្ញើ `temperature` ទៅ `gpt-5-mini` អ្នកនឹងទទួលបានកំហុស "parameter not supported"។ ដូច្នេះ ដើម្បីសាកល្បងឧទាហរណ៍សីតុណ្ហភាពខាងលើ សូមភ្ជាប់វាទៅម៉ូដែលដែលនៅតែគាំទ្រការគ្រប់គ្រងការយកគំរូ - ឧទាហរណ៍ ម៉ូដែល **Llama** បើកចំហដូចជា `Llama-3.3-70B-Instruct` ពី [កាតាឡុកម៉ូដែល Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ដែលហៅតាមរយៈចំណុចបញ្ចប់ Foundry Models / Azure AI Inference (តាមរបៀបដូចគំរូ `githubmodels-*`)។ សម្រាប់ម៉ូដែលហេតុផលដូចជា GPT-5 អ្នកកំណត់ទិសដៅលទ្ធផលតាមវិធីផ្សេង៖
  - **វិស្វកម្ម prompt** - ការណែនាំច្បាស់លាស់ ឧទាហរណ៍ និងលទ្ធផលដែលមានរចនាសម្ព័ន្ធ (សូមមើលមេរៀន [04 - វិស្វកម្ម Prompt](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) ជំនួសមុខងារដែលប៊ូតុងកំណត់ការយកគំរូធ្លាប់ធ្វើ។
  - **ការគ្រប់គ្រងការហេតុផល** - ប៉ារ៉ាម៉ែត្រដូចជា កម្រិតនៃការហេតុផល/ភាពលម្អិត លៃតម្រូវជម្រៅនៃការហេតុផលជាមួយនឹងភាពយឺតយ៉ាវ និងតម្លៃចំណាយ។

  សរុបមក៖ `temperature`/`top_p` នៅតែមានសុពលភាពលើម៉ូដែលជាច្រើន (Llama, Mistral, Phi និងគ្រួសារ GPT-4.x - ទោះបីជា GPT-4.x កំពុងត្រូវបានបញ្ឈប់ប្រើប្រាស់ក៏ដោយ) ប៉ុន្តែទិសដៅនាពេលអនាគតគឺការធ្វើវិស្វកម្ម prompt + ការគ្រប់គ្រងការហេតុផលលើម៉ូដែលហេតុផលដូចជា GPT-5។

## កិច្ចការ

សម្រាប់កិច្ចការនេះ អ្នកអាចជ្រើសរើសអ្វីដែលត្រូវបង្កើត។

នេះគឺជាសំណើមួយចំនួន៖

- កែសម្រួលកម្មវិធីបង្កើតរូបមន្ត ដើម្បីធ្វើឱ្យវាកាន់តែប្រសើរឡើង។ សាកល្បងតម្លៃសីតុណ្ហភាព និង prompt ផ្សេងៗ ដើម្បីមើលថាតើអ្នកអាចបង្កើតអ្វីបាន។
- បង្កើត "មិត្តរួមរៀន"។ កម្មវិធីនេះគួរតែអាចឆ្លើយសំណួរអំពីប្រធានបទមួយ ឧទាហរណ៍ Python។ អ្នកអាចមាន prompt ដូចជា "តើប្រធានបទណាមួយក្នុង Python ជាអ្វី?" ឬអ្នកអាចមាន prompt ដែលនិយាយថា បង្ហាញកូដសម្រាប់ប្រធានបទណាមួយ ជាដើម។
- បូតប្រវត្តិសាស្ត្រ ធ្វើឱ្យប្រវត្តិសាស្ត្រមានជីវិតឡើងវិញ ដោយណែនាំបូតឱ្យដើរតួជាតួអង្គប្រវត្តិសាស្ត្រណាមួយ ហើយសួរវាអំពីជីវិត និងសម័យកាលរបស់តួអង្គនោះ។

## ដំណោះស្រាយ

### មិត្តរួមរៀន

ខាងក្រោមនេះជាគំរូ prompt ចាប់ផ្ដើម សូមមើលថាតើអ្នកអាចប្រើវា និងកែសម្រួលវាតាមចំណូលចិត្តរបស់អ្នកបានយ៉ាងដូចម្ដេច។

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### បូតប្រវត្តិសាស្ត្រ

នេះគឺជា prompt មួយចំនួនដែលអ្នកអាចប្រើបាន៖

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## តេស្តចំណេះដឹង

តើគោលគំនិតសីតុណ្ហភាពធ្វើអ្វី?

1. វាគ្រប់គ្រងថាតើលទ្ធផលមានភាពចៃដន្យកម្រិតណា។
1. វាគ្រប់គ្រងទំហំចម្លើយ។
1. វាគ្រប់គ្រងចំនួនតូខឹនដែលបានប្រើ។

## 🚀 ការប្រកួតប្រជែង

នៅពេលធ្វើកិច្ចការ សូមសាកល្បងផ្លាស់ប្ដូរសីតុណ្ហភាព ហើយសាកល្បងកំណត់វាទៅជា 0, 0.5 និង 1។ ចងចាំថា 0 មានភាពចម្រុះតិចបំផុត ហើយ 1 មានភាពចម្រុះច្រើនបំផុត។ តើតម្លៃមួយណាដំណើរការល្អបំផុតសម្រាប់កម្មវិធីរបស់អ្នក?

## ធ្វើបានល្អណាស់! បន្តការសិក្សារបស់អ្នក

បន្ទាប់ពីបញ្ចប់មេរៀននេះ សូមចូលមើល [បណ្ដុំសិក្សា Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) របស់យើង ដើម្បីបន្តពង្រឹងចំណេះដឹង Generative AI របស់អ្នក!

សូមទៅកាន់មេរៀនទី 7 ដែលយើងនឹងសិក្សាពីរបៀប [បង្កើតកម្មវិធីជជែក](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->