# Fejlesztés a Meta modellcsalád modelljeivel 

## Bevezetés 

Ebben a leckében a következőkről lesz szó: 

- A két fő Meta-modell, a Llama 3.1 és a Llama 3.2, valamint a kódmintákban használt, jelenleg elérhető alternatívák bemutatása (Llama 3.3 és Llama 4) 
- Az egyes modellek felhasználási módjainak és alkalmazási eseteinek megismerése 
- Kódminta, amely bemutatja az egyes modellek egyedi jellemzőit 


## A Meta modellcsalád 

Ebben a leckében a Meta modellcsalád, vagyis a „Llama-nyáj” két modelljét mutatjuk be: a Llama 3.1-et és a Llama 3.2-t. A meglévő kódpéldákban a Llama 3.3 és a Llama 4 üzemeltetett változatai szerepelnek, de ezek az alábbiakban ismertetett hat hónapos tanulási időszak alatt már nem érhetők el.

Ezek a modellek különböző változatokban érhetők el a [Microsoft Foundry Models katalógusában](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Megjegyzés:** A GitHub Models 2026. július végén megszűnt. További részletek a következő használatáról: [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) AI-modellekkel való prototípuskészítéshez.

> **Életciklus miatti akadály (2026. december 11-i ellenőrzés):** Az alább használt üzemeltetett `Llama-3.3-70B-Instruct` és `Llama-4-Scout-17B-16E-Instruct` ajánlatok kivezetésre kerülnek **2027. február 3-án**, a **2027. június 11-i** határidő előtt. A generálási beállításaik változatlanok maradnak, mivel nem sikerült igazolni, hogy van olyan kompatibilis Meta-alternatíva, amely a szükséges időtávon elérhető. Lásd a [szolgáltatói életciklus áttekintését](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Ez nem jelenti a letölthető Llama-súlyok kivezetését, és azt sem, hogy egy másik kiadó terméke a Meta leckéjének egyenértékű helyettesítője lenne.

Az üzemeltetett labor használatának feloldásához egy karbantartónak olyan, azonos kiadótól származó üzemeltetési megoldást kell választania, amelynek dokumentált az életciklusa: jóváhagyott felügyelt számítási környezetben történő üzembe helyezést vagy külön támogatott helyi futtatókörnyezetet. A kód módosítása előtt ellenőrizze a Llama licencét, a gyorsító- vagy helyi hardverkövetelményeket, a költségeket, valamint az alább használt eszközhívási és képbemeneti viselkedést. Az ellenőrzött ütemterv nem sorol fel helyettesítőt ezekhez az üzemeltetett ajánlatokhoz; ne váltson másik kiadó termékére, és ne feltételezze, hogy a súlyok letöltése bizonyítja az üzemeltetett labor további működőképességét.

A Foundry Local katalógusában nem szerepelt Meta/Llama-bejegyzés az ehhez az
áttekintéshez ellenőrzött katalógusban. Nem állítjuk, hogy létezik Foundry Local-helyettesítő vagy működő helyi eszköz-/és látásalapú labor.
Lásd a [helyi kompatibilitási mátrixot](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Modellváltozatok (az eredetileg ebben a leckében tárgyaltak szerint): 
- Llama 3.1 – 70B Instruct (kivezetve) 
- Llama 3.1 – 405B Instruct (kivezetve) 
- Llama 3.2 – 11B Vision Instruct (kivezetve) 
- Llama 3.2 – 90B Vision Instruct (kivezetve) 

A kódpéldákban használt, jelenleg elérhető alternatívák: 
- Llama 3.3 – 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout – 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Megjegyzés: A fent tárgyalt Llama 3-változatok történeti kontextus miatt szerepelnek itt; a Microsoft Foundry Models szolgáltatásban már nem érhetők el.*

## Llama 3.1 

A 405 milliárd paraméterével a Llama 3.1 a nyílt forráskódú LLM-ek kategóriájába tartozik. 

A modell a korábbi Llama 3 kiadás továbbfejlesztett változata, amely a következőket kínálja: 

- Nagyobb kontextusablak – 128 ezer token a 8 ezerrel szemben 
- Nagyobb maximális kimeneti tokenszám – 4096 a 2048-cal szemben 
- Jobb többnyelvű támogatás – a betanításhoz használt tokenszám növelésének köszönhetően 

Ezek révén a Llama 3.1 összetettebb felhasználási eseteket is képes kezelni a GenAI-alkalmazások készítésekor, például: 
- Natív függvényhívás – külső eszközök és függvények meghívásának lehetősége az LLM-munkafolyamaton kívül
- Jobb RAG-teljesítmény – a nagyobb kontextusablaknak köszönhetően 
- Szintetikus adatok generálása – felhasználható adatok létrehozásának lehetősége olyan feladatokhoz, mint a finomhangolás 

### Natív függvényhívás 

A Llama 3.1-et úgy hangolták finomra, hogy hatékonyabban hajtson végre függvény- vagy eszközhívásokat. Emellett két beépített eszközzel is rendelkezik, amelyeket a modell a felhasználói prompt alapján szükségesnek ítélhet. Ezek az eszközök: 

- **Brave Search** - Webes kereséssel naprakész információk, például időjárási adatok lekérésére használható 
- **Wolfram Alpha** - Összetettebb matematikai számításokhoz használható, így nincs szükség saját függvények írására. 

Saját egyéni eszközöket is létrehozhat, amelyeket az LLM meghívhat. 

Az alábbi kódpéldában: 

- Meghatározzuk az elérhető eszközöket (brave_search, wolfram_alpha) a rendszerpromptban. 
- Olyan felhasználói promptot küldünk, amely egy adott város időjárásáról kérdez. 
- Az LLM egy eszközhívással válaszol a Brave Search eszközhöz, amely így fog kinézni `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Megjegyzés: Ez a példa csak az eszközhívást hajtja végre. Az eredmények lekéréséhez hozzon létre egy ingyenes fiókot a Brave API oldalán, és definiálja magát a függvényt.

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

Bár LLM, a Llama 3.1 egyik korlátozása a multimodalitás hiánya. Vagyis nem képes különböző típusú bemeneteket, például képeket promptként használni, és ezekre választ adni. Ez a képesség a Llama 3.2 egyik fő jellemzője. További jellemzői: 

- Multimodalitás – szöveges és képi promptok értelmezésére is képes 
- Kis és közepes méretű változatok (11B és 90B) – ez rugalmas üzembe helyezési lehetőségeket kínál, 
- Csak szöveges változatok (1B és 3B) – ezek lehetővé teszik a modell peremeszközökön való üzembe helyezését / és mobileszközökön való használatát, alacsony késleltetés mellett 

A multimodális támogatás jelentős előrelépést jelent a nyílt forráskódú modellek világában. Az alábbi kódpélda egy képet és egy szöveges promptot is felhasznál a kép elemzéséhez. Mivel a Llama 3.2 90B Vision Instruct kivezetésre került, a példa ezt használja: `Llama-4-Scout-17B-16E-Instruct`, egy jelenleg elérhető, natív multimodális alternatívát. 


### Multimodális támogatás (Llama 3.2-koncepció; a példa ezt használja: `Llama-4-Scout-17B-16E-Instruct`)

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

A lecke elvégzése után tekintse meg a [Generatív AI-tanulási gyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) hogy tovább bővítse a generatív AI-val kapcsolatos ismereteit!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->