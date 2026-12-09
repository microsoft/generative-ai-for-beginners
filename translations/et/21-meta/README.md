# Meta perekonna mudelitega ehitamine 

## Sissejuhatus 

See õppetund hõlmab: 

- Kaks peamist Meta perekonna mudelit - Llama 3.1 ja Llama 3.2 ning käesolevates koodinäidetes kasutatavad hetkel saadaval olevad alternatiivid (Llama 3.3 ja Llama 4) 
- Iga mudeli kasutusjuhtumite ja stsenaariumide mõistmine 
- Koodinäide, mis näitab iga mudeli ainulaadseid omadusi 


## Meta perekonna mudelid 

Selles õppetükis uurime 2 mudelit Meta perekonnast ehk "Llama karjast" - Llama 3.1 ja Llama 3.2. Käivitatavad koodinäited kasutavad Llama 3.3 ja Llama 4, mis on Microsoft Foundry mudelite kataloogis hetkel saadaval olevad alternatiivid.

Need mudelid on saadaval erinevates variatsioonides ja neid leiab [Microsoft Foundry Models kataloogist](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Märkus:** GitHub Models suleti 2026. aasta juuli lõpus. Siit leiate lisateavet [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) kasutamise kohta AI mudelite prototüüpimiseks.

> **Märkus:** Selle õppetüki algselt käsitletud konkreetseid mudeliversioone (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) ei ole Microsoft Foundry Models kataloogis enam saadaval. Allolevad koodinäited kasutavad `Llama-3.3-70B-Instruct` ja `Llama-4-Scout-17B-16E-Instruct`, mis on Microsoft Foundry Models kataloogis praegu kättesaadavad alternatiivid, nii et need töötavad endiselt.

Mudeli variandid (nagu algselt selles õppetükis käsitletud): 
- Llama 3.1 - 70B Instruct (loobutud) 
- Llama 3.1 - 405B Instruct (loobutud) 
- Llama 3.2 - 11B Vision Instruct (loobutud) 
- Llama 3.2 - 90B Vision Instruct (loobutud) 

Käesolevatel koodinäidetel kasutatavad hetkel saadaval olevad alternatiivid: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Märkus: Ülaltoodud Llama 3 variandid on säilitatud ajaloolise konteksti jaoks ja neid ei ole Microsoft Foundry Models kataloogis enam saadaval.*

## Llama 3.1 

405 miljardi parameetriga sobitub Llama 3.1 avatud lähtekoodiga LLM kategooriasse. 

Mudel on eelmise väljaande Llama 3 täiendus, pakkudes: 

- Suuremat kontekstiakent - 128k tokenti võrreldes 8k tokeniga 
- Suuremat maksimaalset väljundtokenite arvu - 4096 võrreldes 2048-ga 
- Paremat mitmekeelset toe - tänu suuremale koolitustokenite hulgale 

See võimaldab Llama 3.1-l käsitleda keerukamaid kasutusjuhtumeid GenAI rakenduste loomisel, sealhulgas: 
- Natiivfunktsioonide kutsumist - võimalust kutsuda väliseid tööriistu ja funktsioone väljaspool LLM töövoogu
- Parem RAG jõudlus - tänu suuremale kontekstiaknale 
- Sünteetilise andmete genereerimine - võimalust luua tõhusaid andmeid sellisteks ülesanneteks nagu peenhäälestamine 

### Natiivfunktsioonide kutsumine 

Llama 3.1 on peenhäälestatud funktsioonide või tööriistade kutsumisel tõhusamaks. Mudelil on ka kaks sisseehitatud tööriista, mida mudel suudab määrata kasutajalt saadud prompti põhjal kasutamiseks vajalike tööriistadena. Need tööriistad on: 

- **Brave Search** - saab kasutada ajakohase info hankimiseks, näiteks ilma kohta, tehes veebipäringu 
- **Wolfram Alpha** - saab kasutada keerukamate matemaatiliste arvutuste jaoks, nii et oma funktsioonide kirjutamine ei ole vajalik. 

Saate luua ka oma kohandatud tööriistu, mida LLM saab kutsuda. 

Allpool koodinäites: 

- Määratleme süsteemipromptis saadaval olevad tööriistad (brave_search, wolfram_alpha). 
- Saadame kasutaja prompti, mis küsib ilma kohta kindlas linnas. 
- LLM vastab Brave Search tööriista kutsumisega, mis näeb välja selline `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Märkus: See näide teeb ainult tööriista kutsumise, kui soovite tulemusi saada, peate looma tasuta konto Brave API lehel ja määratlema funktsiooni ise.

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

Hoolimata sellest, et on LLM, on Llama 3.1-l üks piirang - selle võimetus kasutada erinevat tüüpi sisendeid, nagu pildid promptidena, ja anda vastuseid. See omadus on üks peamistest Llama 3.2 funktsioonidest. Nendeks funktsioonideks on ka: 

- Mitmemeediumiline tugi - suutlikkus hinnata nii tekstilisi kui ka pildiprompt’e 
- Väikese ja keskmise suurusega variandid (11B ja 90B) - tagab paindlikud juurutusvõimalused, 
- Ainult tekstipõhised variandid (1B ja 3B) - võimaldab mudelit juurutada ääre- või mobiiliseadmetel ning tagab väikese latentsuse 

Mitmemeediumiline tugi tähistab suurt sammu avatud lähtekoodiga mudelite maailmas. Järgmine koodinäide kasutab nii pildi- kui tekstiprompti, et saada pildi analüüs. Kuna Llama 3.2 90B Vision Instruct on tagasi võetud, kasutab näide `Llama-4-Scout-17B-16E-Instruct`, mis on praegu saadaval olev natiivselt mitmemeediumiline alternatiiv. 


### Mitmemeediumiline tugi (Llama 3.2 kontseptsioon; näide kasutab `Llama-4-Scout-17B-16E-Instruct`)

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

## Õppimine siin ei lõpe, jätka teekonda

Pärast selle õppetüki lõpetamist vaata meie [Generative AI õppekollektsiooni](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), et jätkata oma Generative AI teadmiste taseme tõstmist!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->