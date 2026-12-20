# Applicaties voor het genereren van afbeeldingen bouwen

[![Applicaties voor het genereren van afbeeldingen bouwen](../../../translated_images/nl/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM's doen meer dan alleen tekst genereren. Je kunt ook afbeeldingen genereren op basis van tekstbeschrijvingen. Afbeeldingen als modaliteit zijn nuttig in de medtech, architectuur, toerisme, gameontwikkeling, marketing en meer. In deze les bekijken we de huidige **GPT Image** -modellen en bouwen we een app voor het genereren van afbeeldingen.

## Inleiding

Met het genereren van afbeeldingen kun je een prompt in natuurlijke taal omzetten in een afbeelding. In deze les werken we met de **`gpt-image`** modelfamilie van OpenAI: de huidige generatie afbeeldingsmodellen die beschikbaar is op **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** en het OpenAI-platform. Deze modellen vervangen de oudere DALL·E-modellen (DALL·E 2/3 zijn verouderde modellen).

In deze les gebruiken we een fictieve startup, **Edu4All**, die leermiddelen ontwikkelt. Het team wil illustraties genereren voor opdrachten en studiemateriaal.

## Leerdoelen

Aan het einde van deze les kun je:

- Uitleggen wat het genereren van afbeeldingen is en waarvoor het nuttig is.
- De `gpt-image` modelfamilie begrijpen en weten waarin deze verschilt van de verouderde DALL·E-modellen.
- Een app voor het genereren van afbeeldingen bouwen in Python (en TypeScript / .NET).
- Afbeeldingen bewerken en veiligheidsmaatregelen toepassen met metaprompts.

## Wat is het genereren van afbeeldingen?

Modellen voor het genereren van afbeeldingen maken afbeeldingen op basis van een tekstprompt. Moderne modellen zoals `gpt-image` zijn gebaseerd op transformer- en diffusietechnieken: tijdens het trainen leert het model de relatie tussen tekst en afbeeldingen. Vervolgens zet het, op basis van een prompt, iteratief willekeurige ruis om in een afbeelding die bij de beschrijving past.

Twee bekende families van afbeeldingsmodellen zijn:

- **`gpt-image` (OpenAI)** - de huidige generatie, die in deze les wordt gebruikt. Ondersteunt het genereren van afbeeldingen op basis van tekst en het bewerken van afbeeldingen (met inpainting en een masker).
- **Midjourney** - een populair model van een derde partij, met een eigen dienst en een op Discord gebaseerde werkwijze.

> Oudere afbeeldingsmodellen van OpenAI - **DALL·E 2** en **DALL·E 3** - zijn verouderd. DALL·E 3 is niet langer beschikbaar voor nieuwe implementaties en functies zoals `create_variation` bestonden alleen in DALL·E 2. Gebruik de `gpt-image` modellen voor nieuwe applicaties.

### Welk `gpt-image` model moet ik gebruiken?

**Lifecyclecontrole, 11 december 2026:** De Python- en TypeScript-voorbeelden gebruiken nu **`gpt-image-2.5-flare`**, met de hieronder beschreven aanvraagindelingen voor genereren en bewerken. Flare is de snelle, alledaagse optie voor afbeeldingen; we gebruiken gemiddelde kwaliteit in plaats van de duurdere maximale instelling. Deze migratie voorkomt de directe OpenAI `gpt-image-2` buiten gebruikstelling, maar **garandeert niet dat het model tot en met 11 juni 2027 niet wordt uitgefaseerd**. Azure en OpenAI rechtstreeks hanteren verschillende tijdschema's.

| Model | Opmerkingen |
| --- | --- |
| **`gpt-image-2.5-flare`** | Nieuwe keuze voor voorbeelden. In het algemene schema van Azure staat versie `2026-09-09`, algemeen beschikbaar, met buitengebruikstelling op 9 september 2027; in de Images API-referentie staat snapshot `2026-09-08`. Controleer de exacte implementatieversie en SKU; ga er niet van uit dat die datums onderling uitwisselbaar zijn. OpenAI rechtstreeks gebruikt snapshot `gpt-image-2.5-flare-2026-09-08`, waarvoor in het gecontroleerde schema geen buitengebruikstelling is aangekondigd; dit is geen garantie van zes maanden. |
| `gpt-image-2` | Vorige keuze voor voorbeelden. Azure-versie `2026-04-21` wordt op 21 oktober 2027 buiten gebruik gesteld. OpenAI heeft deze versie rechtstreeks uitgefaseerd en sluit deze af op 10 februari 2027. |
| `gpt-image-2.5-sunburst` | Een andere algemeen beschikbare Azure-optie in het schema. Niet nodig voor deze oefening; beoordeel de kosten en kwaliteit voordat je overstapt. |
| `gpt-image-1.5` | De buitengebruikstelling door Azure op 16 juni 2027 valt slechts vijf dagen na de grensdatum en biedt dus geen garantie dat het model niet wordt uitgefaseerd. OpenAI heeft het rechtstreeks op 1 december 2026 buiten gebruik gesteld. |
| `gpt-image-1-mini` | Azure stelt dit model op 7 april 2027 buiten gebruik; OpenAI heeft het rechtstreeks op 1 december 2026 buiten gebruik gesteld. Geen vervanging voor deze periode. |
| `gpt-image-1` | De preview-aanbieding van Azure is op 28 oktober 2026 beëindigd. Implementeer deze niet. |

Azure documenteert Flare op het v1- [eindpunt voor genereren](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) en het [eindpunt voor bewerken](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Beide accepteren `1024x1024`, `quality="medium"` en `output_format="png"` en retourneren afbeeldingsgegevens in base64-indeling. Verstuur de verouderde parameter `response_format` niet. De [modelkaart van OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) bevestigt dat de snapshot van OpenAI rechtstreeks genereren, bewerken en inpainting ondersteunt.

Voer vóór het inrichten de [controle van de levenscyclus van de provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)uit, inclusief de uitfaseringsdatums voor nieuwe klanten, de regionale beschikbaarheid en de kosten. De API-indelingen zijn gecontroleerd aan de hand van documentatie en offline tests, niet met een live implementatie van het afbeeldingsmodel.

**Het live lab blijft gedurende deze beoordelingsperiode geblokkeerd.** In de gecontroleerde regionale catalogus van de testresource werd geen Flare-vermelding
gevonden en er werd geen afbeeldingsmodel
geïmplementeerd. Het afbeeldingsbeleid van OpenAI rechtstreeks vereist minimaal drie maanden kennisgeving vóór buitengebruikstelling,
geen zes maanden. De onderstaande instructies behouden de oefening voor het genereren en
bewerken voor een afzonderlijk goedgekeurde implementatie; noch nep-PNG-gegevens
noch tekstgeneratie met Foundry Local valideert dit afbeeldingslab.

> **Belangrijk:** `gpt-image` modellen retourneren de gegenereerde afbeelding als **base64** (`b64_json`), niet als URL. Je code decodeert de base64-tekenreeks naar bytes en slaat deze op; er is geen afbeeldings-URL om te downloaden.

## Configuratie

Je kunt de voorbeelden uitvoeren met **Azure OpenAI in Microsoft Foundry** (de `aoai-*` voorbeelden) of het **OpenAI-platform** (de `oai-*` voorbeelden).

### 1. Maak een model en implementeer het

Selecteer voor Azure een `gpt-image-2.5-flare` implementatie nadat je de exacte versie, regio en levenscyclus hierboven hebt gecontroleerd. Gebruik de [handleiding voor het maken van een resource](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) als je nog geen geschikte resource hebt. Bevestig voor OpenAI rechtstreeks dat je toegang hebt tot `gpt-image-2.5-flare-2026-09-08`. Voor afbeeldingsaanvragen worden kosten in rekening gebracht; het OpenAI-script maakt rechtstreeks één aanvraag om een afbeelding te genereren en één om een afbeelding te bewerken.

### 2. Configureer je `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Je vindt deze waarden op de pagina **Implementaties** van je resource in de [Foundry-portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Houd de afbeeldingsimplementatie gescheiden van `AZURE_OPENAI_DEPLOYMENT`, die andere lessen gebruiken voor tekst. De zelfstandige Azure-scripts en TypeScript-app accepteren de oude variabele nog als terugvaloptie voor bestaande configuraties die alleen afbeeldingen gebruiken.

Stel voor OpenAI rechtstreeks `OPENAI_API_KEY`in. Het script gebruikt standaard de gedateerde Flare-snapshot; stel `OPENAI_IMAGE_MODEL` alleen in als je bewust een ander compatibel afbeeldingsmodel kiest waarvan de levenscyclus is gecontroleerd.

### 3. Installeer de bibliotheken

Maak een `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Maak vervolgens een virtuele omgeving en activeer deze, en installeer daarna:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## De app bouwen

Maak `app.py` met de volgende code. Hiermee wordt een afbeelding gegenereerd en als PNG opgeslagen.

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

Voer het uit met `python app.py`. Er wordt een PNG opgeslagen in `images/`.

> Elke aanroep van `images.generate` levert een andere afbeelding op, zelfs bij dezelfde prompt. Afbeeldingsmodellen hebben geen parameter `temperature` voor (een besturingselement voor tekstgeneratie). Roep de API gewoon opnieuw aan voor variatie; maak je prompt specifieker om de variatie te beperken.

## Afbeeldingen bewerken

`gpt-image` modellen kunnen **bewerken** een bestaande afbeelding: geef de afbeelding en eventueel een **masker** (op dat het te wijzigen gebied aangeeft), plus een prompt die de wijziging beschrijft. Net als bij het genereren worden bewerkingen als base64 geretourneerd. Een masker moet een PNG-bestand kleiner dan 4 MB zijn, dezelfde afmetingen hebben als de invoerafbeelding en transparante pixels gebruiken voor het gebied dat moet worden gewijzigd.

Voer dit voorbeeld uit vanuit de lesmap om de afbeelding van de lounge en het bijbehorende masker in `images/`te gebruiken. Het gebruikt dezelfde client en implementatie als het voorbeeld voor het genereren. Gebruik `images.edit`, niet de verouderde DALL-E- `images.create_variation` bewerking.

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/nl/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/nl/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/nl/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Grenzen stellen met metaprompts

Zodra je afbeeldingen kunt genereren, heb je veiligheidsmaatregelen nodig om te voorkomen dat je app onveilige of niet bij het merk passende inhoud produceert. Een **metaprompt** is tekst die je vóór de prompt van de gebruiker plaatst om de uitvoer van het model te beperken.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# pass `prompt` to client.images.generate(...)
```

Elke afbeelding wordt nu gegenereerd binnen de grenzen die door de metaprompt zijn vastgesteld. Combineer dit met de ingebouwde inhoudsfilters van Microsoft Foundry voor gelaagde bescherming.

## Opdracht - laten we leerlingen helpen

Leerlingen van Edu4All hebben afbeeldingen nodig voor hun beoordelingen. Bouw een app die afbeeldingen genereert van **monumenten** (welke monumenten kies je zelf) in verschillende, creatieve contexten - bijvoorbeeld een beroemde bezienswaardigheid bij zonsondergang, terwijl een kind ernaar kijkt.

Probeer het zelf en vergelijk daarna je werk met de voorbeeldoplossingen:

- **Python (Azure) oplossing:** Vergelijk je werk met [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) app:** Bekijk het volledige voorbeeld voor het genereren van afbeeldingen in [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) app:** Bekijk het OpenAI-voorbeeld rechtstreeks in [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) app:** Bekijk [het project voor het genereren van afbeeldingen](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) notebook:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) maakt nog gebruik van het oudere SDK-pad. Het Flare-aanvraagcontract en de runtime moeten nog worden gevalideerd; gebruik voor deze migratie het Python- of TypeScript-voorbeeld voor v1.

Werk voor begeleide oefening de notebooks door in [de Python-map](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` voor Azure of `oai-assignment.ipynb` voor OpenAI.

## Goed gedaan! Ga verder met leren

Bekijk na het voltooien van deze les onze [leercollectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

Ga naar les 10 om verder te leren.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->