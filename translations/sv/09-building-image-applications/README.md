# Skapa bildgenereringsapplikationer

[![Skapa bildgenereringsapplikationer](../../../translated_images/sv/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

Det finns mer i LLMs än textgenerering. Du kan också generera bilder från textbeskrivningar. Bilder som modalitet är användbara inom MedTech, arkitektur, turism, spelutveckling, marknadsföring och mer. I denna lektion tittar vi på dagens **GPT Image**-modeller och bygger en bildgenereringsapp.

## Introduktion

Bildgenerering låter dig förvandla en natur-språkig prompt till en bild. I denna lektion arbetar vi med **`gpt-image`** familjen av modeller från OpenAI – den nuvarande generationen av bildmodeller tillgängliga på **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** och OpenAI-plattformen. Dessa modeller ersätter de äldre DALL·E-modellerna (DALL·E 2/3 är föråldrade).

Under lektionen använder vi en fiktiv startup, **Edu4All**, som bygger lärverktyg. Teamet vill generera illustrationer för uppgifter och studiematerial.

## Lärandemål

I slutet av denna lektion kommer du att kunna:

- Förklara vad bildgenerering är och var det är användbart.
- Förstå familjen `gpt-image` modeller och hur de skiljer sig från de äldre DALL·E-modellerna.
- Bygga en bildgenereringsapp i Python (och TypeScript / .NET).
- Redigera bilder och tillämpa säkerhetsåtgärder med metaprompter.

## Vad är bildgenerering?

Bildgenereringsmodeller skapar bilder från en textprompt. Moderna modeller som `gpt-image` är byggda på transformer- och diffusionsmetoder: modellen lär sig sambandet mellan text och bilder under träning, och sedan, givet en prompt, iterativt "borttagande av brus" från slumpmässigt brus till en bild som matchar beskrivningen.

Två välkända familjer av bildmodeller är:

- **`gpt-image` (OpenAI)** – den nuvarande generationen, som används i denna lektion. Den stödjer text-till-bild-generering och bildredigering (inpainting med mask).
- **Midjourney** – en populär tredjepartsmodell med egen tjänst och Discord-baserat arbetsflöde.

> Äldre OpenAI-bildmodeller – **DALL·E 2** och **DALL·E 3** – är föråldrade. DALL·E 3 är inte längre tillgänglig för nya distributioner, och funktioner som `create_variation` fanns endast i DALL·E 2. Använd `gpt-image`-modellerna för nya applikationer.

### Vilken `gpt-image`-modell ska jag använda?

**Livscykelgranskning, 11 december 2026:** Python- och TypeScript-exemplen använder nu **`gpt-image-2.5-flare`**, med de format för genererings- och redigeringsförfrågningar som beskrivs nedan. Flare är det snabba bildalternativet för vardagsbruk; vi använder medelhög kvalitet i stället för den dyrare maxinställningen. Den här migreringen tar bort den direkta OpenAI `gpt-image-2` avstängningen, men den **garanterar inte att ingen avveckling sker fram till och med den 11 juni 2027**. Azure och direkt OpenAI har olika tidsplaner.

| Modell | Anteckningar |
| --- | --- |
| **`gpt-image-2.5-flare`** | Nytt exempelval. Azures allmänna tidsplan anger version `2026-09-09`, GA, avveckling den 9 september 2027; referensen för Images API anger ögonblicksbild `2026-09-08`. Kontrollera den exakta distributionsversionen och SKU:n i stället för att behandla datumen som utbytbara. Direct OpenAI använder ögonblicksbild `gpt-image-2.5-flare-2026-09-08`, utan något aviserat avstängningsdatum i den granskade tidsplanen; det är ingen garanti på sex månader. |
| `gpt-image-2` | Föregående exempelval. Azure-versionen `2026-04-21` tas ur bruk den 21 oktober 2027. Direct OpenAI har fasat ut den och stänger ned den den 10 februari 2027. |
| `gpt-image-2.5-sunburst` | Ett annat Azure-alternativ med GA-status i tidsplanen. Behövs inte för den här övningen; bedöm kostnaden och kvaliteten innan du byter. |
| `gpt-image-1.5` | Azures avveckling den 16 juni 2027 ger bara fem dagar efter brytdatumet, inte någon garanti för att den inte fasas ut. Direct OpenAI stängde ned den den 1 december 2026. |
| `gpt-image-1-mini` | Azure avvecklar den den 7 april 2027; Direct OpenAI stängde ned den den 1 december 2026. Inte en ersättning för den här tidsperioden. |
| `gpt-image-1` | Azures förhandsversionserbjudande avvecklades den 28 oktober 2026. Distribuera det inte. |

Azure dokumenterar Flare på v1- [genereringsslutpunkten](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) och [redigeringsslutpunkten](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Båda accepterar `1024x1024`, `quality="medium"` och `output_format="png"` och returnerar bilddata i base64. Skicka inte den äldre `response_format` parametern. [OpenAI:s modellkort](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) bekräftar generering, redigering och inpainting för den direkta OpenAI-snapshoten.

Före provisioneringen ska du slutföra [granskningen av leverantörens livscykel](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), inklusive datum för när stödet för nya kunder upphör, regional tillgänglighet och kostnader. API-formaten kontrollerades mot dokumentationen och offline-tester, inte genom en live-driftsättning av en avbildning.

**Det aktiva labbet är fortfarande blockerat under den här granskningsperioden.** Ingen Flare-post
returnerades i den kontrollerade testresursens regionala katalog, och ingen bildmodell hade
distribuerats. Direct OpenAI:s bildpolicy anger ett minsta varsel om avveckling på tre månader
i förväg, inte sex månader. Instruktionerna nedan bevarar genererings- och
redigeringsövningen för en separat godkänd distribution; varken simulerade PNG-byte
eller textgenerering i Foundry Local verifierar detta bildlabb.

> **Viktigt:** `gpt-image`-modeller returnerar den genererade bilden som **base64** (`b64_json`), inte som en URL. Din kod avkodar base64-strängen till bytes och sparar den – det finns ingen bild-URL att ladda ner.

## Setup

Du kan köra exemplen mot **Azure OpenAI i Microsoft Foundry** (exemplen `aoai-*`) eller **OpenAI-plattformen** (exemplen `oai-*`).

### 1. Skapa och distribuera en modell

För Azure väljer du en `gpt-image-2.5-flare` distribution efter att ha kontrollerat den exakta versionen, regionen och livscykeln ovan. Använd [guide för att skapa en resurs](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) om du inte redan har en kompatibel resurs. För direkt OpenAI bekräftar du åtkomsten till `gpt-image-2.5-flare-2026-09-08`. Bildförfrågningar medför kostnader; det direkta OpenAI-skriptet gör en begäran om generering och en begäran om redigering.

### 2. Konfigurera din `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Hitta dessa värden på **Distributioner** sidan för din resurs i [Foundry-portalen](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Håll bilddistributionen separat från `AZURE_OPENAI_DEPLOYMENT`, som andra lektioner använder för text. De fristående Azure-skripten och TypeScript-appen accepterar fortfarande den gamla variabeln som reservlösning för befintliga konfigurationer som bara använder bilder.

För direkt OpenAI anger du `OPENAI_API_KEY`. Skriptet använder som standard den daterade Flare-snapshoten; ange `OPENAI_IMAGE_MODEL` endast när du medvetet väljer en annan kompatibel, livscykelgranskad bildmodell.

### 3. Installera biblioteken

Skapa en `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Skapa sedan och aktivera en virtuell miljö och installera:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Bygg appen

Skapa `app.py` med följande kod. Den genererar en bild och sparar den som en PNG.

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

Kör den med `python app.py`. Du får en PNG sparad under `images/`.

> Varje anrop till `images.generate` producerar en annan bild för samma prompt – bildmodeller har inte en `temperature`-parameter (det är en textgenereringskontroll). För att få variation, anropa API:et igen; för att minska variationen, gör din prompt mer specifik.

## Redigera bilder

`gpt-image` modeller kan **redigera** en befintlig bild: ange bilden, en valfri **mask** (som markerar området som ska ändras), och en prompt som beskriver ändringen. Precis som vid generering returneras redigeringar som base64. En mask måste vara en PNG mindre än 4 MB, ha samma mått som indatabilden och använda transparenta pixlar för området som ska ändras.

Kör det här exemplet från lektionskatalogen för att använda loungebilden och den matchande masken i `images/`Det använder samma klient och distribution som genereringsexemplet. Använd `images.edit`, inte den utfasade DALL-E `images.create_variation` operationen.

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
  <img src="../../../translated_images/sv/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/sv/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/sv/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Sätta gränser med metaprompter

När du kan generera bilder behöver du skyddsåtgärder så att din app inte producerar osäkert eller icke-varumärkesenligt innehåll. En **metaprompt** är text som du lägger till före användarens prompt för att begränsa modellens output.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# skicka `prompt` till client.images.generate(...)
```

Varje bild genereras nu inom de gränser som metaprompten sätter. Kombinera detta med innehållsfiltren som är inbyggda i Microsoft Foundry för ett försvar i flera lager.

## Uppgift – låt oss hjälpa studenter

Edu4All-studenter behöver bilder till sina bedömningar. Bygg en app som genererar bilder av **monument** (vilka monument det blir bestämmer du) placerade i olika, kreativa sammanhang – till exempel en känd landmärke vid solnedgång med ett barn som tittar på.

Prova själv, jämför sedan med referenslösningarna:

- **Python (Azure) lösning:** Jämför ditt arbete med [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) app:** Utforska det fullständiga genereringsexemplet i [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) app:** Se det direkta OpenAI-exemplet i [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) app:** Utforska [bildgenereringsprojektet](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) anteckningsbok:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) har kvar sin äldre SDK-sökväg. Dess Flare-begärandekontrakt och körmiljö behöver fortfarande valideras; använd Python- eller TypeScript-exemplet för v1 vid den här migreringen.

För guidad övning går du igenom notebook-filerna i [Python-mappen](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` för Azure eller `oai-assignment.ipynb` för OpenAI.

## Bra jobbat! Fortsätt ditt lärande

Efter att ha slutfört denna lektion, kolla in vår [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) för att fortsätta nivå upp din Generative AI-kunskap!

Gå till lektion 10 för att fortsätta lära dig.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->