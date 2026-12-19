# Створення застосунків для генерування зображень

[![Створення застосунків для генерування зображень](../../../translated_images/uk/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM — це не лише генерування тексту. За текстовими описами також можна генерувати зображення. Зображення як модальність корисні в медичних технологіях, архітектурі, туризмі, розробці ігор, маркетингу та багатьох інших сферах. У цьому уроці розглянемо сучасні **GPT Image** моделі та створимо застосунок для генерування зображень.

## Вступ

Генерування зображень дає змогу перетворювати запит природною мовою на зображення. У цьому уроці ми працюватимемо із сімейством моделей **`gpt-image`** OpenAI — поточним поколінням моделей для роботи із зображеннями, доступних у **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** та на платформі OpenAI. Ці моделі замінюють старіші моделі DALL·E (DALL·E 2 і/3 — застарілі).

Упродовж уроку ми використовуватимемо вигаданий стартап **Edu4All**, який створює навчальні інструменти. Команда хоче генерувати ілюстрації для завдань і навчальних матеріалів.

## Цілі навчання

Після завершення цього уроку ви зможете:

- Пояснити, що таке генерування зображень і де воно корисне.
- Зрозуміти `gpt-image` сімейство моделей і те, чим воно відрізняється від застарілих моделей DALL·E.
- Створити застосунок для генерування зображень мовою Python (і TypeScript / .NET).
- Редагувати зображення та застосовувати захисні обмеження за допомогою метапідказок.

## Що таке генерування зображень?

Моделі генерування зображень створюють зображення на основі текстового запиту. Сучасні моделі, як-от `gpt-image` побудовані на поєднанні трансформерних і дифузійних методів: під час навчання модель засвоює зв’язок між текстом і зображеннями, а потім за запитом поступово «прибирає шум» із випадкового шуму, перетворюючи його на зображення, що відповідає опису.

Два відомі сімейства моделей для роботи із зображеннями:

- **`gpt-image` (OpenAI)** — поточне покоління, яке використовується в цьому уроці. Воно підтримує генерування зображень із тексту та редагування зображень (за допомогою маски (inpainting)).
- **Midjourney** — популярна стороння модель із власним сервісом і робочим процесом на основі Discord.

> Старіші моделі OpenAI для роботи із зображеннями — **DALL·E 2** і **DALL·E 3** — застарілі. DALL·E 3 більше не доступна для нових розгортань, а такі функції, як `create_variation` існували лише в DALL·E 2. Для нових застосунків використовуйте моделі `gpt-image` GPT Image

### Яку `gpt-image` модель використовувати?

**Огляд життєвого циклу, 11 грудня 2026 року:** У прикладах для Python і TypeScript тепер використовується **`gpt-image-2.5-flare`**, Flare із форматами запитів для генерування та редагування, описаними нижче. Flare — це швидкий варіант для повсякденного використання; ми обираємо середню якість, а не дорожчий максимальний рівень. Ця міграція усуває пряме вимкнення OpenAI `gpt-image-2` Flare, але не **гарантує відсутність припинення підтримки до 11 червня 2027 року**. Azure та OpenAI мають різні графіки.

| Модель | Примітки |
| --- | --- |
| **`gpt-image-2.5-flare`** | Новий вибір для прикладу. Загальний графік Azure вказує для версії `2026-09-09`Flare статус GA та дату завершення підтримки 9 вересня 2027 року; у довіднику Images API для неї вказано знімок `2026-09-08`Flare. Перевіряйте точну версію та SKU розгортання, а не вважайте ці дати взаємозамінними. У прямому OpenAI використовується знімок `gpt-image-2.5-flare-2026-09-08`Flare; у перевіреному графіку вимкнення не оголошено, але це не гарантія на шість місяців. |
| `gpt-image-2` | Попередній вибір для прикладу. Підтримка версії Azure `2026-04-21` Flare завершується 21 жовтня 2027 року. OpenAI припинила її підтримку, і 10 лютого 2027 року її буде вимкнено. |
| `gpt-image-2.5-sunburst` | Ще один варіант Azure зі статусом GA у графіку. Для цієї вправи він не потрібен; перед переходом оцініть його вартість і якість. |
| `gpt-image-1.5` | Підтримка Azure завершується 16 червня 2027 року — лише через п’ять днів після граничної дати, тож це не гарантія від припинення підтримки. OpenAI вимкнула його 1 грудня 2026 року. |
| `gpt-image-1-mini` | Підтримка Azure завершується 7 квітня 2027 року; OpenAI вимкнула його 1 грудня 2026 року. Не є заміною на цей період. |
| `gpt-image-1` | Попередню пропозицію Azure припинено 28 жовтня 2026 року. Не розгортайте її. |

У документації Azure описано Flare для кінцевої точки генерування v1 [для генерування](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) та [кінцевої точки редагування](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Обидві приймають `1024x1024`, `quality="medium"` і `output_format="png"` та повертають дані зображення у форматі base64. Не передавайте застарілий параметр `response_format` . У [картці моделі OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) підтверджено генерування, редагування та inpainting для прямого знімка OpenAI.

Перш ніж створювати ресурси, ознайомтеся з [оглядом життєвого циклу постачальника](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), зокрема з датами припинення підтримки для нових клієнтів, регіональною доступністю та вартістю. Формати API перевірено за документацією та автономними тестами, а не на розгорнутій службі генерування зображень.

**На період цієї перевірки практична лабораторна робота недоступна.** У перевіреному регіональному каталозі тестового ресурсу не було запису Flare
і жодну модель для роботи із зображеннями не було
розгорнуто. Політика OpenAI щодо зображень передбачає мінімальне попередження про завершення підтримки за три місяці,
а не за шість. Наведені нижче інструкції зберігають вправу з генерування та
редагування для окремо схваленого розгортання; ані тестові байти PNG,
ані генерування тексту у Foundry Local не підтверджують роботу цієї лабораторної роботи.

> **Важливо:** `gpt-image` Моделі повертають згенероване зображення у форматі **base64** (`b64_json`), а не як URL-адресу. Код декодує рядок base64 у байти та зберігає їх — URL-адреси зображення для завантаження немає.

## Налаштування

Приклади можна запускати з **Azure OpenAI у Microsoft Foundry** ((приклади для `aoai-*` Azure) ) або з **платформою OpenAI** ((приклади для `oai-*` OpenAI).

### 1. Створіть і розгорніть модель

Для Azure виберіть `gpt-image-2.5-flare` розгортання, попередньо перевіривши точну версію, регіон і наведені вище відомості про життєвий цикл. Скористайтеся посібником зі [створення ресурсу](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) якщо у вас ще немає сумісного ресурсу. Для прямого OpenAI перевірте наявність доступу до `gpt-image-2.5-flare-2026-09-08`моделі. Запити зображень тарифікуються; скрипт для прямого OpenAI надсилає один запит на генерування та один запит на редагування.

### 2. Налаштуйте `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Знайдіть ці значення на сторінці **Deployments** ресурсу в [порталі Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Розгортання моделі для зображень зберігайте окремо від `AZURE_OPENAI_DEPLOYMENT`, яку використовують інші уроки для роботи з текстом. Окремі скрипти Azure і застосунок TypeScript досі приймають стару змінну як резервний варіант для наявних конфігурацій, призначених лише для зображень.

Для прямого OpenAI задайте значення `OPENAI_API_KEY`. За замовчуванням скрипт використовує датований знімок Flare; задавайте `OPENAI_IMAGE_MODEL` лише якщо навмисно вибираєте іншу сумісну модель для роботи із зображеннями, життєвий цикл якої перевірено.

### 3. Установіть бібліотеки

Створіть файл `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Потім створіть і активуйте віртуальне середовище та встановіть бібліотеки:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Створення застосунку

Створіть файл `app.py` із наведеним нижче кодом. Він генерує зображення та зберігає його у форматі PNG.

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

Запустіть його за допомогою `python app.py`. PNG-файл буде збережено в `images/`.

> Кожен виклик `images.generate` створює інше зображення для того самого запиту — моделі зображень не приймають параметр `temperature` temperature (— це параметр керування генеруванням тексту). Щоб отримати різноманітні результати, просто викличте API ще раз; щоб зменшити варіативність, зробіть запит конкретнішим.

## Редагування зображень

`gpt-image` Моделі **GPT Image можуть редагувати** наявне зображення: передайте зображення, необов’язкову **маску** (яка позначає ділянку для зміни)і запит із описом зміни. Як і під час генерування, результати редагування повертаються у форматі base64. Маска має бути файлом PNG розміром менш ніж 4 МБ, мати ті самі розміри, що й вхідне зображення, і використовувати прозорі пікселі для ділянки, яку потрібно змінити.

Запустіть цей приклад із каталогу уроку, щоб використати зображення вітальні та відповідну маску з `images/`. У ньому використовуються ті самі клієнт і розгортання, що й у прикладі генерування. Використовуйте операцію `images.edit`, а не застарілу операцію DALL·E `images.create_variation` .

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
  <img src="../../../translated_images/uk/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/uk/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/uk/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Встановлення обмежень за допомогою метапідказок

Коли ви вже вмієте генерувати зображення, потрібні захисні обмеження, щоб ваш застосунок не створював небезпечний контент або контент, що не відповідає стилю бренду. **Метапідказка** — це текст, який додається перед запитом користувача, щоб обмежити результат моделі.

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

Тепер кожне зображення генерується в межах, заданих метапідказкою. Поєднайте її з фільтрами вмісту, вбудованими в Microsoft Foundry, для багаторівневого захисту.

## Завдання — допоможімо учням

Учням Edu4All потрібні зображення для оцінювання знань. Створіть застосунок, який генерує зображення **пам’яток** (вибір пам’яток — за вами) у різних творчих контекстах — наприклад, відомої пам’ятки на заході сонця, на яку дивиться дитина.

Спробуйте самостійно, а потім порівняйте з еталонними рішеннями:

- **Python (Azure) рішення:** Порівняйте свою роботу з [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Застосунок (Azure на Python) для:** Перегляньте повний приклад генерування у файлі [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Застосунок (OpenAI на Python) для:** Перегляньте приклад для прямого OpenAI у файлі [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **Застосунок (Azure на TypeScript) для:** Ознайомтеся з [проєктом генерування зображень](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **..NET (Azure) ноутбук:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) і далі використовує старий шлях SDK. Контракт запитів Flare та середовище виконання ще потребують перевірки; для цієї міграції використовуйте приклад v1 для Python або TypeScript.

Для практики з інструкціями виконайте завдання в ноутбуках із [папки Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` для Azure або `oai-assignment.ipynb` для OpenAI.

## Чудова робота! Продовжуйте навчання

Після завершення цього уроку перегляньте нашу [добірку навчальних матеріалів із генеративного ШІ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) щоб і далі поглиблювати свої знання з генеративного ШІ!

Перейдіть до уроку 10, щоб продовжити навчання.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->