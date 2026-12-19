# Изградња са моделима породице Meta 

## Увод 

У овој лекцији обрадићемо: 

- Истраживање два главна модела породице Meta — Llama 3.1 и Llama 3.2, као и тренутно доступних алтернатива које се користе у примерима кода (Llama 3.3 и Llama 4) 
- Разумевање случајева употребе и сценарија за сваки модел 
- Пример кода који приказује јединствене функције сваког модела 


## Породица модела Meta 

У овој лекцији истражићемо 2 модела из породице Meta, односно „крда Llama“ — Llama 3.1 и Llama 3.2. Постојећи примери кода користе хостоване понуде Llama 3.3 и Llama 4, али остају блокирани током шестомесечног периода за учење који је описан у наставку.

Ови модели долазе у различитим варијантама и доступни су у [каталогу модела Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Напомена:** GitHub Models је повучен крајем јула 2026. Ево више детаља о коришћењу [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) за израду прототипа помоћу AI модела.

> **Блокада због животног циклуса (проверено 11. децембра 2026.):** Хостоване `Llama-3.3-70B-Instruct` и `Llama-4-Scout-17B-16E-Instruct` понуде које се користе у наставку повлаче се **3. фебруара 2027.**, пре **11. јуна 2027.** крајњег датума. Избори за генерисање остају непромењени јер није потврђена компатибилна замена компаније Meta са потребним временским оквиром. Погледајте [преглед животног циклуса добављача](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). То не значи да се повлаче Llama тежине које се могу преузети нити да је други издавач еквивалентна замена за ову лекцију о Meta.

Да би се деблокирала хостована лабораторијска вежба, одржавалац треба да изабере путању хостовања код истог издавача са документованим животним циклусом: одобрено управљано рачунарско окружење или засебно подржано локално окружење за извршавање. Пре измене кода проверите лиценцу за Llama, захтеве за акцелератор или локални хардвер, трошкове и понашање при позивању алата и уносу слика које се користи у наставку. У провереном распореду није наведена замена за ове хостоване понуде; немојте прелазити на другог издавача нити претпостављати да преузимање тежина доказује да хостована лабораторијска вежба и даље функционише.

Ниједан Meta/Llama модел није пронађен у каталогу Foundry Local који је проверен за овај
преглед. Не тврди се да постоји замена у Foundry Local-у нити функционална локална лабораторијска вежба за алате и/обраду слика.
Погледајте [матрицу локалне компатибилности](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Варијанте модела (како су првобитно обрађене у овој лекцији): 
- Llama 3.1 - 70B Instruct (повучен) 
- Llama 3.1 - 405B Instruct (повучен) 
- Llama 3.2 - 11B Vision Instruct (повучен) 
- Llama 3.2 - 90B Vision Instruct (повучен) 

Тренутно доступне алтернативе које се користе у примерима кода: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Напомена: Варијанте Llama 3 о којима је било речи изнад задржане су ради историјског контекста и више нису доступне у Microsoft Foundry Models.*

## Llama 3.1 

Са 405 милијарди параметара, Llama 3.1 спада у категорију LLM-ова отвореног кода. 

Овај модел је надоградња претходног издања Llama 3, са следећим побољшањима: 

- Већи контекстни прозор — 128k токена уместо 8k токена 
- Већи максимални број излазних токена — 4096 уместо 2048 
- Боља вишејезична подршка — захваљујући повећању броја токена за обучавање 

Ова побољшања омогућавају моделу Llama 3.1 да обрађује сложеније случајеве употребе при изради апликација генеративне AI, укључујући: 
- Нативно позивање функција — могућност позивања спољних алата и функција изван тока рада LLM-а
- Боље RAG перформансе — захваљујући већем контекстном прозору 
- Генерисање синтетичких података — могућност креирања корисних података за задатке као што је фино подешавање 

### Нативно позивање функција 

Модел Llama 3.1 је додатно обучен како би ефикасније позивао функције или алате. Поседује и два уграђена алата које модел може да препозна као потребне на основу корисничког упита. То су: 

- **Brave Search** - Може да се користи за добијање ажурираних информација, као што су временске прилике, претрагом веба 
- **Wolfram Alpha** - Може да се користи за сложеније математичке прорачуне, па није потребно писати сопствене функције. 

Можете да направите и сопствене прилагођене алате које LLM може да позива. 

У примеру кода у наставку: 

- Дефинишемо доступне алате (brave_search, wolfram_alpha) у системском упиту. 
- Шаљемо кориснички упит о временским приликама у одређеном граду. 
- LLM ће одговорити позивом алата Brave Search, који ће изгледати овако `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Напомена: Овај пример само позива алат. Да бисте добили резултате, треба да направите бесплатан налог на страници Brave API-ја и дефинишете саму функцију.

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

Упркос томе што је LLM, једно ограничење модела Llama 3.1 јесте недостатак мултимодалности. Другим речима, не може да користи различите врсте уноса, као што су слике у упитима, нити да на њих одговара. Та могућност је једна од главних одлика модела Llama 3.2. Ове одлике обухватају и: 

- Мултимодалност — могућност анализе текстуалних упита и упита са сликама 
- Варијанте мале до средње величине (11B и 90B) - што омогућава флексибилне опције за примену, 
- Варијанте које обрађују само текст (1B и 3B) - што омогућава примену модела на рубним уређајима / и мобилним уређајима и обезбеђује мало кашњење 

Подршка за мултимодалност представља велики корак у свету модела отвореног кода. Пример кода у наставку користи и слику и текстуални упит да би анализирао слику. Пошто је Llama 3.2 90B Vision Instruct повучен, пример користи `Llama-4-Scout-17B-16E-Instruct`, тренутно доступну изворно мултимодалну алтернативу. 


### Подршка за мултимодалност (концепт модела Llama 3.2; у примеру се користи `Llama-4-Scout-17B-16E-Instruct`)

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

Када завршите ову лекцију, погледајте нашу колекцију [за учење генеративне AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) и наставите да унапређујете своје знање о генеративној AI!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->