# الإعداد المحلي 🖥️

**استخدم هذا الدليل إذا كنت تفضّل تشغيل كل شيء على حاسوبك المحمول.**   
لديك خياران: **(أ) Python أصلي + بيئة افتراضية** أو **(ب) حاوية تطوير VS Code مع Docker**.  
اختر ما تراه أسهل—فالخياران يوصّلانك إلى الدروس نفسها.

**يختلف تشغيل التعليمات البرمجية محليًا عن الاستدلال محليًا.** تثبّت الخيارات أدناه أدوات الدورة
على جهازك؛ وتظل الأمثلة السحابية بحاجة إلى مزوّد الخدمة. للاستدلال على الجهاز،
استخدم البيئة الأصلية و [أداة تشخيص Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
لا يمكن لـ Codespaces الوصول إلى عنوان loopback الخاص بحاسوبك المحمول، كما أن
`localhost` يشير داخل الحاوية إلى تلك الحاوية، لا إلى الجهاز المضيف.

## 1. المتطلبات الأساسية

| الأداة               | الإصدار / ملاحظات                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) موصى به؛ الحد الأدنى Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) لعينات TypeScript في الدروس 6-9 و11 |
| **Git**            | الأحدث (يأتي مع Xcode / Git for Windows / مدير الحزم في Linux)                   |
| **VS Code**        | اختياري، لكن يُنصح به <https://code.visualstudio.com>                             |
| **Docker Desktop** | *فقط* للخيار ب. تثبيت مجاني: <https://docs.docker.com/desktop/>                |

> 💡 **نصيحة** – تحقّق من الأدوات في الطرفية:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

بالنسبة إلى عينات TypeScript، تحقّق من `node --version` قبل تثبيت التبعيات. في دليل كل عينة، شغّل `npm ci`, `npm run build`، ثم `npm start`. احتفظ بمُصرّف TypeScript 5 المضمّن: إذ تستخدم العينات `ts-node`، وهي تحتاج إلى واجهة برمجية للمُصرّف لا توفرها TypeScript 7.

يتلقى Python 3.14 إصلاحات للأخطاء وإصلاحات أمنية من مشروع Python. أما Python
3.12 و3.13 فما زالا مدعومين بإصلاحات أمنية، لكنهما ليسا الخيار الموصى به
للبدء ببيئة جديدة. راجع [حالة إصدارات Python](https://devguide.python.org/versions/)
عند اختيار المفسّر.

ابدأ بالإصدار الموصى به بدل افتراض أن إصدار Python الأحدث
يحتوي على حزم لكل درس. وعلى وجه الخصوص، تحتاج مكتبة FAISS المستخدمة في الدرس 20
إلى إصدار مبني لنسخة Python ونظام التشغيل لديك.

## 2. الخيار أ – Python الأصلي (الأسرع)

### الخطوة 1: استنسخ هذا المستودع

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### الخطوة 2: أنشئ بيئة افتراضية وفعّلها

أولًا، شغّل `python --version` للتحقّق من المفسّر الذي تستخدمه الطرفية.
إذا كنت تحدّث بيئة موجودة، فأنشئ بيئة جديدة باستخدام تثبيت Python الأحدث
بدلًا من نسخ البيئة القديمة. تفصل البيئة الافتراضية
حزم هذه الدورة عن المشاريع الأخرى.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ من المفترض أن يبدأ موجّه الأوامر الآن بـ (.venv)—وهذا يعني أنك داخل البيئة.

### الخطوة 3: ثبّت التبعيات

```bash
python -m pip install -r requirements.txt
python -m pip check
```

إذا كان للدرس ملف `requirements.txt`خاص به، فأنشئ بيئة افتراضية منفصلة
لهذا الدرس وثبّت ذلك الملف بدلًا من ذلك. وبذلك تبقى إصدارات SDK الخاصة به معًا؛
فعلى سبيل المثال، يستخدم الدرس 17 مجموعة Agent Framework بإصدارات محددة على نحو منفصل.

انتقل إلى القسم 3 بشأن [مفاتيح API](#3-add-your-api-keys)

## 2. الخيار ب – حاوية تطوير VS Code (وDocker)

أعددنا هذا المستودع والدورة باستخدام [حاوية تطوير](https://containers.dev?WT.mc_id=academic-105485-koreyst) تحافظ على أدوات .NET وNode.js وJava الخاصة بصورة Universal، وتختار Python 3.14.11. يوجد الإعداد في `.devcontainer/devcontainer.json`. عند فتح دفتر ملاحظات، اختر نواة **Python (لدورة GenAI)** .

>**لماذا تختار هذا الخيار?**
>بيئة مطابقة لـ Codespaces؛ بلا اختلاف في التبعيات.

### الخطوة 0: ثبّت الإضافات

تأكّد من أن Docker Desktop ```docker --version``` يعمل.
إضافة Remote – Containers في VS Code (المعرّف: ms-vscode-remote.remote-containers).

### الخطوة 1: افتح المستودع في VS Code

ملف ▸ فتح مجلد… → generative-ai-for-beginners

يكتشف VS Code ملف .devcontainer/ ويعرض مطالبة.

### الخطوة 2: أعد الفتح داخل الحاوية

انقر على «إعادة الفتح داخل الحاوية». قد يستغرق الإنشاء الأول عدة دقائق أثناء تثبيت Python وحزم الدورة.
عندما يظهر موجّه الطرفية، ستكون داخل الحاوية.

## 2. الخيار ج – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) مثبّت خفيف لتثبيت [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)وPython، بالإضافة إلى بضع حزم.
Conda في حد ذاته مدير حزم، يسهّل إعداد [**البيئات الافتراضية**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) والتبديل بينها، وكذلك بين حزم Python. كما يفيد في تثبيت الحزم غير المتاحة عبر `pip`.

### الخطوة 0: تثبيت Miniconda

اتّبع [دليل تثبيت MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) لإعداده.

```bash
conda --version
```

### الخطوة 1: إنشاء بيئة افتراضية

استخدم ملف `.devcontainer/environment.yml` الموفّر في جذر المستودع.

### الخطوة 2: إعداد ملف البيئة

يختار الملف أحدث إصدار تصحيحي متاح من Python 3.14 في قناة Conda `defaults`
. قد تتوفر حزم Conda بعد إصدار Python.org؛ استخدم الخيار أ
إذا كنت بحاجة إلى مفسّر Python 3.14.11 بالضبط فورًا.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### الخطوة 3: أنشئ بيئة Conda

شغّل الأوامر أدناه في الطرفية، أي/سطر الأوامر

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

راجع [دليل بيئات Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) إذا واجهت أي مشكلات.

## 2. الخيار د – Jupyter التقليدي / Jupyter Lab (في متصفحك)

> **لمن هذا الخيار؟?**  
> لكل من يفضّل واجهة Jupyter التقليدية أو يريد تشغيل دفاتر الملاحظات دون VS Code.  

### الخطوة 1: تأكّد من تثبيت Jupyter

لبدء Jupyter محليًا، انتقل إلى/سطر الأوامر، وانتقل إلى دليل الدورة، ثم نفّذ:

```bash
jupyter notebook
```

أو

```bash
jupyterhub
```

سيؤدي ذلك إلى بدء تشغيل نسخة من Jupyter، وسيظهر عنوان URL اللازم للوصول إليها في نافذة سطر الأوامر.

بعد الوصول إلى عنوان URL، سترى مخطط الدورة وستتمكن من الانتقال إلى أي `*.ipynb` ملف. على سبيل المثال، `08-building-search-applications/python/oai-solution.ipynb`.

## 3. أضف مفاتيح API

من المهم الحفاظ على مفاتيح API آمنة ومحمية عند إنشاء أي نوع من التطبيقات. نوصي بعدم تخزين أي مفاتيح API مباشرةً في التعليمات البرمجية. فقد يؤدي إيداع هذه المعلومات في مستودع عام إلى مشكلات أمنية، بل وحتى تكاليف غير مرغوب فيها إذا أساء أحد استخدامها.
إليك دليلًا خطوة بخطوة لإنشاء ملف `.env` لـ Python وإضافة بيانات اعتماد Microsoft Foundry Models:

> **ملاحظة:** يهيّئ هذا القسم أمثلة [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) المعتمدة على المفاتيح. إذا كان موردك يعطّل مفاتيح API، فلا تفعّلها لأجل الدورة؛ استخدم إعداد [الدرس 06 دون مفتاح](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) أو [الدرس 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). لا يحتاج Foundry Local إلى مفتاح سحابي، لكن تنزيلات/بيئة تشغيل النموذج الأولية تحتاج إلى اتصال بالشبكة، ولم يُتحقق بعد من مدة دعمها في الإصدار الأولي.

1. **انتقل إلى دليل مشروعك**: افتح الطرفية أو موجه الأوامر وانتقل إلى الدليل الجذر لمشروعك، حيث تريد إنشاء ملف `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **أنشئ الملف `.env` «»**: استخدم محرر النصوص الذي تفضّله لإنشاء ملف جديد باسم `.env`. إذا كنت تستخدم سطر الأوامر، فيمكنك استخدام `touch` (على الأنظمة المستندة إلى Unix) أو `echo` (على Windows):

   الأنظمة المستندة إلى Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **حرّر الملف `.env` «»**: افتح ملف `.env` في محرر نصوص (مثل VS Code أو Notepad++ أو أي محرر آخر). أضف الأسطر التالية إلى الملف، واستبدل العناصر النائبة بنقطة نهاية مشروع Microsoft Foundry ومفتاح API الفعليين:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **احفظ الملف**: احفظ التغييرات وأغلق محرر النصوص.

5. **التثبيت `python-dotenv`**: إذا لم تكن قد فعلت ذلك من قبل، فستحتاج إلى تثبيت حزمة `python-dotenv` لتحميل متغيرات البيئة من ملف `.env` إلى تطبيق Python. يمكنك تثبيتها باستخدام `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **تحميل متغيرات البيئة في سكربت Python**: في سكربت Python، استخدم حزمة `python-dotenv` لتحميل متغيرات البيئة من ملف `.env` :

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

🔐 لا تودع ملف .env مطلقًا—فهو مدرج بالفعل في .gitignore.
تجد تعليمات المزوّد الكاملة في [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. ما الخطوة التالية؟

| أريد أن…          | انتقل إلى…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ابدأ الدرس 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| أعدّ موفّر LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| تعرّف إلى متعلمين آخرين | [انضم إلى Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. استكشاف الأخطاء وإصلاحها

| العَرَض                                   | الحل                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | أضف Python إلى PATH أو أعد فتح الطرفية بعد التثبيت            |
| `pip` تعذّر إنشاء ملفات wheel (Windows)       | `pip install --upgrade pip setuptools wheel` ثم أعد المحاولة.        |
| `ModuleNotFoundError: dotenv`             | شغّل `pip install -r requirements.txt` (لم تُثبّت البيئة).   |
| فشل إنشاء Docker *لا توجد مساحة متبقية*        | Docker Desktop ▸ *الإعدادات* ▸ *الموارد* → زد مساحة القرص. |
| يستمر VS Code في المطالبة بإعادة الفتح         | قد يكون كلا الخيارين مفعّلًا؛ اختر أحدهما (venv **أو** الحاوية)|
| أخطاء OpenAI 401 / و429                   | تحقّق من `OPENAI_API_KEY` القيمة / وحدود معدل الطلبات.             |
| تعذّر على Conda العثور على إصدار Python المطلوب    | تحقّق من الإصدارات المتاحة في القناة المحددة، أو استخدم الخيار أ لإصدار Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->