# Израда помоћу модела из породице Meta 

## Увод 

У овој лекцији обрадићемо: 

- Упознавање са два главна модела из породице Meta — Llama 3.1 и Llama 3.2, као и тренутно доступним алтернативама које се користе у примерима кода (Llama 3.3 и Llama 4) 
- Разумевање намена и сценарија за сваки модел 
- Пример кода који приказује јединствене функције сваког модела 


## Породица модела Meta 

У овој лекцији истражићемо 2 модела из породице Meta, односно „стада Llama“ — Llama 3.1 и Llama 3.2. Примери кода који се могу покренути користе Llama 3.3 и Llama 4, тренутно доступне алтернативе у каталогу модела Microsoft Foundry Models.

Ови модели су доступни у различитим варијантама у [каталогу модела Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Напомена:** GitHub Models је повучен из употребе крајем јула 2026. Овде можете пронаћи више детаља о коришћењу модела [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) за израду прототипова са моделима вештачке интелигенције.

> **Напомена:** Одређене верзије модела на основу којих је ова лекција првобитно написана (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) у међувремену су повучене из каталога модела Microsoft Foundry Models. Примери кода у наставку користе `Llama-3.3-70B-Instruct` и `Llama-4-Scout-17B-16E-Instruct` као тренутно доступне алтернативе у каталогу модела Microsoft Foundry Models, па се и даље могу покретати.

Варијанте модела (како су првобитно обрађене у овој лекцији): 
- Llama 3.1 - 70B Instruct (повучен из употребе) 
- Llama 3.1 - 405B Instruct (повучен из употребе) 
- Llama 3.2 - 11B Vision Instruct (повучен из употребе) 
- Llama 3.2 - 90B Vision Instruct (повучен из употребе) 

Тренутно доступне алтернативе које се користе у примерима кода: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Напомена: Варијанте модела Llama 3 о којима је било речи изнад задржане су ради историјског контекста и више нису доступне у Microsoft Foundry Models.*

## Llama 3.1 

Са 405 милијарди параметара, Llama 3.1 спада у категорију модела великих језичких модела отвореног кода (LLM). 

Овај модел је унапређење претходног издања Llama 3, које доноси: 

- Већи контекстуални прозор — 128 хиљада токена уместо 8 хиљада токена 
- Већи максимални број излазних токена — 4096 уместо 2048 
- Бољу вишејезичну подршку — захваљујући повећаном броју токена за обучавање 

Ова побољшања омогућавају моделу Llama 3.1 да обрађује сложеније случајеве употребе приликом израде апликација генеративне вештачке интелигенције, укључујући: 
- Изворно позивање функција — могућност позивања спољних алатки и функција изван тока рада LLM-а
- Боље RAG перформансе — захваљујући већем контекстуалном прозору 
- Генерисање синтетичких података — могућност креирања ефикасних података за задатке као што је фино подешавање 

### Изворно позивање функција 

Llama 3.1 је фино подешен тако да ефикасније позива функције или алатке. Такође има две уграђене алатке које модел може да препозна као неопходне за употребу на основу корисничког упита. То су: 

- **Brave Search** — Може да се користи за добијање ажурних информација, као што су временски услови, претраживањем веба 
- **Wolfram Alpha** — Може да се користи за сложеније математичке прорачуне, тако да није потребно писати сопствене функције. 

Можете и да креирате сопствене алатке које LLM може да позива. 

У примеру кода у наставку: 

- Дефинишемо доступне алатке (brave_search, wolfram_alpha) у системском упиту. 
- Шаљемо кориснички упит о времену у одређеном граду. 
- LLM ће одговорити позивом алатке Brave Search, који ће изгледати овако: `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Напомена: Овај пример само позива алатку. Ако желите да добијете резултате, мораћете да направите бесплатан налог на страници Brave API и дефинишете саму функцију.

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

Иако је LLM, једно од ограничења модела Llama 3.1 јесте недостатак мултимодалности. Другим речима, не може да користи различите типове улаза, као што су слике, као упите и да пружа одговоре. Ова могућност је једна од главних функција модела Llama 3.2. Ове функције обухватају и: 

- Мултимодалност — могућност обраде текстуалних упита и упита са сликама 
- Варијанте мале до средње величине (11B и 90B) — омогућавају флексибилне опције примене, 
- Варијанте које обрађују само текст (1B и 3B) — омогућавају примену модела на рубним/мобилним уређајима и пружају малу латенцију 

Подршка за мултимодалност представља велики корак у свету модела отвореног кода. Пример кода у наставку користи и слику и текстуални упит да би добио анализу слике. Пошто је Llama 3.2 90B Vision Instruct повучен из употребе, пример користи `Llama-4-Scout-17B-16E-Instruct`, тренутно доступну изворно мултимодалну алтернативу. 


### Мултимодална подршка (концепт модела Llama 3.2; пример користи `Llama-4-Scout-17B-16E-Instruct`)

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

## Учење се овде не завршава — наставите путовање

Када завршите ову лекцију, погледајте нашу [колекцију за учење о генеративној вештачкој интелигенцији](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) да бисте наставили да унапређујете своје знање о генеративној вештачкој интелигенцији!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->