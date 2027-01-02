# ការបង្កើតកម្មវិធីបង្កើតអត្ថបទ

[![ការបង្កើតកម្មវិធីបង្កើតអត្ថបទ](../../../translated_images/km/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(ចុចរូបភាពខាងលើ ដើម្បីមើលវីដេអូនៃមេរៀននេះ)_

តាមរយៈកម្មវិធីសិក្សានេះ អ្នកបានឃើញរួចមកហើយថា មានគោលគំនិតសំខាន់ៗដូចជា prompt និងវិស័យទាំងមូលមួយហៅថា «វិស្វកម្ម prompt»។ ឧបករណ៍ជាច្រើនដែលអ្នកអាចប្រើដូចជា ChatGPT, Office 365, Microsoft Power Platform និងឧបករណ៍ផ្សេងៗទៀត គាំទ្រការប្រើ prompt ដើម្បីសម្រេចកិច្ចការមួយ។

ដើម្បីបន្ថែមបទពិសោធន៍បែបនេះទៅក្នុងកម្មវិធី អ្នកត្រូវយល់ពីគោលគំនិតដូចជា prompt និង completions ហើយជ្រើសរើសបណ្ណាល័យមួយដើម្បីប្រើ។ នេះជាអ្វីដែលអ្នកនឹងរៀននៅក្នុងជំពូកនេះ។

## សេចក្តីផ្តើម

ក្នុងជំពូកនេះ អ្នកនឹង៖

- ស្វែងយល់អំពីបណ្ណាល័យ openai និងគោលគំនិតសំខាន់ៗរបស់វា។
- បង្កើតកម្មវិធីបង្កើតអត្ថបទដោយប្រើ openai។
- យល់ពីរបៀបប្រើគោលគំនិតដូចជា prompt, temperature និង tokens ដើម្បីបង្កើតកម្មវិធីបង្កើតអត្ថបទ។

## គោលដៅសិក្សា

នៅចុងបញ្ចប់នៃមេរៀននេះ អ្នកនឹងអាច៖

- ពន្យល់ថាកម្មវិធីបង្កើតអត្ថបទជាអ្វី។
- បង្កើតកម្មវិធីបង្កើតអត្ថបទដោយប្រើ openai។
- កំណត់រចនាសម្ព័ន្ធកម្មវិធីរបស់អ្នកឱ្យប្រើ tokens ច្រើនឬតិច និងផ្លាស់ប្តូរ temperature ដើម្បីឱ្យលទ្ធផលមានភាពខុសប្លែកគ្នា។

## តើកម្មវិធីបង្កើតអត្ថបទជាអ្វី?

ជាធម្មតា នៅពេលអ្នកបង្កើតកម្មវិធី វាមានចំណុចប្រទាក់មួយប្រភេទ ដូចខាងក្រោម៖

- ផ្អែកលើពាក្យបញ្ជា។ កម្មវិធីកុងសូលគឺជាកម្មវិធីធម្មតា ដែលអ្នកវាយពាក្យបញ្ជា ហើយវាអនុវត្តកិច្ចការមួយ។ ឧទាហរណ៍ `git` គឺជាកម្មវិធីផ្អែកលើពាក្យបញ្ជា។
- ចំណុចប្រទាក់អ្នកប្រើ (UI)។ កម្មវិធីខ្លះមានចំណុចប្រទាក់អ្នកប្រើជាក្រាហ្វិក (GUI) ដែលអ្នកចុចប៊ូតុង បញ្ចូលអត្ថបទ ជ្រើសរើសជម្រើស និងអ្វីៗផ្សេងទៀត។

### កម្មវិធីកុងសូល និងកម្មវិធី UI មានកម្រិត

ប្រៀបធៀបវាជាមួយកម្មវិធីផ្អែកលើពាក្យបញ្ជា ដែលអ្នកវាយពាក្យបញ្ជា៖

- **វាមានកម្រិត**. អ្នកមិនអាចវាយពាក្យបញ្ជាណាមួយក៏បានទេ គឺអាចវាយបានតែពាក្យបញ្ជាដែលកម្មវិធីគាំទ្រប៉ុណ្ណោះ។
- **ជាក់លាក់ចំពោះភាសា**. កម្មវិធីខ្លះគាំទ្រភាសាច្រើន ប៉ុន្តែតាមលំនាំដើម កម្មវិធីត្រូវបានបង្កើតឡើងសម្រាប់ភាសាជាក់លាក់មួយ ទោះបីជាអ្នកអាចបន្ថែមការគាំទ្រភាសាផ្សេងទៀតក៏ដោយ។

### អត្ថប្រយោជន៍នៃកម្មវិធីបង្កើតអត្ថបទ

ដូច្នេះ តើកម្មវិធីបង្កើតអត្ថបទខុសពីកម្មវិធីផ្សេងយ៉ាងដូចម្តេច?

នៅក្នុងកម្មវិធីបង្កើតអត្ថបទ អ្នកមានភាពបត់បែនច្រើនជាងមុន ដោយមិនត្រូវបានកម្រិតត្រឹមសំណុំពាក្យបញ្ជា ឬភាសាបញ្ចូលជាក់លាក់មួយទេ។ ផ្ទុយទៅវិញ អ្នកអាចប្រើភាសាធម្មជាតិដើម្បីធ្វើអន្តរកម្មជាមួយកម្មវិធី។ អត្ថប្រយោជន៍មួយទៀតគឺ អ្នកកំពុងធ្វើអន្តរកម្មជាមួយប្រភពទិន្នន័យដែលបានហ្វឹកហាត់លើទិន្នន័យដ៏ច្រើនសន្ធឹកសន្ធាប់ ខណៈដែលកម្មវិធីបែបប្រពៃណីអាចមានកម្រិតត្រឹមតែទិន្នន័យនៅក្នុងមូលដ្ឋានទិន្នន័យប៉ុណ្ណោះ។

### តើខ្ញុំអាចបង្កើតអ្វីខ្លះដោយប្រើកម្មវិធីបង្កើតអត្ថបទ?

មានអ្វីជាច្រើនដែលអ្នកអាចបង្កើតបាន។ ឧទាហរណ៍៖

- **ជជែកបូត**. ជជែកបូតដែលឆ្លើយសំណួរអំពីប្រធានបទដូចជា ក្រុមហ៊ុនរបស់អ្នក និងផលិតផលរបស់វា អាចជាជម្រើសដ៏ល្អ។
- **ជំនួយការ**. LLM មានសមត្ថភាពល្អក្នុងកិច្ចការដូចជា សង្ខេបអត្ថបទ ទាញយកការយល់ដឹងពីអត្ថបទ បង្កើតអត្ថបទដូចជា ប្រវត្តិរូបសង្ខេប និងអ្វីៗជាច្រើនទៀត។
- **ជំនួយការសរសេរកូដ**. អាស្រ័យលើម៉ូដែលភាសាដែលអ្នកប្រើ អ្នកអាចបង្កើតជំនួយការសរសេរកូដដែលជួយអ្នកសរសេរកូដបាន។ ឧទាហរណ៍ អ្នកអាចប្រើផលិតផលដូចជា GitHub Copilot និង ChatGPT ដើម្បីជួយអ្នកសរសេរកូដ។

## តើខ្ញុំអាចចាប់ផ្តើមដោយរបៀបណា?

អ្នកត្រូវស្វែងរកវិធីធ្វើសមាហរណកម្មជាមួយ LLM ដែលជាទូទៅមានវិធីសាស្ត្រពីរដូចខាងក្រោម៖

- ប្រើ API។ វិធីនេះ អ្នកបង្កើតសំណើគេហទំព័រដែលមាន prompt របស់អ្នក ហើយទទួលបានអត្ថបទដែលបានបង្កើតត្រឡប់មកវិញ។
- ប្រើបណ្ណាល័យ។ បណ្ណាល័យជួយរុំព័ទ្ធការហៅ API និងធ្វើឱ្យការប្រើប្រាស់វាកាន់តែងាយស្រួល។

សម្រាប់ Microsoft Foundry សូមអនុវត្តតាមការណែនាំអំពី [ការដំឡើងអ្នកផ្តល់សេវា និងវដ្តជីវិត](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
មុនពេលដាក់ឱ្យប្រើប្រាស់។ គំរូ [រូបមន្ត Python ឯករាជ្យ](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
គាំទ្រការប្រើសោធនធានដែលបានអនុញ្ញាត ឬ [ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ Microsoft Entra ID ដោយមិនប្រើសោ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
ការប្តូរវិធីផ្ទៀងផ្ទាត់នេះអនុវត្តតែចំពោះស្គ្រីបនេះប៉ុណ្ណោះ។ សៀវភៅកត់ត្រា និងឧទាហរណ៍
TypeScript នៅតែប្រើការកំណត់ដោយផ្អែកលើសោ ដែលមានឯកសារពន្យល់របស់វា។

## បណ្ណាល័យ/SDK

មានបណ្ណាល័យល្បីៗមួយចំនួនសម្រាប់ធ្វើការជាមួយ LLM ដូចជា៖

- **openai**, បណ្ណាល័យនេះធ្វើឱ្យការតភ្ជាប់ទៅម៉ូដែលរបស់អ្នក និងផ្ញើ prompt ទៅកាន់វាកាន់តែងាយស្រួល។

បន្ទាប់មក មានបណ្ណាល័យដែលដំណើរការក្នុងកម្រិតខ្ពស់ជាងនេះ ដូចជា៖

- **Langchain**. Langchain មានភាពល្បីល្បាញ និងគាំទ្រ Python។
- **Semantic Kernel**. Semantic Kernel គឺជាបណ្ណាល័យរបស់ Microsoft ដែលគាំទ្រភាសា C#, Python និង Java។

## កម្មវិធីដំបូងដោយប្រើ openai

សូមមើលពីរបៀបបង្កើតកម្មវិធីដំបូងរបស់យើង ថាត្រូវការបណ្ណាល័យអ្វីខ្លះ ត្រូវការកម្រិតណា និងអ្វីៗផ្សេងទៀត។

### ដំឡើង openai

មានបណ្ណាល័យជាច្រើនសម្រាប់ធ្វើអន្តរកម្មជាមួយ OpenAI ឬ Azure OpenAI។ ក៏អាចប្រើភាសាសរសេរកម្មវិធីជាច្រើនដែរ ដូចជា C#, Python, JavaScript, Java និងភាសាផ្សេងៗទៀត។ យើងបានជ្រើសរើសប្រើ `openai` បណ្ណាល័យ Python ដូច្នេះយើងនឹងប្រើ `pip` ដើម្បីដំឡើងវា។

```bash
pip install openai
```

### បង្កើតធនធាន

អ្នកត្រូវអនុវត្តជំហានដូចខាងក្រោម៖

- បង្កើតគណនី Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- ទទួលបានសិទ្ធិប្រើ Azure OpenAI។ ចូលទៅ [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ហើយស្នើសុំសិទ្ធិចូលប្រើ។

  > [!NOTE]
  > នៅពេលសរសេរអត្ថបទនេះ អ្នកត្រូវដាក់ពាក្យស្នើសុំសិទ្ធិចូលប្រើ Azure OpenAI។

- ដំឡើង Python <https://www.python.org/>
- បានបង្កើតធនធាន Azure OpenAI Service។ សូមមើលមគ្គុទ្ទេសក៍នេះ ដើម្បីដឹងពីរបៀប [បង្កើតធនធាន](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### ស្វែងរកសោ API និង endpoint

នៅចំណុចនេះ អ្នកត្រូវប្រាប់បណ្ណាល័យ `openai` របស់អ្នកថាត្រូវប្រើសោ API មួយណា។ ដើម្បីស្វែងរកសោ API របស់អ្នក សូមចូលទៅផ្នែក «Keys and Endpoint» នៃធនធាន Azure OpenAI របស់អ្នក ហើយចម្លងតម្លៃ «Key 1»។

![ផ្ទាំងធនធាន Keys and Endpoint នៅក្នុង Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

ឥឡូវអ្នកបានចម្លងព័ត៌មាននេះរួចហើយ សូមកំណត់ឱ្យបណ្ណាល័យប្រើវា។

> [!NOTE]
> គួររក្សាសោ API ឱ្យដាច់ពីកូដរបស់អ្នក។ អ្នកអាចធ្វើដូច្នេះបានដោយប្រើអថេរបរិស្ថាន។
>
> - កំណត់អថេរបរិស្ថាន `OPENAI_API_KEY` ឱ្យមានតម្លៃជាសោ API របស់អ្នក។
>   `export OPENAI_API_KEY='sk-...'`

### រៀបចំការកំណត់ Azure

ប្រសិនបើអ្នកកំពុងប្រើ Azure OpenAI (ដែលឥឡូវជាផ្នែកមួយនៃ Microsoft Foundry), នេះជារបៀបរៀបចំការកំណត់។ យើងប្រើ `OpenAI` client ស្តង់ដារ ដែលកំណត់ឱ្យចង្អុលទៅ `/openai/v1/` endpoint របស់ Azure OpenAI ដែលដំណើរការជាមួយ Responses API ហើយមិនត្រូវការ `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

ខាងលើ យើងកំពុងកំណត់ដូចខាងក្រោម៖

- `api_key`, នេះគឺជាសោ API របស់អ្នក ដែលរកឃើញនៅក្នុង Azure Portal ឬ Microsoft Foundry portal។
- `base_url`, នេះគឺជា endpoint ធនធាន Foundry របស់អ្នក ដែលមាន `/openai/v1/` ភ្ជាប់បន្ថែម។ endpoint v1 ដែលមានស្ថិរភាពនេះដំណើរការជាមួយ OpenAI និង Azure OpenAI ដោយមិនចាំបាច់មានការគ្រប់គ្រង `api_version` ឡើយ។

> [!NOTE] > `os.environ` អានអថេរបរិស្ថាន។ អ្នកអាចប្រើវាដើម្បីអានអថេរបរិស្ថានដូចជា `AZURE_OPENAI_API_KEY` និង `AZURE_OPENAI_ENDPOINT`។ កំណត់អថេរបរិស្ថានទាំងនេះនៅក្នុង terminal របស់អ្នក ឬដោយប្រើបណ្ណាល័យដូចជា `dotenv`.

## បង្កើតអត្ថបទ

វិធីបង្កើតអត្ថបទគឺប្រើ Responses API តាមរយៈ `responses.create` method។ នេះជាឧទាហរណ៍៖

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

នៅក្នុងកូដខាងលើ យើងបង្កើត response ហើយបញ្ជូនម៉ូដែលដែលយើងចង់ប្រើ និង prompt ទៅក្នុងនោះ។ បន្ទាប់មក យើងបោះពុម្ពអត្ថបទដែលបានបង្កើតតាមរយៈ `response.output_text`.

### ការសន្ទនាច្រើនវេន

Responses API ស័ក្តិសមទាំងសម្រាប់ការបង្កើតអត្ថបទមួយវេន និងជជែកបូតច្រើនវេន — អ្នកផ្តល់បញ្ជីសារនៅក្នុង `input` ដើម្បីបង្កើតការសន្ទនាឡើង៖

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

សូមរង់ចាំស្វែងយល់បន្ថែមអំពីមុខងារនេះនៅក្នុងជំពូកខាងមុខ។

## លំហាត់៖ កម្មវិធីបង្កើតអត្ថបទដំបូងរបស់អ្នក

ឥឡូវយើងបានរៀនពីរបៀបដំឡើង និងកំណត់រចនាសម្ព័ន្ធ openai ហើយ ដល់ពេលបង្កើតកម្មវិធីបង្កើតអត្ថបទដំបូងរបស់អ្នកហើយ។ ដើម្បីបង្កើតកម្មវិធី សូមអនុវត្តតាមជំហានទាំងនេះ៖

1. បង្កើតបរិស្ថាននិម្មិត ហើយដំឡើង openai៖

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > ប្រសិនបើអ្នកប្រើ Windows សូមវាយ `venv\Scripts\activate` ជំនួសឱ្យ `source venv/bin/activate`.

   > [!NOTE]
   > ស្វែងរកសោ Azure OpenAI របស់អ្នកដោយចូលទៅ [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) ហើយស្វែងរក `Open AI` រួចជ្រើសរើស `Open AI resource` បន្ទាប់មកជ្រើសរើស `Keys and Endpoint` ហើយចម្លងតម្លៃ `Key 1` ។

1. បង្កើតឯកសារ _app.py_ ហើយដាក់កូដខាងក្រោមចូលក្នុងវា៖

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
   > ប្រសិនបើអ្នកប្រើ OpenAI ធម្មតា (មិនមែន Azure)ទេ សូមប្រើ `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ដោយមិនមាន `base_url`) ហើយបញ្ជូនឈ្មោះម៉ូដែលដូចជា `gpt-6-luna` ជំនួសឱ្យឈ្មោះ deployment។ សូមពិនិត្យមើល [ការពិនិត្យឡើងវិញអំពីវដ្តជីវិតជាក់លាក់របស់អ្នកផ្តល់សេវា](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)ព្រោះ Azure និង OpenAI ផ្ទាល់មានកាលវិភាគខុសគ្នា។

   អ្នកគួរតែឃើញលទ្ធផលប្រហាក់ប្រហែលដូចខាងក្រោម៖

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## ប្រភេទ prompt ផ្សេងៗ សម្រាប់កិច្ចការផ្សេងៗ

ឥឡូវអ្នកបានឃើញរបៀបបង្កើតអត្ថបទដោយប្រើ prompt ហើយ។ អ្នកក៏មានកម្មវិធីមួយដែលកំពុងដំណើរការ ហើយអាចកែប្រែវាដើម្បីបង្កើតអត្ថបទប្រភេទផ្សេងៗបាន។

Prompt អាចប្រើសម្រាប់កិច្ចការជាច្រើនប្រភេទ។ ឧទាហរណ៍៖

- **បង្កើតអត្ថបទប្រភេទណាមួយ**. ឧទាហរណ៍ អ្នកអាចបង្កើតកំណាព្យ សំណួរសម្រាប់កម្រងសំណួរ និងអ្វីៗផ្សេងទៀត។
- **ស្វែងរកព័ត៌មាន**. អ្នកអាចប្រើ prompt ដើម្បីស្វែងរកព័ត៌មាន ដូចជាឧទាហរណ៍ខាងក្រោម «តើ CORS មានន័យដូចម្តេចក្នុងការអភិវឌ្ឍគេហទំព័រ?»។
- **បង្កើតកូដ**. អ្នកអាចប្រើ prompt ដើម្បីបង្កើតកូដ ឧទាហរណ៍ បង្កើតកន្សោមធម្មតាដែលប្រើសម្រាប់ផ្ទៀងផ្ទាត់អ៊ីមែល ឬក៏បង្កើតកម្មវិធីទាំងមូល ដូចជាកម្មវិធីគេហទំព័រមួយ។

## ករណីប្រើប្រាស់ជាក់ស្តែងជាងមុន៖ កម្មវិធីបង្កើតរូបមន្តម្ហូប

ស្រមៃថាអ្នកមានគ្រឿងផ្សំនៅផ្ទះ ហើយចង់ចម្អិនម្ហូបមួយមុខ។ ដើម្បីធ្វើដូច្នេះ អ្នកត្រូវការរូបមន្ត។ វិធីមួយដើម្បីស្វែងរករូបមន្តគឺប្រើម៉ាស៊ីនស្វែងរក ឬអ្នកអាចប្រើ LLM ដើម្បីធ្វើដូច្នោះ។

អ្នកអាចសរសេរ prompt ដូចនេះ៖

> «បង្ហាញរូបមន្ត 5 មុខសម្រាប់ម្ហូបដែលមានគ្រឿងផ្សំដូចខាងក្រោម៖ សាច់មាន់ ដំឡូង និងការ៉ុត។ សូមរាយគ្រឿងផ្សំទាំងអស់ដែលប្រើក្នុងរូបមន្តនីមួយៗ»

ដោយប្រើ prompt ខាងលើ អ្នកអាចទទួលបានចម្លើយប្រហាក់ប្រហែលដូចនេះ៖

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

លទ្ធផលនេះល្អណាស់ ខ្ញុំដឹងហើយថាត្រូវចម្អិនម្ហូបអ្វី។ នៅចំណុចនេះ អ្វីដែលអាចជាការកែលម្អមានប្រយោជន៍គឺ៖

- ដកគ្រឿងផ្សំដែលខ្ញុំមិនចូលចិត្ត ឬមានប្រតិកម្មអាលែកស៊ីចេញ។
- បង្កើតបញ្ជីទិញឥវ៉ាន់ ក្នុងករណីដែលខ្ញុំមិនមានគ្រឿងផ្សំទាំងអស់នៅផ្ទះ។

សម្រាប់ករណីខាងលើ សូមបន្ថែម prompt មួយទៀត៖

> «សូមដករូបមន្តដែលមានខ្ទឹមសចេញ ព្រោះខ្ញុំមានប្រតិកម្មអាលែកស៊ី ហើយជំនួសវាដោយអ្វីផ្សេង។ សូមបង្កើតបញ្ជីទិញឥវ៉ាន់សម្រាប់រូបមន្តទាំងនោះផង ដោយគិតថាខ្ញុំមានសាច់មាន់ ដំឡូង និងការ៉ុតនៅផ្ទះរួចហើយ»

ឥឡូវអ្នកមានលទ្ធផលថ្មីមួយ គឺ៖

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

នោះគឺជារូបមន្តទាំងប្រាំរបស់អ្នក ដែលមិនមានខ្ទឹមស ហើយអ្នកក៏មានបញ្ជីទិញឥវ៉ាន់ដោយគិតពីអ្វីដែលអ្នកមាននៅផ្ទះរួចហើយដែរ។

## លំហាត់៖ បង្កើតកម្មវិធីបង្កើតរូបមន្តម្ហូប

ឥឡូវយើងបានសាកល្បងសេណារីយ៉ូមួយហើយ សូមសរសេរកូដឱ្យស្របតាមសេណារីយ៉ូដែលបានបង្ហាញ។ ដើម្បីធ្វើដូច្នេះ សូមអនុវត្តតាមជំហានទាំងនេះ៖

1. ប្រើឯកសារ _app.py_ ដែលមានស្រាប់ជាចំណុចចាប់ផ្តើម
1. ស្វែងរកអថេរ `prompt` ហើយប្តូរកូដរបស់វាទៅជាកូដខាងក្រោម៖

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   ប្រសិនបើអ្នកដំណើរការកូដឥឡូវនេះ អ្នកគួរតែឃើញលទ្ធផលប្រហាក់ប្រហែលដូចនេះ៖

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ចំណាំ៖ LLM របស់អ្នកមិនកំណត់លទ្ធផលជាក់លាក់ទេ ដូច្នេះអ្នកអាចទទួលបានលទ្ធផលខុសៗគ្នារាល់ពេលដែលដំណើរការកម្មវិធី។

   ល្អណាស់ សូមមើលរបៀបកែលម្អវា។ ដើម្បីកែលម្អ យើងចង់ធានាថាកូដមានភាពបត់បែន ដូច្នេះគ្រឿងផ្សំ និងចំនួនរូបមន្តអាចកែប្រែបាន។

1. សូមកែប្រែកូដតាមរបៀបដូចខាងក្រោម៖

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   បើសាកល្បងដំណើរការកូដ វាអាចមើលទៅដូចនេះ៖

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### កែលម្អដោយបន្ថែមតម្រង និងបញ្ជីទិញឥវ៉ាន់

ឥឡូវយើងមានកម្មវិធីដែលដំណើរការបាន ហើយអាចបង្កើតរូបមន្តបាន។ វាមានភាពបត់បែន ដោយសារពឹងផ្អែកលើការបញ្ចូលរបស់អ្នកប្រើ ទាំងចំនួនរូបមន្ត និងគ្រឿងផ្សំដែលប្រើ។

ដើម្បីកែលម្អបន្ថែម យើងចង់បន្ថែមចំណុចដូចខាងក្រោម៖

- **ត្រងគ្រឿងផ្សំចេញ**. យើងចង់អាចត្រងគ្រឿងផ្សំដែលយើងមិនចូលចិត្ត ឬមានប្រតិកម្មអាលែកស៊ីចេញបាន។ ដើម្បីធ្វើការផ្លាស់ប្តូរនេះ យើងអាចកែសម្រួល prompt ដែលមានស្រាប់ ហើយបន្ថែមលក្ខខណ្ឌតម្រងនៅចុងបញ្ចប់ដូចនេះ៖

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  ខាងលើ យើងបន្ថែម `{filter}` ទៅចុងបញ្ចប់នៃ prompt ហើយក៏ទទួលយកតម្លៃតម្រងពីអ្នកប្រើផងដែរ។

  ឧទាហរណ៍នៃការបញ្ចូលនៅពេលដំណើរការកម្មវិធី អាចមើលទៅដូចនេះ៖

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

  ដូចដែលអ្នកឃើញ រូបមន្តណាដែលមានទឹកដោះគោត្រូវបានត្រងចេញ។ ប៉ុន្តែ ប្រសិនបើអ្នកមិនអាចទទួលទាន lactose បាន អ្នកប្រហែលជាចង់ត្រងរូបមន្តដែលមានឈីសចេញផងដែរ ដូច្នេះត្រូវបញ្ជាក់ឱ្យច្បាស់។

- **បង្កើតបញ្ជីទិញឥវ៉ាន់**. យើងចង់បង្កើតបញ្ជីទិញឥវ៉ាន់ ដោយគិតពីអ្វីដែលយើងមាននៅផ្ទះរួចហើយ។

  សម្រាប់មុខងារនេះ យើងអាចព្យាយាមដោះស្រាយគ្រប់យ៉ាងក្នុង prompt តែមួយ ឬបែងចែកវាជា prompt ពីរ។ សូមសាកល្បងវិធីក្រោយ។ នៅទីនេះ យើងស្នើឱ្យបន្ថែម prompt មួយទៀត ប៉ុន្តែដើម្បីឱ្យវាដំណើរការ យើងត្រូវបន្ថែមលទ្ធផលពី prompt ដំបូងជាបរិបទសម្រាប់ prompt បន្ទាប់។

  ស្វែងរកផ្នែកក្នុងកូដដែលបោះពុម្ពលទ្ធផលពី prompt ដំបូង ហើយបន្ថែមកូដខាងក្រោម៖

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  សូមចំណាំដូចខាងក្រោម៖

  1. យើងកំពុងបង្កើតប្រអប់បញ្ចូលថ្មី ដោយបន្ថែមលទ្ធផលពីប្រអប់បញ្ចូលដំបូងទៅក្នុងប្រអប់បញ្ចូលថ្មី៖

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. យើងបង្កើតសំណើថ្មី ប៉ុន្តែក៏គិតពីចំនួនថូខឹនដែលយើងបានស្នើនៅក្នុងប្រអប់បញ្ចូលដំបូងផងដែរ ដូច្នេះលើកនេះយើងនិយាយថា `max_output_tokens` គឺ 1200។

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     យកកូដនេះមកសាកល្បង ឥឡូវនេះយើងទទួលបានលទ្ធផលដូចខាងក្រោម៖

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

អ្វីដែលយើងមានរហូតមកដល់ពេលនេះ គឺជាកូដដែលដំណើរការ ប៉ុន្តែមានការកែតម្រូវមួយចំនួនដែលយើងគួរធ្វើ ដើម្បីកែលម្អអ្វីៗបន្ថែមទៀត។ អ្វីខ្លះដែលយើងគួរធ្វើមាន៖

- **បំបែកព័ត៌មានសម្ងាត់ចេញពីកូដ**, ដូចជា API key។ ព័ត៌មានសម្ងាត់មិនគួរដាក់នៅក្នុងកូដទេ ហើយគួររក្សាទុកនៅកន្លែងដែលមានសុវត្ថិភាព។ ដើម្បីបំបែកព័ត៌មានសម្ងាត់ចេញពីកូដ យើងអាចប្រើអថេរបរិស្ថាន និងបណ្ណាល័យដូចជា `python-dotenv` ដើម្បីផ្ទុកព័ត៌មានទាំងនោះពីឯកសារ។ ខាងក្រោមនេះជារបៀបដែលវានឹងមើលទៅក្នុងកូដ៖

  1. បង្កើតឯកសារ `.env` ដែលមានខ្លឹមសារដូចខាងក្រោម៖

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > ចំណាំ៖ សម្រាប់ Azure OpenAI នៅក្នុង Microsoft Foundry អ្នកត្រូវកំណត់អថេរបរិស្ថានខាងក្រោមជំនួសវិញ៖

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     ក្នុងកូដ អ្នកអាចផ្ទុកអថេរបរិស្ថានដូចនេះ៖

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **ចំណុចខ្លះៗអំពីប្រវែងថូខឹន**. យើងគួរគិតថាតើត្រូវការថូខឹនប៉ុន្មាន ដើម្បីបង្កើតអត្ថបទដែលយើងចង់បាន។ ថូខឹនមានតម្លៃ ដូច្នេះនៅពេលអាចធ្វើបាន យើងគួរព្យាយាមប្រើថូខឹនឱ្យសន្សំសំចៃ។ ឧទាហរណ៍ តើយើងអាចសរសេរប្រអប់បញ្ចូលឡើងវិញ ដើម្បីប្រើថូខឹនតិចជាងនេះបានទេ?

  ដើម្បីផ្លាស់ប្តូរចំនួនថូខឹនដែលប្រើ អ្នកអាចប្រើ `max_output_tokens` ប៉ារ៉ាម៉ែត្រ។ ឧទាហរណ៍ ប្រសិនបើអ្នកចង់ប្រើ 100 ថូខឹន អ្នកអាចធ្វើដូចនេះ៖

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **សាកល្បងជាមួយសីតុណ្ហភាព**. យើងមិនទាន់បាននិយាយអំពីសីតុណ្ហភាពទេ ប៉ុន្តែវាជាបរិបទសំខាន់មួយដែលប៉ះពាល់ដល់របៀបដំណើរការរបស់កម្មវិធីយើង។ តម្លៃសីតុណ្ហភាពកាន់តែខ្ពស់ លទ្ធផលនឹងកាន់តែចៃដន្យ។ ផ្ទុយទៅវិញ តម្លៃសីតុណ្ហភាពកាន់តែទាប លទ្ធផលនឹងកាន់តែអាចព្យាករណ៍បាន។ សូមពិចារណាថាតើអ្នកចង់ឱ្យលទ្ធផលមានភាពប្រែប្រួលឬអត់។

  ដើម្បីកែប្រែសីតុណ្ហភាព អ្នកអាចប្រើ `temperature` ប៉ារ៉ាម៉ែត្រ។ ឧទាហរណ៍ ប្រសិនបើអ្នកចង់ប្រើសីតុណ្ហភាព 0.5 អ្នកអាចធ្វើដូចនេះ៖

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > ចំណាំ៖ កាន់តែខិតជិត 1.0 លទ្ធផលនឹងកាន់តែមានភាពប្រែប្រួល។

- **ការយកសំណាកអាស្រ័យលើម៉ូដែល និងការកំណត់ការវែកញែក**. ឧទាហរណ៍ទាំងនេះប្រើ `gpt-6-luna` ដោយបិទការវែកញែក។ សៀវភៅកត់ត្រា `githubmodels-*` temperature និងគំរូ JavaScript ប្រើ Chat Completions ដូច្នេះពួកវាកំណត់ `reasoning_effort="none"` និង `max_completion_tokens` ជំនួសវិញ។ សូមរក្សាការកំណត់នោះ នៅពេលប្រៀបធៀបសីតុណ្ហភាព។ គំរូចាស់ៗ `gpt-5-mini` មិនគាំទ្រការគ្រប់គ្រងការយកសំណាកទាំងនេះទេ ហើយជម្រើស Llama ដែលធ្លាប់បង្ហោះពីមុននឹងត្រូវបញ្ឈប់ មុនថ្ងៃកំណត់ពិនិត្យរបស់យើង។ សម្រាប់ម៉ូដែលដែលដំណើរការដោយបើកការវែកញែក សូមប្រើ៖
  - **វិស្វកម្មប្រអប់បញ្ចូល** - ការណែនាំច្បាស់លាស់ ឧទាហរណ៍ និងទម្រង់លទ្ធផលមានរចនាសម្ព័ន្ធ (មេរៀន [04 - វិស្វកម្មប្រអប់បញ្ចូល](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) ជំនួសការងារដែលប៊ូតុងកំណត់ការយកសំណាកធ្លាប់ធ្វើ។
  - **ការគ្រប់គ្រងការវែកញែក** - ប៉ារ៉ាម៉ែត្រដូចជា reasoning effort និង/verbosity ជាការសម្របសម្រួលរវាងជម្រៅនៃការវែកញែក និងពេលវេលាពន្យារពេល ព្រមទាំងថ្លៃដើម។

  ពិនិត្យមើល [ការណែនាំអំពីប៉ារ៉ាម៉ែត្រ GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) និង [ការគាំទ្រការវែកញែករបស់ Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) មុនពេលប្តូរម៉ូដែល។ ម៉ូដែលដែលអាចវែកញែកបាន មិនមែនមានន័យថាវាទទួលយកការគ្រប់គ្រងការយកសំណាកដោយស្វ័យប្រវត្តិនោះទេ។ កម្រិតថូខឹនតូចមួយក៏រួមបញ្ចូលថូខឹនសម្រាប់ការវែកញែកផងដែរ ដូច្នេះលំហាត់ខ្លីៗទាំងនេះបិទការវែកញែក ដើម្បីទុកកន្លែងសម្រាប់លទ្ធផលដែលមើលឃើញ។

## កិច្ចការអនុវត្ត

សម្រាប់កិច្ចការអនុវត្តនេះ អ្នកអាចជ្រើសរើសអ្វីដែលត្រូវបង្កើត។

នេះជាគំនិតមួយចំនួន៖

- កែសម្រួលកម្មវិធីបង្កើតរូបមន្ត ដើម្បីកែលម្អវាបន្ថែមទៀត។ សាកល្បងតម្លៃសីតុណ្ហភាព និងប្រអប់បញ្ចូលផ្សេងៗ ដើម្បីមើលថាអ្នកអាចបង្កើតអ្វីបានខ្លះ។
- បង្កើត «មិត្តជួយរៀន»។ កម្មវិធីនេះគួរតែអាចឆ្លើយសំណួរអំពីប្រធានបទណាមួយ ឧទាហរណ៍ Python។ អ្នកអាចប្រើប្រអប់បញ្ចូលដូចជា «តើប្រធានបទណាមួយក្នុង Python ជាអ្វី?» ឬប្រអប់បញ្ចូលដែលនិយាយថា បង្ហាញកូដសម្រាប់ប្រធានបទណាមួយ។ល។
- បូតប្រវត្តិសាស្ត្រ៖ ធ្វើឱ្យប្រវត្តិសាស្ត្ររស់រវើក ដោយណែនាំបូតឱ្យដើរតួជាបុគ្គលប្រវត្តិសាស្ត្រណាមួយ ហើយសួរវាអំពីជីវិត និងសម័យកាលរបស់បុគ្គលនោះ។

## ដំណោះស្រាយ

### មិត្តជួយរៀន

ខាងក្រោមនេះជាប្រអប់បញ្ចូលចាប់ផ្តើមមួយ សាកល្បងប្រើវា ហើយកែសម្រួលតាមចំណង់ចំណូលចិត្តរបស់អ្នក។

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### បូតប្រវត្តិសាស្ត្រ

នេះជាប្រអប់បញ្ចូលមួយចំនួនដែលអ្នកអាចប្រើ៖

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## ពិនិត្យចំណេះដឹង

តើគោលគំនិតសីតុណ្ហភាពមានមុខងារអ្វី?

1. វាគ្រប់គ្រងកម្រិតភាពចៃដន្យនៃលទ្ធផល។
1. វាគ្រប់គ្រងទំហំចម្លើយ។
1. វាគ្រប់គ្រងចំនួនថូខឹនដែលប្រើ។

## 🚀 ការប្រកួតប្រជែង

នៅពេលធ្វើកិច្ចការអនុវត្ត សូមសាកល្បងប្តូរសីតុណ្ហភាព ដោយកំណត់វាទៅជា 0, 0.5 និង 1។ សូមចងចាំថា 0 មានភាពប្រែប្រួលតិចបំផុត ហើយ 1 មានភាពប្រែប្រួលច្រើនបំផុត។ តើតម្លៃមួយណាដំណើរការល្អបំផុតសម្រាប់កម្មវិធីរបស់អ្នក?

## ធ្វើបានល្អណាស់! បន្តការសិក្សារបស់អ្នក

បន្ទាប់ពីបញ្ចប់មេរៀននេះ សូមមើល [បណ្ដុំមេរៀនសិក្សា Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) របស់យើង ដើម្បីបន្តពង្រឹងចំណេះដឹង Generative AI របស់អ្នក!

សូមចូលទៅកាន់មេរៀនទី 7 ដែលយើងនឹងមើលពីរបៀប [បង្កើតកម្មវិធីជជែក](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->