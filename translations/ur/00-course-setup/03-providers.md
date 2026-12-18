# LLM فراہم کنندہ منتخب کرنا اور ترتیب دینا 🔑

اسائنمنٹس **بھی** ایک یا زیادہ بڑے زبان ماڈلز (LLM) کی تعیناتیوں کے ساتھ کام کرنے کے لیے ترتیب دیے جا سکتے ہیں، کسی معاون سروس فراہم کنندہ جیسے OpenAI، Azure یا Hugging Face کے ذریعے۔ یہ ایک _میزبان اینڈ پوائنٹ_ (API) فراہم کرتے ہیں، جس تک ہم درست اسناد کے ساتھ پروگرام کے ذریعے رسائی حاصل کر سکتے ہیں (API کلید یا ٹوکن)۔ اس کورس میں، ہم ان فراہم کنندگان پر بات کرتے ہیں:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) متنوع ماڈلز کے ساتھ، جن میں بنیادی GPT سیریز شامل ہے۔
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) کاروباری اداروں کی ضروریات پر توجہ دیتے ہوئے OpenAI ماڈلز کے لیے
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI، Meta، Mistral، Cohere، Microsoft اور دیگر کے ماڈلز کے لیے؛ اینڈ پوائنٹ کی معاونت کے مطابق Microsoft Entra ID یا ریسورس API کلید سے تصدیق کے ساتھ
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) اوپن سورس ماڈلز اور انفرنس سرور کے لیے
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) یا [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) اگر آپ ماڈلز کو مکمل طور پر آف لائن، اپنے آلے پر چلانا پسند کریں، جس کے لیے کلاؤڈ سبسکرپشن درکار نہیں

**ان مشقوں کے لیے آپ کو اپنے اکاؤنٹس استعمال کرنے ہوں گے**. اسائنمنٹس اختیاری ہیں، اس لیے آپ اپنی دلچسپی کے مطابق ایک، تمام یا کوئی بھی فراہم کنندہ ترتیب نہ دینے کا انتخاب کر سکتے ہیں۔ سائن اپ کے لیے چند ہدایات:

| سائن اپ | لاگت | API کلید | پلے گراؤنڈ | تبصرے |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [قیمتیں](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [پروجیکٹ پر مبنی](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [بغیر کوڈ، ویب](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | متعدد ماڈلز دستیاب |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [قیمتیں](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK فوری آغاز](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio فوری آغاز](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [رسائی کے لیے پیشگی درخواست دینا ضروری ہے](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [قیمتیں](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [پروجیکٹ کی ترتیب](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry پلے گراؤنڈ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure سبسکرپشن درکار ہے؛ ماڈل/ٹول کے چارجز، آزمائشی اہلیت اور کوٹے دیکھیں |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [قیمتیں](https://huggingface.co/pricing) | [رسائی کے ٹوکن](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat میں ماڈلز محدود ہیں](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | مفت (آپ کے آلے پر چلتا ہے) | درکار نہیں | [مقامی CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | مکمل طور پر آف لائن، OpenAI سے مطابقت رکھنے والا اینڈ پوائنٹ |
| | | | | |

ذیل میں دی گئی ہدایات پر عمل کر کے اس _ریپوزٹری کو_ مختلف فراہم کنندگان کے ساتھ استعمال کے لیے ترتیب دیں۔ جن اسائنمنٹس کے لیے کسی مخصوص فراہم کنندہ کی ضرورت ہو، ان کے فائل نام میں ان میں سے ایک ٹیگ ہوگا:

- `aoai` - Azure OpenAI اینڈ پوائنٹ اور کلید درکار ہے
- `oai` - OpenAI اینڈ پوائنٹ اور کلید درکار ہے
- `hf` - Hugging Face ٹوکن درکار ہے
- `githubmodels` - پرانا فائل نامی سابقہ؛ ان منتقل کردہ نمونوں کے لیے Microsoft Foundry Models کا اینڈ پوائنٹ اور کلید درکار ہے

آپ ایک، کوئی نہیں، یا تمام فراہم کنندگان ترتیب دے سکتے ہیں۔ متعلقہ اسائنمنٹس صرف اس وقت خرابی دکھائیں گے جب اسناد موجود نہ ہوں۔

## فائل بنائیں `.env` فائل

ہم فرض کرتے ہیں کہ آپ اوپر دی گئی ہدایات پہلے ہی پڑھ چکے ہیں، متعلقہ فراہم کنندہ کے ساتھ سائن اپ کر چکے ہیں، اور مطلوبہ تصدیقی اسناد (API_KEY یا ٹوکن)حاصل کر چکے ہیں۔ Azure OpenAI کی صورت میں، ہم یہ بھی فرض کرتے ہیں کہ آپ کے پاس Azure OpenAI Service کی ایک درست تعیناتی موجود ہے، جس کا (اینڈ پوائنٹ) چیٹ مکمل کرنے کے لیے کم از کم ایک GPT ماڈل پر تعینات ہو۔

اگلا مرحلہ اپنے **مقامی ماحول کے متغیرات** کو اس طرح ترتیب دینا ہے:

1. روٹ فولڈر میں یہ فائل تلاش کریں `.env.copy` جس کا مواد کچھ اس طرح ہونا چاہیے:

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

2. اس فائل کو نقل کر کے `.env` یہاں رکھیں، ذیل کی کمانڈ استعمال کرتے ہوئے۔ یہ فائل _gitignore میں شامل ہے_, تاکہ راز محفوظ رہیں۔

   ```bash
   cp .env.copy .env
   ```

3. قدریں درج کریں (دائیں جانب موجود پلیس ہولڈرز کو بدل کر `=`) جیسا کہ اگلے حصے میں بتایا گیا ہے۔

4. (متبادل) اگر آپ GitHub Codespaces استعمال کرتے ہیں، تو آپ کے پاس ماحول کے متغیرات کو _Codespaces secrets_ کے طور پر اس ریپوزٹری سے منسلک کر کے محفوظ کرنے کا اختیار ہے۔ ایسی صورت میں، آپ کو مقامی .env فائل ترتیب دینے کی ضرورت نہیں ہوگی۔ **تاہم، یاد رہے کہ یہ اختیار صرف GitHub Codespaces استعمال کرنے کی صورت میں کام کرتا ہے.** اگر آپ اس کے بجائے Docker Desktop استعمال کرتے ہیں، تو پھر بھی .env فائل ترتیب دینی ہوگی۔

## فائل میں قدریں درج کریں `.env` فائل

آئیے متغیرات کے ناموں پر ایک سرسری نظر ڈالیں تاکہ سمجھ سکیں کہ ان سے کیا مراد ہے:

| متغیر  | تفصیل  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | یہ صارف کا رسائی ٹوکن ہے جسے آپ نے اپنے پروفائل میں ترتیب دیا تھا |
| OPENAI_API_KEY | یہ غیر Azure OpenAI اینڈ پوائنٹس کے لیے سروس استعمال کرنے کی اجازت دینے والی کلید ہے |
| AZURE_OPENAI_API_KEY | یہ اس سروس کو استعمال کرنے کی اجازت دینے والی کلید ہے |
| AZURE_OPENAI_ENDPOINT | یہ Azure OpenAI ریسورس کا تعین شدہ اینڈ پوائنٹ ہے |
| AZURE_OPENAI_DEPLOYMENT | یہ _متن تیار کرنے والے_ ماڈل کی تعیناتی کا اینڈ پوائنٹ ہے |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | یہ _متن کی ایمبیڈنگز بنانے والے_ ماڈل کی تعیناتی کا اینڈ پوائنٹ ہے |
| AZURE_INFERENCE_ENDPOINT | یہ آپ کے Microsoft Foundry ریسورس کا بنیادی اینڈ پوائنٹ ہے (مثلاً `https://<resource-name>.services.ai.azure.com`)، Microsoft Foundry Models کے لیے استعمال ہوتا ہے۔ نمونے اس کے ساتھ یہ شامل کرتے ہیں `/openai/v1/` اس میں |
| AZURE_INFERENCE_CREDENTIAL | یہ آپ کے Microsoft Foundry پروجیکٹ کی API کلید ہے |
| | |

نوٹ: Azure OpenAI کے آخری دو متغیرات چیٹ مکمل کرنے کے لیے طے شدہ ماڈل کی عکاسی کرتے ہیں (متن تیار کرنے) اور ویکٹر تلاش کے (ایمبیڈنگز) کے لیے۔ انہیں ترتیب دینے کی ہدایات متعلقہ اسائنمنٹس میں دی جائیں گی۔

## Azure OpenAI ترتیب دیں: پورٹل سے

> **نوٹ:** Azure OpenAI Service اب [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)کا حصہ ہے۔ ریسورسز اور تعیناتیاں اب بھی Azure Portal میں نظر آتی ہیں، لیکن روزمرہ کی ماڈل مینجمنٹ (، تعیناتیاں، پلے گراؤنڈ اور نگرانی) اب پرانے علیحدہ "Azure OpenAI Studio" کے بجائے Foundry پورٹل میں ہوتی ہے۔

Azure OpenAI کے اینڈ پوائنٹ اور کلید کی قدریں [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) میں ملیں گی، تو آئیے وہیں سے شروع کرتے ہیں۔

1. یہاں جائیں [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. پر کلک کریں **Keys and Endpoint** اختیار پر، جو سائڈبار میں ہے (بائیں جانب کے مینو میں).
1. کلک کریں **Show Keys** - آپ کو یہ نظر آنے چاہییں: KEY 1، KEY 2 اور Endpoint۔
1. کے لیے KEY 1 کی قدر استعمال کریں AZURE_OPENAI_API_KEY
1. کے لیے Endpoint کی قدر استعمال کریں AZURE_OPENAI_ENDPOINT

اب ہمیں ان مخصوص ماڈلز کے اینڈ پوائنٹس درکار ہیں جنہیں ہم نے تعینات کیا ہے۔

1. کلک کریں **Model deployments** اختیار پر، جو سائڈبار میں ہے (بائیں جانب کے مینو میں) Azure OpenAI ریسورس کے لیے۔
1. اگلے صفحے پر، کلک کریں **Go to Microsoft Foundry portal** (یا **Manage Deployments**, اپنے ریسورس کی قسم کے مطابق)

اس سے آپ Microsoft Foundry پورٹل پر پہنچ جائیں گے، جہاں ہمیں ذیل میں بیان کردہ دوسری قدریں ملیں گی۔

## Azure OpenAI ترتیب دیں: Microsoft Foundry پورٹل سے

1. اس پر جائیں [Microsoft Foundry پورٹل](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **اپنے ریسورس سے** جیسا کہ اوپر بتایا گیا ہے۔
1. کلک کریں **Deployments** ٹیب پر (بائیں جانب کی سائڈبار میں) تاکہ فی الحال تعینات ماڈلز دیکھ سکیں۔
1. اگر آپ کا مطلوبہ ماڈل تعینات نہیں ہے، تو استعمال کریں **Deploy model** اسے تعینات کرنے کے لیے [ماڈل کیٹلاگ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. آپ کو ایک _متن تیار کرنے والے_ ماڈل کی ضرورت ہوگی؛ ہماری تجویز ہے: **gpt-5-mini**
1. آپ کو ایک _متن کی ایمبیڈنگ بنانے والے_ ماڈل کی ضرورت ہوگی؛ ہماری تجویز ہے **text-embedding-3-small**

اب ماحول کے متغیرات کو استعمال شدہ _تعیناتی کے نام_ کے مطابق اپ ڈیٹ کریں۔ عموماً یہ ماڈل کے نام جیسا ہی ہوگا، جب تک کہ آپ نے اسے واضح طور پر تبدیل نہ کیا ہو۔ مثلاً، آپ کے پاس یہ ہو سکتا ہے:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env فائل مکمل ہونے پر محفوظ کرنا نہ بھولیں**. اب آپ فائل بند کر کے نوٹ بک چلانے کی ہدایات پر واپس جا سکتے ہیں۔

## OpenAI ترتیب دیں: پروفائل سے

آپ کی OpenAI API کلید یہاں ملے گی [OpenAI اکاؤنٹ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)میں۔ اگر آپ کا اکاؤنٹ نہیں ہے، تو آپ سائن اپ کر کے API کلید بنا سکتے ہیں۔ کلید ملنے کے بعد، اسے اس میں درج کرنے کے لیے استعمال کریں `OPENAI_API_KEY` متغیر کو `.env` فائل میں۔

## Hugging Face ترتیب دیں: پروفائل سے

آپ کا Hugging Face ٹوکن آپ کے پروفائل میں یہاں ملے گا [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)کے تحت۔ اسے عوامی طور پر شائع یا شیئر نہ کریں۔ اس کے بجائے، اس پروجیکٹ کے استعمال کے لیے نیا ٹوکن بنائیں اور اسے یہاں نقل کریں `.env` فائل میں، `HUGGING_FACE_API_KEY` متغیر کے تحت۔ _نوٹ:_ تکنیکی طور پر یہ API کلید نہیں ہے، لیکن تصدیق کے لیے استعمال ہوتا ہے، اس لیے یکسانیت کی خاطر ہم نام رکھنے کی یہی روایت برقرار رکھے ہوئے ہیں۔

## Microsoft Foundry Models ترتیب دیں: پورٹل سے

> **نوٹ:** Microsoft Foundry Models میں متعدد فراہم کنندگان کے ماڈلز کا کیٹلاگ موجود ہے۔ استعمال لازماً مفت نہیں: سبسکرپشن کی بلنگ، ماڈل کی قیمتیں اور کوٹے دیکھیں۔ کورس کے موجودہ نمونے، ریسورس کے `/openai/v1/` اینڈ پوائنٹ کے ذریعے معیاری OpenAI SDK استعمال کرتے ہیں۔

1. جائیں [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) اور بنائیں (یا کھولیں) ایک Foundry پروجیکٹ۔
1. دیکھیں [ماڈل کیٹلاگ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) اور ایک ماڈل تعینات کریں، مثلاً `gpt-5-mini`.
1. پروجیکٹ کے **Overview** صفحے پر، نقل کریں **اینڈ پوائنٹ** اور **API کلید**.
1. کلید کی قدر یہاں استعمال کریں `AZURE_INFERENCE_CREDENTIAL` اور ریسورس کا بنیادی URL یہاں استعمال کریں `AZURE_INFERENCE_ENDPOINT` اپنی `.env` فائل میں - بس `https://<resource-name>.services.ai.azure.com`، کسی بھی `/models` یا `/api/projects/...` لاحقے کے بغیر۔ نمونے اس کے ساتھ یہ شامل کرتے ہیں `/openai/v1/` اور استعمال کرتے ہیں `openai` SDK، لہٰذا یہی اینڈ پوائنٹ OpenAI ماڈلز کے لیے کام کرتا ہے (مثلاً `gpt-5-mini`) اور کیٹلاگ کے دیگر ماڈلز کے لیے (مثلاً `Llama-3.3-70B-Instruct`).

### سبق 17: کلید کے بغیر ایجنٹ کی ترتیب

[سبق 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) استعمال کرتا ہے **پروجیکٹ کا
اینڈ پوائنٹ**, اوپر دیے گئے ریسورس کے بنیادی URL کے بجائے۔ اس کے لیے Python 3.12+ (یا .NET 8
SDK)، ماڈل کی تعیناتی اور اس شناخت کی ضرورت ہے جس کے پاس **Foundry User** کردار ہو
(جسے پہلے **Azure AI User**) کہا جاتا تھا،
مناسب دائرۂ اختیار میں۔ ریسورس/کی تعیناتی بنانے کے لیے اضافی اجازتیں درکار ہیں۔
اس پر عمل کریں [Foundry ریسورس کا فوری آغاز](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

چلائیں `az login`، اپنی سبسکرپشن منتخب کریں، پھر سبق 17 کا یہ نقل کریں
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) اس میں `.env` اس سبق کی ڈائریکٹری میں:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

سبق کے لیے مقررہ تقاضے انسٹال کریں، Agent Framework کو
پورے کورس کے ماحول میں شامل کرنے کے بجائے۔ مثالیں Python میں `AzureCliCredential` اور .NET میں
`DefaultAzureCredential` استعمال کرتی ہیں۔ تعینات کردہ ایپلی کیشنز کے لیے، منظم
شناخت واضح طور پر ترتیب دیں۔ ماڈل API کلید یا GitHub اسناد درکار نہیں۔

## آف لائن / مقامی فراہم کنندگان

اگر آپ کلاؤڈ سبسکرپشن بالکل استعمال نہیں کرنا چاہتے، تو آپ ہم آہنگ اوپن ماڈلز اپنے آلے پر براہِ راست چلا سکتے ہیں:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft کا آلے پر چلنے والا رن ٹائم۔ یہ خودکار طور پر بہترین عمل درآمد فراہم کنندہ منتخب کرتا ہے (NPU، GPU یا CPU) اور OpenAI سے مطابقت رکھنے والا اینڈ پوائنٹ فراہم کرتا ہے، اس لیے آپ اس کورس کے زیادہ تر نمونہ کوڈ کو معمولی تبدیلیوں کے ساتھ دوبارہ استعمال کر سکتے ہیں۔ شروع کرنے کے لیے دیکھیں [Foundry Local کی دستاویزات](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) یا اسے یہاں سے انسٹال کریں `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama، Phi، Mistral اور Gemma جیسے اوپن ماڈلز مقامی طور پر چلانے کا ایک مقبول متبادل۔

دیکھیں [سبق 19: SLMs کے ساتھ تعمیر](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) دونوں اختیارات کے عملی نمونوں کے لیے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->