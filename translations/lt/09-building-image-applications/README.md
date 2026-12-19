# Vaizdų generavimo programų kūrimas

[![Vaizdų generavimo programų kūrimas](../../../translated_images/lt/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM gali ne tik generuoti tekstą. Taip pat galite generuoti vaizdus pagal tekstinius aprašymus. Vaizdai, kaip modalumas, naudingi medicinos technologijų, architektūros, turizmo, žaidimų kūrimo, rinkodaros ir kitose srityse. Šioje pamokoje apžvelgsime šiandieninius **GPT Image** modelius ir sukursime vaizdų generavimo programą.

## Įvadas

Vaizdų generavimas leidžia natūraliosios kalbos užklausą paversti paveikslėliu. Šioje pamokoje dirbsime su OpenAI **`gpt-image`** modelių šeima – dabartinės kartos vaizdų modeliais, prieinamais platformoje **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** ir OpenAI platformoje. Šie modeliai pakeičia senesnius DALL·E modelius (DALL·E 2/ir 3 yra pasenę).

Visoje pamokoje naudosime išgalvotą pradedančiąją įmonę **Edu4All**, kuri kuria mokymosi priemones. Komanda nori generuoti iliustracijas užduotims ir mokymosi medžiagai.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Paaiškinti, kas yra vaizdų generavimas ir kur jis naudingas.
- Suprasti `gpt-image` modelių šeimą ir kuo ji skiriasi nuo pasenusių DALL·E modelių.
- Sukurti vaizdų generavimo programą naudojant Python (ir TypeScript / .NET).
- Redaguoti vaizdus ir taikyti saugos apribojimus naudojant metapromptus.

## Kas yra vaizdų generavimas?

Vaizdų generavimo modeliai kuria vaizdus pagal tekstinę užklausą. Šiuolaikiniai modeliai, pavyzdžiui, `gpt-image` grindžiami transformatorių ir difuzijos metodais: mokymo metu modelis išmoksta teksto ir vaizdų sąsajas, o gavęs užklausą iteratyviai „pašalina triukšmą“ iš atsitiktinio triukšmo, kol sukuriamas aprašymą atitinkantis vaizdas.

Dvi gerai žinomos vaizdų modelių šeimos:

- **`gpt-image` (OpenAI)** – dabartinės kartos modeliai, kuriuos naudosime šioje pamokoje. Jie palaiko vaizdų generavimą iš teksto ir vaizdų redagavimą (srities užpildymą naudojant kaukę).
- **Midjourney** – populiarus trečiosios šalies modelis, turintis nuosavą paslaugą ir „Discord“ pagrįstą darbo eigą.

> Senesni OpenAI vaizdų modeliai – **DALL·E 2** ir **DALL·E 3** – yra pasenę. DALL·E 3 nebegalima naudoti naujiems diegimams, o tokios funkcijos kaip `create_variation` buvo prieinamos tik DALL·E 2. Naujoms programoms naudokite `gpt-image` modelius.

### Kurį `gpt-image` modelį turėčiau naudoti?

**Gyvavimo ciklo peržiūra, 2026 m. gruodžio 11 d.:** Python ir TypeScript pavyzdžiuose dabar naudojamas **`gpt-image-2.5-flare`**, su toliau aprašytais generavimo ir redagavimo užklausų formatais. Flare yra greitas, kasdieniam naudojimui skirtas vaizdų modelis; naudojame vidutinę kokybę, o ne brangesnį maksimalios kokybės nustatymą. Ši migracija panaikina tiesioginės OpenAI versijos `gpt-image-2` išjungimo riziką, bet **negarantuoja, kad modelis nebus nebenaudojamas iki 2027 m. birželio 11 d.**. Azure ir tiesioginio OpenAI tvarkaraščiai skiriasi.

| Modelis | Pastabos |
| --- | --- |
| **`gpt-image-2.5-flare`** | Naujas pasirinkimas pavyzdžiuose. Azure bendrame tvarkaraštyje nurodyta versija `2026-09-09`, bendrojo pasiekiamumo, nebenaudojimo data – 2027 m. rugsėjo 9 d.; „Images API“ nuorodoje nurodyta momentinė versija `2026-09-08`. Patikrinkite tikslią diegimo versiją ir SKU, o šių datų nelaikykite lygiavertėmis. Tiesioginiame OpenAI naudojama momentinė versija `gpt-image-2.5-flare-2026-09-08`, kurios išjungimas patikrintame tvarkaraštyje nepaskelbtas; tai nėra šešių mėnesių garantija. |
| `gpt-image-2` | Ankstesnis pasirinkimas pavyzdžiuose. Azure versija `2026-04-21` nebebus naudojama nuo 2027 m. spalio 21 d. Tiesioginiame OpenAI ji nebenaudojama ir bus išjungta 2027 m. vasario 10 d. |
| `gpt-image-2.5-sunburst` | Dar viena tvarkaraštyje nurodyta Azure GA parinktis. Šiam darbui jos nereikia; prieš pereidami įvertinkite kainą ir kokybę. |
| `gpt-image-1.5` | Azure nebenaudojimo data – 2027 m. birželio 16 d., taigi iki ribinės datos lieka tik penkios dienos, o ne garantija, kad modelis nebus nebenaudojamas. Tiesioginiame OpenAI jis buvo išjungtas 2026 m. gruodžio 1 d. |
| `gpt-image-1-mini` | Azure jo nebenaudos nuo 2027 m. balandžio 7 d.; tiesioginiame OpenAI jis buvo išjungtas 2026 m. gruodžio 1 d. Tai nėra tinkamas pakaitalas šiam laikotarpiui. |
| `gpt-image-1` | Azure peržiūros pasiūlymas nebenaudojamas nuo 2026 m. spalio 28 d. Jo nediekite. |

Azure dokumentacijoje Flare nurodytas v1 [generavimo galiniame taške](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) ir [redagavimo galiniame taške](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Abu priima `1024x1024`, `quality="medium"` bei `output_format="png"` grąžina vaizdo duomenis base64 formatu. Nesiųskite pasenusio `response_format` parametro. Tiesioginio OpenAI momentinės versijos [modelio kortelėje](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) patvirtinta, kad palaikomas generavimas, redagavimas ir srities užpildymas.

Prieš paruošdami išteklius, atlikite [teikėjo gyvavimo ciklo peržiūrą](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), įskaitant naujų klientų modelių nebenaudojimo datas, prieinamumą regionuose ir kainą. API formatai buvo patikrinti pagal dokumentaciją ir neprisijungus atliekamus testus, o ne vykdant tiesioginį vaizdų diegimą.

**Šiuo peržiūros laikotarpiu tiesioginė laboratorinė užduotis lieka užblokuota.** Patikrinto bandomojo ištekliaus regioniniame kataloge Flare įrašo
nerasta, o vaizdų modelis nebuvo
įdiegtas. Tiesioginio OpenAI vaizdų politika numato mažiausiai trijų mėnesių įspėjimą apie nutraukimą,
o ne šešių mėnesių. Toliau pateiktose instrukcijose paliekama galimybė atlikti generavimo ir
redagavimo užduotį naudojant atskirai patvirtintą diegimą; nei netikri PNG baitai,
nei Foundry Local teksto generavimas nepatvirtina šios vaizdų laboratorinės užduoties.

> **Svarbu:** `gpt-image` modeliai sugeneruotą vaizdą grąžina **base64** (`b64_json`)formatu, o ne kaip URL. Jūsų kodas dekoduoja base64 eilutę į baitus ir juos įrašo – vaizdo URL, kurį būtų galima atsisiųsti, nėra.

## Sąranka

Pavyzdžius galite vykdyti naudodami **Azure OpenAI platformoje Microsoft Foundry** (atitinkamus `aoai-*` pavyzdžius) arba **OpenAI platformą** (ir jos `oai-*` pavyzdžius).

### 1. Sukurkite ir įdiekite modelį

Azure atveju pasirinkite `gpt-image-2.5-flare` diegimą, prieš tai patikrinę tikslią versiją, regioną ir pirmiau nurodytą gyvavimo ciklą. Jei dar neturite suderinamo ištekliaus, vadovaukitės [ištekliaus kūrimo vadovu](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) . Tiesioginio OpenAI atveju patvirtinkite prieigą prie `gpt-image-2.5-flare-2026-09-08`. Už vaizdų užklausas taikomi mokesčiai; tiesioginio OpenAI scenarijus pateikia vieną generavimo ir vieną redagavimo užklausą.

### 2. Sukonfigūruokite savo `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Šias reikšmes rasite savo ištekliaus **Diegimai** puslapyje, esančiame [Foundry portale](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Vaizdų diegimą laikykite atskirai nuo `AZURE_OPENAI_DEPLOYMENT`, kurią kitose pamokose naudojame tekstui. Atskiri Azure scenarijai ir TypeScript programa vis dar priima senąjį kintamąjį kaip atsarginę parinktį jau esamoms, tik vaizdams skirtoms konfigūracijoms.

Tiesioginio OpenAI atveju nustatykite `OPENAI_API_KEY`. Pagal numatytuosius nustatymus scenarijus naudoja datuotą Flare momentinę versiją; nustatykite `OPENAI_IMAGE_MODEL` tik tada, jei sąmoningai pasirenkate kitą suderinamą, gyvavimo ciklo požiūriu patikrintą vaizdų modelį.

### 3. Įdiekite bibliotekas

Sukurkite `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Tada sukurkite ir aktyvinkite virtualiąją aplinką bei įdiekite:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Programos kūrimas

Sukurkite `app.py` naudodami toliau pateiktą kodą. Jis sugeneruoja vaizdą ir išsaugo jį kaip PNG failą.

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

Paleiskite jį naudodami `python app.py`. PNG failas bus išsaugotas aplanke `images/`.

> Kiekvieną kartą iškvietus `images.generate` tam pačiam užklausos tekstui sukuriamas vis kitoks vaizdas – vaizdų modeliai neturi `temperature` parametro (kuris yra teksto generavimo valdiklis). Norėdami gauti įvairesnių rezultatų, tiesiog dar kartą iškvieskite API; norėdami sumažinti įvairovę, patikslinkite užklausą.

## Vaizdų redagavimas

`gpt-image` modeliai gali **redaguoti** esamą vaizdą: pateikite vaizdą, pasirinktinę **kaukę** (kuri nurodo keistiną sritį)ir pakeitimą apibūdinančią užklausą. Kaip ir generavimo atveju, redagavimo rezultatai grąžinami base64 formatu. Kaukė turi būti PNG formato, mažesnė nei 4 MB, tokio paties dydžio kaip pradinis vaizdas, o keičiamai sričiai nurodyti turi būti naudojami skaidrūs pikseliai.

Paleiskite šį pavyzdį pamokos kataloge, kad naudotumėte svetainės poilsio zonos vaizdą ir atitinkamą kaukę, esančius faile `images/`. Jis naudoja tą patį klientą ir diegimą kaip ir generavimo pavyzdys. Naudokite `images.edit`, o ne nebenaudojamą DALL-E `images.create_variation` operaciją.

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
  <img src="../../../translated_images/lt/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/lt/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/lt/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Apribojimų nustatymas metapromptais

Kai jau galite generuoti vaizdus, reikia apsaugos priemonių, kad programa nekurtų nesaugaus ar prekės ženklo neatitinkančio turinio. Metapromptas – **metapromptas** tai tekstas, kurį pridedate prieš naudotojo užklausą, kad apribotumėte modelio išvestį.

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

Dabar kiekvienas vaizdas generuojamas laikantis metaprompto nustatytų apribojimų. Derinkite tai su Microsoft Foundry integruotais turinio filtrais, kad apsauga būtų dar patikimesnė.

## Užduotis – suteikime mokiniams galimybių

Edu4All mokiniams reikia vaizdų atsiskaitymo užduotims. Sukurkite programą, kuri generuotų vaizdus, kuriuose **paminklai** (kokius paminklus pasirinkti, spręskite patys) vaizduojami skirtinguose kūrybiškuose kontekstuose, pavyzdžiui, garsus objektas saulėlydžio metu, stebimas vaiko.

Išbandykite patys, tada palyginkite su pavyzdiniais sprendimais:

- **Python (Azure) sprendimas:** Palyginkite savo darbą su failu [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) programa:** Peržiūrėkite visą generavimo pavyzdį faile [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) programa:** Tiesioginio OpenAI pavyzdį rasite faile [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) programa:** Peržiūrėkite [vaizdų generavimo projektą](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **..NET (Azure) užrašinė:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) naudoja senesnį SDK kelią. Jos Flare užklausos sutartį ir vykdymo aplinką dar reikia patikrinti; šiai migracijai naudokite Python arba TypeScript v1 pavyzdį.

Jei norite praktikuotis su pagalba, atlikite užrašinėse pateiktas užduotis, esančias aplanke [Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Azure skirtą užrašinę arba `oai-assignment.ipynb` OpenAI skirtą užrašinę.

## Puikiai padirbėta! Tęskite mokymąsi

Baigę šią pamoką, peržiūrėkite mūsų [generatyvinio DI mokymosi rinkinį](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite savo generatyvinio DI žinias!

Tęskite mokymąsi 10-oje pamokoje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->