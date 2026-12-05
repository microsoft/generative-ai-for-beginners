# Darbas su Meta šeimos modeliais 

## Įvadas 

Ši pamoka apims: 

- Tyrinėjame du pagrindinius Meta šeimos modelius – Llama 3.1 ir Llama 3.2, taip pat šiuo metu naudojamus alternatyvius modelius kodo pavyzdžiuose (Llama 3.3 ir Llama 4) 
- Suprantame kiekvieno modelio naudojimo atvejus ir scenarijus 
- Kodo pavyzdį, rodantį kiekvieno modelio unikalias funkcijas 


## Meta šeimos modeliai 

Šioje pamokoje nagrinėsime 2 modelius iš Meta šeimos arba „Llama Herd“ – Llama 3.1 ir Llama 3.2. Veikiantys kodo pavyzdžiai naudoja Llama 3.3 ir Llama 4, kurie šiuo metu yra prieinami Microsoft Foundry Models kataloge.

Šie modeliai yra skirtingų variantų ir yra prieinami [Microsoft Foundry Models kataloge](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Pastaba:** GitHub Models buvo nutrauktas 2026 metų liepą. Daugiau informacijos apie [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) naudojimą AI modelių prototipavimui rasite čia.

> **Pastaba:** Konkrečios modelių versijos, prieš kuriuos ši pamoka buvo parašyta (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct), nuo to laiko buvo pašalintos iš Microsoft Foundry Models katalogo. Žemiau pateikti kodo pavyzdžiai naudoja `Llama-3.3-70B-Instruct` ir `Llama-4-Scout-17B-16E-Instruct` kaip šiuo metu prieinamas alternatyvas iš Microsoft Foundry Models katalogo, todėl jie vis dar veikia šiandien.

Modelio variantai (kaip iš pradžių aptarta šioje pamokoje): 
- Llama 3.1 - 70B Instruct (nutrauktas) 
- Llama 3.1 - 405B Instruct (nutrauktas) 
- Llama 3.2 - 11B Vision Instruct (nutrauktas) 
- Llama 3.2 - 90B Vision Instruct (nutrauktas) 

Šiuo metu kodo pavyzdžiuose naudojamos prieinamos alternatyvos: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Pastaba: Aukščiau aptarti Llama 3 variantai išlaikomi istoriniu kontekstu ir nebėra prieinami Microsoft Foundry Models kataloge.*

## Llama 3.1 

Turint 405 milijardus parametrų, Llama 3.1 patenka į atviro kodo LLM kategoriją. 

Modelis yra ankstesniojo Llama 3 atnaujinimas, siūlantis: 

- Didesnį konteksto langą – 128 tūkst. žodžių vietoj 8 tūkst. žodžių 
- Didesnį maksimalų išeities žodžių skaičių – 4096 vietoj 2048 
- Geresnę daugiakalbę palaikymą – dėl padidinto treniruočių žodžių kiekio 

Tai leidžia Llama 3.1 efektyviau tvarkyti sudėtingesnius GenAI programų naudojimo atvejus, įskaitant: 
- Vietinį funkcijų kvietimą – galimybę kviesti išorinius įrankius ir funkcijas už LLM darbo eigų ribų 
- Geresnį RAG veikimą – dėl didesnio konteksto lango 
- Sintetinį duomenų generavimą – galimybę kurti veiksmingus duomenis, skirtus užduočių, tokių kaip tobulinimas, atlikimui 

### Vietinis funkcijų kvietimas 

Llama 3.1 yra tiksliau sureguliuotas efektyviau vykdyti funkcijų ar įrankių kvietimus. Taip pat jis turi du integruotus įrankius, kuriuos modelis gali identifikuoti kaip reikalingus naudoti pagal naudotojo užklausą. Šie įrankiai yra: 

- **Brave Search** – gali būti naudojamas gauti atnaujintą informaciją, pavyzdžiui, orų prognozę, atliekant internetinę paiešką 
- **Wolfram Alpha** – gali būti naudojamas sudėtingesniems matematiniams skaičiavimams, todėl nebereikia rašyti savo funkcijų. 

Taip pat galite sukurti savo pritaikytus įrankius, kuriuos LLM gali kviesti. 

Žemiau pateiktame kodo pavyzdyje: 

- Sistemos užklausoje apibrėžiame prieinamus įrankius (brave_search, wolfram_alpha). 
- Išsiunčiame naudotojo užklausą, klausiant apie orą tam tikrame mieste. 
- LLM atsakys įrankio kvietimu Brave Search įrankiui, kuris atrodys taip: `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Pastaba: šis pavyzdys tik kviečia įrankį, jei norite gauti rezultatus, turėsite susikurti nemokamą paskyrą Brave API puslapyje ir apibrėžti pačią funkciją. 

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

Nors tai ir LLM, vienas iš Llama 3.1 trūkumų yra multimodalumo trūkumas. Tai reiškia, kad jis negali naudoti skirtingų tipus įvesties, pavyzdžiui, vaizdų kaip užklausų ir pateikti atsakymus. Ši galimybė yra viena pagrindinių Llama 3.2 savybių. Kitos savybės taip pat apima: 

- Multimodalumas – gali įvertinti tiek teksto, tiek vaizdo užklausas 
- Maži ir vidutiniai dydžio variantai (11B ir 90B) – tai suteikia lankstumo diegimo galimybes 
- Tik teksto variantai (1B ir 3B) – leidžia modelį diegti prie vartų / mobiliuosiuose įrenginiuose ir užtikrina mažą delsą 

Multimodalumo palaikymas yra didelis žingsnis atvirojo kodo modelių pasaulyje. Žemiau pateiktas kodo pavyzdys naudoja tiek vaizdą, tiek teksto užklausą vaizdo analizei. Kadangi Llama 3.2 90B Vision Instruct buvo nutrauktas, pavyzdyje naudojama `Llama-4-Scout-17B-16E-Instruct`, šiuo metu prieinama natūraliai multimodali alternatyva. 


### Multimodalo palaikymas (Llama 3.2 koncepcija; pavyzdyje naudojama `Llama-4-Scout-17B-16E-Instruct`)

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

## Mokymasis čia nesibaigia, tęskite kelionę

Baigę šią pamoką, peržiūrėkite mūsų [Generatyviosios AI mokymosi kolekciją](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), kad toliau gilintumėtės į generatyviosios AI žinias!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->