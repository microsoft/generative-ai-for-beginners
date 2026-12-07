# Bouwen met de Meta-familiemodellen 

## Inleiding 

In deze les behandelen we: 

- De twee belangrijkste modellen van de Meta-familie verkennen: Llama 3.1 en Llama 3.2, plus de momenteel beschikbare alternatieven die in de codevoorbeelden worden gebruikt (Llama 3.3 en Llama 4) 
- De toepassingen en scenario's voor elk model begrijpen 
- Een codevoorbeeld dat de unieke functies van elk model laat zien 


## De Meta-familie van modellen 

In deze les verkennen we 2 modellen uit de Meta-familie, of de "Llama Herd": Llama 3.1 en Llama 3.2. De uitvoerbare codevoorbeelden gebruiken Llama 3.3 en Llama 4, momenteel beschikbare alternatieven in de Microsoft Foundry Models-catalogus.

Deze modellen zijn verkrijgbaar in verschillende varianten en zijn beschikbaar in de [Microsoft Foundry Models-catalogus](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Opmerking:** GitHub Models is eind juli 2026 buiten gebruik gesteld. Hier vind je meer informatie over het gebruik van [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) om prototypes te maken met AI-modellen.

> **Opmerking:** De specifieke modelversies waarop deze les oorspronkelijk was gebaseerd (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) zijn inmiddels uit de Microsoft Foundry Models-catalogus verwijderd. De onderstaande codevoorbeelden gebruiken `Llama-3.3-70B-Instruct` en `Llama-4-Scout-17B-16E-Instruct` als momenteel beschikbare alternatieven in de Microsoft Foundry Models-catalogus, zodat ze vandaag nog steeds werken.

Modelvarianten (zoals oorspronkelijk behandeld in deze les): 
- Llama 3.1 - 70B Instruct (buiten gebruik gesteld) 
- Llama 3.1 - 405B Instruct (buiten gebruik gesteld) 
- Llama 3.2 - 11B Vision Instruct (buiten gebruik gesteld) 
- Llama 3.2 - 90B Vision Instruct (buiten gebruik gesteld) 

Momenteel beschikbare alternatieven die in de codevoorbeelden worden gebruikt: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Opmerking: De hierboven besproken Llama 3-varianten zijn opgenomen voor historische context en zijn niet langer beschikbaar in Microsoft Foundry Models.*

## Llama 3.1 

Met 405 miljard parameters valt Llama 3.1 in de categorie open-sourcetaalmodellen. 

Het model is een upgrade van de eerdere release Llama 3 en biedt: 

- Een groter contextvenster: 128k tokens tegenover 8k tokens 
- Meer maximale uitvoertokens: 4096 tegenover 2048 
- Betere meertalige ondersteuning dankzij een toename van het aantal trainingstokens 

Hierdoor kan Llama 3.1 complexere toepassingen aan bij het bouwen van GenAI-toepassingen, waaronder: 
- Native function calling: de mogelijkheid om externe tools en functies buiten de LLM-workflow aan te roepen
- Betere RAG-prestaties dankzij het grotere contextvenster 
- Synthetische gegevens genereren: de mogelijkheid om effectieve gegevens te maken voor taken zoals fine-tuning 

### Native function calling 

Llama 3.1 is verder verfijnd om effectiever functies of tools aan te roepen. Het heeft ook twee ingebouwde tools waarvan het model op basis van de prompt van de gebruiker kan bepalen dat ze nodig zijn. Deze tools zijn: 

- **Brave Search** - Kan worden gebruikt om actuele informatie, zoals het weer, op te zoeken via een zoekopdracht op internet 
- **Wolfram Alpha** - Kan worden gebruikt voor complexere wiskundige berekeningen, zodat je niet zelf functies hoeft te schrijven. 

Je kunt ook je eigen aangepaste tools maken die de LLM kan aanroepen. 

In het onderstaande codevoorbeeld: 

- Definiëren we de beschikbare tools (brave_search, wolfram_alpha) in de systeemprompt. 
- Verzenden we een gebruikersprompt met de vraag naar het weer in een bepaalde stad. 
- Reageert de LLM met een toolaanroep naar de Brave Search-tool, die er als volgt uitziet: `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Opmerking: Dit voorbeeld voert alleen de toolaanroep uit. Als je de resultaten wilt ophalen, moet je een gratis account aanmaken op de Brave API-pagina en de functie zelf definiëren.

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

Ondanks dat Llama 3.1 een LLM is, is een beperking ervan het gebrek aan multimodaliteit. Dat wil zeggen: het kan geen verschillende soorten invoer, zoals afbeeldingen, als prompts gebruiken en daarop antwoorden geven. Deze mogelijkheid is een van de belangrijkste functies van Llama 3.2. Deze functies omvatten ook: 

- Multimodaliteit - kan zowel tekst- als afbeeldingsprompts verwerken 
- Kleine tot middelgrote varianten (11B en 90B) - biedt flexibele implementatiemogelijkheden, 
- Variaties die alleen tekst verwerken (1B en 3B) - maakt implementatie van het model op edge-/mobiele apparaten mogelijk en zorgt voor een lage latentie 

De ondersteuning voor multimodaliteit is een grote stap in de wereld van open-sourcemodellen. Het onderstaande codevoorbeeld gebruikt zowel een afbeelding als een tekstprompt om een analyse van de afbeelding te verkrijgen. Omdat Llama 3.2 90B Vision Instruct buiten gebruik is gesteld, gebruikt het voorbeeld `Llama-4-Scout-17B-16E-Instruct`, een momenteel beschikbaar alternatief met ingebouwde multimodale mogelijkheden. 


### Multimodale ondersteuning (Llama 3.2-concept; het voorbeeld gebruikt `Llama-4-Scout-17B-16E-Instruct`)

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

## Leren stopt hier niet, zet je reis voort

Bekijk na het voltooien van deze les onze [Generatieve AI-leercollectie](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->