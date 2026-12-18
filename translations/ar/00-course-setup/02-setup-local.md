# الإعداد المحلي 🖥️

**استخدم هذا الدليل إذا كنت تفضّل تشغيل كل شيء على حاسوبك المحمول.**   
لديك خياران: **(A) Python أصلي + بيئة افتراضية** أو **(B) حاوية تطوير VS Code مع Docker**.  
اختر الخيار الأسهل بالنسبة إليك—فكلاهما يقود إلى الدروس نفسها.

## 1. المتطلبات الأساسية

| الأداة               | الإصدار / ملاحظات                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) موصى به؛ الحد الأدنى Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) لعينات TypeScript في الدروس 6–9 و11 |
| **Git**            | الأحدث (يأتي مع Xcode / Git for Windows / مدير الحزم في Linux)                   |
| **VS Code**        | اختياري لكنه موصى به <https://code.visualstudio.com>                             |
| **Docker Desktop** | *فقط* للخيار B. تثبيت مجاني: <https://docs.docker.com/desktop/>                |

> 💡 **نصيحة** – تحقّق من الأدوات في الطرفية:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

بالنسبة إلى عينات TypeScript، تحقّق من `node --version` قبل تثبيت التبعيات. في مجلد كل عينة، شغّل `npm ci`, `npm run build`، و `npm start`. احتفظ بمصرّف TypeScript 5 المضمّن: تستخدم العينات `ts-node`، الذي يحتاج إلى واجهة برمجة التطبيقات الخاصة بالمصرّف التي لا يوفرها TypeScript 7.

يتلقى Python 3.14 إصلاحات للأخطاء وتحديثات أمنية من مشروع Python. ويظل Python
3.12 و3.13 مدعومين بالتحديثات الأمنية، لكنهما ليسا الخيار الموصى به
لبدء بيئة جديدة. راجع [حالة إصدارات Python](https://devguide.python.org/versions/)
عند اختيار مفسّر.

ابدأ بالإصدار الموصى به بدلاً من افتراض أن إصدار Python الأحدث
يتوفر له حزم لكل درس. وعلى وجه الخصوص، تحتاج مكتبة FAISS المستخدمة في الدرس 20
إلى إصدار مُعدّ لنسخة Python ونظام التشغيل لديك.

## 2. الخيار A – Python أصلي (الأسرع)

### الخطوة 1: استنسخ هذا المستودع

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### الخطوة 2: أنشئ بيئة افتراضية وفعّلها

أولاً، شغّل `python --version` للتحقق من المفسّر الذي تستخدمه طرفيتك.
إذا كنت تحدّث بيئة موجودة، فأنشئ بيئة جديدة باستخدام تثبيت Python الأحدث
بدلاً من نسخ البيئة القديمة. تحافظ البيئة الافتراضية
على فصل حزم هذه الدورة عن المشاريع الأخرى.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ يُفترض أن يبدأ موجّه الأوامر الآن بـ (.venv)—وهذا يعني أنك داخل البيئة.

### الخطوة 3: ثبّت التبعيات

```bash
python -m pip install -r requirements.txt
python -m pip check
```

إذا كان لأحد الدروس ملف `requirements.txt`خاص به، فأنشئ بيئة افتراضية منفصلة
لذلك الدرس وثبّت ذلك الملف بدلاً من ذلك. يحافظ هذا على تجميع إصدارات SDK الخاصة به؛
فعلى سبيل المثال، يستخدم الدرس 17 حزمة Agent Framework محددة الإصدارات بشكل منفصل.

انتقل إلى القسم 3 بشأن [مفاتيح API](#3-add-your-api-keys)

## 2. الخيار B – حاوية تطوير VS Code (Docker)

أعددنا هذا المستودع والدورة باستخدام [حاوية تطوير](https://containers.dev?WT.mc_id=academic-105485-koreyst) تحافظ على أدوات .NET وNode.js وJava في صورة Universal وتختار Python 3.14.11. يوجد الإعداد في `.devcontainer/devcontainer.json`. عند فتح دفتر ملاحظات، اختر نواة **Python (لدورة GenAI)** .

>**لماذا تختار هذا الخيار؟?**
>بيئة مطابقة لـ Codespaces؛ دون اختلافات في التبعيات.

### الخطوة 0: ثبّت الإضافات

تحقّق من أن ```docker --version``` Docker Desktop يعمل.
إضافة VS Code Remote – Containers (المعرّف: ms-vscode-remote.remote-containers).

### الخطوة 1: افتح المستودع في VS Code

ملف ▸ فتح مجلد… → generative-ai-for-beginners

يكتشف VS Code ملف .devcontainer/ ويعرض مطالبة.

### الخطوة 2: أعد الفتح في الحاوية

انقر على «إعادة الفتح في الحاوية». قد يستغرق البناء الأول عدة دقائق أثناء تثبيت Python وحزم الدورة.
عندما يظهر موجّه الطرفية، ستكون داخل الحاوية.

## 2. الخيار C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) هو مُثبّت خفيف لتثبيت [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)وPython، بالإضافة إلى بعض الحزم.
إن Conda بحد ذاته مدير حزم، يسهّل إعداد بيئات Python المختلفة [**الافتراضية**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) والتبديل بينها وبين الحزم. كما أنه مفيد لتثبيت الحزم غير المتاحة عبر `pip`.

### الخطوة 0: ثبّت Miniconda

اتبع [دليل تثبيت MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) لإعداده.

```bash
conda --version
```

### الخطوة 1: أنشئ بيئة افتراضية

استخدم الملف المرفق `.devcontainer/environment.yml` من جذر المستودع.

### الخطوة 2: جهّز ملف البيئة

يختار الملف أحدث إصدار تصحيحي متاح من Python 3.14 في قناة Conda `defaults`
. قد تصدر حزم Conda بعد إصدار Python.org؛ استخدم الخيار A
إذا كنت بحاجة إلى مفسّر Python 3.14.11 المحدد فوراً.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### الخطوة 3: أنشئ بيئة Conda

شغّل الأوامر أدناه في/طرفية سطر الأوامر

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

راجع [دليل بيئات Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) إذا واجهت أي مشكلات.

## 2. الخيار D – Jupyter التقليدي / Jupyter Lab (في متصفحك)

> **لمن يناسب هذا؟?**  
> لكل من يفضّل واجهة Jupyter التقليدية أو يريد تشغيل دفاتر الملاحظات من دون VS Code.  

### الخطوة 1: تأكّد من تثبيت Jupyter

لبدء Jupyter محلياً، انتقل إلى/سطر الأوامر في الطرفية، وانتقل إلى مجلد الدورة، ثم نفّذ:

```bash
jupyter notebook
```

أو

```bash
jupyterhub
```

سيؤدي هذا إلى تشغيل مثيل Jupyter، وسيظهر عنوان URL للوصول إليه في نافذة سطر الأوامر.

بعد فتح عنوان URL، سترى مخطط الدورة وستتمكن من الانتقال إلى أي `*.ipynb` ملف. على سبيل المثال، `08-building-search-applications/python/oai-solution.ipynb`.

## 3. أضف مفاتيح API الخاصة بك

من المهم الحفاظ على أمان مفاتيح API عند إنشاء أي نوع من التطبيقات. نوصي بعدم تخزين أي مفاتيح API مباشرةً في التعليمات البرمجية. وقد يؤدي إيداع هذه المعلومات في مستودع عام إلى مشكلات أمنية، بل وإلى تكاليف غير مرغوب فيها إذا أساء أحد استخدامها.
إليك دليلاً خطوة بخطوة لإنشاء ملف `.env` لـ Python وإضافة بيانات اعتماد Microsoft Foundry Models:

> **ملاحظة:** يستخدم هذا الدليل [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [يستخدم الدرس 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) الحد الأدنى نفسه لإصدار Python والمصادقة عبر Microsoft Entra ID بدلاً من مفاتيح API للنموذج؛ اتبع إعداد الدرس نفسه. أتفضّل العمل دون اتصال بالكامل؟ راجع [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **انتقل إلى مجلد مشروعك**: افتح الطرفية أو موجه الأوامر وانتقل إلى المجلد الجذر لمشروعك، حيث تريد إنشاء الملف `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **أنشئ الملف `.env` الملف**: استخدم محرر النصوص المفضّل لديك لإنشاء ملف جديد باسم `.env`. إذا كنت تستخدم سطر الأوامر، يمكنك استخدام `touch` (على الأنظمة المستندة إلى Unix) أو `echo` (على Windows):

   الأنظمة المستندة إلى Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **حرّر الملف `.env` الملف**: افتح الملف `.env` في محرر نصوص (مثل VS Code أو Notepad++ أو أي محرر آخر). أضف الأسطر التالية إلى الملف، واستبدل العناصر النائبة بنقطة نهاية مشروع Microsoft Foundry ومفتاح API الفعليين:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **احفظ الملف**: احفظ التغييرات وأغلق محرر النصوص.

5. **ثبّت `python-dotenv`**: إذا لم تكن قد فعلت ذلك من قبل، فستحتاج إلى تثبيت حزمة `python-dotenv` لتحميل متغيرات البيئة من ملف `.env` إلى تطبيق Python. يمكنك تثبيتها باستخدام `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **حمّل متغيرات البيئة في برنامج Python النصي**: في برنامج Python النصي، استخدم حزمة `python-dotenv` لتحميل متغيرات البيئة من ملف `.env` :

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

هذا كل شيء! لقد أنشأت بنجاح ملف `.env` وأضفت بيانات اعتماد Microsoft Foundry Models وحمّلتها إلى تطبيق Python.

🔐 لا تُودِع ملف .env مطلقاً—فهو مُدرج بالفعل في .gitignore.
تجد تعليمات المزوّد الكاملة في [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. ما الخطوة التالية؟

| أريد أن…          | انتقل إلى…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ابدأ الدرس 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| إعداد مزوّد LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| تعرّف إلى متعلمين آخرين | [انضم إلى Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. استكشاف الأخطاء وإصلاحها

| العَرَض                                   | الحل                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | أضف Python إلى PATH أو أعد فتح الطرفية بعد التثبيت            |
| `pip` تعذّر إنشاء العجلات (Windows)       | `pip install --upgrade pip setuptools wheel` ثم أعد المحاولة.        |
| `ModuleNotFoundError: dotenv`             | شغّل `pip install -r requirements.txt` (لم تُثبّت البيئة).   |
| فشل بناء Docker *لا توجد مساحة كافية*        | Docker Desktop ▸ *الإعدادات* ▸ *الموارد* → زد مساحة القرص. |
| يواصل VS Code طلب إعادة الفتح         | قد يكون لديك الخياران مفعّلين؛ اختر أحدهما (venv **أو** الحاوية)|
| خطأ OpenAI 401 / أخطاء 429                   | تحقّق من `OPENAI_API_KEY` القيمة / وحدود معدل الطلبات.             |
| تعذّر على Conda العثور على إصدار Python المطلوب    | تحقّق من الإصدارات المتاحة في القناة المحددة، أو استخدم الخيار A للحصول على إصدار Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->