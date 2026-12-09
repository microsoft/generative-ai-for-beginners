# ساخت برنامه‌های تولید متن

[![ساخت برنامه‌های تولید متن](../../../translated_images/fa/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(برای تماشای ویدیوی این درس، روی تصویر بالا کلیک کنید)_

در طول این دوره تا اینجا دیده‌اید که مفاهیم بنیادینی مانند پرامپت‌ها وجود دارند و حتی رشته‌ای کامل به نام «مهندسی پرامپت» شکل گرفته است. بسیاری از ابزارهایی که می‌توانید با آن‌ها تعامل کنید، مانند ChatGPT، Office 365، Microsoft Power Platform و ابزارهای دیگر، از پرامپت‌ها پشتیبانی می‌کنند تا بتوانید کاری را انجام دهید.

برای افزودن چنین تجربه‌ای به یک برنامه، باید مفاهیمی مانند پرامپت‌ها و تکمیل‌ها را درک کنید و کتابخانه‌ای را برای کار انتخاب کنید. دقیقاً همین‌ها را در این فصل یاد خواهید گرفت.

## مقدمه

در این فصل:

- دربارهٔ کتابخانهٔ openai و مفاهیم بنیادین آن یاد می‌گیرید.
- با استفاده از openai یک برنامهٔ تولید متن می‌سازید.
- یاد می‌گیرید چگونه از مفاهیمی مانند پرامپت، دما و توکن‌ها برای ساخت یک برنامهٔ تولید متن استفاده کنید.

## اهداف یادگیری

در پایان این درس، می‌توانید:

- توضیح دهید برنامهٔ تولید متن چیست.
- با استفاده از openai یک برنامهٔ تولید متن بسازید.
- برنامهٔ خود را طوری پیکربندی کنید که از توکن‌های بیشتر یا کمتری استفاده کند و همچنین دما را برای ایجاد خروجی‌های متنوع تغییر دهید.

## برنامهٔ تولید متن چیست؟

معمولاً وقتی برنامه‌ای می‌سازید، نوعی رابط دارد، مانند موارد زیر:

- مبتنی بر فرمان. برنامه‌های کنسولی نمونه‌ای از برنامه‌های معمولی هستند که در آن‌ها فرمانی را تایپ می‌کنید و برنامه کاری را انجام می‌دهد. برای مثال، `git` یک برنامهٔ مبتنی بر فرمان است.
- رابط کاربری (UI). بعضی برنامه‌ها رابط‌های کاربری گرافیکی (GUIs) دارند که در آن‌ها روی دکمه‌ها کلیک می‌کنید، متن وارد می‌کنید، گزینه‌ها را انتخاب می‌کنید و کارهای دیگری انجام می‌دهید.

### برنامه‌های کنسولی و رابط کاربری محدودیت دارند

این را با یک برنامهٔ مبتنی بر فرمان مقایسه کنید که در آن فرمانی را تایپ می‌کنید:

- **محدود است**. نمی‌توانید هر فرمانی را تایپ کنید، فقط فرمان‌هایی را می‌توانید وارد کنید که برنامه از آن‌ها پشتیبانی می‌کند.
- **وابسته به زبان خاص است**. بعضی برنامه‌ها از زبان‌های زیادی پشتیبانی می‌کنند، اما برنامه به‌طور پیش‌فرض برای یک زبان خاص ساخته شده است، حتی اگر بتوانید پشتیبانی از زبان‌های بیشتری به آن اضافه کنید.

### مزایای برنامه‌های تولید متن

پس برنامهٔ تولید متن چه تفاوتی دارد؟

در یک برنامهٔ تولید متن، انعطاف‌پذیری بیشتری دارید و به مجموعه‌ای از فرمان‌ها یا یک زبان ورودی خاص محدود نیستید. در عوض، می‌توانید با زبان طبیعی با برنامه تعامل کنید. مزیت دیگر این است که از همان ابتدا با یک منبع داده تعامل می‌کنید که با مجموعهٔ عظیمی از اطلاعات آموزش دیده است، درحالی‌که ممکن است یک برنامهٔ سنتی به محتوای موجود در پایگاه داده محدود باشد.

### با برنامهٔ تولید متن چه چیزی می‌توانم بسازم؟

می‌توانید چیزهای زیادی بسازید. برای مثال:

- **چت‌بات**. چت‌باتی که به پرسش‌هایی دربارهٔ موضوعاتی مانند شرکت شما و محصولاتش پاسخ می‌دهد، می‌تواند انتخاب خوبی باشد.
- **دستیار**. مدل‌های زبانی بزرگ (LLMها) در کارهایی مانند خلاصه‌سازی متن، استخراج بینش از متن، تولید متونی مانند رزومه و موارد دیگر بسیار خوب عمل می‌کنند.
- **دستیار کدنویسی**. بسته به مدل زبانی‌ای که استفاده می‌کنید، می‌توانید دستیار کدنویسی‌ای بسازید که به نوشتن کد کمک کند. برای مثال، می‌توانید از محصولی مانند GitHub Copilot و همچنین ChatGPT برای کمک به نوشتن کد استفاده کنید.

## چطور شروع کنم؟

برای این کار، باید راهی برای یکپارچه‌سازی با یک LLM پیدا کنید که معمولاً شامل دو روش زیر است:

- استفاده از API. در این روش، درخواست‌های وب را همراه با پرامپت خود می‌سازید و متن تولیدشده را دریافت می‌کنید.
- استفاده از کتابخانه. کتابخانه‌ها کمک می‌کنند فراخوانی‌های API را کپسوله کنید و استفاده از آن‌ها را آسان‌تر می‌کنند.

## کتابخانه‌ها/کیت‌های توسعهٔ نرم‌افزار

چند کتابخانهٔ شناخته‌شده برای کار با LLMها وجود دارد، مانند:

- **openai**، این کتابخانه اتصال به مدل و ارسال پرامپت‌ها را آسان می‌کند.

همچنین کتابخانه‌هایی وجود دارند که در سطح بالاتری عمل می‌کنند، مانند:

- **Langchain**. Langchain شناخته‌شده است و از Python پشتیبانی می‌کند.
- **Semantic Kernel**. Semantic Kernel کتابخانه‌ای از Microsoft است که از زبان‌های C#، Python و Java پشتیبانی می‌کند.

## نخستین برنامه با openai

بیایید ببینیم چطور می‌توانیم نخستین برنامه‌مان را بسازیم، به چه کتابخانه‌هایی نیاز داریم، چه مقدار کار لازم است و موارد دیگر.

### نصب openai

کتابخانه‌های زیادی برای تعامل با OpenAI یا Azure OpenAI وجود دارند. همچنین می‌توان از زبان‌های برنامه‌نویسی متعددی مانند C#، Python، JavaScript، Java و زبان‌های دیگر استفاده کرد. ما کتابخانهٔ Python یعنی `openai` را انتخاب کرده‌ایم؛ بنابراین برای نصب آن از `pip` استفاده می‌کنیم.

```bash
pip install openai
```

### ایجاد یک منبع

باید مراحل زیر را انجام دهید:

- در Azure حسابی ایجاد کنید [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- به Azure OpenAI دسترسی پیدا کنید. به [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) بروید و درخواست دسترسی کنید.

  > [!NOTE]
  > هنگام نگارش این متن، باید برای دسترسی به Azure OpenAI درخواست ثبت کنید.

- Python را نصب کنید <https://www.python.org/>
- یک منبع Azure OpenAI Service ایجاد کنید. برای آشنایی با نحوهٔ [ایجاد منبع](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst)، این راهنما را ببینید.

### یافتن کلید API و نقطهٔ پایانی

در این مرحله، باید به کتابخانهٔ `openai` خود بگویید از کدام کلید API استفاده کند. برای یافتن کلید API، به بخش «Keys and Endpoint» منبع Azure OpenAI خود بروید و مقدار «Key 1» را کپی کنید.

![پنل منبع Keys and Endpoint در Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

حالا که این اطلاعات را کپی کرده‌اید، به کتابخانه‌ها می‌گوییم از آن استفاده کنند.

> [!NOTE]
> بهتر است کلید API را از کد خود جدا نگه دارید. می‌توانید این کار را با استفاده از متغیرهای محیطی انجام دهید.
>
> - متغیر محیطی `OPENAI_API_KEY` را روی کلید API خود تنظیم کنید.
>   `export OPENAI_API_KEY='sk-...'`

### تنظیم پیکربندی Azure

اگر از Azure OpenAI (که اکنون بخشی از Microsoft Foundry است) استفاده می‌کنید، روش تنظیم پیکربندی به این صورت است. ما از کلاینت استاندارد `OpenAI` استفاده می‌کنیم که به نقطهٔ پایانی `/openai/v1/` در Azure OpenAI اشاره می‌کند. این کلاینت با Responses API کار می‌کند و به `api_version` نیاز ندارد:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

در بالا، موارد زیر را تنظیم می‌کنیم:

- `api_key`، این کلید API شماست که در Azure Portal یا پورتال Microsoft Foundry پیدا می‌شود.
- `base_url`، این نقطهٔ پایانی منبع Foundry شماست که `/openai/v1/` به آن افزوده شده است. نقطهٔ پایانی پایدار v1 با OpenAI و Azure OpenAI کار می‌کند و به مدیریت `api_version` نیازی ندارد.

> [!NOTE] > `os.environ` متغیرهای محیطی را می‌خواند. می‌توانید از آن برای خواندن متغیرهای محیطی مانند `AZURE_OPENAI_API_KEY` و `AZURE_OPENAI_ENDPOINT` استفاده کنید. این متغیرهای محیطی را در ترمینال خود یا با استفاده از کتابخانه‌ای مانند `dotenv` تنظیم کنید.

## تولید متن

برای تولید متن، از Responses API و متد `responses.create` استفاده کنید. در اینجا نمونه‌ای آمده است:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

در کد بالا، یک پاسخ می‌سازیم و مدل موردنظرمان و prompt را به آن می‌دهیم. سپس متن تولیدشده را از طریق `response.output_text`.

### گفت‌وگوهای چندنوبتی

Responses API هم برای تولید متن تک‌نوبتی و هم برای ربات‌های گفت‌وگویی چندنوبتی مناسب است؛ برای ساختن یک گفت‌وگو، فهرستی از پیام‌ها را در `input` قرار می‌دهید:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

در فصلی که به‌زودی منتشر می‌شود، بیشتر با این قابلیت آشنا خواهید شد.

## تمرین - اولین برنامهٔ تولید متن شما

حالا که یاد گرفتیم چطور openai را راه‌اندازی و پیکربندی کنیم، وقت آن است که اولین برنامهٔ تولید متن خود را بسازید. برای ساخت برنامه، این مراحل را دنبال کنید:

1. یک محیط مجازی بسازید و openai را نصب کنید:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > اگر از Windows استفاده می‌کنید، تایپ کنید `venv\Scripts\activate` به‌جای `source venv/bin/activate`.

   > [!NOTE]
   > برای پیدا کردن کلید Azure OpenAI خود، به [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) بروید و عبارت `Open AI` را جست‌وجو کنید و `Open AI resource` را انتخاب کنید و سپس `Keys and Endpoint` را انتخاب `Key 1` و مقدار آن را کپی کنید.

1. یک فایلِ _app.py_ بسازید و کد زیر را در آن قرار دهید:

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
   > اگر از OpenAI معمولی (نه Azure)استفاده می‌کنید، از `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (استفاده نکنید و `base_url`) نام مدلی مانند `gpt-5-mini` را به‌جای نام استقرار وارد کنید.

   باید خروجی‌ای شبیه این ببینید:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## انواع مختلف prompt برای کارهای مختلف

حالا دیدید که چطور با استفاده از یک prompt متن تولید کنید. حتی برنامه‌ای دارید که اجرا می‌شود و می‌توانید آن را تغییر دهید تا انواع مختلفی از متن تولید کند.

از promptها می‌توان برای انواع‌واقسام کارها استفاده کرد. برای مثال:

- **تولید یک نوع متن**. برای مثال، می‌توانید شعر یا پرسش‌هایی برای یک آزمون و مانند آن تولید کنید.
- **یافتن اطلاعات**. می‌توانید از promptها برای پیدا کردن اطلاعات استفاده کنید؛ مثلاً: «CORS در توسعهٔ وب به چه معناست؟»
- **تولید کد**. می‌توانید از promptها برای تولید کد استفاده کنید؛ برای مثال، ساختن یک عبارت باقاعده برای اعتبارسنجی ایمیل‌ها، یا حتی تولید یک برنامهٔ کامل مثل یک برنامهٔ وب.

## یک کاربرد عملی‌تر: تولیدکنندهٔ دستور پخت

تصور کنید در خانه مواد اولیه‌ای دارید و می‌خواهید غذایی بپزید. برای این کار به یک دستور پخت نیاز دارید. برای پیدا کردن دستور پخت می‌توانید از موتور جست‌وجو استفاده کنید یا از یک LLM کمک بگیرید.

می‌توانید promptی مانند این بنویسید:

> «۵ دستور پخت برای غذایی با مواد اولیهٔ زیر به من نشان بده: مرغ، سیب‌زمینی و هویج. مواد اولیهٔ استفاده‌شده در هر دستور پخت را فهرست کن.»

با توجه به prompt بالا، ممکن است پاسخی شبیه این دریافت کنید:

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

این نتیجه عالی است؛ حالا می‌دانم چه چیزی بپزم. در این مرحله، این بهبودها می‌توانند مفید باشند:

- حذف موادی که دوست ندارم یا به آن‌ها حساسیت دارم.
- تهیهٔ فهرست خرید، اگر همهٔ مواد اولیه را در خانه نداشته باشم.

برای موارد بالا، بیایید یک prompt دیگر اضافه کنیم:

> «لطفاً دستورهای پختی را که سیر دارند حذف کن، چون به آن حساسیت دارم، و آن را با چیز دیگری جایگزین کن. همچنین، با در نظر گرفتن اینکه مرغ، سیب‌زمینی و هویج را از قبل در خانه دارم، فهرست خریدی برای دستورهای پخت تهیه کن.»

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

این هم پنج دستور پخت شما؛ هیچ‌کدام سیر ندارند و فهرست خرید هم با توجه به چیزهایی که از قبل در خانه دارید تهیه شده است.

## تمرین - ساخت یک تولیدکنندهٔ دستور پخت

حالا که یک سناریو را بررسی کردیم، بیایید کدی بنویسیم که با سناریوی نمایش‌داده‌شده مطابقت داشته باشد. برای این کار، مراحل زیر را دنبال کنید:

1. از فایل موجودِ _app.py_ به‌عنوان نقطهٔ شروع استفاده کنید
1. متغیر `prompt` را پیدا کنید و کد آن را به شکل زیر تغییر دهید:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   اگر حالا کد را اجرا کنید، باید خروجی‌ای شبیه این ببینید:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > توجه: LLM شما غیرقطعی است، بنابراین ممکن است هر بار که برنامه را اجرا می‌کنید، نتایج متفاوتی بگیرید.

   عالی است، بیایید ببینیم چطور می‌توانیم کار را بهتر کنیم. برای بهبود کار، می‌خواهیم مطمئن شویم که کد انعطاف‌پذیر است تا بتوان مواد اولیه و تعداد دستورهای پخت را تغییر داد.

1. بیایید کد را به شکل زیر تغییر دهیم:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   اجرای آزمایشی کد می‌تواند چنین چیزی به نظر برسد:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### بهبود با افزودن فیلتر و فهرست خرید

حالا برنامه‌ای داریم که کار می‌کند و می‌تواند دستورهای پخت تولید کند. این برنامه انعطاف‌پذیر است، چون ورودی‌های کاربر، هم تعداد دستورهای پخت و هم مواد اولیهٔ مورد استفاده، را می‌گیرد.

برای بهبود بیشتر، می‌خواهیم موارد زیر را اضافه کنیم:

- **حذف مواد اولیه با فیلتر**. می‌خواهیم بتوانیم موادی را که دوست نداریم یا به آن‌ها حساسیت داریم حذف کنیم. برای این تغییر، می‌توانیم prompt موجودمان را ویرایش کنیم و در انتهای آن شرط فیلتر اضافه کنیم، به این شکل:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  در بالا، `{filter}` را به انتهای prompt اضافه می‌کنیم و مقدار فیلتر را هم از کاربر می‌گیریم.

  حالا ورودی نمونهٔ برنامه می‌تواند چنین چیزی باشد:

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

  همان‌طور که می‌بینید، دستورهای پختی که شیر دارند حذف شده‌اند. اما اگر به لاکتوز حساسیت دارید، شاید بخواهید دستورهای پختی را که پنیر دارند هم حذف کنید؛ پس باید دقیق‌تر مشخص کنید.

- **تهیهٔ فهرست خرید**. می‌خواهیم با در نظر گرفتن چیزهایی که از قبل در خانه داریم، فهرست خرید تهیه کنیم.

  برای این قابلیت، می‌توانیم تلاش کنیم همه‌چیز را در یک prompt حل کنیم یا کار را به دو prompt تقسیم کنیم. بیایید روش دوم را امتحان کنیم. در اینجا پیشنهاد می‌کنیم یک prompt دیگر اضافه کنیم، اما برای اینکه این روش کار کند، باید نتیجهٔ prompt اول را به‌عنوان زمینه به prompt دوم اضافه کنیم.

  بخشی از کد را که نتیجهٔ prompt اول را چاپ می‌کند پیدا کنید و کد زیر را پس از آن اضافه کنید:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  به این نکته توجه کنید:

  1. با افزودن نتیجهٔ prompt اول به prompt جدید، یک prompt تازه می‌سازیم:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. درخواست جدیدی می‌فرستیم و تعداد توکن‌هایی را هم که در prompt اول درخواست کردیم در نظر می‌گیریم؛ بنابراین این بار می‌گوییم `max_output_tokens` برابر با ۱۲۰۰ است.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     با اجرای آزمایشی این کد، حالا به خروجی زیر می‌رسیم:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## بهبود تنظیمات شما

چیزی که تا اینجا داریم کدی است که کار می‌کند، اما چند تغییر کوچک هست که باید برای بهبود بیشتر انجام دهیم. برخی از کارهایی که باید انجام دهیم عبارت‌اند از:

- **جدا کردن اسرار از کد**، مانند کلید API. اسرار نباید در کد باشند و باید در مکانی امن ذخیره شوند. برای جدا کردن اسرار از کد، می‌توانیم از متغیرهای محیطی و کتابخانه‌هایی مانند `python-dotenv` استفاده کنیم تا آن‌ها را از یک فایل بارگیری کنیم. کد به این شکل خواهد بود:

  1. یک فایل `.env` با محتوای زیر ایجاد کنید:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > توجه کنید که برای Azure OpenAI در Microsoft Foundry، باید متغیرهای محیطی زیر را تنظیم کنید:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     در کد، متغیرهای محیطی را به این شکل بارگیری می‌کنید:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **نکته‌ای دربارهٔ طول توکن**. باید در نظر بگیریم برای تولید متن موردنظرمان به چند توکن نیاز داریم. توکن‌ها هزینه دارند، پس تا جایی که ممکن است باید سعی کنیم در تعداد توکن‌هایی که استفاده می‌کنیم صرفه‌جویی کنیم. برای مثال، آیا می‌توانیم دستور را طوری بیان کنیم که از توکن‌های کمتری استفاده کنیم؟

  برای تغییر تعداد توکن‌های استفاده‌شده، می‌توانید از پارامتر `max_output_tokens` استفاده کنید. برای مثال، اگر بخواهید از ۱۰۰ توکن استفاده کنید، این کار را انجام می‌دهید:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **آزمایش با دما**. تا اینجا به دما اشاره نکرده‌ایم، اما این عامل برای عملکرد برنامهٔ ما اهمیت دارد. هرچه مقدار دما بالاتر باشد، خروجی تصادفی‌تر خواهد بود. برعکس، هرچه مقدار دما پایین‌تر باشد، خروجی قابل‌پیش‌بینی‌تر خواهد بود. در نظر بگیرید که آیا می‌خواهید خروجی شما تنوع داشته باشد یا نه.

  برای تغییر دما، می‌توانید از پارامتر `temperature` استفاده کنید. برای مثال، اگر بخواهید از دمای ۰٫۵ استفاده کنید، این کار را انجام می‌دهید:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > توجه کنید که هرچه مقدار به ۱٫۰ نزدیک‌تر باشد، خروجی متنوع‌تر خواهد بود.

- **مدل‌های استدلالی از `temperature` استفاده نمی‌کنند**. این تغییر مهمی در سال ۲۰۲۶ است. مدل‌های فعلی و منسوخ‌نشده در Microsoft Foundry، **مدل‌های استدلالی** هستند (خانوادهٔ GPT-5 و سری o) و **از `temperature` یا `top_p` پشتیبانی نمی‌کنند** (و همچنین از `max_tokens` پشتیبانی نمی‌کنند؛ از `max_output_tokens` استفاده کنید). اگر `temperature` را به `gpt-5-mini` بفرستید، خطای «پارامتر پشتیبانی نمی‌شود» دریافت خواهید کرد. بنابراین برای آزمایش نمونهٔ دمای بالا، آن را به مدلی هدایت کنید که هنوز از کنترل‌های نمونه‌گیری پشتیبانی می‌کند؛ برای مثال، یک مدل باز **Llama** مانند `Llama-3.3-70B-Instruct` از [فهرست مدل‌های Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) که ازطریق نقطهٔ پایانی Foundry Models / Azure AI Inference فراخوانی می‌شود (به همان شیوهٔ نمونه‌های `githubmodels-*`). برای مدل‌های استدلالی مانند GPT-5، خروجی را به شکل دیگری هدایت می‌کنید:
  - **مهندسی دستور** - دستورالعمل‌های روشن، نمونه‌ها و خروجی ساختاریافته (به درس [04 - مهندسی دستور](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst) مراجعه کنید) همان کاری را انجام می‌دهند که پیش‌تر تنظیمات نمونه‌گیری انجام می‌دادند.
  - **کنترل‌های استدلال** - پارامترهایی مانند میزان تلاش استدلالی و پرگویی، عمق استدلال را در برابر تأخیر و هزینه متعادل می‌کنند.

  خلاصه: `temperature`/`top_p` همچنان در بسیاری از مدل‌ها معتبر هستند (Llama، Mistral، Phi و خانوادهٔ GPT-4.x؛ هرچند GPT-4.x در حال منسوخ شدن است)، اما روند کلی برای مدل‌های استدلالی مانند GPT-5 به‌سمت مهندسی دستور و کنترل‌های استدلال است.

## تکلیف

برای این تکلیف، می‌توانید انتخاب کنید چه چیزی بسازید.

چند پیشنهاد:

- برنامهٔ تولید دستور پخت را کمی تغییر دهید تا آن را بیشتر بهبود دهید. با مقادیر دما و دستورها بازی کنید و ببینید به چه نتیجه‌ای می‌رسید.
- یک «همیار مطالعه» بسازید. این برنامه باید بتواند به پرسش‌هایی دربارهٔ موضوعی مانند Python پاسخ دهد. برای مثال، می‌توانید دستورهایی مانند «یک موضوع خاص در Python چیست؟» داشته باشید، یا دستوری بنویسید که از برنامه بخواهد برای موضوعی خاص کد نشان دهد و مانند آن.
- ربات تاریخ بسازید تا تاریخ را زنده کنید؛ به ربات دستور دهید نقش شخصیتی تاریخی را بازی کند و دربارهٔ زندگی و دوران او از آن پرسش کنید.

## راه‌حل

### همیار مطالعه

در ادامه یک دستور اولیه آمده است؛ ببینید چطور می‌توانید از آن استفاده کنید و مطابق سلیقهٔ خود تغییرش دهید.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### ربات تاریخ

در ادامه چند دستور آمده که می‌توانید از آن‌ها استفاده کنید:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## سنجش آموخته‌ها

مفهوم دما چه کاری انجام می‌دهد؟

1. میزان تصادفی بودن خروجی را کنترل می‌کند.
1. اندازهٔ پاسخ را کنترل می‌کند.
1. تعداد توکن‌های استفاده‌شده را کنترل می‌کند.

## 🚀 چالش

هنگام انجام تکلیف، سعی کنید دما را تغییر دهید و آن را روی ۰، ۰٫۵ و ۱ تنظیم کنید. به یاد داشته باشید که ۰ کمترین تنوع و ۱ بیشترین تنوع را دارد. کدام مقدار برای برنامهٔ شما بهتر عمل می‌کند؟

## آفرین! یادگیری را ادامه دهید

پس از تکمیل این درس، برای ادامهٔ ارتقای دانش خود دربارهٔ هوش مصنوعی مولد، به [مجموعهٔ یادگیری هوش مصنوعی مولد ما](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) سر بزنید!

به درس ۷ بروید تا ببینیم چطور [برنامه‌های گفت‌وگو بسازیم](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->