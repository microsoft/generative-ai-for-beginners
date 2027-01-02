# Изграждане с моделите от семейството Meta 

## Въведение 

В този урок ще разгледаме: 

- Двата основни модела от семейството Meta — Llama 3.1 и Llama 3.2 — както и наличните в момента алтернативи, използвани в примерите с код (Llama 3.3 и Llama 4) 
- Случаите на употреба и сценариите за всеки модел 
- Пример с код, който показва уникалните характеристики на всеки модел 


## Семейството модели Meta 

В този урок ще разгледаме 2 модела от семейството Meta, наричано още „Llama Herd“ — Llama 3.1 и Llama 3.2. Съществуващите примери с код използват хостваните предложения Llama 3.3 и Llama 4, но те остават блокирани през описания по-долу шестмесечен период на обучение.

Тези модели се предлагат в различни варианти и са налични в каталога на [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Забележка:** GitHub Models беше спрян в края на юли 2026 г. Ето повече подробности за използването на [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) за прототипиране с модели на ИИ.

> **Блокиращ проблем с жизнения цикъл (проверено на 11 декември 2026 г.):** Хостваните `Llama-3.3-70B-Instruct` и `Llama-4-Scout-17B-16E-Instruct` предложения, използвани по-долу, се спират на **3 февруари 2027 г.**, преди крайния срок **11 юни 2027 г.** Изборът им за генериране остава непроменен, тъй като не е проверена съвместима замяна от Meta с необходимия времеви хоризонт. Вижте [прегледа на жизнения цикъл на доставчика](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Това не означава, че изтегляемите тегла на Llama се спират, нито че друг издател е равностойна замяна за този урок на Meta.

За да бъде отблокирана лабораторната работа с хостваните модели, поддържащ трябва да избере път за хостване от същия издател с документиран жизнен цикъл: одобрено внедряване с управлявани изчислителни ресурси или отделно поддържана локална среда за изпълнение. Преди да промените кода, потвърдете лиценза на Llama, изискванията за ускорител или локален хардуер, разходите, както и използваните по-долу възможности за извикване на инструменти и въвеждане на изображения. В проверения график няма посочена замяна за тези хоствани предложения; не преминавайте към друг издател и не приемайте, че изтеглянето на теглата доказва, че хостваната лабораторна работа все още функционира.

Няма запис за Meta/Llama в каталога Foundry Local, проверен за този
преглед. Не се твърди, че има заместител във Foundry Local или работеща локална лабораторна среда за инструменти и/зрение.
Вижте [матрицата за локална съвместимост](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Варианти на моделите (както бяха разгледани първоначално в този урок): 
- Llama 3.1 - 70B Instruct (спрян) 
- Llama 3.1 - 405B Instruct (спрян) 
- Llama 3.2 - 11B Vision Instruct (спрян) 
- Llama 3.2 - 90B Vision Instruct (спрян) 

Налични в момента алтернативи, използвани в примерите с код: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Забележка: Вариантите на Llama 3, разгледани по-горе, са запазени за исторически контекст и вече не са налични в Microsoft Foundry Models.*

## Llama 3.1 

Със своите 405 милиарда параметъра Llama 3.1 попада в категорията на LLM моделите с отворен код. 

Моделът е надграждане спрямо предишното издание Llama 3, като предлага: 

- По-голям контекстен прозорец — 128k токена вместо 8k токена 
- По-голям максимален брой изходни токени — 4096 вместо 2048 
- По-добра многоезична поддръжка — благодарение на увеличения брой токени за обучение 

Благодарение на това Llama 3.1 може да се справя със сложни случаи на употреба при създаването на приложения с GenAI, включително: 
- Вградена поддръжка за извикване на функции — възможност за извикване на външни инструменти и функции извън работния процес на LLM
- По-добра производителност при RAG — благодарение на по-големия контекстен прозорец 
- Генериране на синтетични данни — възможност за създаване на ефективни данни за задачи като фина настройка 

### Вградена поддръжка за извикване на функции 

Llama 3.1 е допълнително обучен, за да извиква по-ефективно функции или инструменти. Разполага и с два вградени инструмента, които моделът може да определи като необходими въз основа на подканата от потребителя. Това са: 

- **Brave Search** — Може да се използва за получаване на актуална информация, например за времето, чрез търсене в интернет 
- **Wolfram Alpha** — Може да се използва за по-сложни математически изчисления, така че няма нужда да пишете собствени функции. 

Можете също да създадете свои персонализирани инструменти, които LLM да извиква. 

В примера с код по-долу: 

- Дефинираме наличните инструменти (brave_search, wolfram_alpha) в системната подкана. 
- Изпращаме подкана от потребител, който пита за времето в даден град. 
- LLM ще отговори с извикване на инструмента Brave Search, което ще изглежда така `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Забележка: Този пример само извиква инструмента. Ако искате да получите резултатите, трябва да създадете безплатен акаунт на страницата на Brave API и сами да дефинирате функцията.

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

Макар да е LLM, едно ограничение на Llama 3.1 е липсата на мултимодалност. Тоест, моделът не може да използва различни видове входни данни, например изображения като подкани, и да генерира отговори. Тази възможност е една от основните характеристики на Llama 3.2. Сред тях са още: 

- Мултимодалност — възможност за обработка както на текстови, така и на графични подкани 
- Варианти с малък до среден размер (11B и 90B) — това осигурява гъвкави възможности за внедряване, 
- Варианти само с текст (1B и 3B) — това позволява моделът да бъде внедрен на крайни устройства / и мобилни устройства, като осигурява ниска латентност 

Поддръжката на мултимодалност е значителна крачка напред за моделите с отворен код. Примерът с код по-долу използва както изображение, така и текстова подкана, за да получи анализ на изображението. Тъй като Llama 3.2 90B Vision Instruct е спрян, в примера се използва `Llama-4-Scout-17B-16E-Instruct`, налична в момента алтернатива с вградена мултимодалност. 


### Поддръжка на мултимодалност (Концепция от Llama 3.2; в примера се използва `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## Ученето не спира дотук — продължете пътешествието

След като завършите този урок, разгледайте нашата колекция [за обучение по генеративен ИИ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) и продължете да надграждате знанията си за генеративния ИИ!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->