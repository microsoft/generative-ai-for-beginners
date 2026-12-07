# ការជ្រើសរើស និងកំណត់រចនាសម្ព័ន្ធអ្នកផ្តល់សេវា LLM 🔑

**អាច** កំណត់ Assignment ឱ្យដំណើរការជាមួយការដាក់ឱ្យប្រើប្រាស់ Large Language Model (LLM) មួយ ឬច្រើន តាមរយៈអ្នកផ្តល់សេវាដែលគាំទ្រ ដូចជា OpenAI, Azure ឬ Hugging Face។ សេវាទាំងនេះផ្តល់ _hosted endpoint_ (API) ដែលយើងអាចចូលប្រើតាមកម្មវិធី ដោយប្រើព័ត៌មានសម្ងាត់ត្រឹមត្រូវ (API key ឬ token)។ ក្នុងវគ្គសិក្សានេះ យើងនឹងពិភាក្សាអំពីអ្នកផ្តល់សេវាទាំងនេះ៖

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) ដែលមានម៉ូដែលជាច្រើន រួមទាំងស៊េរី GPT ស្នូល។
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) សម្រាប់ម៉ូដែល OpenAI ដោយផ្តោតលើការត្រៀមខ្លួនសម្រាប់សហគ្រាស
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) សម្រាប់ម៉ូដែលពី OpenAI, Meta, Mistral, Cohere, Microsoft និងច្រើនទៀត ដោយប្រើ Microsoft Entra ID ឬការផ្ទៀងផ្ទាត់ដោយ resource API key តាមការគាំទ្ររបស់ endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) សម្រាប់ម៉ូដែលប្រភពបើកចំហ និង inference server
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ឬ [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ប្រសិនបើអ្នកចង់ដំណើរការម៉ូដែលទាំងស្រុងដោយគ្មានអ៊ីនធឺណិតនៅលើឧបករណ៍ផ្ទាល់ខ្លួន ដោយមិនចាំបាច់មានការជាវសេវាពពក

**អ្នកត្រូវប្រើគណនីផ្ទាល់ខ្លួនរបស់អ្នកសម្រាប់លំហាត់ទាំងនេះ**។ Assignment គឺជាជម្រើស ដូច្នេះអ្នកអាចជ្រើសរើសរៀបចំអ្នកផ្តល់សេវាមួយ ទាំងអស់ ឬមិនរៀបចំសោះ ដោយផ្អែកលើចំណាប់អារម្មណ៍របស់អ្នក។ ការណែនាំខ្លះៗសម្រាប់ការចុះឈ្មោះ៖

| ការចុះឈ្មោះ | តម្លៃ | API Key | Playground | មតិយោបល់ |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [តម្លៃ](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [ផ្អែកលើគម្រោង](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [មិនចាំបាច់សរសេរកូដ, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | មានម៉ូដែលជាច្រើន |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [តម្លៃ](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [ការណែនាំរហ័សសម្រាប់ SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [ការណែនាំរហ័សសម្រាប់ Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [ត្រូវដាក់ពាក្យស្នើសុំការចូលប្រើជាមុន](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [តម្លៃ](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [ការរៀបចំគម្រោង](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | ត្រូវការការជាវ Azure; ពិនិត្យថ្លៃប្រើប្រាស់ម៉ូដែល/ឧបករណ៍ សិទ្ធិទទួលបានការសាកល្បង និងកូតា |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [តម្លៃ](https://huggingface.co/pricing) | [Access Tokens](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat មានម៉ូដែលកំណត់](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | ឥតគិតថ្លៃ (ដំណើរការលើឧបករណ៍របស់អ្នក) | មិនត្រូវការ | [Local CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | ដំណើរការទាំងស្រុងដោយគ្មានអ៊ីនធឺណិត និងមាន endpoint ដែលឆបគ្នាជាមួយ OpenAI |
| | | | | |

អនុវត្តតាមការណែនាំខាងក្រោម ដើម្បី _កំណត់រចនាសម្ព័ន្ធ_ ឃ្លាំងកូដនេះឱ្យប្រើជាមួយអ្នកផ្តល់សេវាផ្សេងៗ។ Assignment ដែលត្រូវការអ្នកផ្តល់សេវាជាក់លាក់ នឹងមានស្លាកមួយក្នុងចំណោមស្លាកទាំងនេះនៅក្នុងឈ្មោះឯកសារ៖

- `aoai` - ត្រូវការ Azure OpenAI endpoint និង key
- `oai` - ត្រូវការ OpenAI endpoint និង key
- `hf` - ត្រូវការ Hugging Face token
- `githubmodels` - បុព្វបទឈ្មោះឯកសារចាស់; គំរូដែលបានផ្ទេរទាំងនេះត្រូវការ Microsoft Foundry Models endpoint និង key

អ្នកអាចកំណត់រចនាសម្ព័ន្ធអ្នកផ្តល់សេវាមួយ មិនកំណត់ ឬកំណត់ទាំងអស់។ Assignment ដែលពាក់ព័ន្ធនឹងបង្ហាញកំហុស ប្រសិនបើបាត់ព័ត៌មានសម្ងាត់។

## បង្កើតឯកសារ `.env`

យើងសន្មតថាអ្នកបានអានការណែនាំខាងលើរួចហើយ និងបានចុះឈ្មោះជាមួយអ្នកផ្តល់សេវាដែលពាក់ព័ន្ធ ព្រមទាំងទទួលបានព័ត៌មានសម្ងាត់សម្រាប់ការផ្ទៀងផ្ទាត់ដែលត្រូវការ (API_KEY ឬ token)។ ក្នុងករណី Azure OpenAI យើងសន្មតថាអ្នកក៏មានការដាក់ឱ្យប្រើប្រាស់ Azure OpenAI Service (endpoint) ត្រឹមត្រូវមួយ ដែលបានដាក់ឱ្យប្រើប្រាស់ម៉ូដែល GPT យ៉ាងហោចណាស់មួយសម្រាប់ការបំពេញការជជែក។

ជំហានបន្ទាប់គឺកំណត់ **អថេរបរិស្ថានក្នុងមូលដ្ឋាន** របស់អ្នកដូចខាងក្រោម៖

1. រកមើលឯកសារ `.env.copy` នៅក្នុងថតឫស ដែលគួរតែមានខ្លឹមសារដូចនេះ៖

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

2. ចម្លងឯកសារនោះទៅជា `.env` ដោយប្រើពាក្យបញ្ជាខាងក្រោម។ ឯកសារនេះត្រូវបាន _gitignore_ ដើម្បីរក្សាព័ត៌មានសម្ងាត់ឱ្យមានសុវត្ថិភាព។

   ```bash
   cp .env.copy .env
   ```

3. បំពេញតម្លៃ (ជំនួសកន្លែងដាក់តម្លៃនៅផ្នែកខាងស្តាំនៃ `=`) ដូចបានពិពណ៌នាក្នុងផ្នែកបន្ទាប់។

4. (ជាជម្រើស) ប្រសិនបើអ្នកប្រើ GitHub Codespaces អ្នកអាចរក្សាទុកអថេរបរិស្ថានជាអថេរសម្ងាត់ _Codespaces secrets_ ដែលភ្ជាប់ជាមួយឃ្លាំងកូដនេះ។ ក្នុងករណីនោះ អ្នកមិនចាំបាច់រៀបចំឯកសារ .env ក្នុងមូលដ្ឋានទេ។ **ទោះយ៉ាងណា សូមចំណាំថាជម្រើសនេះដំណើរការតែពេលអ្នកប្រើ GitHub Codespaces ប៉ុណ្ណោះ។** អ្នកនៅតែត្រូវរៀបចំឯកសារ .env ប្រសិនបើអ្នកប្រើ Docker Desktop ជំនួសវិញ។

## បំពេញឯកសារ `.env`

សូមពិនិត្យមើលឈ្មោះអថេរយ៉ាងខ្លី ដើម្បីយល់ថាវាតំណាងឱ្យអ្វីខ្លះ៖

| អថេរ  | សេចក្ដីពិពណ៌នា  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | នេះជាសញ្ញាសម្ងាត់ចូលប្រើរបស់អ្នកប្រើ ដែលអ្នកបានរៀបចំនៅក្នុងប្រវត្តិរូបរបស់អ្នក |
| OPENAI_API_KEY | នេះជាសោអនុញ្ញាតសម្រាប់ប្រើសេវាកម្មជាមួយ endpoint របស់ OpenAI ដែលមិនមែន Azure |
| AZURE_OPENAI_API_KEY | នេះជាសោអនុញ្ញាតសម្រាប់ប្រើសេវាកម្មនោះ |
| AZURE_OPENAI_ENDPOINT | នេះជា endpoint ដែលបានដាក់ឱ្យប្រើប្រាស់សម្រាប់ធនធាន Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | នេះជា endpoint នៃការដាក់ឱ្យប្រើប្រាស់ម៉ូដែល _បង្កើតអត្ថបទ_ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | នេះជា endpoint នៃការដាក់ឱ្យប្រើប្រាស់ម៉ូដែល _បង្កើត embeddings អត្ថបទ_ |
| AZURE_INFERENCE_ENDPOINT | នេះជា endpoint មូលដ្ឋាននៃធនធាន Microsoft Foundry របស់អ្នក (ឧ. `https://<resource-name>.services.ai.azure.com`) ដែលប្រើសម្រាប់ Microsoft Foundry Models។ គំរូបន្ថែម `/openai/v1/` ទៅលើវា |
| AZURE_INFERENCE_CREDENTIAL | នេះជា API key សម្រាប់គម្រោង Microsoft Foundry របស់អ្នក |
| | |

ចំណាំ៖ អថេរ Azure OpenAI ពីរចុងក្រោយឆ្លុះបញ្ចាំងពីម៉ូដែលលំនាំដើមមួយសម្រាប់ការបំពេញការជជែក (ការបង្កើតអត្ថបទ) និងការស្វែងរកវ៉ិចទ័រ (embeddings) រៀងៗខ្លួន។ ការណែនាំសម្រាប់ការកំណត់វានឹងត្រូវបានបង្ហាញនៅក្នុង assignment ដែលពាក់ព័ន្ធ។

## កំណត់រចនាសម្ព័ន្ធ Azure OpenAI៖ ពី Portal

> **ចំណាំ៖** ឥឡូវនេះ Azure OpenAI Service ជាផ្នែកមួយនៃ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)។ ធនធាន និងការដាក់ឱ្យប្រើប្រាស់នៅតែបង្ហាញក្នុង Azure Portal ប៉ុន្តែការគ្រប់គ្រងម៉ូដែលប្រចាំថ្ងៃ (ការដាក់ឱ្យប្រើប្រាស់, playground, ការត្រួតពិនិត្យ) ឥឡូវនេះធ្វើឡើងក្នុង Foundry portal ជំនួសឱ្យ "Azure OpenAI Studio" ដាច់ដោយឡែកពីមុន។

តម្លៃ endpoint និង key របស់ Azure OpenAI មាននៅក្នុង [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) ដូច្នេះសូមចាប់ផ្តើមពីទីនោះ។

1. ចូលទៅកាន់ [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. ចុចជម្រើស **Keys and Endpoint** នៅក្នុងរបារចំហៀង (ម៉ឺនុយនៅខាងឆ្វេង)។
1. ចុច **Show Keys** - អ្នកគួរតែឃើញ៖ KEY 1, KEY 2 និង Endpoint។
1. ប្រើតម្លៃ KEY 1 សម្រាប់ AZURE_OPENAI_API_KEY
1. ប្រើតម្លៃ Endpoint សម្រាប់ AZURE_OPENAI_ENDPOINT

បន្ទាប់មក យើងត្រូវការ endpoint សម្រាប់ម៉ូដែលជាក់លាក់ដែលយើងបានដាក់ឱ្យប្រើប្រាស់។

1. ចុចជម្រើស **Model deployments** នៅក្នុងរបារចំហៀង (ម៉ឺនុយខាងឆ្វេង) សម្រាប់ធនធាន Azure OpenAI។
1. នៅទំព័រដែលបើកឡើង ចុច **Go to Microsoft Foundry portal** (ឬ **Manage Deployments** អាស្រ័យលើប្រភេទធនធានរបស់អ្នក)

វានឹងនាំអ្នកទៅកាន់ Microsoft Foundry portal ដែលយើងនឹងរកឃើញតម្លៃផ្សេងទៀតដូចបានពិពណ៌នាខាងក្រោម។

## កំណត់រចនាសម្ព័ន្ធ Azure OpenAI៖ ពី Microsoft Foundry portal

1. ចូលទៅកាន់ [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **ពីធនធានរបស់អ្នក** ដូចបានពិពណ៌នាខាងលើ។
1. ចុចផ្ទាំង **Deployments** (របារចំហៀង ខាងឆ្វេង) ដើម្បីមើលម៉ូដែលដែលបានដាក់ឱ្យប្រើប្រាស់បច្ចុប្បន្ន។
1. ប្រសិនបើម៉ូដែលដែលអ្នកចង់បានមិនទាន់បានដាក់ឱ្យប្រើប្រាស់ទេ សូមប្រើ **Deploy model** ដើម្បីដាក់ឱ្យប្រើប្រាស់ពី [កាតាឡុកម៉ូដែល](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)។
1. អ្នកត្រូវការម៉ូដែល _បង្កើតអត្ថបទ_ - យើងណែនាំ៖ **gpt-5-mini**
1. អ្នកត្រូវការម៉ូដែល _បង្កើត text-embedding_ - យើងណែនាំ **text-embedding-3-small**

ឥឡូវនេះ សូមធ្វើបច្ចុប្បន្នភាពអថេរបរិស្ថានឱ្យឆ្លុះបញ្ចាំងពី _ឈ្មោះ Deployment_ ដែលបានប្រើ។ ជាទូទៅ វាដូចគ្នានឹងឈ្មោះម៉ូដែល លុះត្រាតែអ្នកបានប្តូរឈ្មោះដោយផ្ទាល់។ ដូច្នេះ ឧទាហរណ៍ អ្នកអាចមាន៖

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**កុំភ្លេចរក្សាទុកឯកសារ .env នៅពេលបញ្ចប់**។ ឥឡូវនេះ អ្នកអាចបិទឯកសារ ហើយត្រឡប់ទៅការណែនាំអំពីការដំណើរការ notebook។

## កំណត់រចនាសម្ព័ន្ធ OpenAI៖ ពីប្រវត្តិរូប

អ្នកអាចរកឃើញ OpenAI API key របស់អ្នកនៅក្នុង [គណនី OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)។ ប្រសិនបើអ្នកមិនទាន់មានទេ អ្នកអាចចុះឈ្មោះគណនី ហើយបង្កើត API key មួយ។ នៅពេលអ្នកមាន key ហើយ អ្នកអាចប្រើវាបំពេញអថេរ `OPENAI_API_KEY` នៅក្នុងឯកសារ `.env`។

## កំណត់រចនាសម្ព័ន្ធ Hugging Face៖ ពីប្រវត្តិរូប

អ្នកអាចរកឃើញ Hugging Face token របស់អ្នកនៅក្នុងប្រវត្តិរូប ក្រោម [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)។ កុំបង្ហោះ ឬចែករំលែក token ទាំងនេះជាសាធារណៈ។ ផ្ទុយទៅវិញ សូមបង្កើត token ថ្មីសម្រាប់ការប្រើប្រាស់គម្រោងនេះ ហើយចម្លងវាទៅក្នុងឯកសារ `.env` ក្រោមអថេរ `HUGGING_FACE_API_KEY`។ _ចំណាំ៖_ តាមបច្ចេកទេស វាមិនមែនជា API key ទេ ប៉ុន្តែត្រូវបានប្រើសម្រាប់ការផ្ទៀងផ្ទាត់ ដូច្នេះយើងរក្សាទុកទម្រង់ដាក់ឈ្មោះនេះដើម្បីឱ្យមានភាពស៊ីសង្វាក់គ្នា។

## កំណត់រចនាសម្ព័ន្ធ Microsoft Foundry Models៖ ពី Portal

> **ចំណាំ៖** Microsoft Foundry Models ផ្តល់កាតាឡុកម៉ូដែលពីអ្នកផ្តល់សេវាច្រើន។ ការប្រើប្រាស់មិនមែនសុទ្ធតែឥតគិតថ្លៃទេ៖ សូមពិនិត្យការចេញវិក្កយបត្រការជាវ តម្លៃម៉ូដែល និងកូតា។ គំរូដែលមានស្រាប់ក្នុងវគ្គសិក្សាប្រើ OpenAI SDK ស្តង់ដារ តាមរយៈ endpoint `/openai/v1/` របស់ធនធាន។

1. ចូលទៅ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ហើយបង្កើត (ឬបើក) គម្រោង Foundry មួយ។
1. រកមើល [កាតាឡុកម៉ូដែល](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ហើយដាក់ឱ្យប្រើប្រាស់ម៉ូដែលមួយ ឧទាហរណ៍ `gpt-5-mini`។
1. នៅទំព័រ **Overview** របស់គម្រោង ចម្លង **endpoint** និង **API key**។
1. ប្រើតម្លៃ key សម្រាប់ `AZURE_INFERENCE_CREDENTIAL` និង URL មូលដ្ឋានរបស់ធនធានសម្រាប់ `AZURE_INFERENCE_ENDPOINT` នៅក្នុងឯកសារ `.env` របស់អ្នក - គឺគ្រាន់តែជា `https://<resource-name>.services.ai.azure.com` ប៉ុណ្ណោះ ដោយមិនមានបច្ច័យ `/models` ឬ `/api/projects/...` ឡើយ។ គំរូបន្ថែម `/openai/v1/` ទៅលើវា ហើយប្រើ SDK `openai` ដូច្នេះ endpoint ដូចគ្នាអាចដំណើរការជាមួយម៉ូដែល OpenAI (ឧ. `gpt-5-mini`) និងម៉ូដែលកាតាឡុកផ្សេងទៀត (ឧ. `Llama-3.3-70B-Instruct`)។

### មេរៀន 17៖ ការរៀបចំ Agent ដោយមិនប្រើ key

[មេរៀន 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ប្រើ **endpoint របស់គម្រោង
** មិនមែន URL មូលដ្ឋានរបស់ធនធានខាងលើទេ។ វាត្រូវការ Python 3.11+ (ឬ .NET 8
SDK), ការដាក់ឱ្យប្រើប្រាស់ម៉ូដែល និងអត្តសញ្ញាណ Entra ដែលមានតួនាទី **Foundry User**
(ពីមុនគឺ **Azure AI User**) នៅ
វិសាលភាពសមស្រប។ ការបង្កើតធនធាន/ការដាក់ឱ្យប្រើប្រាស់ត្រូវការសិទ្ធិបន្ថែម។
អនុវត្តតាម [ការណែនាំរហ័សសម្រាប់ធនធាន Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)។

ដំណើរការ `az login` ជ្រើសរើសការជាវរបស់អ្នក បន្ទាប់មកចម្លង
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) របស់មេរៀន 17 ទៅកាន់ `.env` នៅក្នុងថតមេរៀននោះ៖

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

ដំឡើងតម្រូវការដែលបានកំណត់ជាក់លាក់របស់មេរៀន ជំនួសឱ្យការបន្ថែម Agent Framework ទៅក្នុង
បរិស្ថានរួមទាំងមូលនៃវគ្គសិក្សា។ ឧទាហរណ៍ប្រើ `AzureCliCredential` នៅក្នុង Python និង
`DefaultAzureCredential` នៅក្នុង .NET។ សម្រាប់កម្មវិធីដែលបានដាក់ឱ្យប្រើប្រាស់ សូមកំណត់រចនាសម្ព័ន្ធ
managed identity ឱ្យច្បាស់លាស់។ មិនត្រូវការ model API key ឬ GitHub credential ទេ។

## អ្នកផ្តល់សេវាក្រៅបណ្តាញ / ក្នុងមូលដ្ឋាន

ប្រសិនបើអ្នកមិនចង់ប្រើការជាវសេវាពពកទាល់តែសោះ អ្នកអាចដំណើរការម៉ូដែលបើកចំហដែលឆបគ្នា ដោយផ្ទាល់នៅលើឧបករណ៍ផ្ទាល់ខ្លួនរបស់អ្នក៖

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - បរិស្ថានពេលដំណើរការរបស់ Microsoft នៅលើឧបករណ៍។ វាជ្រើសរើសអ្នកផ្តល់សេវាប្រតិបត្តិល្អបំផុតដោយស្វ័យប្រវត្តិ (NPU, GPU ឬ CPU) ហើយបង្ហាញ endpoint ដែលឆបគ្នាជាមួយ OpenAI ដូច្នេះអ្នកអាចប្រើកូដគំរូភាគច្រើនក្នុងវគ្គសិក្សានេះឡើងវិញ ដោយមានការកែប្រែតិចតួចបំផុត។ សូមមើល [ឯកសារ Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) ដើម្បីចាប់ផ្តើម ឬដំឡើងដោយប្រើ `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS)។
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - ជាជម្រើសពេញនិយមសម្រាប់ដំណើរការម៉ូដែលបើកចំហដូចជា Llama, Phi, Mistral និង Gemma ក្នុងមូលដ្ឋាន។

សូមមើល [មេរៀន 19៖ ការបង្កើតជាមួយ SLMs](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) សម្រាប់ឧទាហរណ៍អនុវត្តដោយផ្ទាល់ដែលប្រើជម្រើសទាំងពីរ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->