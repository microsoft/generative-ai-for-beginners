# Kūrimas naudojant Meta šeimos modelius 

## Įvadas 

Šioje pamokoje aptarsime: 

- Apžvelgsime du pagrindinius Meta šeimos modelius – Llama 3.1 ir Llama 3.2, taip pat šiuo metu prieinamas alternatyvas, naudojamas kodo pavyzdžiuose (Llama 3.3 ir Llama 4) 
- Suprasime kiekvieno modelio naudojimo atvejus ir scenarijus 
- Kodo pavyzdys, kuriame parodomos išskirtinės kiekvieno modelio funkcijos 


## Meta modelių šeima 

Šioje pamokoje apžvelgsime 2 Meta šeimos, arba „Llama bandos“, modelius – Llama 3.1 ir Llama 3.2. Esamuose kodo pavyzdžiuose naudojamos priglobtos Llama 3.3 ir Llama 4 pasiūlos, tačiau jos lieka neprieinamos toliau aprašytu šešių mėnesių mokymosi laikotarpiu.

Šie modeliai siūlomi įvairiais variantais ir yra prieinami [Microsoft Foundry Models kataloge](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Pastaba:** GitHub Models veikla nutraukta 2026 m. liepos pabaigoje. Daugiau informacijos apie naudojimą rasite [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) kuriant prototipus su DI modeliais.

> **Gyvavimo ciklo kliūtis (patikrinta 2026 m. gruodžio 11 d.):** Priglobtos `Llama-3.3-70B-Instruct` ir `Llama-4-Scout-17B-16E-Instruct` pasiūlos, naudojamos toliau, bus nutrauktos **2027 m. vasario 3 d.**, iki **2027 m. birželio 11 d.** ribinės datos. Jų generavimo parinktys nesikeičia, nes nepatvirtinta, kad yra suderinamas Meta pakaitalas, atitinkantis reikalaujamą laikotarpį. Žr. [teikėjo gyvavimo ciklo apžvalgą](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Tai nereiškia, kad nutraukiamas atsisiunčiamų Llama svorių teikimas, arba kad kitas leidėjas yra lygiavertis pakaitalas šiai Meta pamokai.

Kad priglobta laboratorija vėl veiktų, prižiūrėtojas turi pasirinkti to paties leidėjo priglobimo būdą su dokumentuotu gyvavimo ciklu: patvirtintą valdomos skaičiavimo aplinkos diegimą arba atskirai palaikomą vietinę vykdymo aplinką. Prieš keičiant kodą, patvirtinkite Llama licenciją, spartintuvo arba vietinės aparatinės įrangos reikalavimus, išlaidas, taip pat toliau naudojamą įrankių iškvietimo ir vaizdų įvesties veikimą. Patikrintame tvarkaraštyje šioms priglobtoms pasiūloms pakaitalas nenurodytas; nepereikite prie kito leidėjo ir nemanykite, kad atsisiuntus svorius priglobta laboratorija vis dar veikia.

Jokio Meta/Llama įrašo negrąžino šiai
peržiūrai tikrintas Foundry Local katalogas. Netvirtinama, kad yra Foundry Local pakaitalas ar veikianti vietinė įrankių ir vaizdo/laboratorija.
Žr. [vietinio suderinamumo matricą](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Modelių variantai (kaip iš pradžių aptarta šioje pamokoje): 
- Llama 3.1 – 70B Instruct (nebepasiekiamas) 
- Llama 3.1 – 405B Instruct (nebepasiekiamas) 
- Llama 3.2 – 11B Vision Instruct (nebepasiekiamas) 
- Llama 3.2 – 90B Vision Instruct (nebepasiekiamas) 

Šiuo metu prieinamos alternatyvos, naudojamos kodo pavyzdžiuose: 
- Llama 3.3 – 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout – 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Pastaba: pirmiau aptarti Llama 3 variantai palikti istoriniam kontekstui ir nebėra prieinami Microsoft Foundry Models.*

## Llama 3.1 

Turėdamas 405 milijardus parametrų, Llama 3.1 priskiriamas atvirojo kodo LLM kategorijai. 

Šis modelis yra ankstesnės Llama 3 versijos patobulinimas, pasižymintis: 

- Didesniu konteksto langu – 128 tūkst. žetonų vietoj 8 tūkst. 
- Didesniu maksimaliu išvesties žetonų skaičiumi – 4096 vietoj 2048 
- Geresniu daugiakalbių kalbų palaikymu dėl didesnio mokymui naudotų žetonų skaičiaus 

Dėl šių savybių Llama 3.1 gali spręsti sudėtingesnius naudojimo atvejus kuriant generatyvinio DI programas, įskaitant: 
- Integruotą funkcijų iškvietimą – galimybę iškviesti išorinius įrankius ir funkcijas už LLM darbo eigos ribų
- Geresnį RAG veikimą dėl didesnio konteksto lango 
- Sintetinių duomenų generavimą – galimybę kurti tinkamus duomenis tokioms užduotims kaip tikslinamasis mokymas 

### Integruotas funkcijų iškvietimas 

Llama 3.1 buvo tiksliai suderintas, kad galėtų veiksmingiau iškviesti funkcijas ar įrankius. Jame taip pat yra du integruoti įrankiai, kuriuos modelis gali atpažinti kaip reikalingus pagal naudotojo užklausą. Šie įrankiai: 

- **Brave Search** – galima naudoti naujausiai informacijai, pavyzdžiui, orams, gauti atliekant paiešką žiniatinklyje 
- **Wolfram Alpha** – galima naudoti sudėtingesniems matematiniams skaičiavimams, todėl nereikia rašyti savo funkcijų. 

Taip pat galite sukurti savo pasirinktinius įrankius, kuriuos LLM galės iškviesti. 

Toliau pateiktame kodo pavyzdyje: 

- Apibrėžiame galimus įrankius (brave_search, wolfram_alpha) sistemos užklausoje. 
- Siunčiame naudotojo užklausą apie orus nurodytame mieste. 
- LLM atsakys iškviesdamas Brave Search įrankį; iškvietimas atrodys taip `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Pastaba: šiame pavyzdyje tik iškviečiamas įrankis. Jei norite gauti rezultatus, turėsite susikurti nemokamą paskyrą Brave API puslapyje ir apibrėžti pačią funkciją.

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

Nors Llama 3.1 yra LLM, vienas jo trūkumų – daugiarūšiškumo nebuvimas. Kitaip tariant, jis negali naudoti skirtingų tipų įvesties, pavyzdžiui, vaizdų kaip užklausų, ir pateikti atsakymų. Ši galimybė yra viena pagrindinių Llama 3.2 funkcijų. Tarp kitų funkcijų: 

- Daugiarūšiškumas – galimybė įvertinti ir tekstines, ir vaizdines užklausas 
- Maži ir vidutinio dydžio variantai (11B ir 90B) – tai suteikia lanksčių diegimo galimybių, 
- Tik tekstą apdorojantys variantai (1B ir 3B) – tai leidžia diegti modelį kraštiniuose įrenginiuose / ir mobiliuosiuose įrenginiuose, užtikrinant mažą delsą 

Daugiarūšio įvesties palaikymas yra didelis žingsnis atvirojo kodo modelių pasaulyje. Toliau pateiktame kodo pavyzdyje analizuojamas vaizdas, pateikiant ir vaizdą, ir tekstinę užklausą. Kadangi Llama 3.2 90B Vision Instruct nebepasiekiamas, pavyzdyje naudojama `Llama-4-Scout-17B-16E-Instruct`, šiuo metu prieinama iš prigimties daugiarūšė alternatyva. 


### Daugiarūšio įvesties palaikymas (Llama 3.2 koncepcija; pavyzdyje naudojama `Llama-4-Scout-17B-16E-Instruct`)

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

## Mokymasis čia nesibaigia – tęskite kelionę

Baigę šią pamoką, peržiūrėkite mūsų [generatyvinio DI mokymosi rinkinį](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite savo generatyvinio DI žinias!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->