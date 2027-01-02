# Képgeneráló alkalmazások készítése

[![Képgeneráló alkalmazások készítése](../../../translated_images/hu/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

Az LLM-ek nem csak szöveget tudnak generálni. Szöveges leírások alapján képeket is készíthetünk velük. A képek mint modalitás hasznosak az orvostechnológiában, az építészetben, a turizmusban, a játékfejlesztésben, a marketingben és még sok más területen. Ebben a leckében a ma elérhető **GPT Image** modelleket tekintjük át, és képgeneráló alkalmazást készítünk.

## Bevezetés

A képgenerálással természetes nyelvű promptból készíthetsz képet. Ebben a leckében az OpenAI **`gpt-image`** modellcsaládjával dolgozunk, amely az aktuálisan elérhető képgeneráló modellek generációja a **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** platformon és az OpenAI platformon. Ezek a modellek váltják fel a korábbi DALL·E-modelleket (A DALL·E 2/és a 3 már elavult).

A leckében egy kitalált startupot használunk, **Edu4All**, amely tanulási eszközöket fejleszt. A csapat illusztrációkat szeretne készíteni feladatokhoz és tananyagokhoz.

## Tanulási célok

A lecke végére képes leszel:

- Elmagyarázni, mi a képgenerálás, és hol hasznos.
- Megérteni a `gpt-image` modellcsaládot, és azt, miben különbözik a korábbi DALL·E-modellektől.
- Képgeneráló alkalmazást készíteni Pythonban (és TypeScriptben / és .NET-ben).
- Képeket szerkeszteni, és metapromptokkal biztonsági korlátozásokat alkalmazni.

## Mi a képgenerálás?

A képgeneráló modellek szöveges prompt alapján képeket hoznak létre. Az olyan modern modellek, mint a `gpt-image` transzformer- és diffúziós technikákra épülnek: a modell a tanítás során megtanulja a szöveg és a képek közötti kapcsolatot, majd a prompt alapján iteratív módon „zajtalanítja” a véletlenszerű zajt, hogy a leírásnak megfelelő képet hozzon létre.

A képgeneráló modellek két ismert családja:

- **`gpt-image` (OpenAI)** – a jelenlegi generáció, amelyet ebben a leckében használunk. Szövegből képet generál, és képszerkesztést is támogat (maszkkal végzett képrészlet-kitöltéssel).
- **Midjourney** – népszerű, külső fejlesztésű modell, saját szolgáltatással és Discord-alapú munkafolyamattal.

> A régebbi OpenAI-képmodellek – a **DALL·E 2** és a **DALL·E 3** – már elavultak. A DALL·E 3 új telepítésekhez már nem érhető el, és például a `create_variation` funkció csak a DALL·E 2-ben volt elérhető. Új alkalmazásokhoz használd a `gpt-image` modelleket.

### Melyik `gpt-image` modellt válasszam?

**Életciklus áttekintése, 2026. december 11.:** A Python- és TypeScript-példák mostantól a **`gpt-image-2.5-flare`**, modellt használják, az alább ismertetett generálási és szerkesztési kérések formátumával. A Flare gyors, mindennapi képgenerálási lehetőség; közepes minőséget használunk a drágább legmagasabb beállítás helyett. Ez az átállás megszünteti a közvetlen OpenAI `gpt-image-2` leállításának kockázatát, de **nem garantálja, hogy 2027. június 11-ig nem történik elavulttá nyilvánítás**. Az Azure és a közvetlen OpenAI ütemezése eltérő.

| Modell | Megjegyzések |
| --- | --- |
| **`gpt-image-2.5-flare`** | Új választás a példákhoz. Az Azure általános ütemezése a `2026-09-09`verzió általános elérhetőségét és 2027. szeptember 9-i kivezetését jelzi; az Images API-referencia a `2026-09-08`pillanatképet sorolja fel. Ellenőrizd a pontos telepített verziót és SKU-t, ne tekintsd felcserélhetőnek ezeket a dátumokat. A közvetlen OpenAI a `gpt-image-2.5-flare-2026-09-08`pillanatképet használja, amelynek kivezetését az ellenőrzött ütemezés még nem jelzi; ez nem jelent hat hónapos garanciát. |
| `gpt-image-2` | A korábbi választás a példákhoz. Az Azure `2026-04-21` verziója 2027. október 21-én kerül kivezetésre. A közvetlen OpenAI elavulttá nyilvánította, és 2027. február 10-én leállítja. |
| `gpt-image-2.5-sunburst` | Egy másik, általánosan elérhető Azure-lehetőség az ütemezésben. Ehhez a gyakorlathoz nem szükséges; váltás előtt mérd fel a költségét és a minőségét. |
| `gpt-image-1.5` | Az Azure-ból 2027. június 16-án történő kivezetés mindössze öt nappal esik a határidő utánra, így nem jelent garanciát arra, hogy nem nyilvánítják elavulttá. A közvetlen OpenAI 2026. december 1-jén leállította. |
| `gpt-image-1-mini` | Az Azure 2027. április 7-én vezeti ki; a közvetlen OpenAI 2026. december 1-jén leállította. Nem helyettesíti a jelenlegi időszakra ajánlott modellt. |
| `gpt-image-1` | Az Azure előzetes verziójú ajánlata 2026. október 28-án megszűnt. Ne telepítsd. |

Az Azure a Flare-t a v1-es [generálási végponton](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) és a [szerkesztési végponton](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst)dokumentálja. Mindkettő elfogadja a `1024x1024`, `quality="medium"` és a `output_format="png"` formátumot, és base64-kódolású képadatot ad vissza. Ne küldd el az elavult `response_format` paramétert. Az [OpenAI-modellkártya](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) megerősíti, hogy a közvetlen OpenAI pillanatképe támogatja a generálást, szerkesztést és képrészlet-kitöltést.

A kiépítés előtt végezd el a [szolgáltató életciklusának áttekintését](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)– többek között ellenőrizd az új ügyfelekre vonatkozó elavulttá nyilvánítási dátumokat, a regionális elérhetőséget és a költségeket. Az API-formátumokat dokumentáció alapján és offline tesztekkel ellenőriztük, nem éles képgeneráló telepítésben.

**Az élő labor továbbra sem végezhető el ebben az ellenőrzési időszakban.** Az ellenőrzött teszterőforrás regionális katalógusa nem adott vissza
Flare-bejegyzést, és képgeneráló modellt sem
telepítettünk. A közvetlen OpenAI képekre vonatkozó szabályzata legalább három hónapos kivezetési
értesítési időt biztosít, nem hat hónapot. Az alábbi utasítások megőrzik a generálási és
szerkesztési gyakorlatot egy külön jóváhagyott telepítéshez; sem a teszt PNG-adatok,
sem a Foundry Local szöveggenerálása nem igazolja, hogy ez a képgeneráló labor működik.

> **Fontos:** `gpt-image` A modellek a létrehozott képet **base64** (`b64_json`)formátumban adják vissza, nem URL-ként. A kódod bájtokká dekódolja a base64-karakterláncot, majd elmenti – nincs letöltendő kép-URL.

## Beállítás

A példákat futtathatod az **Azure OpenAI a Microsoft Foundryban** (szolgáltatással és a `aoai-*` példákkal) vagy az **OpenAI platformon** (található `oai-*` példákkal).

### 1. Hozz létre és telepíts egy modellt

Az Azure esetében válassz egy `gpt-image-2.5-flare` telepítést, miután ellenőrizted a pontos verziót, régiót és a fenti életciklust. Használd az [erőforrás-létrehozási útmutatót](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ha még nincs kompatibilis erőforrásod. Közvetlen OpenAI-használat esetén ellenőrizd a hozzáférést a `gpt-image-2.5-flare-2026-09-08`szolgáltatáshoz. A képkérések díjkötelesek; a közvetlen OpenAI-szkript egy generálási és egy szerkesztési kérést küld.

### 2. Állítsd be a `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Ezeket az értékeket az erőforrásod **Telepítések** oldalán találod a [Foundry-portálon](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). A képgeneráló telepítést tartsd külön a `AZURE_OPENAI_DEPLOYMENT`modelltől, amelyet más leckék használnak szöveghez. Az önálló Azure-szkriptek és a TypeScript-alkalmazás továbbra is elfogadják a régi változót tartalékként a meglévő, csak képgenerálásra használt beállításokhoz.

Közvetlen OpenAI-használat esetén állítsd be a `OPENAI_API_KEY`értékét. A szkript alapértelmezés szerint a dátummal ellátott Flare-pillanatképet használja; a `OPENAI_IMAGE_MODEL` értéket csak akkor állítsd be, ha szándékosan másik, kompatibilis és életciklus szempontjából ellenőrzött képgeneráló modellt választasz.

### 3. Telepítsd a könyvtárakat

Hozz létre egy `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Ezután hozz létre és aktiválj egy virtuális környezetet, majd telepítsd a következőket:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Az alkalmazás elkészítése

Hozd létre a `app.py` fájlt a következő kóddal. Ez képet generál, majd PNG-ként menti.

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

Futtasd a következővel: `python app.py`. A PNG-fájlt a következő helyre menti: `images/`.

> Az `images.generate` API minden hívása más képet eredményez ugyanahhoz a prompthoz – a képgeneráló modellek nem fogadnak el `temperature` paramétert (– ez szöveggenerálási vezérlő). Változatossághoz egyszerűen hívd meg újra az API-t; a változatosság csökkentéséhez pontosítsd a promptot.

## Képek szerkesztése

`gpt-image` A modellek képesek **szerkeszteni** egy meglévő képet: add meg a képet, egy opcionális **maszkot** (amely kijelöli a módosítandó területet)és a változtatást leíró promptot. A generáláshoz hasonlóan a szerkesztések eredménye is base64-kódolású. A maszknak 4 MB-nál kisebb PNG-fájlnak kell lennie, méreteinek meg kell egyezniük a bemeneti kép méreteivel, a módosítandó területet pedig átlátszó képpontokkal kell jelölni.

Futtasd ezt a példát a lecke könyvtárából, hogy a `images/`fájlban lévő társalgóképet és a hozzá illő maszkot használd. Ugyanazt az ügyfelet és telepítést használja, mint a generálási példa. Használd a `images.edit`műveletet, ne az elavult DALL-E `images.create_variation` műveletet.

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
  <img src="../../../translated_images/hu/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/hu/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/hu/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Korlátok beállítása metapromptokkal

Miután megtanultál képeket generálni, biztonsági korlátozásokra van szükséged, hogy az alkalmazásod ne állítson elő nem biztonságos vagy a márkához nem illő tartalmat. A **metaprompt** olyan szöveg, amelyet a felhasználó promptja elé illesztesz, hogy korlátozd a modell kimenetét.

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

Mostantól minden kép a metaprompt által meghatározott korlátokon belül készül. A többrétegű védelem érdekében kombináld ezt a Microsoft Foundry beépített tartalomszűrőivel.

## Feladat – segítsünk a diákoknak

Az Edu4All diákjainak képekre van szükségük a feladataikhoz. Készíts egy alkalmazást, amely különböző **műemlékekről** (te döntheted el, mely műemlékekről) készít képeket kreatív környezetben – például egy híres nevezetességről naplementekor, amint egy gyermek nézi.

Próbáld ki magad, majd hasonlítsd össze a referencia-megoldásokkal:

- **Python (Azure-) megoldás:** Hasonlítsd össze a munkádat ezzel: [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure-) alkalmazás:** A teljes generálási példát itt tekintheted meg: [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI-) alkalmazás:** A közvetlen OpenAI-példát itt találod: [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure-) alkalmazás:** Ismerd meg [a képgeneráló projektet](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **..NET- (Azure-) jegyzetfüzet:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) a régebbi SDK-útvonalat használja. A Flare-kérés formátumát és a futtatókörnyezetet még ellenőrizni kell; ehhez az átálláshoz használd a Python- vagy TypeScript-alapú v1-példát.

Irányított gyakorláshoz dolgozd végig a jegyzetfüzeteket a következő helyen: [a Python mappa](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` az Azure-hoz, vagy `oai-assignment.ipynb` az OpenAI-hoz.

## Szép munka! Folytasd a tanulást

A lecke elvégzése után tekintsd meg a [Generatív MI-tanulási gyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) hogy tovább mélyítsd a generatív MI-vel kapcsolatos ismereteidet!

A tanulás folytatásához lépj a 10. leckére.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->