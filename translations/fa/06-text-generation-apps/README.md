# ساخت برنامه‌های تولید متن

[![ساخت برنامه‌های تولید متن](../../../translated_images/fa/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(برای تماشای ویدیوی این درس، روی تصویر بالا کلیک کنید)_

تا اینجای دوره دیده‌اید که مفاهیم اساسی مانند پرامپت‌ها و حتی یک حوزه کامل به نام «مهندسی پرامپت» وجود دارند. بسیاری از ابزارهایی که می‌توانید با آن‌ها تعامل کنید، مانند ChatGPT، Office 365، Microsoft Power Platform و غیره، به شما امکان می‌دهند با استفاده از پرامپت‌ها کاری را انجام دهید.

برای افزودن چنین قابلیتی به یک برنامه، باید مفاهیمی مانند پرامپت و تکمیل متن را درک کنید و کتابخانه‌ای برای کار انتخاب کنید. این دقیقاً همان چیزی است که در این فصل خواهید آموخت.

## مقدمه

در این فصل، شما:

- با کتابخانه openai و مفاهیم اصلی آن آشنا می‌شوید.
- با استفاده از openai یک برنامه تولید متن می‌سازید.
- می‌آموزید چگونه از مفاهیمی مانند پرامپت، دما و توکن برای ساخت یک برنامه تولید متن استفاده کنید.

## اهداف یادگیری

در پایان این درس، می‌توانید:

- توضیح دهید برنامه تولید متن چیست.
- با استفاده از openai یک برنامه تولید متن بسازید.
- برنامه خود را طوری پیکربندی کنید که از توکن‌های بیشتر یا کمتری استفاده کند و دما را نیز برای تولید خروجی متنوع تغییر دهید.

## برنامه تولید متن چیست؟

معمولاً وقتی برنامه‌ای می‌سازید، نوعی رابط مانند موارد زیر دارد:

- مبتنی بر فرمان. برنامه‌های کنسولی نمونه‌های رایجی هستند که در آن‌ها فرمانی را تایپ می‌کنید و برنامه کاری را انجام می‌دهد. برای مثال، `git` یک برنامه مبتنی بر فرمان است.
- رابط کاربری (UI). برخی برنامه‌ها رابط کاربری گرافیکی دارند (GUIs) که در آن‌ها روی دکمه‌ها کلیک می‌کنید، متن وارد می‌کنید، گزینه‌ها را انتخاب می‌کنید و کارهای دیگری انجام می‌دهید.

### برنامه‌های کنسولی و دارای رابط کاربری محدود هستند

آن را با یک برنامه مبتنی بر فرمان مقایسه کنید که در آن فرمانی را تایپ می‌کنید:

- **محدود است**. نمی‌توانید هر فرمانی را تایپ کنید، بلکه فقط فرمان‌هایی را می‌توانید وارد کنید که برنامه از آن‌ها پشتیبانی می‌کند.
- **وابسته به زبان است**. برخی برنامه‌ها از زبان‌های زیادی پشتیبانی می‌کنند، اما به‌طور پیش‌فرض برای یک زبان خاص ساخته می‌شوند، حتی اگر بتوانید پشتیبانی از زبان‌های بیشتری را اضافه کنید.

### مزایای برنامه‌های تولید متن

پس یک برنامه تولید متن چه تفاوتی دارد؟

در یک برنامه تولید متن انعطاف‌پذیری بیشتری دارید و به مجموعه‌ای از فرمان‌ها یا یک زبان ورودی خاص محدود نیستید. در عوض، می‌توانید برای تعامل با برنامه از زبان طبیعی استفاده کنید. مزیت دیگر این است که با منبع داده‌ای تعامل می‌کنید که بر اساس مجموعه عظیمی از اطلاعات آموزش دیده است، در حالی که یک برنامه سنتی ممکن است به محتویات یک پایگاه داده محدود باشد.

### با یک برنامه تولید متن چه چیزی می‌توانم بسازم؟

می‌توانید چیزهای زیادی بسازید. برای مثال:

- **چت‌بات**. چت‌باتی که به پرسش‌هایی درباره موضوعاتی مانند شرکت شما و محصولات آن پاسخ می‌دهد، می‌تواند گزینه خوبی باشد.
- **دستیار**. مدل‌های زبانی بزرگ در کارهایی مانند خلاصه‌سازی متن، استخراج بینش از متن، تولید متن‌هایی مانند رزومه و موارد دیگر بسیار توانمند هستند.
- **دستیار کدنویسی**. بسته به مدل زبانی مورد استفاده، می‌توانید یک دستیار کدنویسی بسازید که به شما در نوشتن کد کمک کند. برای مثال، می‌توانید از محصولی مانند GitHub Copilot و همچنین ChatGPT برای کمک به نوشتن کد استفاده کنید.

## چگونه می‌توانم شروع کنم؟

باید راهی برای یکپارچه‌سازی با یک مدل زبانی بزرگ پیدا کنید که معمولاً شامل یکی از دو رویکرد زیر است:

- از یک API استفاده کنید. در این روش درخواست‌های وب را همراه با پرامپت خود می‌سازید و متن تولیدشده را دریافت می‌کنید.
- از یک کتابخانه استفاده کنید. کتابخانه‌ها فراخوانی‌های API را در خود کپسوله می‌کنند و استفاده از آن‌ها را آسان‌تر می‌سازند.

برای Microsoft Foundry، دستورالعمل [راه‌اندازی ارائه‌دهنده و چرخه عمر](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
را پیش از استقرار دنبال کنید. نمونه [دستورالعمل مستقل Python](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
از کلید مجاز منبع یا [احراز هویت بدون کلید Microsoft Entra ID پشتیبانی می‌کند](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
این تغییر روش احراز هویت فقط برای این اسکریپت اعمال می‌شود؛ نوت‌بوک‌ها و
مثال‌های TypeScript همچنان از تنظیمات مبتنی بر کلید مستندشده خود استفاده می‌کنند.

## کتابخانه‌ها/SDKها

چند کتابخانه شناخته‌شده برای کار با مدل‌های زبانی بزرگ وجود دارد، مانند:

- **openai**, این کتابخانه اتصال به مدل و ارسال پرامپت‌ها را آسان می‌کند.

همچنین کتابخانه‌هایی وجود دارند که در سطح بالاتری عمل می‌کنند، مانند:

- **Langchain**. Langchain شناخته‌شده است و از Python پشتیبانی می‌کند.
- **Semantic Kernel**. Semantic Kernel کتابخانه‌ای از Microsoft است که از زبان‌های C#، Python و Java پشتیبانی می‌کند.

## اولین برنامه با استفاده از openai

بیایید ببینیم چگونه می‌توانیم اولین برنامه خود را بسازیم، به چه کتابخانه‌هایی نیاز داریم، چقدر کار لازم است و موارد دیگر.

### نصب openai

کتابخانه‌های زیادی برای تعامل با OpenAI یا Azure OpenAI وجود دارند. همچنین می‌توان از زبان‌های برنامه‌نویسی متعددی مانند C#، Python، JavaScript، Java و غیره استفاده کرد. ما کتابخانه Python `openai` را انتخاب کرده‌ایم، بنابراین برای نصب آن از `pip` استفاده می‌کنیم.

```bash
pip install openai
```

### ایجاد یک منبع

باید مراحل زیر را انجام دهید:

- یک حساب در Azure ایجاد کنید [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- به Azure OpenAI دسترسی بگیرید. به [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) بروید و درخواست دسترسی دهید.

  > [!NOTE]
  > در زمان نگارش این متن، برای دسترسی به Azure OpenAI باید درخواست بدهید.

- Python را نصب کنید <https://www.python.org/>
- یک منبع Azure OpenAI Service ایجاد کرده باشید. برای آشنایی با نحوه ایجاد منبع، به این راهنما مراجعه کنید: [ایجاد یک منبع](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### یافتن کلید API و نقطه پایانی

در این مرحله، باید به کتابخانه `openai` بگویید از کدام کلید API استفاده کند. برای یافتن کلید API، به بخش «Keys and Endpoint» منبع Azure OpenAI خود بروید و مقدار «Key 1» را کپی کنید.

![صفحه منبع Keys and Endpoint در Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

حالا که این اطلاعات را کپی کرده‌اید، بیایید به کتابخانه‌ها بگوییم از آن‌ها استفاده کنند.

> [!NOTE]
> بهتر است کلید API خود را از کد جدا نگه دارید. می‌توانید این کار را با استفاده از متغیرهای محیطی انجام دهید.
>
> - متغیر محیطی `OPENAI_API_KEY` را روی کلید API خود تنظیم کنید.
>   `export OPENAI_API_KEY='sk-...'`

### انجام تنظیمات Azure

اگر از Azure OpenAI استفاده می‌کنید (که اکنون بخشی از Microsoft Foundry است)، در اینجا نحوه انجام تنظیمات آمده است. ما از کلاینت استاندارد `OpenAI` استفاده می‌کنیم که به نقطه پایانی `/openai/v1/` در Azure OpenAI اشاره می‌کند؛ این نقطه پایانی با Responses API کار می‌کند و نیازی ندارد به `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

در بالا موارد زیر را تنظیم می‌کنیم:

- `api_key`، این کلید API شماست که در Azure Portal یا پورتال Microsoft Foundry یافت می‌شود.
- `base_url`، این نقطه پایانی منبع Foundry شماست که `/openai/v1/` به آن افزوده شده است. نقطه پایانی پایدار v1 در OpenAI و Azure OpenAI بدون نیاز به مدیریت `api_version` کار می‌کند.

> [!NOTE] > `os.environ` متغیرهای محیطی را می‌خواند. می‌توانید از آن برای خواندن متغیرهای محیطی مانند `AZURE_OPENAI_API_KEY` و `AZURE_OPENAI_ENDPOINT`. این متغیرهای محیطی را در ترمینال خود یا با استفاده از کتابخانه‌ای مانند `dotenv`.

## تولید متن

برای تولید متن، از Responses API و متد `responses.create` استفاده کنید. مثالی در ادامه آمده است:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

در کد بالا، یک پاسخ ایجاد می‌کنیم و مدلی را که می‌خواهیم استفاده کنیم و همچنین prompt را به آن می‌دهیم. سپس متن تولیدشده را از طریق `response.output_text`.

### گفت‌وگوهای چندمرحله‌ای

Responses API هم برای تولید متن در یک مرحله و هم برای ساخت چت‌بات‌های چندمرحله‌ای مناسب است؛ برای ساختن یک گفت‌وگو، فهرستی از پیام‌ها را در `input` قرار می‌دهید:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

در فصلی آتی بیشتر دربارهٔ این قابلیت خواهیم گفت.

## تمرین - اولین برنامهٔ تولید متن شما

حالا که یاد گرفتیم چگونه openai را راه‌اندازی و پیکربندی کنیم، وقت آن است که اولین برنامهٔ تولید متن خود را بسازید. برای ساخت برنامه، این مراحل را دنبال کنید:

1. یک محیط مجازی بسازید و openai را نصب کنید:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > اگر از ویندوز استفاده می‌کنید، بنویسید `venv\Scripts\activate` به‌جای `source venv/bin/activate`.

   > [!NOTE]
   > کلید Azure OpenAI خود را با رفتن به [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) پیدا کنید و عبارت `Open AI` را جست‌وجو و گزینهٔ `Open AI resource` را انتخاب کنید و سپس `Keys and Endpoint` را انتخاب کرده و مقدار `Key 1` را کپی کنید.

1. یک فایل _app.py_ بسازید و کد زیر را در آن قرار دهید:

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
   > اگر از OpenAI معمولی (و نه Azure)استفاده می‌کنید، از `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (استفاده نکنید `base_url`) و نام مدلی مانند `gpt-6-luna` را به‌جای نام استقرار وارد کنید. بررسی کنید: [بررسی چرخهٔ عمر مخصوص ارائه‌دهنده](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)؛ Azure و OpenAI مستقیم برنامه‌های زمانی متفاوتی دارند.

   باید خروجی‌ای مشابه نمونهٔ زیر ببینید:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## انواع مختلف prompt برای کاربردهای گوناگون

حالا دیدید که چگونه با استفاده از یک prompt متن تولید کنید. حتی برنامه‌ای دارید که اجرا می‌شود و می‌توانید آن را تغییر دهید تا انواع مختلفی از متن تولید کند.

می‌توان از promptها برای کارهای گوناگونی استفاده کرد. برای مثال:

- **تولید نوعی متن**. برای مثال، می‌توانید شعر، پرسش‌هایی برای یک آزمون و مواردی از این دست تولید کنید.
- **جست‌وجوی اطلاعات**. می‌توانید از promptها برای جست‌وجوی اطلاعات استفاده کنید؛ برای نمونه: «CORS در توسعهٔ وب به چه معناست؟»
- **تولید کد**. می‌توانید با promptها کد تولید کنید؛ برای مثال، یک عبارت باقاعده برای اعتبارسنجی ایمیل‌ها بسازید یا حتی یک برنامهٔ کامل، مانند یک وب‌اپلیکیشن، تولید کنید.

## یک کاربرد عملی‌تر: تولیدکنندهٔ دستور پخت

تصور کنید در خانه موادی دارید و می‌خواهید غذایی درست کنید. برای این کار به دستور پخت نیاز دارید. یکی از راه‌های پیدا کردن دستور پخت، استفاده از موتور جست‌وجو است؛ یا می‌توانید از یک LLM کمک بگیرید.

می‌توانید promptی مانند این بنویسید:

> «۵ دستور پخت غذا با مواد اولیهٔ زیر به من نشان بده: مرغ، سیب‌زمینی و هویج. مواد اولیهٔ استفاده‌شده در هر دستور را فهرست کن.»

با توجه به prompt بالا، ممکن است پاسخی مشابه این دریافت کنید:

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

این نتیجه عالی است؛ حالا می‌دانم چه غذایی درست کنم. در این مرحله، بهبودهای مفیدی که می‌توان در نظر گرفت عبارت‌اند از:

- حذف موادی که دوست ندارم یا به آن‌ها حساسیت دارم.
- تهیهٔ فهرست خرید، اگر همهٔ مواد اولیه را در خانه نداشته باشم.

برای موارد بالا، یک prompt دیگر اضافه کنیم:

> «لطفاً دستورهایی را که سیر دارند حذف کن، چون به سیر حساسیت دارم، و آن را با چیز دیگری جایگزین کن. همچنین، با در نظر گرفتن اینکه مرغ، سیب‌زمینی و هویج را در خانه دارم، برای دستورهای پخت فهرست خرید تهیه کن.»

حالا نتیجهٔ جدیدی دارید، یعنی:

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

این‌ها پنج دستور پخت شما هستند؛ در آن‌ها سیر نیامده و فهرست خرید نیز با در نظر گرفتن چیزهایی که از قبل در خانه دارید تهیه شده است.

## تمرین - ساخت یک تولیدکنندهٔ دستور پخت

حالا که یک سناریو را بررسی کردیم، بیایید کدی بنویسیم که با سناریوی نمایش‌داده‌شده مطابقت داشته باشد. برای این کار، این مراحل را دنبال کنید:

1. از فایل موجود _app.py_ به‌عنوان نقطهٔ شروع استفاده کنید
1. بخش `prompt` را پیدا کنید و کد آن را به شکل زیر تغییر دهید:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   اگر حالا کد را اجرا کنید، باید خروجی‌ای مشابه این ببینید:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > توجه: LLM شما قطعی نیست؛ بنابراین ممکن است هر بار که برنامه را اجرا می‌کنید، نتیجهٔ متفاوتی بگیرید.

   عالی است؛ بیایید ببینیم چطور می‌توانیم اوضاع را بهتر کنیم. برای این کار، باید مطمئن شویم کد انعطاف‌پذیر است تا بتوان مواد اولیه و تعداد دستورهای پخت را تغییر داد.

1. کد را به شکل زیر تغییر می‌دهیم:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   اجرای آزمایشی کد ممکن است این‌طور باشد:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### بهبود با افزودن فیلتر و فهرست خرید

حالا برنامه‌ای کاربردی داریم که می‌تواند دستورهای پخت تولید کند و انعطاف‌پذیر است، چون به ورودی‌های کاربر، هم برای تعداد دستورها و هم برای مواد اولیهٔ مورد استفاده، متکی است.

برای بهبود بیشتر، می‌خواهیم موارد زیر را اضافه کنیم:

- **حذف مواد اولیه با فیلتر**. می‌خواهیم بتوانیم موادی را که دوست نداریم یا به آن‌ها حساسیت داریم حذف کنیم. برای این تغییر، می‌توانیم prompt فعلی را ویرایش کنیم و در انتهای آن شرطی برای فیلتر اضافه کنیم، مانند این:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  در بالا، `{filter}` را به انتهای prompt اضافه می‌کنیم و همچنین مقدار فیلتر را از کاربر می‌گیریم.

  حالا ورودی نمونه هنگام اجرای برنامه می‌تواند به این شکل باشد:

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

  همان‌طور که می‌بینید، همهٔ دستورهایی که شیر دارند حذف شده‌اند. اما اگر به لاکتوز حساسیت دارید، شاید بخواهید دستورهایی را که پنیر دارند نیز حذف کنید؛ بنابراین باید دقیق و روشن باشید.

- **تهیهٔ فهرست خرید**. می‌خواهیم با در نظر گرفتن چیزهایی که از قبل در خانه داریم، فهرست خرید تهیه کنیم.

  برای این قابلیت، می‌توانیم همه‌چیز را در یک prompt حل کنیم یا آن را به دو prompt تقسیم کنیم. بیایید روش دوم را امتحان کنیم. در اینجا پیشنهاد می‌کنیم یک prompt دیگر اضافه کنیم؛ اما برای اینکه این روش کار کند، باید نتیجهٔ prompt قبلی را به‌عنوان زمینه به prompt بعدی بدهیم.

  بخشی از کد را که نتیجهٔ prompt اول را چاپ می‌کند پیدا کنید و کد زیر را پس از آن اضافه کنید:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  به نکتهٔ زیر توجه کنید:

  1. با افزودن نتیجهٔ پرامپت اول به پرامپت جدید، پرامپت تازه‌ای می‌سازیم:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. درخواست تازه‌ای می‌فرستیم، اما این بار تعداد توکن‌هایی را هم که در پرامپت اول درخواست کردیم در نظر می‌گیریم؛ بنابراین این بار می‌گوییم `max_output_tokens` ۱۲۰۰ است.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     حالا با اجرای این کد، به خروجی زیر می‌رسیم:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## تنظیمات خود را بهبود دهید

تا اینجا کدی داریم که کار می‌کند، اما برای بهبود بیشتر، باید چند تغییر در آن بدهیم. برخی از کارهایی که باید انجام دهیم عبارت‌اند از:

- **جدا کردن اطلاعات محرمانه از کد**, مثل کلید API. اطلاعات محرمانه نباید در کد قرار بگیرند و باید در مکانی امن نگهداری شوند. برای جدا کردن اطلاعات محرمانه از کد، می‌توانیم از متغیرهای محیطی و کتابخانه‌هایی مانند `python-dotenv` برای بارگذاری آن‌ها از یک فایل استفاده کنیم. در ادامه می‌بینید که این کار در کد چگونه انجام می‌شود:

  1. یک `.env` فایل با محتوای زیر بسازید:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > توجه داشته باشید که برای Azure OpenAI در Microsoft Foundry، باید متغیرهای محیطی زیر را تنظیم کنید:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     در کد، متغیرهای محیطی را این‌گونه بارگذاری می‌کنید:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **چند نکته دربارهٔ طول توکن**. باید در نظر بگیریم برای تولید متنی که می‌خواهیم، به چند توکن نیاز داریم. توکن‌ها هزینه دارند؛ بنابراین بهتر است تا جای ممکن در تعداد توکن‌های مصرفی صرفه‌جویی کنیم. برای مثال، آیا می‌توانیم پرامپت را طوری بنویسیم که به توکن‌های کمتری نیاز داشته باشد؟

  برای تغییر تعداد توکن‌های مصرفی، می‌توانید از پارامتر `max_output_tokens` استفاده کنید. برای مثال، اگر بخواهید از ۱۰۰ توکن استفاده کنید، این‌طور عمل می‌کنید:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **آزمایش با دما**. تا اینجا به دما اشاره نکرده‌ایم، اما این عامل در عملکرد برنامهٔ ما اهمیت دارد. هرچه مقدار دما بیشتر باشد، خروجی تصادفی‌تر خواهد بود. برعکس، هرچه مقدار دما کمتر باشد، خروجی قابل‌پیش‌بینی‌تر خواهد بود. در نظر بگیرید که آیا می‌خواهید خروجی شما تنوع داشته باشد یا نه.

  برای تغییر دما، می‌توانید از پارامتر `temperature` استفاده کنید. برای مثال، اگر بخواهید دما را روی ۰٫۵ تنظیم کنید، این‌طور عمل می‌کنید:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > توجه داشته باشید که هرچه مقدار به ۱٫۰ نزدیک‌تر باشد، خروجی متنوع‌تر خواهد بود.

- **نمونه‌گیری به مدل و تنظیم استدلال بستگی دارد**. در این مثال‌ها از `gpt-6-luna` با استدلال غیرفعال استفاده شده است. دفترچه‌های یادداشت مربوط به دما و نمونهٔ JavaScript از Chat Completions استفاده می‌کنند؛ بنابراین به‌جای آن، `githubmodels-*` و `reasoning_effort="none"` را تنظیم می‌کنند. هنگام مقایسهٔ دماها، این تنظیم را حفظ کنید. نمونه‌های قدیمی‌تر `max_completion_tokens` از این کنترل‌های نمونه‌گیری پشتیبانی نمی‌کردند و گزینهٔ قبلی Llama میزبانی‌شده، پیش از مهلت بازبینی ما از رده خارج می‌شود. برای مدلی که استدلال در آن فعال است، از این موارد استفاده کنید: `gpt-5-mini` مهندسی پرامپت
  - **- دستورالعمل‌های روشن، مثال‌ها و خروجی ساختاریافته** - پارامترهایی مانند میزان تلاش برای استدلال (به درس [۰۴ - مهندسی پرامپت](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) جایگزین کنترل‌های نمونه‌گیری قدیمی می‌شوند.
  - **کنترل‌های استدلال** - پارامترهایی مانند میزان تلاش برای استدلال/و میزان تفصیل، میان عمق استدلال، تأخیر و هزینه توازن برقرار می‌کنند.

  راهنمای پارامترهای [GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) و [پشتیبانی Azure از استدلال](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) را پیش از تغییر مدل بررسی کنید. مدلی که قابلیت استدلال دارد، لزوماً از کنترل‌های نمونه‌گیری پشتیبانی نمی‌کند. سقف پایین توکن، توکن‌های استدلال را هم در بر می‌گیرد؛ بنابراین در این تمرین‌های کوتاه، استدلال را غیرفعال می‌کنیم تا برای خروجی قابل‌مشاهده جا بماند.

## تکلیف

برای این تکلیف، می‌توانید هر چیزی را که می‌خواهید بسازید.

چند پیشنهاد:

- برنامهٔ تولیدکنندهٔ دستور پخت را تغییر دهید تا بهتر شود. با مقادیر مختلف دما و پرامپت‌ها بازی کنید و ببینید چه چیزی می‌توانید بسازید.
- یک «همراه مطالعه» بسازید. این برنامه باید بتواند به پرسش‌هایی دربارهٔ یک موضوع پاسخ دهد؛ برای مثال، Python. می‌توانید پرامپت‌هایی مثل «موضوع مشخصی در Python چیست؟» داشته باشید یا پرامپتی بنویسید که مثلاً برای موضوعی خاص کد نشان دهد.
- ربات تاریخ بسازید تا تاریخ را زنده کند. به ربات دستور دهید نقش یک شخصیت تاریخی مشخص را بازی کند و دربارهٔ زندگی و زمانه‌اش از او سؤال بپرسید.

## راه‌حل

### همراه مطالعه

در ادامه یک پرامپت آغازین آمده است؛ ببینید چگونه می‌توانید از آن استفاده کنید و آن را مطابق سلیقهٔ خود تغییر دهید.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### ربات تاریخ

چند پرامپت که می‌توانید استفاده کنید:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## سنجش دانش

مفهوم دما چه کاری انجام می‌دهد؟

1. میزان تصادفی بودن خروجی را کنترل می‌کند.
1. اندازهٔ پاسخ را کنترل می‌کند.
1. تعداد توکن‌های مصرفی را کنترل می‌کند.

## 🚀 چالش

هنگام انجام تکلیف، مقادیر مختلف دما را امتحان کنید؛ آن را روی ۰، ۰٫۵ و ۱ تنظیم کنید. به یاد داشته باشید که ۰ کمترین تنوع و ۱ بیشترین تنوع را دارد. کدام مقدار برای برنامهٔ شما بهتر است؟

## آفرین! یادگیری خود را ادامه دهید

پس از تکمیل این درس، مجموعهٔ [یادگیری هوش مصنوعی مولد](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ما را ببینید تا دانش خود را در زمینهٔ هوش مصنوعی مولد ارتقا دهید!

به درس ۷ بروید تا بررسی کنیم چگونه می‌توان [برنامه‌های گفت‌وگو ساخت](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->