# LLM فراہم کنندہ منتخب کرنا اور تشکیل دینا 🔑

اسائنمنٹس **کو** ایک یا زیادہ بڑے لینگویج ماڈل (LLM) کی تعیناتیوں کے ساتھ کام کرنے کے لیے بھی ترتیب دیا جا سکتا ہے، کسی معاون سروس فراہم کنندہ مثلاً OpenAI، Azure یا Hugging Face کے ذریعے۔ یہ ایک _میزبان کردہ اینڈ پوائنٹ_ (API) فراہم کرتے ہیں، جس تک ہم درست اسناد کے ساتھ پروگرام کے ذریعے رسائی حاصل کر سکتے ہیں (API کلید یا ٹوکن)۔ اس کورس میں، ہم ان فراہم کنندگان پر بات کرتے ہیں:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) متنوع ماڈلز کے ساتھ، جن میں GPT کی بنیادی سیریز شامل ہے۔
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) OpenAI ماڈلز کے لیے، جس میں انٹرپرائز کی ضروریات کو ترجیح دی گئی ہے
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI، Meta، Mistral، Cohere، Microsoft اور دیگر کے ماڈلز کے لیے؛ اینڈ پوائنٹ کی معاونت کے مطابق Microsoft Entra ID یا ریسورس API کلید کے ذریعے توثیق کے ساتھ
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) اوپن سورس ماڈلز اور انفرنس سرور کے لیے
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) یا [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) اگر آپ ماڈلز کو مکمل طور پر آف لائن، اپنے آلے پر چلانا پسند کریں، اور کلاؤڈ سبسکرپشن کی ضرورت نہ ہو

**ان مشقوں کے لیے آپ کو اپنے اکاؤنٹس استعمال کرنے ہوں گے**. اسائنمنٹس اختیاری ہیں، اس لیے آپ اپنی دلچسپی کے مطابق ایک، سب یا کوئی بھی فراہم کنندہ ترتیب دے سکتے ہیں۔ اکاؤنٹ بنانے کے لیے چند رہنما نکات:

| اکاؤنٹ بنانا | لاگت | API کلید | پلے گراؤنڈ | تبصرے |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [قیمتیں](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [پروجیکٹ پر مبنی](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [بغیر کوڈ، ویب](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | متعدد ماڈلز دستیاب ہیں |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [قیمتیں](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK کی فوری شروعات](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio کی فوری شروعات](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [رسائی کے لیے پہلے درخواست دینا ضروری ہے](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [قیمتیں](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [پروجیکٹ کی ترتیب](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry پلے گراؤنڈ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure سبسکرپشن درکار ہے؛ ماڈل/ٹول کے اخراجات، آزمائشی اہلیت اور کوٹے دیکھیں |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [قیمتیں](https://huggingface.co/pricing) | [رسائی کے ٹوکن](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat میں محدود ماڈلز دستیاب ہیں](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | مفت (آپ کے آلے پر چلتا ہے) | درکار نہیں | [مقامی CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | مکمل طور پر آف لائن، OpenAI سے مطابقت رکھنے والا اینڈ پوائنٹ |
| | | | | |

نیچے دی گئی ہدایات پر عمل کریں تاکہ _ترتیب دیں_ اس ریپوزٹری کو مختلف فراہم کنندگان کے ساتھ استعمال کے لیے۔ جن اسائنمنٹس کے لیے کسی مخصوص فراہم کنندہ کی ضرورت ہو، ان کے فائل نام میں درج ذیل میں سے ایک ٹیگ ہوگا:

- `aoai` - Azure OpenAI اینڈ پوائنٹ اور کلید درکار ہے
- `oai` - OpenAI اینڈ پوائنٹ اور کلید درکار ہے
- `hf` - Hugging Face ٹوکن درکار ہے
- `githubmodels` - پرانا فائل نامی سابقہ؛ منتقل کیے گئے ان نمونوں کے لیے Microsoft Foundry Models اینڈ پوائنٹ اور کلید درکار ہیں

آپ ایک، کوئی نہیں یا تمام فراہم کنندگان ترتیب دے سکتے ہیں۔ متعلقہ اسائنمنٹس میں اسناد موجود نہ ہونے پر خرابی ظاہر ہوگی۔

## بنائیں `.env` فائل

ہم فرض کرتے ہیں کہ آپ نے اوپر دی گئی رہنمائی پہلے ہی پڑھ لی ہے، متعلقہ فراہم کنندہ کے ساتھ اکاؤنٹ بنا لیا ہے اور مطلوبہ توثیقی اسناد حاصل کر لی ہیں (API_KEY یا ٹوکن)۔ Azure OpenAI کے معاملے میں، ہم یہ بھی فرض کرتے ہیں کہ آپ کے پاس Azure OpenAI سروس کی ایک درست تعیناتی موجود ہے (اینڈ پوائنٹ) جس میں چیٹ مکمل کرنے کے لیے کم از کم ایک GPT ماڈل تعینات ہو۔

اگلا مرحلہ یہ ہے کہ آپ اپنے **مقامی ماحول کے متغیرات** کو درج ذیل کے مطابق ترتیب دیں:

1. روٹ فولڈر میں یہ `.env.copy` فائل تلاش کریں، جس کے مندرجات کچھ اس طرح ہونے چاہئیں:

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

2. اس فائل کو `.env` میں نقل کرنے کے لیے نیچے دی گئی کمانڈ استعمال کریں۔ یہ فائل _gitignore میں شامل ہے_, تاکہ راز محفوظ رہیں۔

   ```bash
   cp .env.copy .env
   ```

3. قدریں درج کریں (دائیں جانب موجود پلیس ہولڈرز کو `=`) اگلے حصے میں دی گئی ہدایات کے مطابق بدلیں۔

4. (متبادل) اگر آپ GitHub Codespaces استعمال کرتے ہیں، تو آپ کے پاس ماحول کے متغیرات کو _Codespaces کے راز_ کے طور پر اس ریپوزٹری سے منسلک کر کے محفوظ کرنے کا اختیار ہے۔ اس صورت میں، آپ کو مقامی .env فائل ترتیب دینے کی ضرورت نہیں ہوگی۔ **تاہم، یاد رکھیں کہ یہ اختیار صرف GitHub Codespaces استعمال کرنے پر کام کرتا ہے.** اگر آپ اس کے بجائے Docker Desktop استعمال کرتے ہیں تو پھر بھی آپ کو .env فائل ترتیب دینی ہوگی۔

## بھریں `.env` فائل

آئیے متغیرات کے ناموں پر مختصر نظر ڈالیں تاکہ سمجھ سکیں کہ وہ کیا ظاہر کرتے ہیں:

| متغیر  | تفصیل  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | یہ وہ صارف رسائی ٹوکن ہے جسے آپ نے اپنے پروفائل میں ترتیب دیا ہے |
| OPENAI_API_KEY | یہ Azure کے علاوہ OpenAI اینڈ پوائنٹس کے لیے سروس استعمال کرنے کی اجازت دینے والی کلید ہے |
| AZURE_OPENAI_API_KEY | یہ اس سروس کو استعمال کرنے کی اجازت دینے والی کلید ہے |
| AZURE_OPENAI_ENDPOINT | یہ Azure OpenAI ریسورس کا تعینات کردہ اینڈ پوائنٹ ہے |
| AZURE_OPENAI_DEPLOYMENT | یہ _متن کی تخلیق_ ماڈل کی تعیناتی کا اینڈ پوائنٹ ہے |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | یہ _متن کی ایمبیڈنگز_ ماڈل کی تعیناتی کا اینڈ پوائنٹ ہے |
| AZURE_INFERENCE_ENDPOINT | یہ آپ کے Microsoft Foundry ریسورس کا بنیادی اینڈ پوائنٹ ہے (مثلاً `https://<resource-name>.services.ai.azure.com`)، جو Microsoft Foundry Models کے لیے استعمال ہوتا ہے۔ نمونے اس کے ساتھ `/openai/v1/` جوڑتے ہیں |
| AZURE_INFERENCE_CREDENTIAL | یہ آپ کے Microsoft Foundry پروجیکٹ کی API کلید ہے |
| | |

نوٹ: Azure OpenAI کے آخری دو متغیرات چیٹ مکمل کرنے کے لیے طے شدہ ماڈل کی عکاسی کرتے ہیں (متن کی تخلیق) اور ویکٹر تلاش (ایمبیڈنگز) کے لیے، بالترتیب۔ انہیں ترتیب دینے کی ہدایات متعلقہ اسائنمنٹس میں دی جائیں گی۔

## Azure OpenAI ترتیب دیں: پورٹل سے

> **نوٹ:** Azure OpenAI Service اب [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)کا حصہ ہے۔ ریسورسز اور تعیناتیاں اب بھی Azure Portal میں دکھائی دیتی ہیں، لیکن ماڈلز کا روزمرہ انتظام (تعیناتیاں، پلے گراؤنڈ، نگرانی) اب پرانے علیحدہ "Azure OpenAI Studio" کے بجائے Foundry پورٹل میں ہوتا ہے۔

Azure OpenAI اینڈ پوائنٹ اور کلید کی قدریں [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) میں ملیں گی، تو آئیے وہیں سے شروع کرتے ہیں۔

1. جائیں [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. پر کلک کریں **Keys and Endpoint** اختیار پر، جو سائیڈ بار میں ہے (بائیں جانب کے مینو میں).
1. کلک کریں **Show Keys** — آپ کو یہ دکھائی دینا چاہیے: KEY 1، KEY 2 اور Endpoint۔
1. KEY 1 کی قدر استعمال کریں AZURE_OPENAI_API_KEY
1. Endpoint کی قدر استعمال کریں AZURE_OPENAI_ENDPOINT

اگلا، ہمیں ان مخصوص ماڈلز کے اینڈ پوائنٹس درکار ہیں جنہیں ہم نے تعینات کیا ہے۔

1. کلک کریں **Model deployments** اختیار پر، جو سائیڈ بار میں ہے (بائیں جانب کے مینو میں) Azure OpenAI ریسورس کے لیے۔
1. منزل کے صفحے پر، کلک کریں **Go to Microsoft Foundry portal** (یا **Manage Deployments**, آپ کے ریسورس کی قسم کے مطابق)

اس سے آپ Microsoft Foundry پورٹل پر پہنچ جائیں گے، جہاں ہمیں ذیل میں بیان کردہ دیگر قدریں ملیں گی۔

## Azure OpenAI ترتیب دیں: Microsoft Foundry پورٹل سے

1. جائیں [Microsoft Foundry پورٹل](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **اپنے ریسورس سے** جیسا کہ اوپر بتایا گیا ہے۔
1. کلک کریں **Deployments** ٹیب پر (سائیڈ بار میں، بائیں جانب) تاکہ اس وقت تعینات ماڈلز دیکھ سکیں۔
1. اگر آپ کا مطلوبہ ماڈل تعینات نہیں ہے، تو استعمال کریں **Deploy model** تاکہ اسے [ماڈل کیٹلاگ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. سے تعینات کیا جا سکے۔ آپ کو ایک _متن تخلیق کرنے والا_ ماڈل درکار ہوگا — ہم تجویز کرتے ہیں: **gpt-5-mini**
1. آپ کو ایک _متن کی ایمبیڈنگ بنانے والا_ ماڈل درکار ہوگا — ہم تجویز کرتے ہیں **text-embedding-3-small**

اب ماحول کے متغیرات کو اپ ڈیٹ کریں تاکہ وہ استعمال ہونے والے _تعیناتی کے نام_ کی عکاسی کریں۔ عموماً یہ ماڈل کے نام جیسا ہی ہوگا، الا یہ کہ آپ نے اسے واضح طور پر تبدیل کیا ہو۔ مثال کے طور پر، آپ کے پاس یہ ہو سکتا ہے:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env فائل مکمل ہونے پر محفوظ کرنا نہ بھولیں**. اب آپ فائل بند کر کے نوٹ بک چلانے کی ہدایات پر واپس جا سکتے ہیں۔

## OpenAI ترتیب دیں: پروفائل سے

آپ کی OpenAI API کلید یہاں مل سکتی ہے [OpenAI اکاؤنٹ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)میں۔ اگر آپ کا اکاؤنٹ نہیں ہے تو اکاؤنٹ بنا کر API کلید حاصل کر سکتے ہیں۔ کلید مل جانے کے بعد، اسے درج ذیل متغیر میں شامل کریں `OPENAI_API_KEY` متغیر کو `.env` فائل میں۔

## Hugging Face ترتیب دیں: پروفائل سے

آپ کا Hugging Face ٹوکن آپ کے پروفائل میں یہاں مل سکتا ہے [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)کے تحت۔ اسے عوامی طور پر شائع یا شیئر نہ کریں۔ اس کے بجائے، اس پروجیکٹ کے استعمال کے لیے نیا ٹوکن بنائیں اور اسے `.env` فائل میں موجود `HUGGING_FACE_API_KEY` متغیر کے تحت نقل کریں۔ _نوٹ:_ تکنیکی طور پر یہ API کلید نہیں ہے، لیکن توثیق کے لیے استعمال ہوتا ہے؛ یکسانیت برقرار رکھنے کے لیے ہم یہی نام استعمال کر رہے ہیں۔

## Microsoft Foundry Models ترتیب دیں: پورٹل سے

> **نوٹ:** Microsoft Foundry Models میں متعدد فراہم کنندگان کے ماڈلز کا کیٹلاگ موجود ہے۔ استعمال لازماً مفت نہیں ہوتا: سبسکرپشن کی بلنگ، ماڈل کی قیمتیں اور کوٹے دیکھیں۔ کورس کے موجودہ نمونے ایک ریسورس کے `/openai/v1/` اینڈ پوائنٹ کے ذریعے معیاری OpenAI SDK استعمال کرتے ہیں۔

1. جائیں [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) اور بنائیں (یا کھولیں) ایک Foundry پروجیکٹ۔
1. دیکھیں [ماڈل کیٹلاگ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) اور کوئی ماڈل تعینات کریں، مثلاً `gpt-5-mini`.
1. پروجیکٹ کے **Overview** صفحے پر، نقل کریں **اینڈ پوائنٹ** اور **API کلید**.
1. کلید کی قدر استعمال کریں `AZURE_INFERENCE_CREDENTIAL` اور ریسورس کا بنیادی URL استعمال کریں `AZURE_INFERENCE_ENDPOINT` اپنی `.env` فائل میں — صرف `https://<resource-name>.services.ai.azure.com`، اس کے بغیر `/models` یا `/api/projects/...` لاحقہ۔ نمونے اس کے ساتھ `/openai/v1/` جوڑتے ہیں اور `openai` SDK استعمال کرتے ہیں، اس لیے یہی اینڈ پوائنٹ OpenAI ماڈلز کے لیے بھی کام کرتا ہے (مثلاً `gpt-5-mini`) اور کیٹلاگ کے دیگر ماڈلز کے لیے بھی (مثلاً `Llama-3.3-70B-Instruct`).

### سبق 17: کلید کے بغیر ایجنٹ کی ترتیب

[سبق 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) استعمال کرتا ہے **پروجیکٹ کا
اینڈ پوائنٹ**, اوپر دیے گئے ریسورس کے بنیادی URL کے بجائے۔ اس کے لیے Python 3.11+ (یا .NET 8
SDK)، ایک ماڈل کی تعیناتی اور اس کردار والی Entra شناخت درکار ہے **Foundry User** کا
(جسے پہلے **Azure AI User**) کہا جاتا تھا، اور یہ
مناسب دائرۂ کار میں ہونا چاہیے۔ ریسورس اور/تعیناتی بنانے کے لیے اضافی اجازتیں درکار ہوتی ہیں۔
ملاحظہ کریں [Foundry ریسورس کی فوری شروعات](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

چلائیں `az login`، اپنی سبسکرپشن منتخب کریں، پھر سبق 17 کی یہ چیز نقل کریں
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) اس میں `.env` سبق کی ڈائریکٹری میں:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

سبق کی مقررہ ضروریات انسٹال کریں، پورے کورس کے ماحول میں Agent Framework شامل نہ کریں۔ مثالیں استعمال کرتی ہیں
Python میں `AzureCliCredential` اور
`DefaultAzureCredential` .NET میں۔ تعینات کردہ ایپلی کیشنز کے لیے منظم شناخت کو واضح طور پر ترتیب دیں۔ ماڈل API کلید یا GitHub اسناد درکار نہیں ہیں۔
ماڈل API کلید یا GitHub اسناد درکار نہیں ہیں۔

## آف لائن / مقامی فراہم کنندگان

اگر آپ کلاؤڈ سبسکرپشن بالکل استعمال نہیں کرنا چاہتے، تو آپ مطابقت رکھنے والے اوپن ماڈلز براہِ راست اپنے آلے پر چلا سکتے ہیں:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — Microsoft کا آلے پر چلنے والا رن ٹائم۔ یہ خودکار طور پر بہترین ایگزیکیوشن فراہم کنندہ منتخب کرتا ہے (NPU، GPU یا CPU) اور OpenAI سے مطابقت رکھنے والا اینڈ پوائنٹ فراہم کرتا ہے، اس لیے آپ کورس کے زیادہ تر نمونہ کوڈ میں معمولی تبدیلیوں کے ساتھ اسے دوبارہ استعمال کر سکتے ہیں۔ شروع کرنے کے لیے دیکھیں [Foundry Local کی دستاویزات](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) یا اسے انسٹال کریں `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — Llama، Phi، Mistral اور Gemma جیسے اوپن ماڈلز مقامی طور پر چلانے کا ایک مقبول متبادل۔

ملاحظہ کریں [سبق 19: SLMs کے ساتھ بنانا](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) دونوں طریقوں کو آزمانے کی عملی مثالوں کے لیے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->