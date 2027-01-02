# Създаване на приложения за генериране на изображения

[![Създаване на приложения за генериране на изображения](../../../translated_images/bg/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM моделите могат повече от генериране на текст. Можете също да създавате изображения по текстови описания. Като модалност изображенията са полезни в медицинските технологии, архитектурата, туризма, разработката на игри, маркетинга и други области. В този урок разглеждаме днешните модели **GPT Image** и създаваме приложение за генериране на изображения.

## Въведение

Генерирането на изображения ви позволява да превърнете подкана на естествен език в картина. В този урок работим със семейството модели **`gpt-image`** на OpenAI — настоящото поколение модели за изображения, налични в **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** и платформата OpenAI. Тези модели заменят по-старите модели DALL·E (DALL·E 2/3 са остарели).

В целия урок използваме измислен стартъп на име **Edu4All**, който създава учебни инструменти. Екипът иска да генерира илюстрации за задачи и учебни материали.

## Цели на обучението

В края на този урок ще можете да:

- обясните какво представлява генерирането на изображения и къде е полезно.
- Разберете `gpt-image` семейството модели и по какво се различава от остарелите модели DALL·E.
- Създадете приложение за генериране на изображения на Python (и TypeScript / .NET).
- Редактирате изображения и прилагате предпазни мерки с метаподкани.

## Какво представлява генерирането на изображения?

Моделите за генериране на изображения създават изображения от текстова подкана. Съвременни модели като `gpt-image` са изградени с техники, съчетаващи трансформатори и дифузия: по време на обучението моделът научава връзката между текста и изображенията, а след това, получавайки подкана, итеративно „премахва шума“ от случаен шум, за да създаде изображение, което съответства на описанието.

Две добре познати семейства модели за изображения са:

- **`gpt-image` (OpenAI)** — настоящото поколение, използвано в този урок. То поддържа генериране на изображения по текст и редактиране на изображения (чрез запълване на област, обозначена с маска).
- **Midjourney** — популярен модел на трета страна със собствена услуга и работен процес, базиран на Discord.

> По-старите модели за изображения на OpenAI — **DALL·E 2** и **DALL·E 3** — са остарели. DALL·E 3 вече не е наличен за нови внедрявания, а функции като `create_variation` са съществували само в DALL·E 2. За нови приложения използвайте моделите `gpt-image` .

### Кой `gpt-image` модел трябва да използвам?

**Преглед на жизнения цикъл, 11 декември 2026 г.:** Примерите на Python и TypeScript вече използват **`gpt-image-2.5-flare`**, с описаните по-долу формати на заявките за генериране и редактиране. Flare е бързият модел за ежедневна употреба; използваме средно качество вместо по-скъпата максимална настройка. Тази миграция премахва непосредственото спиране на OpenAI `gpt-image-2` но не **гарантира липса на остаряване до 11 юни 2027 г.**. Azure и OpenAI директно имат различни графици.

| Модел | Бележки |
| --- | --- |
| **`gpt-image-2.5-flare`** | Нов избор за примерите. Общият график на Azure посочва версия `2026-09-09`, с обща наличност (GA) и дата на прекратяване 9 септември 2027 г.; справочникът за Images API посочва моментна снимка `2026-09-08`. Проверете точната версия и SKU на внедряването, вместо да приемате тези дати за взаимозаменяеми. OpenAI директно използва моментна снимка `gpt-image-2.5-flare-2026-09-08`, без обявено спиране в проверения график; това не е гаранция за шест месеца. |
| `gpt-image-2` | Предишен избор за примерите. Версията на Azure `2026-04-21` се прекратява на 21 октомври 2027 г. OpenAI я е обявила за остаряла и ще я спре на 10 февруари 2027 г. |
| `gpt-image-2.5-sunburst` | Друга опция на Azure с обща наличност според графика. Не е необходима за това упражнение; преценете цената и качеството ѝ, преди да преминете към нея. |
| `gpt-image-1.5` | Прекратяването от Azure на 16 юни 2027 г. е само пет дни след крайния срок, а не гаранция, че моделът няма да остарее. OpenAI директно го спря на 1 декември 2026 г. |
| `gpt-image-1-mini` | Azure го прекратява на 7 април 2027 г.; OpenAI директно го спря на 1 декември 2026 г. Не е заместител за този период. |
| `gpt-image-1` | Предложението на Azure в предварителен преглед беше прекратено на 28 октомври 2026 г. Не го внедрявайте. |

Azure документира Flare в крайна точка за генериране v1 [за генериране](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) и [крайна точка за редактиране](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). И двете приемат `1024x1024`, `quality="medium"` и `output_format="png"` и връщат данни на изображението в base64 формат. Не изпращайте остарелия параметър `response_format` . Картата на модела [OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) потвърждава поддръжка на генериране, редактиране и запълване на области за моментната снимка на OpenAI.

Преди да осигурите ресурс, завършете [прегледа на жизнения цикъл на доставчика](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), включително датите за прекратяване за нови клиенти, регионалната наличност и цената. Форматите на API бяха проверени спрямо документацията и офлайн тестовете, а не чрез внедряване на живо на модел за изображения.

**Лабораторното упражнение с реални ресурси остава блокирано през този период на преглед.** В проверения регионален каталог на тестовия ресурс не беше намерен запис за Flare
и не беше внедрен модел за изображения. Политиката за изображения на OpenAI директно предвижда минимално предизвестие от три месеца за прекратяване, а не шест месеца. Инструкциите по-долу запазват упражнението за генериране и редактиране за отделно одобрено внедряване; нито примерните PNG байтове
нито генерирането на текст с Foundry Local потвърждават работата на тази лабораторна среда за изображения.
Важна информация
Моделите
връщат генерираното изображение като данни в

> **base64:** `gpt-image` , а не като URL адрес. Кодът ви декодира низа base64 до байтове и ги записва — няма URL адрес на изображение за изтегляне. **Настройка** (`b64_json`)Можете да изпълнявате примерите чрез

## Azure OpenAI в Microsoft Foundry

примерите за **или** (OpenAI платформата `aoai-*` примерите за) 1. Създайте и внедрете модел **За Azure изберете внедряване на** (след като проверите точната версия, региона и жизнения цикъл, описани по-горе. Използвайте ръководството за `oai-*` създаване на ресурс).

### ако все още нямате съвместим ресурс. За OpenAI директно потвърдете достъпа до

. Заявките за изображения се таксуват; скриптът за OpenAI директно изпраща една заявка за генериране и една за редактиране. `gpt-image-2.5-flare` 2. Конфигурирайте своя [Намерете тези стойности на страницата](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) Deployments `gpt-image-2.5-flare-2026-09-08`за вашия ресурс в

### портала Foundry `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

. Дръжте внедряването на изображения отделно от **, което други уроци използват за текст. Самостоятелните Azure скриптове и приложението TypeScript все още приемат старата променлива като резервен вариант за съществуващи настройки, използвани само за изображения.** За OpenAI директно задайте [. По подразбиране скриптът използва моментната снимка на Flare с посочена дата; задайте](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)само ако умишлено избирате друг съвместим модел за изображения, чийто жизнен цикъл е проверен. `AZURE_OPENAI_DEPLOYMENT`3. Инсталирайте библиотеките

Създайте `OPENAI_API_KEY`След това създайте и активирайте виртуална среда и инсталирайте: `OPENAI_IMAGE_MODEL` Създайте приложението

### Създайте

със следния код. Той генерира изображение и го записва като PNG файл. `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Изпълнете го с

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## . Ще получите PNG файл, записан в

Всеки извик на `app.py` създава различно изображение за една и съща подкана — моделите за изображения не приемат параметър

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

това е настройка за генериране на текст `python app.py`. За да получите разнообразие, просто извикайте API отново; за да го намалите, направете подканата по-конкретна. `images/`.

> Редактиране на изображения `images.generate` Моделите `temperature` могат да (редактират)съществуващо изображение: предоставете изображението, незадължителна

## маска

`gpt-image` която обозначава областта за промяна **и подкана, описваща промяната. Както при генерирането, резултатите от редактирането се връщат в base64 формат. Маската трябва да е PNG файл с размер под 4 MB, със същите размери като входното изображение и с прозрачни пиксели в областта за промяна.** Изпълнете този пример от директорията на урока, за да използвате изображението на салона и съответстващата му маска в **. Той използва същия клиент и внедряване като примера за генериране. Използвайте** (, а не остарялата операция DALL-E).

Задаване на граници с метаподкани `images/`След като можете да генерирате изображения, са ви необходими предпазни мерки, за да не създава приложението ви неподходящо съдържание или съдържание, несъответстващо на бранда. Една `images.edit`метаподкана `images.create_variation` е текст, който добавяте пред подканата на потребителя, за да ограничите резултата на модела.

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/bg/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/bg/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/bg/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Всяко изображение вече се генерира в рамките на ограниченията, зададени от метаподканата. Съчетайте това с вградените във Microsoft Foundry филтри за съдържание за многослойна защита.

Задание — нека дадем възможност на учениците **Учениците на Edu4All имат нужда от изображения за своите оценки. Създайте приложение, което генерира изображения на** паметници

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# pass `prompt` to client.images.generate(...)
```

изборът на паметници е ваш

## поставени в различни, творчески контексти — например известна забележителност по залез, а дете я наблюдава.

Опитайте сами, след което сравнете с примерните решения: **Python** (решение за) Azure

Сравнете работата си с

- **aoai-solution.py (Приложение на Python за) Azure:** Разгледайте пълния пример за генериране в [aoai-app.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Приложение на Python за (OpenAI) Вижте примера за OpenAI директно в:** oai-app.py [Приложение на TypeScript за](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Azure (Разгледайте) проекта за генериране на изображения:** Бележник за Azure .NET [notebook-azure-openai.dib](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **запазва по-стария път на SDK. Договорът на заявката за Flare и средата за изпълнение все още трябва да бъдат проверени; за тази миграция използвайте примера v1 на Python или TypeScript. (За насочена практика изпълнете бележниците в) папката Python:** за Azure или [за OpenAI.](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.Страхотна работа (Продължете обучението си) След като завършите този урок, разгледайте нашата:** [колекция от обучения по генеративен ИИ](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) за да продължите да надграждате знанията си за генеративния ИИ

Преминете към урок 10, за да продължите обучението си. [Създаване на приложения за генериране на изображения](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Създаване на приложения за генериране на изображения `oai-assignment.ipynb` Има още неща, които LLM моделите могат да правят освен генериране на текст. Можете също да генерирате изображения по текстови описания. Изображенията като модалност са полезни в медицинските технологии, архитектурата, туризма, разработката на игри, маркетинга и други области. В този урок разглеждаме днешните модели

## GPT Image! и изграждаме приложение за генериране на изображения.

Въведение [Генерирането на изображения ви позволява да превърнете подкана на естествен език в картина. В този урок работим със семейството модели](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) на OpenAI — настоящото поколение модели за изображения, налични в!

Microsoft Foundry

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->