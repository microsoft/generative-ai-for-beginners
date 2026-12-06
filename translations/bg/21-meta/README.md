# Създаване с моделите от семейството на Meta 

## Въведение 

Този урок ще обхване: 

- Изследване на двата основни модела от семейството на Meta - Llama 3.1 и Llama 3.2, както и наличните в момента алтернативи, използвани в примерите с код (Llama 3.3 и Llama 4) 
- Разбиране на случаите на употреба и сценарии за всеки модел 
- Пример с код за показване на уникалните характеристики на всеки модел 


## Семейството от модели на Meta 

В този урок ще разгледаме 2 модела от семейството на Meta или "стадото Llama" - Llama 3.1 и Llama 3.2. Работещите примери с код използват Llama 3.3 и Llama 4, които са налични алтернативи в каталога на Microsoft Foundry Models.

Тези модели се предлагат в различни варианти и са достъпни в [каталога на Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Забележка:** GitHub Models беше прекратен в края на юли 2026 г. Тук има повече подробности за използването на [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) за прототипиране с AI модели.

> **Забележка:** Конкретните версии на моделите, за които първоначално е написан този урок (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct), вече са прекратени от каталога на Microsoft Foundry Models. Примерите с код по-долу използват `Llama-3.3-70B-Instruct` и `Llama-4-Scout-17B-16E-Instruct` като налични в момента алтернативи в каталога на Microsoft Foundry Models, така че те все още работят днес.

Варианти на моделите (както са разглеждани първоначално в този урок): 
- Llama 3.1 - 70B Instruct (прекратен) 
- Llama 3.1 - 405B Instruct (прекратен) 
- Llama 3.2 - 11B Vision Instruct (прекратен) 
- Llama 3.2 - 90B Vision Instruct (прекратен) 

В момента налични алтернативи, използвани в примерите с код: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Забележка: Вариантите на Llama 3, обсъдени по-горе, се запазват за исторически контекст и вече не са налични в Microsoft Foundry Models.*

## Llama 3.1 

С 405 милиарда параметри, Llama 3.1 попада в категорията с отворен код на езикови модели (LLM). 

Моделът е надграждане на по-ранното издание Llama 3, като предлага: 

- По-голям контекстен прозорец - 128k токена срещу 8k токена 
- Повече максимални изходни токени - 4096 срещу 2048 
- По-добра мултиезична поддръжка - поради увеличението на обучителните токени 

Това позволява на Llama 3.1 да обработва по-сложни сценарии при изграждането на приложения с GenAI, включително: 
- Вградени повиквания на функции - възможност за извикване на външни инструменти и функции извън работния процес на LLM
- По-добра ефективност на RAG - поради по-големия контекстен прозорец 
- Генериране на синтетични данни - възможност за създаване на ефективни данни за задачи като финна настройка 

### Вградени повиквания на функции 

Llama 3.1 е финно настроен да бъде по-ефективен при извикване на функции или инструменти. Той също така има два вградени инструмента, които моделът може да разпознае, че трябва да се използват въз основа на подканата от потребителя. Тези инструменти са: 

- **Brave Search** - Може да се използва за получаване на актуална информация като времето чрез търсене в интернет 
- **Wolfram Alpha** - Може да се използва за по-сложни математически изчисления, така че да не е нужно да пишете собствени функции. 

Можете също да създадете свои собствени персонализирани инструменти, които LLM може да извиква. 

В примера с код по-долу: 

- Дефинираме наличните инструменти (brave_search, wolfram_alpha) в системната подканва. 
- Изпращаме потребителски въпрос, който пита за времето в определен град. 
- LLM ще отговори с повикване на инструмента Brave Search, което ще изглежда така `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Забележка: Този пример само извършва повикване на инструмента, ако искате да получите резултатите, ще трябва да създадете безплатен акаунт на страницата на Brave API и да дефинирате функцията сама по себе си.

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

Въпреки че е LLM, едно ограничение на Llama 3.1 е липсата на мултимодалност. Тоест, неспособността да използва различни видове входни данни като изображения като подканващи елементи и да предоставя отговори. Тази способност е една от основните характеристики на Llama 3.2. Тези характеристики включват също: 

- Мултимодалност - има възможност да оценява както текстови, така и изображенчески подканващи елементи 
- Вариации с малък до среден размер (11B и 90B) - това осигурява гъвкави опции за внедряване, 
- Само текстови вариации (1B и 3B) - това позволява моделът да се внедрява на гранични / мобилни устройства и осигурява ниска латентност 

Поддръжката на мултимодалност представлява голяма стъпка в света на моделите с отворен код. Примерът с код по-долу приема както изображение, така и текстова подканваща команда, за да получи анализ на изображението. Тъй като Llama 3.2 90B Vision Instruct е прекратен, примерът използва `Llama-4-Scout-17B-16E-Instruct`, налична в момента нативно мултимодална алтернатива. 


### Поддръжка на мултимодалност (концепция на Llama 3.2; примерът използва `Llama-4-Scout-17B-16E-Instruct`)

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

## Обучението не спира тук, продължете пътешествието

След завършване на този урок, разгледайте нашата [колекция за обучение по генеративен AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), за да продължите да повишавате знанията си по генеративен AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->