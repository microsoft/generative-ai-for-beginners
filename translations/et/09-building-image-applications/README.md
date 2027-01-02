# Piltide genereerimise rakenduste loomine

[![Piltide genereerimise rakenduste loomine](../../../translated_images/et/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM-id võimaldavad enamat kui teksti genereerimine. Tekstikirjelduste põhjal saab luua ka pilte. Pildid kui andmemodaalsus on kasulikud meditsiinitehnoloogias, arhitektuuris, turismis, mänguarenduses, turunduses ja mujal. Selles õppetunnis vaatleme tänapäevaseid **GPT Image’i** mudeleid ja loome piltide genereerimise rakenduse.

## Sissejuhatus

Piltide genereerimine võimaldab muuta loomulikus keeles kirjutatud viiba pildiks. Selles õppetunnis kasutame OpenAI **`gpt-image`** mudeliperekonda, mis on praegune pildimudelite põlvkond, mis on saadaval platvormidel **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** ja OpenAI. Need mudelid asendavad vanemad DALL·E mudelid (DALL·E 2/ja 3 on pärandmudelid).

Kogu õppetunni vältel kasutame väljamõeldud idufirmat nimega **Edu4All**, mis loob õppevahendeid. Meeskond soovib luua ülesannete ja õppematerjalide jaoks illustratsioone.

## Õpieesmärgid

Õppetunni lõpuks oskad:

- Selgitada, mis on piltide genereerimine ja kus sellest kasu on.
- Mõista `gpt-image` mudeliperekonda ja seda, mille poolest see erineb pärandmudelitest DALL·E.
- Luua Pythonis piltide genereerimise rakendus (ja TypeScriptis / ja .NETis).
- Redigeerida pilte ja rakendada metaviipade abil turvapiiranguid.

## Mis on piltide genereerimine?

Piltide genereerimise mudelid loovad tekstiviiba põhjal pilte. Tänapäevased mudelid, näiteks `gpt-image` põhinevad trafovõrkude ja difusiooni tehnikatel: mudel õpib treeningu käigus teksti ja piltide vahelisi seoseid ning muudab seejärel viiba põhjal juhusliku müra iteratiivselt kirjeldusele vastavaks pildiks.

Kaks tuntud pildimudelite perekonda on järgmised:

- **`gpt-image` (OpenAI)** – praegune põlvkond, mida selles õppetunnis kasutame. See toetab teksti põhjal piltide genereerimist ja piltide redigeerimist (maskiga pildiosade täitmist).
- **Midjourney** – populaarne kolmanda osapoole mudel oma teenuse ja Discordi-põhise töövooga.

> Vanemad OpenAI pildimudelid – **DALL·E 2** ja **DALL·E 3** – on pärandmudelid. DALL·E 3 pole enam uute juurutuste jaoks saadaval ning sellised funktsioonid nagu `create_variation` olid olemas ainult DALL·E 2-s. Uute rakenduste jaoks kasuta `gpt-image` mudeleid.

### Millist `gpt-image` mudelit peaksin kasutama?

**Elutsükli ülevaade, 11. detsember 2026:** Pythoni ja TypeScripti näidised kasutavad nüüd **`gpt-image-2.5-flare`**, allpool kirjeldatud genereerimis- ja redigeerimispäringute vorminguid. Flare on kiire ja igapäevaseks kasutuseks mõeldud pildivalik; kasutame keskmist kvaliteeti, mitte kallimat maksimumseadistust. See üleviimine kõrvaldab OpenAI otsese teenuse `gpt-image-2` sulgemise riski, kuid ei **taga, et mudelit ei lõpetata enne 11. juunit 2027**. Azure’il ja OpenAI otseplatvormil on erinevad ajakavad.

| Mudel | Märkused |
| --- | --- |
| **`gpt-image-2.5-flare`** | Uus valik näidistes. Azure’i üldine ajakava loetleb versiooni `2026-09-09`, mis on üldiselt saadaval ja mille kasutuselt kõrvaldamise kuupäev on 9. september 2027; selle Images API viites on loetletud hetktõmmis `2026-09-08`. Kontrolli täpset juurutatud versiooni ja SKU-d, selle asemel et käsitleda neid kuupäevi samaväärsetena. OpenAI otseplatvorm kasutab hetktõmmist `gpt-image-2.5-flare-2026-09-08`, mille puhul pole kontrollitud ajakavas sulgemisest teada antud; see ei tähenda kuuekuulist garantiid. |
| `gpt-image-2` | Eelmine valik näidistes. Azure’i versiooni `2026-04-21` kasutus lõpetatakse 21. oktoobril 2027. OpenAI otseplatvorm on selle kasutuselt kõrvaldanud ja sulgeb selle 10. veebruaril 2027. |
| `gpt-image-2.5-sunburst` | Veel üks Azure’i üldiselt saadaval olev valik ajakavas. See pole selle harjutuse jaoks vajalik; enne vahetamist hinda selle maksumust ja kvaliteeti. |
| `gpt-image-1.5` | Azure’i kasutuselt kõrvaldamine 16. juunil 2027 jätab tähtajani vaid viis päeva ega taga, et mudelit ei kõrvaldata. OpenAI otseplatvorm sulges selle 1. detsembril 2026. |
| `gpt-image-1-mini` | Azure lõpetab selle kasutamise 7. aprillil 2027; OpenAI otseplatvorm sulges selle 1. detsembril 2026. See ei asenda selle ajavahemiku jaoks sobivat mudelit. |
| `gpt-image-1` | Azure’i eelvaatepakkumise kasutamine lõpetati 28. oktoobril 2026. Ära juuruta seda. |

Azure’i dokumentatsioonis on Flare’i jaoks kirjas v1 [genereerimise lõpp-punkt](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) ja [redigeerimise lõpp-punkt](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Mõlemad aktsepteerivad `1024x1024`, `quality="medium"` ja `output_format="png"` ning tagastavad pildiandmed base64-vormingus. Ära saada pärandparameetrit `response_format` . [OpenAI mudelikaart](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) kinnitab, et OpenAI otseplatvormi hetktõmmis toetab genereerimist, redigeerimist ja pildiosade täitmist.

Enne ressursside loomist vaata läbi [teenusepakkuja elutsükli ülevaade](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), sealhulgas uute klientide jaoks kehtivad kasutuselt kõrvaldamise kuupäevad, piirkondlik saadavus ja maksumus. API vorminguid kontrolliti dokumentatsiooni ja võrguühenduseta testide põhjal, mitte reaalajas piltide juurutusega.

**Reaalajas labori kasutamine on selle ülevaateperioodi jooksul endiselt blokeeritud.** Kontrollitud testiressursi piirkondlikust kataloogist ei
leitud Flare’i kirjet ning ühtegi pildimudelit ei
juurutatud. OpenAI otseplatvormi pildipoliitika näeb ette vähemalt kolme kuu pikkuse kasutuselt kõrvaldamise
etteteatamise, mitte kuut kuud. Alltoodud juhised säilitavad genereerimis- ja
redigeerimisharjutuse eraldi heakskiidetud juurutuse jaoks; ei näidis-PNG-baidid
ega Foundry Locali teksti genereerimine kinnita selle pildilabori toimivust.

> **Oluline:** `gpt-image` mudelid tagastavad loodud pildi **base64-vormingus** (`b64_json`), mitte URL-ina. Sinu kood dekodeerib base64-stringi baitideks ja salvestab selle – allalaadimiseks pole pildi URL-i.

## Seadistamine

Näidiseid saab käitada järgmiste teenustega: **Azure OpenAI Microsoft Foundrys** (ja `aoai-*` näidised) või **OpenAI platvorm** (ja selle `oai-*` näidised).

### 1. Loo mudel ja juuruta see

Azure’i puhul vali `gpt-image-2.5-flare` juurutus pärast täpse versiooni, piirkonna ja ülaltoodud elutsükli kontrollimist. Kui sul pole veel sobivat ressurssi, kasuta juhendit [ressursi loomiseks](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) . OpenAI otseplatvormi puhul kontrolli juurdepääsu `gpt-image-2.5-flare-2026-09-08`. Päringute eest tuleb tasuda; OpenAI otseplatvormi skript teeb ühe genereerimispäringu ja ühe redigeerimispäringu.

### 2. Konfigureeri oma `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Need väärtused leiad oma ressursi **juurutuste** lehelt [Foundry portaalis](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Hoia pildimudel eraldi mudelist `AZURE_OPENAI_DEPLOYMENT`, mida teised õppetunnid teksti jaoks kasutavad. Eraldiseisvad Azure’i skriptid ja TypeScripti rakendus aktsepteerivad olemasolevate ainult piltidega seadistuste jaoks endiselt vana muutujat varuvariandina.

OpenAI otseplatvormi puhul määra `OPENAI_API_KEY`. Skript kasutab vaikimisi kuupäevaga Flare’i hetktõmmist; määra `OPENAI_IMAGE_MODEL` ainult siis, kui valid teadlikult mõne muu ühilduva ja elutsükli ülevaatuse läbinud pildimudeli.

### 3. Paigalda teegid

Loo `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Seejärel loo ja aktiveeri virtuaalkeskkond ning paigalda:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Rakenduse loomine

Loo `app.py` järgmise koodiga. See genereerib pildi ja salvestab selle PNG-failina.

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

Käivita see käsuga `python app.py`. PNG-fail salvestatakse asukohta `images/`.

> Iga `images.generate` kutse loob sama viiba korral erineva pildi – pildimudelitel pole `temperature` parameetrit (mis juhib teksti genereerimist). Variatsioonide saamiseks kutsu lihtsalt API-t uuesti; variatsioonide vähendamiseks täpsusta viipa.

## Piltide redigeerimine

`gpt-image` mudelid saavad **redigeerida** olemasolevat pilti: lisa pilt, valikuline **mask** (mis märgib muudetava ala)ning muudatust kirjeldav viip. Nagu genereerimiselgi, tagastatakse redigeeritud pilt base64-vormingus. Mask peab olema alla 4 MB suurune PNG, sisendpildiga samade mõõtmetega ning muutmist vajava ala pikslid peavad olema läbipaistvad.

Käivita see näide õppetunni kataloogist, et kasutada puhkeruumi pilti ja sellele vastavat maski failis `images/`. See kasutab sama klienti ja juurutust nagu genereerimisnäide. Kasuta `images.edit`, mitte kasutuselt kõrvaldatud DALL·E `images.create_variation` toimingut.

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
  <img src="../../../translated_images/et/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/et/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/et/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Piirangute seadmine metaviipade abil

Kui oskad juba pilte genereerida, vajad turvapiiranguid, et rakendus ei looks ohtlikku ega brändiga sobimatut sisu. Metaviip **on** tekst, mille lisad kasutaja viiba ette, et piirata mudeli väljundit.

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

Nüüd genereeritakse iga pilt metaviibaga seatud piirangute raames. Lisa sellele kaitse lisamiseks Microsoft Foundrysse sisseehitatud sisufiltrid.

## Ülesanne – aitame õpilasi

Edu4Alli õpilased vajavad hindamistööde jaoks pilte. Loo rakendus, mis genereerib pilte **monumentidest** (vali ise, millistest monumentidest) erinevates loomingulistes olukordades – näiteks kuulsast vaatamisväärsusest päikeseloojangul, kui laps seda vaatab.

Proovi ise ja võrdle seejärel viitelahendustega:

- **Python (Azure’i) lahendus:** Võrdle oma tööd failiga [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Pythoni (Azure’i) rakendus:** Tutvu täieliku genereerimisnäitega failis [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Pythoni (OpenAI) rakendus:** Vaata OpenAI otseplatvormi näidet failis [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScripti (Azure’i) rakendus:** Tutvu projektiga [piltide genereerimiseks](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure’i) märkmik:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) kasutab endiselt vanemat SDK-teed. Selle Flare’i päringuvorming ja käituskeskkond vajavad veel valideerimist; selle üleviimise jaoks kasuta Pythoni või TypeScripti v1 näidet.

Juhendatud harjutamiseks lahenda märkmikud [Pythoni kaustas](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Azure’i või `oai-assignment.ipynb` OpenAI jaoks.

## Tubli töö! Jätka õppimist

Pärast selle õppetunni läbimist vaata meie [generatiivse tehisintellekti õppekogu](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ja arenda oma generatiivse tehisintellekti alaseid teadmisi edasi!

Jätka õppimist 10. õppetunnis.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->