# Meta perekonna mudelitega töötamine 

## Sissejuhatus 

Selles õppetükis käsitleme järgmist: 

- Tutvume Meta perekonna kahe peamise mudeliga – Llama 3.1 ja Llama 3.2 – ning praegu saadaolevate alternatiividega, mida koodinäidetes kasutatakse (Llama 3.3 ja Llama 4) 
- Saame aru iga mudeli kasutusjuhtudest ja -stsenaariumidest 
- Koodinäide, mis tutvustab iga mudeli eripärasid 


## Meta mudelite perekond 

Selles õppetükis tutvume Meta perekonna ehk „Llama karja“ kahe mudeliga: Llama 3.1 ja Llama 3.2. Olemasolevates koodinäidetes kasutatakse hostitud Llama 3.3 ja Llama 4 pakkumisi, kuid need jäävad allpool kirjeldatud kuuekuulise õppeperioodi jooksul blokeerituks.

Neid mudeleid on saadaval eri variantidena ning need on leitavad kataloogist [Microsoft Foundry mudelid](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Märkus:** GitHub Models eemaldati kasutuselt 2026. aasta juuli lõpus. Lisateavet tehisintellektimudelite prototüüpimiseks kasutamise kohta leiate [Microsoft Foundry mudelite](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) abil.

> **Elutsükli takistus (kontrollitud 11. detsembril 2026):** Allhostitud `Llama-3.3-70B-Instruct` ja `Llama-4-Scout-17B-16E-Instruct` allpool kasutatavate pakkumiste kasutusaeg lõpeb **3. veebruaril 2027**, enne **11. juuni 2027** tähtaega. Nende genereerimisvalikud jäävad samaks, sest pole kontrollitud, kas leidub nõutud ajavahemiku jaoks sobivat Meta asendust. Vt [pakkuja elutsükli ülevaadet](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). See ei tähenda allalaaditavate Llama kaalude kasutuselt kõrvaldamist ega seda, et mõni teine väljaandja oleks selle Meta õppetüki samaväärne asendus.

Hostitud labori kasutamise takistuse kõrvaldamiseks peab hooldaja valima sama väljaandja hostimistee, mille elutsükkel on dokumenteeritud: heakskiidetud hallatud arvutusressurssidel juurutuse või eraldi toetatud kohaliku käituskeskkonna. Enne koodi muutmist kontrollige Llama litsentsi, kiirendi- või kohaliku riistvara nõudeid, kulusid ning allpool kasutatavat tööriistakutsete ja pildivaate sisendi käitumist. Kontrollitud ajakavas pole nende hostitud pakkumiste jaoks asendust loetletud; ärge lülituge teisele väljaandjale ega eeldage, et kaalude allalaadimine tõendab hostitud labori toimivust.

Meta/Llama kirjet ei leitud selle ülevaate jaoks kontrollitud Foundry Locali kataloogist
. Foundry Locali asendust ega toimivat kohalikku tööriista- ja/nägemisvõimega laborit ei pakuta.
Vt [kohaliku ühilduvuse maatriksit](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Mudelite variandid (nagu neid selles õppetükis algselt käsitleti): 
- Llama 3.1 – 70B Instruct (kasutuselt kõrvaldatud) 
- Llama 3.1 – 405B Instruct (kasutuselt kõrvaldatud) 
- Llama 3.2 – 11B Vision Instruct (kasutuselt kõrvaldatud) 
- Llama 3.2 – 90B Vision Instruct (kasutuselt kõrvaldatud) 

Koodinäidetes kasutatavad praegu saadaolevad alternatiivid: 
- Llama 3.3 – 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout – 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Märkus. Eespool käsitletud Llama 3 variandid on ajaloolise konteksti huvides alles jäetud, kuid need pole Microsoft Foundry mudelites enam saadaval.*

## Llama 3.1 

405 miljardi parameetriga Llama 3.1 kuulub avatud lähtekoodiga suurte keelemudelite kategooriasse. 

Mudel on varasema Llama 3 versiooni edasiarendus, pakkudes järgmist: 

- Suurem kontekstiaken – 128 000 tokenit 8000 tokeni asemel 
- Suurem maksimaalne väljundtokenite arv – 4096 2048 asemel 
- Parem mitmekeelsuse tugi – tänu treeningtokenite arvu suurendamisele 

Need võimalused aitavad Llama 3.1-l tulla toime keerukamate kasutusjuhtudega generatiivse tehisintellekti rakenduste loomisel, sealhulgas: 
- Natiivne funktsioonikutse – võimalus kutsuda LLM-i töövoost väljaspool olevaid väliseid tööriistu ja funktsioone
- Parem RAG-i jõudlus – tänu suuremale kontekstiaknale 
- Sünteetiliste andmete genereerimine – võimalus luua tõhusalt andmeid selliste ülesannete jaoks nagu peenhäälestus 

### Natiivne funktsioonikutse 

Llama 3.1 on peenhäälestatud, et funktsiooni- või tööriistakutseid tõhusamalt teha. Sellel on ka kaks sisseehitatud tööriista, mille kasutamise vajaduse saab mudel tuvastada kasutaja viiba põhjal. Need tööriistad on: 

- **Brave Search** – saab kasutada ajakohase teabe, näiteks ilmaennustuse leidmiseks veebiotsingu abil 
- **Wolfram Alpha** – saab kasutada keerukamate matemaatiliste arvutuste tegemiseks, nii et oma funktsioone pole vaja kirjutada. 

Samuti saate luua oma kohandatud tööriistu, mida LLM saab kutsuda. 

Allolevas koodinäites: 

- Määratleme saadaolevad tööriistad (brave_search, wolfram_alpha) süsteemiviibas. 
- Saadame kasutaja viiba, milles küsitakse ühes kindlas linnas valitseva ilma kohta. 
- LLM vastab tööriistakutsega Brave Searchile, mis näeb välja nii `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Märkus. See näide teeb ainult tööriistakutse. Tulemuste saamiseks tuleb luua tasuta konto Brave API lehel ja määratleda funktsioon ise.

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

Kuigi Llama 3.1 on suur keelemudel, on selle üks piiranguid multimodaalsuse puudumine. See tähendab, et mudel ei saa kasutada eri tüüpi sisendeid, näiteks pilte viipadeks, ega neile vastata. See võimalus on Llama 3.2 üks peamisi omadusi. Muud omadused on järgmised: 

- Multimodaalsus – suudab hinnata nii teksti- kui ka pildiviipasid 
- Väikesed ja keskmise suurusega variandid (11B ja 90B) – see pakub paindlikke juurutusvõimalusi, 
- Ainult teksti töötlevad variandid (1B ja 3B) – see võimaldab mudelit juurutada servseadmetesse / ja mobiilseadmetesse ning tagab väikese latentsuse 

Multimodaalse toe lisandumine on avatud lähtekoodiga mudelite maailmas suur samm edasi. Allolev koodinäide kasutab pildi analüüsimiseks nii pilti kui ka tekstiviipa. Kuna Llama 3.2 90B Vision Instruct on kasutuselt kõrvaldatud, kasutatakse näites mudelit `Llama-4-Scout-17B-16E-Instruct`, mis on praegu saadaval ja olemuslikult multimodaalne alternatiiv. 


### Multimodaalne tugi (Llama 3.2 kontseptsioon; näites kasutatakse mudelit `Llama-4-Scout-17B-16E-Instruct`)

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

## Õppimine ei lõpe siin – jätkake teekonda

Pärast selle õppetüki läbimist tutvuge meie [generatiivse tehisintellekti õpperessursside kogumikuga](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ja jätkake oma generatiivse tehisintellekti alaste teadmiste täiendamist!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->