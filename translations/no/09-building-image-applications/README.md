# Bygge applikasjoner for bilde-generering

[![Bygge applikasjoner for bilde-generering](../../../translated_images/no/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

Det finnes mer med LLM-er enn bare tekstgenerering. Du kan også generere bilder fra tekstbeskrivelser. Bilder som modalitet er nyttig innen MedTech, arkitektur, turisme, spillutvikling, markedsføring og mer. I denne leksjonen ser vi på dagens **GPT Image** modeller og bygger en bilde-genereringsapp.

## Introduksjon

Bildegenerering lar deg omdanne en naturlig språk-prompt til et bilde. I denne leksjonen jobber vi med **`gpt-image`** familien av modeller fra OpenAI – dagens generasjon av bilde-modeller tilgjengelig på **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** og OpenAI-plattformen. Disse modellene erstatter de eldre DALL·E-modellene (DALL·E 2/3 er eldre generasjoner).

Gjennom leksjonen bruker vi en fiktiv startup, **Edu4All**, som bygger læringsverktøy. Teamet ønsker å generere illustrasjoner til oppgaver og studiemateriell.

## Læringsmål

Ved slutten av denne leksjonen skal du kunne:

- Forklare hva bilde-generering er og hvor det er nyttig.
- Forstå `gpt-image` modellfamilien og hvordan den skiller seg fra de eldre DALL·E-modellene.
- Bygge en bilde-genereringsapp i Python (og TypeScript / .NET).
- Redigere bilder og bruke sikkerhetsgrep med metaprompter.

## Hva er bilde-generering?

Bildegenereringsmodeller lager bilder fra en tekst-prompt. Moderne modeller som `gpt-image` er bygget på transformer- og diffusjonsteknikker: modellen lærer sammenhengen mellom tekst og bilder under trening, deretter "støyfjerner" den iterativt tilfeldig støy til et bilde som matcher beskrivelsen gitt en prompt.

To kjente modellfamilier for bilder er:

- **`gpt-image` (OpenAI)** – den nåværende generasjonen, brukt i denne leksjonen. Støtter tekst-til-bilde-generering og bilde-redigering (inpainting med maske).
- **Midjourney** – en populær tredjepartsmodell med egen tjeneste og Discord-basert arbeidsflyt.

> Eldre OpenAI-bildemodeller - **DALL·E 2** og **DALL·E 3** - er utdaterte. DALL·E 3 er ikke tilgjengelig for nye utrullinger, og funksjoner som `create_variation` fantes kun i DALL·E 2. Bruk `gpt-image` modellene for nye apper.

### Hvilken `gpt-image` modell bør jeg bruke?

**Livssyklusgjennomgang, 11. desember 2026:** Python- og TypeScript-eksemplene bruker nå **`gpt-image-2.5-flare`**, med formatene for genererings- og redigeringsforespørsler som beskrives nedenfor. Flare er det raske bildealternativet til daglig bruk; vi bruker middels kvalitet i stedet for den dyrere maksimale innstillingen. Denne migreringen fjerner den direkte OpenAI `gpt-image-2` -nedstengningen, men den **garanterer ikke at det ikke skjer noen avvikling før 11. juni 2027**. Azure og direkte OpenAI har ulike tidsplaner.

| Modell | Merknader |
| --- | --- |
| **`gpt-image-2.5-flare`** | Nytt eksempelvalg. Azures generelle tidsplan oppgir versjon `2026-09-09`, GA, utfasing 9. september 2027; referansen for Images API oppgir snapshot `2026-09-08`. Sjekk den nøyaktige distribusjonsversjonen og SKU-en i stedet for å behandle disse datoene som om de var utbyttbare. Direkte OpenAI bruker snapshot `gpt-image-2.5-flare-2026-09-08`, uten noen annonsert nedstenging i den kontrollerte tidsplanen; det er ingen garanti på seks måneder. |
| `gpt-image-2` | Forrige eksempelvalg. Azure-versjon `2026-04-21` fases ut 21. oktober 2027. Direkte OpenAI har avviklet den og stenger den ned 10. februar 2027. |
| `gpt-image-2.5-sunburst` | Et annet Azure-alternativ med GA-status i tidsplanen. Ikke nødvendig for denne øvelsen; vurder kostnad og kvalitet før du bytter. |
| `gpt-image-1.5` | Utfasing i Azure 16. juni 2027 gir bare fem dager etter fristen, ikke noen garanti mot avvikling. Direkte OpenAI stengte den ned 1. desember 2026. |
| `gpt-image-1-mini` | Azure faser den ut 7. april 2027; direkte OpenAI stengte den ned 1. desember 2026. Ikke en erstatning for denne perioden. |
| `gpt-image-1` | Azures forhåndsversjonstilbud ble faset ut 28. oktober 2026. Ikke distribuer det. |

Azure dokumenterer Flare på v1 via [genereringsendepunktet](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) og [redigeringsendepunktet](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Begge godtar `1024x1024`, `quality="medium"` og `output_format="png"` og returnerer base64-bildedata. Ikke send den utdaterte `response_format` parameteren. Det [OpenAI-modellkortet](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) bekrefter generering, redigering og inpainting for det direkte OpenAI-snapshotet.

Før klargjøring må du fullføre [gjennomgangen av leverandørens livssyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), inkludert datoer for når tilbudet fases ut for nye kunder, regional tilgjengelighet og kostnader. API-formatene ble kontrollert mot dokumentasjon og frakoblede tester, ikke mot en faktisk utrulling av et image.

**Det aktive laboratoriet forblir blokkert i denne gjennomgangsperioden.** Ingen Flare-oppføring ble
funnet i den kontrollerte testressursens regionale katalog, og ingen bildemodell ble
distribuert. OpenAIs retningslinjer for bilder angir et minimumsvarsel om avvikling på tre måneder
, ikke seks måneder. Instruksjonene nedenfor bevarer øvelsen i generering og
redigering for en separat godkjent utrulling; verken simulerte PNG-byte
eller tekstgenerering med Foundry Local verifiserer dette bildelaboratoriet.

> **Viktig:** `gpt-image` modeller returnerer det genererte bildet som **base64** (`b64_json`), ikke som en URL. Koden din dekoder base64-strengen til bytes og lagrer det – det finnes ingen bilde-URL å laste ned.

## Oppsett

Du kan kjøre eksemplene mot **Azure OpenAI i Microsoft Foundry** (de `aoai-*` eksemplene) eller **OpenAI-plattformen** (de `oai-*` eksemplene).

### 1. Opprett og distribuer en modell

For Azure, velg en `gpt-image-2.5-flare` distribusjon etter at du har kontrollert den nøyaktige versjonen, regionen og livssyklusen ovenfor. Bruk [veiledning for å opprette en ressurs](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) hvis du ikke allerede har en kompatibel ressurs. For direkte OpenAI må du bekrefte at du har tilgang til `gpt-image-2.5-flare-2026-09-08`. Bildeforespørsler medfører kostnader; skriptet for direkte OpenAI utfører én genereringsforespørsel og én redigeringsforespørsel.

### 2. Konfigurer din `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Finn disse verdiene på **Distribusjoner** siden for ressursen din i [Foundry-portalen](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Hold bildedistribusjonen atskilt fra `AZURE_OPENAI_DEPLOYMENT`, som andre leksjoner bruker til tekst. De frittstående Azure-skriptene og TypeScript-appen godtar fortsatt den gamle variabelen som reserve for eksisterende oppsett som bare bruker bilder.

For direkte OpenAI-bruk, angi `OPENAI_API_KEY`. Skriptet bruker som standard det daterte Flare-snapshotet; angi `OPENAI_IMAGE_MODEL` bare når du bevisst velger en annen kompatibel bildemodell som er vurdert med hensyn til livssyklus.

### 3. Installer bibliotekene

Lag en `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Deretter oppretter og aktiverer du et virtuelt miljø og installerer:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Bygg appen

Lag `app.py` med følgende kode. Den genererer et bilde og lagrer det som PNG.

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

Kjør det med `python app.py`. Du får en PNG lagret under `images/`.

> Hver kall til `images.generate` gir et annet bilde for samme prompt – bildemodeller har ikke en `temperature`-parameter (det er en tekstgenereringskontroll). For variasjon, kall API-en på nytt; for mindre variasjon, gjør prompten mer spesifikk.

## Redigere bilder

`gpt-image` modeller kan **redigere** et eksisterende bilde: oppgi bildet, en valgfri **maske** (som markerer området som skal endres), og en ledetekst som beskriver endringen. I likhet med generering returneres redigeringer som base64. En maske må være en PNG-fil på mindre enn 4 MB, ha samme dimensjoner som inndatabildet og bruke gjennomsiktige piksler for området som skal endres.

Kjør dette eksemplet fra leksjonskatalogen for å bruke lounge-bildet og den tilhørende masken i `images/`. Det bruker samme klient og distribusjon som genereringseksemplet. Bruk `images.edit`, ikke den utgåtte DALL-E- `images.create_variation` operasjonen.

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
  <img src="../../../translated_images/no/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/no/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/no/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Sette grenser med metaprompter

Når du kan generere bilder, trenger du sikkerhetsgrenser slik at appen ikke produserer usikkert eller uønsket innhold. En **metaprompt** er tekst du legger foran brukerens prompt for å begrense modellens output.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# send `prompt` til client.images.generate(...)
```

Hvert bilde genereres nå innenfor rammene satt av metaprompten. Kombiner dette med innholdsfiltrene som er innebygd i Microsoft Foundry for ekstra sikkerhet.

## Oppgave – la oss hjelpe studentene

Studentene hos Edu4All trenger bilder til sine vurderinger. Bygg en app som genererer bilder av **monumenter** (hvilke monumenter bestemmer du) plassert i forskjellige, kreative kontekster – for eksempel et kjent landemerke i solnedgang med et barn som ser på.

Prøv selv, og sammenlign deretter med referanseløsningene:

- **Python (Azure) løsning:** Sammenlign arbeidet ditt med [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) app:** Utforsk hele genereringseksempelet i [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) app:** Se det direkte OpenAI-eksempelet i [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) app:** Utforsk [prosjektet for bildegenerering](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) notatbok:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) beholder den eldre SDK-banen sin. Kontrakten for Flare-forespørsler og kjøretiden må fortsatt valideres; bruk Python- eller TypeScript v1-eksempelet for denne migreringen.

For veiledet øving kan du gå gjennom notatbøkene i [Python-mappen](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` for Azure eller `oai-assignment.ipynb` for OpenAI.

## Flott arbeid! Fortsett læringen

Etter å ha fullført denne leksjonen, sjekk ut vår [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for å fortsette å utvide din kunnskap om Generativ AI!

Gå til leksjon 10 for å fortsette læringen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->