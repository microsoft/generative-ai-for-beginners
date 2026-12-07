# Építés a Meta család modelljeivel 

## Bevezetés 

Ez a lecke a következőket tárgyalja: 

- A Meta család két fő modelljének – a Llama 3.1-nek és a Llama 3.2-nek –, valamint a kódmintákban használt, jelenleg elérhető alternatíváknak (Llama 3.3 és Llama 4) a megismerése 
- Az egyes modellek felhasználási eseteinek és forgatókönyveinek megértése 
- Kódminta az egyes modellek egyedi jellemzőinek bemutatására 


## A Meta modellek családja 

Ebben a leckében a Meta család, vagyis a „Llama-csorda” két modelljét vizsgáljuk meg: a Llama 3.1-et és a Llama 3.2-t. A futtatható kódpéldák a Llama 3.3-at és a Llama 4-et használják, amelyek jelenleg elérhető alternatívák a Microsoft Foundry Models katalógusában.

Ezek a modellek különböző változatokban érhetők el a [Microsoft Foundry Models katalógusában](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Megjegyzés:** A GitHub Models 2026. július végén megszűnt. További részleteket arról, hogyan készíthet prototípusokat MI-modellekkel a [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) használatával, itt talál.

> **Megjegyzés:** Azok a konkrét modellverziók, amelyekhez eredetileg ezt a leckét írtuk (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct), azóta kikerültek a Microsoft Foundry Models katalógusából. Az alábbi kódpéldák a `Llama-3.3-70B-Instruct` és a `Llama-4-Scout-17B-16E-Instruct` modelleket használják, amelyek jelenleg elérhető alternatívák a Microsoft Foundry Models katalógusában, így ma is futtathatók.

Modellváltozatok (ahogyan ez a lecke eredetileg bemutatta őket): 
- Llama 3.1 - 70B Instruct (kivezetve) 
- Llama 3.1 - 405B Instruct (kivezetve) 
- Llama 3.2 - 11B Vision Instruct (kivezetve) 
- Llama 3.2 - 90B Vision Instruct (kivezetve) 

A kódpéldákban használt, jelenleg elérhető alternatívák: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Megjegyzés: A fent tárgyalt Llama 3 változatok történeti összefüggésben szerepelnek, és már nem érhetők el a Microsoft Foundry Models szolgáltatásban.*

## Llama 3.1 

A 405 milliárd paraméteres Llama 3.1 a nyílt forráskódú LLM-ek kategóriájába tartozik. 

A modell a korábbi Llama 3 kiadás továbbfejlesztett változata, amely a következőket kínálja: 

- Nagyobb kontextusablak – 128 ezer token a 8 ezer tokennel szemben 
- Nagyobb maximális kimeneti tokenszám – 4096 a 2048-cal szemben 
- Jobb többnyelvű támogatás – a betanításhoz használt tokenek számának növekedése miatt 

Ezek lehetővé teszik, hogy a Llama 3.1 összetettebb felhasználási eseteket kezeljen a generatív MI-alkalmazások fejlesztésekor, többek között: 
- Natív függvényhívás – külső eszközök és függvények meghívásának lehetősége az LLM munkafolyamatán kívül
- Jobb RAG-teljesítmény – a nagyobb kontextusablaknak köszönhetően 
- Szintetikus adatok generálása – hatékony adatok létrehozásának lehetősége olyan feladatokhoz, mint például a finomhangolás 

### Natív függvényhívás 

A Llama 3.1-et finomhangolták, hogy hatékonyabban hajtson végre függvény- vagy eszközhívásokat. Két beépített eszközzel is rendelkezik, amelyeket a modell a felhasználói prompt alapján szükségesnek ítélhet. Ezek az eszközök: 

- **Brave Search** – használható naprakész információk, például az időjárás lekérésére webes kereséssel 
- **Wolfram Alpha** – összetettebb matematikai számításokhoz használható, így nincs szükség saját függvények írására. 

Saját egyéni eszközöket is létrehozhat, amelyeket az LLM meghívhat. 

Az alábbi kódpéldában: 

- A rendszerpromptban definiáljuk az elérhető eszközöket (brave_search, wolfram_alpha). 
- Olyan felhasználói promptot küldünk, amely egy adott város időjárásáról kérdez. 
- Az LLM a Brave Search eszköz meghívásával válaszol, így: `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Megjegyzés: Ez a példa csak az eszközhívást hajtja végre. Ha szeretné megkapni az eredményeket is, hozzon létre egy ingyenes fiókot a Brave API oldalán, és definiálja magát a függvényt.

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

Annak ellenére, hogy LLM, a Llama 3.1 egyik korlátja a multimodalitás hiánya. Ez azt jelenti, hogy nem képes különböző típusú bemeneteket, például képeket promptként használni és válaszokat adni rájuk. Ez a képesség a Llama 3.2 egyik fő jellemzője. További jellemzői: 

- Multimodalitás – képes a szöveges és képi promptok együttes értékelésére 
- Kis és közepes méretű változatok (11B és 90B) – rugalmas telepítési lehetőségeket biztosítanak, 
- Csak szöveges változatok (1B és 3B) – lehetővé teszik a modell perem- és mobileszközökön való telepítését, és alacsony késleltetést biztosítanak 

A multimodális támogatás jelentős előrelépést képvisel a nyílt forráskódú modellek világában. Az alábbi kódpélda kép és szöveges prompt együttes használatával elemzi a képet. Mivel a Llama 3.2 90B Vision Instruct kikerült a kínálatból, a példa a `Llama-4-Scout-17B-16E-Instruct` modellt használja, amely jelenleg elérhető, natívan multimodális alternatíva. 


### Multimodális támogatás (a Llama 3.2 koncepciója; a példa a `Llama-4-Scout-17B-16E-Instruct` modellt használja)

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

## A tanulás itt nem ér véget, folytassa az utat

A lecke elvégzése után tekintse meg a [Generatív MI-tanulási gyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), hogy tovább bővítse generatív MI-ismereteit!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->