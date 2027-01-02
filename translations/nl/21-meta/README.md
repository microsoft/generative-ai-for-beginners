# Bouwen met de modellen van de Meta-familie 

## Inleiding 

In deze les behandelen we: 

- De twee belangrijkste modellen van de Meta-familie verkennen: Llama 3.1 en Llama 3.2, plus de momenteel beschikbare alternatieven die in de codevoorbeelden worden gebruikt (Llama 3.3 en Llama 4) 
- De toepassingen en scenario's voor elk model begrijpen 
- Een codevoorbeeld dat de unieke functies van elk model laat zien 


## De modellen van de Meta-familie 

In deze les verkennen we 2 modellen uit de Meta-familie, ook wel de ‘Llama-kudde’ genoemd: Llama 3.1 en Llama 3.2. De bestaande codevoorbeelden gebruiken de gehoste aanbiedingen Llama 3.3 en Llama 4, maar blijven geblokkeerd gedurende de hieronder beschreven leerperiode van zes maanden.

Deze modellen zijn verkrijgbaar in verschillende varianten en zijn beschikbaar in de [Microsoft Foundry Models-catalogus](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Opmerking:** GitHub Models is eind juli 2026 uitgefaseerd. Hier vind je meer informatie over het gebruik van [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) om prototypes te maken met AI-modellen.

> **Blokkade vanwege de levenscyclus (gecontroleerd op 11 december 2026):** De gehoste aanbiedingen `Llama-3.3-70B-Instruct` en `Llama-4-Scout-17B-16E-Instruct` die hieronder worden gebruikt, worden uitgefaseerd op **3 februari 2027**, vóór de **afkapdatum van 11 juni 2027** . De modelkeuzes blijven ongewijzigd, omdat er geen compatibele Meta-vervanger is geverifieerd die aan de vereiste horizon voldoet. Zie de [beoordeling van de levenscyclus van de provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Dit betekent niet dat downloadbare Llama-gewichten worden uitgefaseerd, en ook niet dat een andere uitgever een gelijkwaardige vervanger is voor deze les over Meta.

Om het gehoste lab weer beschikbaar te maken, moet een beheerder een hostingoptie van dezelfde uitgever kiezen met een gedocumenteerde levenscyclus: een goedgekeurde implementatie op beheerde rekenkracht of een afzonderlijk ondersteunde lokale runtime. Controleer de Llama-licentie, de vereisten voor accelerators of lokale hardware, de kosten en het gedrag voor toolaanroepen en afbeeldingsinvoer dat hieronder wordt gebruikt voordat je de code wijzigt. In het gecontroleerde schema staat geen vervanging voor deze gehoste aanbiedingen; stap niet over op een andere uitgever en ga er niet van uit dat het downloaden van gewichten bewijst dat het gehoste lab nog werkt.

Er is geen Meta-/Llama-vermelding gevonden in de Foundry Local-catalogus die voor deze
beoordeling is gecontroleerd. Er wordt geen Foundry Local-vervanger of werkend lokaal lab voor toolaanroepen en/visie geclaimd.
Zie de [matrix voor lokale compatibiliteit](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Modelvarianten (zoals deze oorspronkelijk in deze les werden behandeld): 
- Llama 3.1 - 70B Instruct (uitgefaseerd) 
- Llama 3.1 - 405B Instruct (uitgefaseerd) 
- Llama 3.2 - 11B Vision Instruct (uitgefaseerd) 
- Llama 3.2 - 90B Vision Instruct (uitgefaseerd) 

Momenteel beschikbare alternatieven die in de codevoorbeelden worden gebruikt: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Opmerking: de hierboven besproken Llama 3-varianten zijn opgenomen voor historische context en zijn niet langer beschikbaar in Microsoft Foundry Models.*

## Llama 3.1 

Met 405 miljard parameters valt Llama 3.1 in de categorie open-sourcetaalmodellen (LLM's). 

Het model is een upgrade van de eerdere release Llama 3 en biedt: 

- Een groter contextvenster: 128k tokens tegenover 8k tokens 
- Meer maximale uitvoertokens: 4096 tegenover 2048 
- Betere meertalige ondersteuning dankzij een toename van het aantal trainingstokens 

Hierdoor kan Llama 3.1 complexere toepassingen aan bij het bouwen van GenAI-applicaties, waaronder: 
- Native functieaanroepen: de mogelijkheid om externe tools en functies aan te roepen buiten de LLM-workflow
- Betere RAG-prestaties dankzij het grotere contextvenster 
- Synthetische gegevens genereren: de mogelijkheid om bruikbare gegevens te maken voor taken zoals fine-tuning 

### Native functieaanroepen 

Llama 3.1 is verfijnd om functie- of toolaanroepen effectiever uit te voeren. Het heeft ook twee ingebouwde tools die het model op basis van de prompt van de gebruiker kan herkennen als tools die moeten worden gebruikt. Deze tools zijn: 

- **Brave Search** - Kan worden gebruikt om via een zoekopdracht op internet actuele informatie op te halen, bijvoorbeeld over het weer 
- **Wolfram Alpha** - Kan worden gebruikt voor complexere wiskundige berekeningen, zodat je niet zelf functies hoeft te schrijven. 

Je kunt ook je eigen aangepaste tools maken die de LLM kan aanroepen. 

In het onderstaande codevoorbeeld: 

- Definiëren we de beschikbare tools (brave_search, wolfram_alpha) in de systeemprompt. 
- Verstuur je een gebruikersprompt met een vraag over het weer in een bepaalde stad. 
- Reageert de LLM met een toolaanroep van de Brave Search-tool, die er als volgt uitziet `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Opmerking: in dit voorbeeld wordt alleen de toolaanroep uitgevoerd. Als je de resultaten wilt ophalen, moet je een gratis account aanmaken op de Brave API-pagina en de functie zelf definiëren.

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

Hoewel Llama 3.1 een LLM is, heeft het als beperking dat het niet multimodaal is. Dat betekent dat het geen verschillende soorten invoer, zoals afbeeldingen, als prompt kan gebruiken en daarop kan reageren. Deze mogelijkheid is een van de belangrijkste functies van Llama 3.2. De functies omvatten ook: 

- Multimodaal: kan zowel tekst- als afbeeldingsprompts verwerken 
- Kleine tot middelgrote varianten (11B en 90B) - dit biedt flexibele implementatiemogelijkheden, 
- Varianten die alleen tekst ondersteunen (1B en 3B) - hierdoor kan het model aan de rand van het netwerk worden geïmplementeerd / op mobiele apparaten en is de latentie laag 

De ondersteuning voor multimodaliteit is een grote stap voor open-sourcemodellen. In het onderstaande codevoorbeeld worden zowel een afbeelding als een tekstprompt ingevoerd om de afbeelding te analyseren. Omdat Llama 3.2 90B Vision Instruct is uitgefaseerd, gebruikt het voorbeeld `Llama-4-Scout-17B-16E-Instruct`, een momenteel beschikbaar, van nature multimodaal alternatief. 


### Ondersteuning voor multimodaliteit (Llama 3.2-concept; het voorbeeld gebruikt `Llama-4-Scout-17B-16E-Instruct`)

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

## Blijf leren en zet je leertraject voort

Bekijk na het afronden van deze les onze [collectie Generative AI Learning](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van Generative AI verder uit te breiden!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->