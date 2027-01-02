# Создание приложений для генерации изображений

[![Создание приложений для генерации изображений](../../../translated_images/ru/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

Возможности LLM выходят за рамки генерации текста. Вы также можете генерировать изображения по текстовым описаниям. Изображения как модальность полезны в MedTech, архитектуре, туризме, разработке игр, маркетинге и других областях. В этом уроке мы рассмотрим современные модели **GPT Image** и создадим приложение для генерации изображений.

## Введение

Генерация изображений позволяет превращать естественно-языковые подсказки в картинку. В этом уроке мы работаем с семейством моделей **`gpt-image`** от OpenAI — текущим поколением моделей для изображений, доступных на **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** и платформе OpenAI. Эти модели заменяют старые модели DALL·E (DALL·E 2/3 — устаревшие).

На протяжении урока мы используем вымышленный стартап **Edu4All**, создающий обучающие инструменты. Команда хочет генерировать иллюстрации для заданий и учебных материалов.

## Цели обучения

К концу этого урока вы сможете:

- Объяснить, что такое генерация изображений и где она полезна.
- Понять семейство моделей `gpt-image` и чем оно отличается от устаревших моделей DALL·E.
- Создать приложение для генерации изображений на Python (и TypeScript / .NET).
- Редактировать изображения и применять защитные метаподсказки.

## Что такое генерация изображений?

Модели генерации изображений создают картинки по текстовой подсказке. Современные модели, такие как `gpt-image`, основаны на трансформерах и диффузионных техниках: модель изучает связь между текстом и изображениями во время обучения, затем, получив подсказку, итеративно «очищает» случайный шум, превращая его в изображение, соответствующее описанию.

Два известных семейства моделей изображений:

- **`gpt-image` (OpenAI)** — текущее поколение, используемое в этом уроке. Поддерживает генерацию изображений из текста и редактирование изображений (заполнение с маской).
- **Midjourney** — популярная сторонняя модель с собственным сервисом и рабочим процессом через Discord.

> Старые модели изображений OpenAI — **DALL·E 2** и **DALL·E 3** — устаревшие. DALL·E 3 больше не доступен для новых развёртываний, а такие функции, как `create_variation`, были только в DALL·E 2. Для новых приложений используйте модели `gpt-image`.

### Какую модель `gpt-image` выбрать?

**Обзор жизненного цикла, 11 декабря 2026 года:** В примерах на Python и TypeScript теперь используются **`gpt-image-2.5-flare`**, с описанными ниже форматами запросов на генерацию и редактирование. Flare — быстрый вариант для повседневной работы с изображениями; мы используем среднее качество, а не более дорогой максимальный уровень. Эта миграция устраняет прямое использование OpenAI `gpt-image-2` и отключение, но это **не гарантирует, что до 11 июня 2027 года не будет объявлено об устаревании**. У Azure и OpenAI напрямую разные графики.

| Модель | Примечания |
| --- | --- |
| **`gpt-image-2.5-flare`** | Новый вариант для примера. В общем графике Azure для версии `2026-09-09`, GA, дата вывода из эксплуатации — 9 сентября 2027 года; в справочнике Images API указано, что снимок `2026-09-08`. Проверьте точную версию развертывания и SKU, не считая эти даты взаимозаменяемыми. В Direct OpenAI используется снимок `gpt-image-2.5-flare-2026-09-08`, и в проверенном графике не объявлено о его отключении; это не гарантия на шесть месяцев. |
| `gpt-image-2` | Предыдущий вариант для примера. Версия Azure `2026-04-21` выводится из эксплуатации 21 октября 2027 года. Direct OpenAI объявила об устаревании этой версии и отключит её 10 февраля 2027 года. |
| `gpt-image-2.5-sunburst` | Ещё один вариант Azure со статусом GA в графике. Для этого упражнения он не нужен; прежде чем переходить на него, оцените стоимость и качество. |
| `gpt-image-1.5` | Дата вывода из эксплуатации в Azure — 16 июня 2027 года, то есть всего на пять дней позже предельной даты; это не гарантия, что версию не объявят устаревшей. Direct OpenAI отключила её 1 декабря 2026 года. |
| `gpt-image-1-mini` | Azure выведет её из эксплуатации 7 апреля 2027 года; Direct OpenAI отключила её 1 декабря 2026 года. Она не подходит на замену на этот период. |
| `gpt-image-1` | Предварительное предложение Azure выведено из эксплуатации 28 октября 2026 года. Не развёртывайте его. |

В документации Azure Flare указан для v1 [конечной точки генерации](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) и [конечной точки редактирования](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Обе принимают `1024x1024`, `quality="medium"` и `output_format="png"` и возвращают данные изображения в формате base64. Не передавайте устаревший `response_format` параметр. Карточка модели [OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) подтверждает генерацию, редактирование и инпейтинг для прямого снимка OpenAI.

Перед развертыванием проведите [проверку жизненного цикла провайдера](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), включая даты прекращения поддержки для новых клиентов, региональную доступность и стоимость. Форматы API проверялись по документации и в автономных тестах, а не при развертывании образа в реальной среде.

**Проведение практической лабораторной работы по-прежнему заблокировано на период этой проверки.** Запись Flare не была
найдена в региональном каталоге проверяемого тестового ресурса, и никакая модель изображений не была
развернута. В правилах OpenAI для генерации изображений прямо установлен минимальный срок уведомления о выводе из эксплуатации — три месяца
а не шесть месяцев. Инструкции ниже сохраняют упражнение по генерации и
редактированию для отдельно одобренного развертывания; ни тестовые байты PNG
ни генерация текста в Foundry Local не подтверждают работоспособность этой лабораторной работы по созданию изображений.

> **Важно:** модели `gpt-image` возвращают сгенерированное изображение в формате **base64** (`b64_json`), а не как URL. Ваш код декодирует строку base64 в байты и сохраняет — URL для загрузки изображения отсутствует.

## Настройка

Вы можете запускать примеры как с **Azure OpenAI в Microsoft Foundry** (примеры `aoai-*`), так и с **платформы OpenAI** (примеры `oai-*`).

### 1. Создайте и разверните модель

Для Azure выберите `gpt-image-2.5-flare` развертывание после проверки указанной выше точной версии, региона и жизненного цикла. Используйте [руководство по созданию ресурса](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) если у вас еще нет совместимого ресурса. Для прямого доступа к OpenAI убедитесь, что у вас есть доступ к `gpt-image-2.5-flare-2026-09-08`. Запросы на создание изображений оплачиваются; скрипт для прямого доступа к OpenAI выполняет один запрос на генерацию и один запрос на редактирование.

### 2. Настройте ваш `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Найдите эти значения на странице **Развертывания** вашего ресурса на [портале Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Храните развертывание образа отдельно от `AZURE_OPENAI_DEPLOYMENT`, которую в других уроках используют для работы с текстом. Автономные сценарии Azure и приложение TypeScript по-прежнему принимают старую переменную в качестве резервного варианта для существующих конфигураций, использующих только изображения.

Для прямого использования OpenAI задайте `OPENAI_API_KEY`. По умолчанию скрипт использует датированный снимок Flare; задайте `OPENAI_IMAGE_MODEL` только если намеренно выбираете другую совместимую модель изображений, прошедшую проверку жизненного цикла.

### 3. Установите библиотеки

Создайте `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Затем создайте и активируйте виртуальное окружение и установите:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Создание приложения

Создайте `app.py` со следующим кодом. Он генерирует изображение и сохраняет его в формате PNG.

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

Запустите командой `python app.py`. Вы получите PNG, сохранённый в папке `images/`.

> Каждый вызов `images.generate` создаёт уникальное изображение для одной и той же подсказки — модели изображений не принимают параметр `temperature` (это управление для генерации текста). Чтобы получить разнообразие, просто вызовите API снова; чтобы уменьшить разнообразие — сделайте подсказку более конкретной.

## Редактирование изображений

`gpt-image` модели могут **редактировать** существующее изображение: укажите изображение, необязательную **маску** (которая отмечает область для изменения), а также запрос с описанием изменений. Как и при генерации, результаты редактирования возвращаются в формате base64. Маска должна быть файлом PNG размером менее 4 МБ, иметь те же размеры, что и входное изображение, и использовать прозрачные пиксели для области, которую нужно изменить.

Запустите этот пример из каталога урока, чтобы использовать изображение гостиной и соответствующую маску в `images/`. В нем используются тот же клиент и развертывание, что и в примере генерации. Используйте `images.edit`, а не устаревший вариант DALL-E `images.create_variation` операции.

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
  <img src="../../../translated_images/ru/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ru/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ru/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Установка границ с метаподсказками

После того, как вы сможете генерировать изображения, нужны защитные механизмы, чтобы приложение не создавало небезопасный или не соответствующий бренду контент. **Метаподсказка** — текст, который добавляется перед подсказкой пользователя для ограничения вывода модели.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# передать `prompt` в client.images.generate(...)
```

Теперь каждое изображение генерируется в рамках, установленных метаподсказкой. Совместите это с встроенными фильтрами контента Microsoft Foundry для многоуровневой защиты.

## Задание — поможем студентам

Студентам Edu4All нужны изображения для их заданий. Создайте приложение, которое генерирует изображения **памятников** (каких именно — решайте вы), размещённых в различных творческих контекстах — например, известный памятник на закате с ребёнком, который смотрит на него.

Попробуйте сами, затем сравните с эталонными решениями:

- **Python (Azure) решение:** Сравните свою работу с [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) приложение:** Изучите полный пример генерации в [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) приложение:** См. прямой пример OpenAI в [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) приложение:** Изучите [проект генерации изображений](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) блокноте:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) сохраняет более старый путь использования SDK. Контракт запроса Flare и среду выполнения ещё нужно проверить; для этой миграции используйте пример v1 на Python или TypeScript.

Для практических занятий с пошаговыми инструкциями изучите ноутбуки в [папке Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` для Azure или `oai-assignment.ipynb` для OpenAI.

## Отличная работа! Продолжайте обучение

По завершении этого урока изучите нашу коллекцию [Обучение генеративному ИИ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), чтобы продолжать развивать свои знания по генеративному ИИ!

Перейдите к уроку 10 для дальнейшего обучения.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->