# Byg applikationer til billedgenerering

[![Byg applikationer til billedgenerering](../../../translated_images/da/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

Der er mere i LLM'er end blot tekstgenerering. Du kan også generere billeder ud fra tekstbeskrivelser. Billeder som modalitet er nyttige inden for MedTech, arkitektur, turisme, spiludvikling, markedsføring og mere. I denne lektion ser vi på dagens **GPT Image** modeller og bygger en app til billedgenerering.

## Introduktion

Billedgenerering lader dig omdanne en naturligt formuleret prompt til et billede. I denne lektion arbejder vi med **`gpt-image`** familien af modeller fra OpenAI - den nuværende generation af billedmodeller tilgængelig på **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** og OpenAI-platformen. Disse modeller erstatter de ældre DALL·E modeller (DALL·E 2/3 er forældede).

Gennem lektionen bruger vi en fiktiv startup, **Edu4All**, der udvikler læringsværktøjer. Teamet ønsker at generere illustrationer til opgaver og studiematerialer.

## Læringsmål

Når du er færdig med denne lektion, vil du kunne:

- Forklare hvad billedgenerering er, og hvor det er brugbart.
- Forstå `gpt-image` model-familien og hvordan den adskiller sig fra de ældre DALL·E modeller.
- Bygge en app til billedgenerering i Python (og TypeScript / .NET).
- Redigere billeder og anvende sikkerhedsforanstaltninger med metaprompts.

## Hvad er billedgenerering?

Billedgenereringsmodeller skaber billeder ud fra en tekstprompt. Moderne modeller som `gpt-image` er bygget på transformer- og diffusions-teknikker: modellen lærer sammenhængen mellem tekst og billeder under træningen, og derefter "denoiser" den gentagne gange tilfældig støj til et billede, der matcher beskrivelsen.

To velkendte familier af billedmodeller er:

- **`gpt-image` (OpenAI)** - den nuværende generation, brugt i denne lektion. Den understøtter tekst-til-billede generering og billedredigering (inpainting med maske).
- **Midjourney** - en populær tredjepartsmodel med egen service og workflow via Discord.

> Ældre OpenAI billedmodeller - **DALL·E 2** og **DALL·E 3** - er forældede. DALL·E 3 er ikke længere tilgængelig for nye udrulninger, og funktioner som `create_variation` fandtes kun i DALL·E 2. Brug `gpt-image` modellerne til nye applikationer.

### Hvilken `gpt-image` model skal jeg bruge?

**Livscyklusgennemgang, 11. december 2026:** Eksemplerne i Python og TypeScript bruger nu **`gpt-image-2.5-flare`**, med de anmodningsformater til generering og redigering, der er beskrevet nedenfor. Flare er den hurtige billedmulighed til hverdagsbrug; vi bruger medium kvalitet frem for den dyrere indstilling med maksimal kvalitet. Denne migrering fjerner nedlukningen af direkte OpenAI `gpt-image-2` nedlukning, men det **garanterer ikke, at der ikke sker en udfasning frem til 11. juni 2027**. Azure og direkte OpenAI har forskellige tidsplaner.

| Model | Noter |
| --- | --- |
| **`gpt-image-2.5-flare`** | Nyt valg af eksempel. Azures generelle tidsplan angiver version `2026-09-09`, GA, udfasning den 9. september 2027; referencen til Images API angiver snapshot `2026-09-08`. Kontrollér den præcise implementeringsversion og SKU i stedet for at behandle disse datoer som udskiftelige. Direct OpenAI bruger snapshot `gpt-image-2.5-flare-2026-09-08`, uden nogen annonceret nedlukning i den gennemgåede tidsplan; det er ikke en garanti på seks måneder. |
| `gpt-image-2` | Tidligere valg af eksempel. Azure-version `2026-04-21` udfases den 21. oktober 2027. Direct OpenAI har udfaset den og lukker den ned den 10. februar 2027. |
| `gpt-image-2.5-sunburst` | En anden Azure GA-mulighed i tidsplanen. Ikke nødvendig til denne øvelse; vurder omkostninger og kvalitet, før du skifter. |
| `gpt-image-1.5` | Azures udfasning den 16. juni 2027 giver kun fem dage efter skæringsdatoen, ikke en garanti for, at den ikke udfases. Direct OpenAI lukkede den ned den 1. december 2026. |
| `gpt-image-1-mini` | Azure udfaser den 7. april 2027; Direct OpenAI lukkede den ned den 1. december 2026. Ikke en erstatning for dette tidsrum. |
| `gpt-image-1` | Azures previewtilbud blev udfaset den 28. oktober 2026. Implementér det ikke. |

Azure dokumenterer Flare på v1 [genereringsendepunkt](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) og [redigeringsendepunkt](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Begge accepterer `1024x1024`, `quality="medium"` og `output_format="png"` og returnerer billeddata i base64-format. Send ikke den forældede `response_format` parameter. Det [OpenAI-modelkort](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) bekræfter generering, redigering og inpainting for det direkte OpenAI-snapshot.

Før klargøring skal du gennemføre den [gennemgang af udbyderens livscyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), herunder datoer for udfasning for nye kunder, regional tilgængelighed og omkostninger. API-formaterne blev kontrolleret i forhold til dokumentationen og offline-tests, ikke ved en live-implementering af et image.

**Det aktive laboratorieforløb er fortsat blokeret i denne gennemgangsperiode.** Ingen Flare-post blev
returneret i det regionale katalog for den kontrollerede testressource, og ingen billedmodel blev
udrullet. Direct OpenAIs billedpolitik foreskriver mindst tre måneders varsel om udfasning, ikke seks måneder. Instruktionerne nedenfor bevarer øvelsen i generering og
redigering til en separat godkendt udrulning; hverken PNG-bytes fra en mockup
eller tekstgenerering med Foundry Local verificerer dette billedlaboratorieforløb.
.

> **Vigtigt:** `gpt-image` modeller returnerer det genererede billede som **base64** (`b64_json`), ikke som en URL. Din kode skal afkode base64-strengen til bytes og gemme den - der findes ingen billed-URL til download.

## Opsætning

Du kan køre eksemplerne mod **Azure OpenAI i Microsoft Foundry** (de `aoai-*` eksempler) eller **OpenAI-platformen** (de `oai-*` eksempler).

### 1. Opret og deploy en model

For Azure skal du vælge en `gpt-image-2.5-flare` implementering efter at have kontrolleret den præcise version, region og livscyklus ovenfor. Brug [vejledning til oprettelse af en ressource](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) hvis du ikke allerede har en kompatibel ressource. For direkte OpenAI skal du bekræfte adgangen til `gpt-image-2.5-flare-2026-09-08`. Billedanmodninger medfører omkostninger; scriptet til direkte OpenAI foretager én genereringsanmodning og én redigeringsanmodning.

### 2. Konfigurer din `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Find disse værdier på **Implementeringer** siden for din ressource i [Foundry-portalen](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Hold billedimplementeringen adskilt fra `AZURE_OPENAI_DEPLOYMENT`, som andre lektioner bruger til tekst. De selvstændige Azure-scripts og TypeScript-appen accepterer stadig den gamle variabel som reserve for eksisterende opsætninger med kun billeder.

Ved direkte brug af OpenAI skal du angive `OPENAI_API_KEY`. Scriptet bruger som standard det daterede Flare-snapshot; angiv `OPENAI_IMAGE_MODEL` kun, hvis du bevidst vælger en anden kompatibel billedmodel, der er livscyklusvurderet.

### 3. Installer bibliotekerne

Opret en `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Så opret og aktiver et virtuelt miljø og installer:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Byg appen

Opret `app.py` med følgende kode. Den genererer et billede og gemmer det som PNG.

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

Kør den med `python app.py`. Du får en PNG gemt under `images/`.

> Hver kald til `images.generate` producerer et forskelligt billede for samme prompt - billedmodeller tager ikke en `temperature` parameter (det er en kontrol for tekstgenerering). For at få variation, kald blot API'en igen; for at reducere variation, gør din prompt mere specifik.

## Redigering af billeder

`gpt-image` modeller kan **redigere** et eksisterende billede: angiv billedet, en valgfri **maske** (der markerer det område, der skal ændres), og en prompt, der beskriver ændringen. Ligesom ved generering returneres redigeringer som base64. En maske skal være en PNG-fil på under 4 MB, have samme dimensioner som inputbilledet og bruge gennemsigtige pixels for det område, der skal ændres.

Kør dette eksempel fra kursusmappen for at bruge lounge-billedet og den tilhørende maske i `images/`. Det bruger samme klient og deployment som genereringseksemplet. Brug `images.edit`, ikke den udfasede DALL-E `images.create_variation` operationen.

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
  <img src="../../../translated_images/da/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/da/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/da/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Sæt grænser med metaprompts

Når du kan generere billeder, har du brug for sikkerhedsforanstaltninger, så din app ikke producerer unsafe eller off-brand indhold. En **metaprompt** er tekst, som du føjer foran brugerens prompt for at begrænse modellens output.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# giv `prompt` til client.images.generate(...)
```

Hvert billede genereres nu inden for de grænser, metaprompten sætter. Kombiner dette med de indbyggede indholdsfiltre i Microsoft Foundry for dybdegående beskyttelse.

## Opgave - lad os hjælpe eleverne

Edu4Alls elever har brug for billeder til deres vurderinger. Byg en app, der genererer billeder af **monumenter** (hvilke monumenter er op til dig) placeret i forskellige, kreative kontekster - for eksempel et berømt vartegn i solnedgang med et barn, der betragter det.

Prøv det selv, og sammenlign derefter med reference-løsningerne:

- **Python (Azure) løsning:** Sammenlign dit arbejde med [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) app:** Se hele genereringseksemplet i [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) app:** Se det direkte OpenAI-eksempel i [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) app:** Udforsk [projektet til billedgenerering](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) notesbog:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) bruger stadig sin ældre SDK-vej. Dens Flare-anmodningskontrakt og runtime skal stadig valideres; brug Python- eller TypeScript v1-eksemplet til denne migrering.

Hvis du vil øve dig med vejledning, kan du gennemgå notesbøgerne i [Python-mappen](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` til Azure eller `oai-assignment.ipynb` til OpenAI.

## Fremragende arbejde! Fortsæt din læring

Når du har gennemført denne lektion, så tjek vores [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for at fortsætte med at udvikle din viden om Generativ AI!

Gå videre til lektion 10 for at fortsætte læringen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->