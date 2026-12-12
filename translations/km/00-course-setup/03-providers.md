# ការជ្រើសរើស និងកំណត់រចនាសម្ព័ន្ធអ្នកផ្តល់សេវា LLM 🔑

កិច្ចការ **អាច** ត្រូវបានដំឡើងឱ្យដំណើរការជាមួយការដាក់ឱ្យប្រើប្រាស់ Large Language Model មួយ ឬច្រើនផងដែរ (LLM) តាមរយៈអ្នកផ្តល់សេវាដែលគាំទ្រ ដូចជា OpenAI, Azure ឬ Hugging Face។ សេវាទាំងនេះផ្តល់ _ចំណុចបញ្ចប់ដែលបង្ហោះលើម៉ាស៊ីនមេ_ (API) ដែលយើងអាចចូលប្រើតាមកម្មវិធីដោយប្រើព័ត៌មានសម្ងាត់ត្រឹមត្រូវ (សោ API ឬថូខិន)។ ក្នុងវគ្គសិក្សានេះ យើងនឹងពិភាក្សាអំពីអ្នកផ្តល់សេវាទាំងនេះ៖

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) ដែលមានម៉ូដែលចម្រុះ រួមទាំងស៊េរី GPT ស្នូល។
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) សម្រាប់ម៉ូដែល OpenAI ដែលផ្តោតលើការត្រៀមខ្លួនប្រើក្នុងសហគ្រាស
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) សម្រាប់ម៉ូដែលពី OpenAI, Meta, Mistral, Cohere, Microsoft និងផ្សេងៗទៀត ដោយប្រើការផ្ទៀងផ្ទាត់ Microsoft Entra ID ឬសោ API របស់ធនធាន តាមអ្វីដែលចំណុចបញ្ចប់គាំទ្រ
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) សម្រាប់ម៉ូដែលប្រភពបើកចំហ និងម៉ាស៊ីនមេ inference
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ឬ [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ប្រសិនបើអ្នកចង់ដំណើរការម៉ូដែលទាំងស្រុងក្រៅបណ្ដាញនៅលើឧបករណ៍ផ្ទាល់ខ្លួន ដោយមិនចាំបាច់ជាវសេវាពពក

**អ្នកនឹងត្រូវប្រើគណនីផ្ទាល់ខ្លួនរបស់អ្នកសម្រាប់លំហាត់ទាំងនេះ**. កិច្ចការជាជម្រើស ដូច្នេះអ្នកអាចជ្រើសរើសដំឡើងអ្នកផ្តល់សេវាមួយ ទាំងអស់ ឬមិនដំឡើងសោះ ដោយផ្អែកលើចំណាប់អារម្មណ៍របស់អ្នក។ ខាងក្រោមជាការណែនាំខ្លះៗសម្រាប់ចុះឈ្មោះ៖

| ការចុះឈ្មោះ | តម្លៃ | សោ API | កន្លែងសាកល្បង | មតិយោបល់ |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [តម្លៃ](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [ផ្អែកលើគម្រោង](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [មិនចាំបាច់សរសេរកូដ ប្រើតាមគេហទំព័រ](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | មានម៉ូដែលច្រើន |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [តម្លៃ](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [ការណែនាំរហ័សសម្រាប់ SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [ការណែនាំរហ័សសម្រាប់ Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [ត្រូវដាក់ពាក្យសុំជាមុន ដើម្បីទទួលបានសិទ្ធិចូលប្រើ](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [តម្លៃ](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [ការដំឡើងគម្រោង](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [កន្លែងសាកល្បង Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | ត្រូវការការជាវ Azure; សូមពិនិត្យមើលម៉ូដែល/ថ្លៃប្រើប្រាស់ឧបករណ៍ សិទ្ធិទទួលការសាកល្បង និងកូតា |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [តម្លៃ](https://huggingface.co/pricing) | [ថូខិនចូលប្រើ](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat មានម៉ូដែលកំណត់](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | ឥតគិតថ្លៃ (ដំណើរការលើឧបករណ៍របស់អ្នក) | មិនត្រូវការទេ | [CLI ក្នុងតំបន់/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | ដំណើរការក្រៅបណ្ដាញទាំងស្រុង មានចំណុចបញ្ចប់ដែលឆបគ្នាជាមួយ OpenAI |
| | | | | |

អនុវត្តតាមការណែនាំខាងក្រោម ដើម្បី _កំណត់រចនាសម្ព័ន្ធ_ ឃ្លាំងកូដនេះឱ្យប្រើជាមួយអ្នកផ្តល់សេវាផ្សេងៗ។ កិច្ចការដែលត្រូវការអ្នកផ្តល់សេវាជាក់លាក់ នឹងមានស្លាកមួយក្នុងចំណោមស្លាកទាំងនេះនៅក្នុងឈ្មោះឯកសារ៖

- `aoai` - ត្រូវការ Azure OpenAI endpoint និង key
- `oai` - ត្រូវការ OpenAI endpoint និង key
- `hf` - ត្រូវការ Hugging Face token
- `githubmodels` - បុព្វបទឈ្មោះឯកសារចាស់; ឧទាហរណ៍ដែលបានផ្ទេរទាំងនេះត្រូវការ Microsoft Foundry Models endpoint និង key

អ្នកអាចកំណត់រចនាសម្ព័ន្ធអ្នកផ្តល់សេវាមួយ គ្មានសោះ ឬទាំងអស់។ កិច្ចការដែលពាក់ព័ន្ធនឹងបង្ហាញកំហុស ប្រសិនបើខ្វះព័ត៌មានសម្ងាត់។

## បង្កើត `.env` ឯកសារ

យើងសន្មតថា អ្នកបានអានការណែនាំខាងលើរួចហើយ បានចុះឈ្មោះជាមួយអ្នកផ្តល់សេវាដែលពាក់ព័ន្ធ និងទទួលបានព័ត៌មានសម្ងាត់សម្រាប់ផ្ទៀងផ្ទាត់ដែលត្រូវការ (API_KEY ឬថូខិន)។ ចំពោះ Azure OpenAI យើងសន្មតថា អ្នកក៏មានការដាក់ឱ្យប្រើប្រាស់ Azure OpenAI Service ដែលត្រឹមត្រូវផងដែរ (ចំណុចបញ្ចប់) ដែលមានយ៉ាងហោចណាស់ម៉ូដែល GPT មួយត្រូវបានដាក់ឱ្យប្រើប្រាស់សម្រាប់ការបំពេញការជជែក។

ជំហានបន្ទាប់ គឺកំណត់រចនាសម្ព័ន្ធ **អថេរបរិស្ថានក្នុងម៉ាស៊ីនរបស់អ្នក** ដូចខាងក្រោម៖

1. ស្វែងរកនៅក្នុងថតឫសនូវ `.env.copy` ឯកសារដែលគួរតែមានខ្លឹមសារដូចនេះ៖

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. ចម្លងឯកសារនោះទៅជា `.env` ដោយប្រើពាក្យបញ្ជាខាងក្រោម។ ឯកសារនេះត្រូវបាន _ដាក់ក្នុង gitignore_, ដើម្បីរក្សាព័ត៌មានសម្ងាត់ឱ្យមានសុវត្ថិភាព។

   ```bash
   cp .env.copy .env
   ```

3. បំពេញតម្លៃ (ដោយជំនួសអក្សរជំនួសនៅផ្នែកខាងស្តាំនៃ `=`) ដូចដែលបានពណ៌នាក្នុងផ្នែកបន្ទាប់។

4. (ជម្រើស) ប្រសិនបើអ្នកប្រើ GitHub Codespaces អ្នកអាចរក្សាទុកអថេរបរិស្ថានជា _secrets របស់ Codespaces_ ដែលភ្ជាប់ជាមួយឃ្លាំងកូដនេះ។ ក្នុងករណីនោះ អ្នកមិនចាំបាច់ដំឡើងឯកសារ .env ក្នុងម៉ាស៊ីនរបស់អ្នកទេ។ **ទោះយ៉ាងណា សូមចំណាំថាជម្រើសនេះដំណើរការតែពេលអ្នកប្រើ GitHub Codespaces ប៉ុណ្ណោះ.** អ្នកនៅតែត្រូវដំឡើងឯកសារ .env ប្រសិនបើអ្នកប្រើ Docker Desktop។

## បំពេញ `.env` ឯកសារ

សូមពិនិត្យឈ្មោះអថេរយ៉ាងរហ័ស ដើម្បីយល់ពីអ្វីដែលវាតំណាងឱ្យ៖

| អថេរ  | ការពិពណ៌នា  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | នេះគឺជាថូខិនចូលប្រើរបស់អ្នកប្រើ ដែលអ្នកបានដំឡើងក្នុងប្រវត្តិរូបរបស់អ្នក |
| OPENAI_API_KEY | នេះគឺជាសោផ្ទៀងផ្ទាត់សម្រាប់ប្រើសេវាកម្ម ចំពោះចំណុចបញ្ចប់ OpenAI ដែលមិនមែនជា Azure |
| AZURE_OPENAI_API_KEY | នេះគឺជាសោផ្ទៀងផ្ទាត់សម្រាប់ប្រើសេវាកម្មនោះ |
| AZURE_OPENAI_ENDPOINT | នេះគឺជាចំណុចបញ្ចប់ដែលបានដាក់ឱ្យប្រើប្រាស់សម្រាប់ធនធាន Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | នេះគឺជា _ការបង្កើតអត្ថបទ_ ចំណុចបញ្ចប់នៃការដាក់ឱ្យប្រើប្រាស់ម៉ូដែល |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | នេះគឺជា _ការបង្កើត embeddings អត្ថបទ_ ចំណុចបញ្ចប់នៃការដាក់ឱ្យប្រើប្រាស់ម៉ូដែល |
| AZURE_INFERENCE_ENDPOINT | នេះគឺជាចំណុចបញ្ចប់គោលរបស់ធនធាន Microsoft Foundry របស់អ្នក (ឧទាហរណ៍ `https://<resource-name>.services.ai.azure.com`), ប្រើសម្រាប់ Microsoft Foundry Models។ ឧទាហរណ៍បន្ថែម `/openai/v1/` នៅខាងចុងវា |
| AZURE_INFERENCE_CREDENTIAL | នេះគឺជាសោ API សម្រាប់គម្រោង Microsoft Foundry របស់អ្នក |
| | |

ចំណាំ៖ អថេរ Azure OpenAI ពីរចុងក្រោយបង្ហាញពីម៉ូដែលលំនាំដើមសម្រាប់ការបំពេញការជជែក (ការបង្កើតអត្ថបទ) និងការស្វែងរកវ៉ិចទ័រ (embeddings) រៀងៗគ្នា។ ការណែនាំសម្រាប់កំណត់ពួកវានឹងមានក្នុងកិច្ចការដែលពាក់ព័ន្ធ។

## កំណត់រចនាសម្ព័ន្ធ Azure OpenAI៖ តាម Portal

> **ចំណាំ:** Azure OpenAI Service ឥឡូវជាផ្នែកមួយនៃ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)។ ធនធាន និងការដាក់ឱ្យប្រើប្រាស់ម៉ូដែលនៅតែបង្ហាញក្នុង Azure Portal ប៉ុន្តែការគ្រប់គ្រងម៉ូដែលប្រចាំថ្ងៃ (ការដាក់ឱ្យប្រើប្រាស់ម៉ូដែល កន្លែងសាកល្បង និងការត្រួតពិនិត្យ) ឥឡូវធ្វើឡើងក្នុង Foundry portal ជំនួសឱ្យ "Azure OpenAI Studio" ដាច់ដោយឡែកពីមុន។

តម្លៃ Azure OpenAI endpoint និង key អាចរកបាននៅក្នុង [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) ដូច្នេះយើងចាប់ផ្តើមនៅទីនោះ។

1. ចូលទៅកាន់ [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. ចុច **Keys and Endpoint** នៅក្នុងរបារចំហៀង (ម៉ឺនុយនៅខាងឆ្វេង).
1. ចុច **Show Keys** - អ្នកគួរតែឃើញ KEY 1, KEY 2 និង Endpoint។
1. ប្រើតម្លៃ KEY 1 សម្រាប់ AZURE_OPENAI_API_KEY
1. ប្រើតម្លៃ Endpoint សម្រាប់ AZURE_OPENAI_ENDPOINT

បន្ទាប់មក យើងត្រូវការចំណុចបញ្ចប់សម្រាប់ម៉ូដែលជាក់លាក់ដែលយើងបានដាក់ឱ្យប្រើប្រាស់។

1. ចុច **Model deployments** នៅក្នុងរបារចំហៀង (ម៉ឺនុយខាងឆ្វេង) សម្រាប់ធនធាន Azure OpenAI។
1. នៅទំព័រគោលដៅ ចុច **Go to Microsoft Foundry portal** (ឬ **Manage Deployments**, អាស្រ័យលើប្រភេទធនធានរបស់អ្នក)

វានឹងនាំអ្នកទៅកាន់ Microsoft Foundry portal ដែលយើងនឹងរកឃើញតម្លៃផ្សេងទៀត ដូចបានពណ៌នាខាងក្រោម។

## កំណត់រចនាសម្ព័ន្ធ Azure OpenAI៖ តាម Microsoft Foundry portal

1. ចូលទៅកាន់ [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **ពីធនធានរបស់អ្នក** ដូចបានពណ៌នាខាងលើ។
1. ចុចផ្ទាំង **Deployments** ផ្ទាំង (របារចំហៀង ខាងឆ្វេង) ដើម្បីមើលម៉ូដែលដែលបានដាក់ឱ្យប្រើប្រាស់បច្ចុប្បន្ន។
1. ប្រសិនបើម៉ូដែលដែលអ្នកចង់បានមិនទាន់បានដាក់ឱ្យប្រើប្រាស់ សូមប្រើ **Deploy model** ដើម្បីដាក់ឱ្យប្រើប្រាស់ពី [កាតាឡុកម៉ូដែល](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. អ្នកនឹងត្រូវការ _ម៉ូដែលបង្កើតអត្ថបទ_ យើងសូមណែនាំ៖ **gpt-5-mini**
1. អ្នកនឹងត្រូវការ _ម៉ូដែលបង្កើត embedding អត្ថបទ_ យើងសូមណែនាំ **text-embedding-3-small**

ឥឡូវធ្វើបច្ចុប្បន្នភាពអថេរបរិស្ថាន ដើម្បីឱ្យត្រូវនឹង _ឈ្មោះការដាក់ឱ្យប្រើប្រាស់_ ដែលបានប្រើ។ ជាទូទៅ វានឹងដូចគ្នានឹងឈ្មោះម៉ូដែល លុះត្រាតែអ្នកបានប្តូរវាដោយផ្ទាល់។ ដូច្នេះ ឧទាហរណ៍ អ្នកអាចមាន៖

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**កុំភ្លេចរក្សាទុកឯកសារ .env នៅពេលរួចរាល់**. ឥឡូវអ្នកអាចបិទឯកសារ ហើយត្រឡប់ទៅការណែនាំអំពីការដំណើរការ notebook។

## កំណត់រចនាសម្ព័ន្ធ OpenAI៖ តាមប្រវត្តិរូប

អ្នកអាចរកឃើញសោ API របស់ OpenAI នៅក្នុង [គណនី OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)របស់អ្នក។ ប្រសិនបើអ្នកមិនទាន់មានទេ អ្នកអាចចុះឈ្មោះគណនី និងបង្កើតសោ API មួយ។ នៅពេលមានសោហើយ អ្នកអាចប្រើវាបំពេញ `OPENAI_API_KEY` អថេរ ក្នុង `.env` ឯកសារ។

## កំណត់រចនាសម្ព័ន្ធ Hugging Face៖ តាមប្រវត្តិរូប

អ្នកអាចរកឃើញថូខិន Hugging Face របស់អ្នកនៅក្នុងប្រវត្តិរូប ក្រោមផ្នែក [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)។ កុំបង្ហោះ ឬចែករំលែកវាជាសាធារណៈ។ ផ្ទុយទៅវិញ បង្កើតថូខិនថ្មីសម្រាប់ការប្រើប្រាស់ក្នុងគម្រោងនេះ ហើយចម្លងវាទៅក្នុង `.env` ឯកសារ ក្រោម `HUGGING_FACE_API_KEY` អថេរ។ _ចំណាំ:_ តាមបច្ចេកទេស វាមិនមែនជាសោ API ទេ ប៉ុន្តែប្រើសម្រាប់ការផ្ទៀងផ្ទាត់ ដូច្នេះយើងរក្សាទម្លាប់ដាក់ឈ្មោះនេះឱ្យមានភាពស្របគ្នា។

## កំណត់រចនាសម្ព័ន្ធ Microsoft Foundry Models៖ តាម Portal

> **ចំណាំ:** Microsoft Foundry Models ផ្តល់កាតាឡុកម៉ូដែលពីអ្នកផ្តល់សេវាច្រើន។ ការប្រើប្រាស់មិនចាំបាច់ឥតគិតថ្លៃទេ៖ សូមពិនិត្យការគិតថ្លៃតាមការជាវ តម្លៃម៉ូដែល និងកូតា។ ឧទាហរណ៍ក្នុងវគ្គសិក្សាដែលមានស្រាប់ប្រើ OpenAI SDK ស្តង់ដារ តាមរយៈ `/openai/v1/` ចំណុចបញ្ចប់របស់ធនធាន។

1. ចូលទៅកាន់ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ហើយបង្កើត (ឬបើក) គម្រោង Foundry មួយ។
1. រកមើលក្នុង [កាតាឡុកម៉ូដែល](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ហើយដាក់ម៉ូដែលមួយឱ្យប្រើប្រាស់ ឧទាហរណ៍ `gpt-5-mini`.
1. នៅលើទំព័រ **Overview** របស់គម្រោង ចម្លង **ចំណុចបញ្ចប់** និង **សោ API**.
1. ប្រើតម្លៃសោសម្រាប់ `AZURE_INFERENCE_CREDENTIAL` និង URL គោលរបស់ធនធានសម្រាប់ `AZURE_INFERENCE_ENDPOINT` ក្នុង `.env` ឯកសាររបស់អ្នក - គ្រាន់តែ `https://<resource-name>.services.ai.azure.com`ប៉ុណ្ណោះ ដោយគ្មាន `/models` ឬ `/api/projects/...` នៅខាងចុង។ ឧទាហរណ៍បន្ថែម `/openai/v1/` នៅខាងចុងវា ហើយប្រើ `openai` SDK ដូច្នេះចំណុចបញ្ចប់ដដែលអាចប្រើបានជាមួយម៉ូដែល OpenAI (ឧទាហរណ៍ `gpt-5-mini`) និងម៉ូដែលផ្សេងទៀតក្នុងកាតាឡុក (ឧទាហរណ៍ `Llama-3.3-70B-Instruct`).

### មេរៀនទី 17៖ ការដំឡើង agent ដោយមិនប្រើសោ

[មេរៀនទី 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ប្រើ **ចំណុចបញ្ចប់របស់គម្រោង
មិនមែន URL គោលរបស់ធនធានខាងលើទេ។ វាត្រូវការ Python 3.12+**, ឬ .NET 8 (SDK
ការដាក់ឱ្យប្រើប្រាស់ម៉ូដែល និងអត្តសញ្ញាណ Entra ដែលមាន)តួនាទី **Foundry User** ជាតួនាទី
(ដែលពីមុនហៅថា **Azure AI User**) នៅក្នុង
វិសាលភាពសមស្រប។ ការបង្កើតការដាក់ឱ្យប្រើប្រាស់ធនធាន/ត្រូវការសិទ្ធិបន្ថែម។
អនុវត្តតាម [ការណែនាំរហ័សអំពីធនធាន Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

ដំណើរការ `az login`រួចជ្រើសរើសការជាវរបស់អ្នក បន្ទាប់មកចម្លងរបស់មេរៀនទី 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ទៅក្នុង `.env` នៅក្នុងថតមេរៀននោះ៖

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

ដំឡើង requirements ដែលបានកំណត់ជាក់លាក់សម្រាប់មេរៀន ជំនួសឱ្យការបន្ថែម Agent Framework ទៅក្នុងបរិស្ថានរួមរបស់វគ្គសិក្សា។ ឧទាហរណ៍ប្រើ
ក្នុង Python និង `AzureCliCredential` ក្នុង .NET។ សម្រាប់កម្មវិធីដែលបានដាក់ឱ្យប្រើប្រាស់ សូមកំណត់រចនាសម្ព័ន្ធអត្តសញ្ញាណដែលគ្រប់គ្រងដោយផ្ទាល់។ មិនត្រូវការសោ API របស់ម៉ូដែល ឬព័ត៌មានសម្ងាត់ GitHub ទេ។
`DefaultAzureCredential` អត្តសញ្ញាណ
ដោយផ្ទាល់។ មិនត្រូវការសោ API របស់ម៉ូដែល ឬព័ត៌មានសម្ងាត់ GitHub ទេ។

## ក្រៅបណ្ដាញ / អ្នកផ្តល់សេវាក្នុងម៉ាស៊ីន

ប្រសិនបើអ្នកមិនចង់ប្រើការជាវសេវាពពកទាល់តែសោះ អ្នកអាចដំណើរការម៉ូដែលបើកចំហដែលឆបគ្នាដោយផ្ទាល់លើឧបករណ៍របស់អ្នក៖

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - កម្មវិធីដំណើរការលើឧបករណ៍របស់ Microsoft។ វាជ្រើសរើសអ្នកផ្តល់សេវាប្រតិបត្តិដែលសមស្របបំផុតដោយស្វ័យប្រវត្តិ (NPU, GPU ឬ CPU) និងផ្តល់ចំណុចបញ្ចប់ដែលឆបគ្នាជាមួយ OpenAI ដូច្នេះអ្នកអាចប្រើកូដគំរូភាគច្រើនក្នុងវគ្គសិក្សានេះឡើងវិញ ដោយមានការផ្លាស់ប្តូរតិចតួច។ សូមមើល [ឯកសារ Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) ដើម្បីចាប់ផ្តើម ឬដំឡើងដោយប្រើ `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - ជម្រើសពេញនិយមមួយទៀតសម្រាប់ដំណើរការម៉ូដែលបើកចំហដូចជា Llama, Phi, Mistral និង Gemma ក្នុងម៉ាស៊ីន។

សូមមើល [មេរៀនទី 19៖ ការបង្កើតជាមួយ SLMs](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) សម្រាប់ឧទាហរណ៍អនុវត្តដោយប្រើជម្រើសទាំងពីរ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->