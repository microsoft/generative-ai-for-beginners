# Pagbuo ng mga Application para sa Image Generation

[![Pagbuo ng mga Application para sa Image Generation](../../../translated_images/tl/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

Hindi lang pagbuo ng teksto ang kayang gawin ng mga LLM. Maaari ka ring bumuo ng mga larawan mula sa mga paglalarawan sa teksto. Kapaki-pakinabang ang mga larawan bilang modality sa MedTech, arkitektura, turismo, pagbuo ng laro, marketing, at iba pa. Sa araling ito, titingnan natin ang mga **GPT Image** modelo sa kasalukuyan at bubuo tayo ng app para sa image generation.

## Panimula

Nagbibigay-daan ang image generation na gawing larawan ang prompt na nasa natural na wika. Sa araling ito, gagamitin natin ang **`gpt-image`** pamilya ng mga modelo mula sa OpenAI—ang pinakabagong henerasyon ng mga modelong panglarawan na available sa **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** at sa OpenAI platform. Pumapalit ang mga modelong ito sa mas lumang mga modelo ng DALL·E (DALL·E 2/at 3 ay legacy na).

Sa buong aralin, gagamit tayo ng kathang-isip na startup na **Edu4All**, na gumagawa ng mga tool para sa pagkatuto. Gusto ng team na bumuo ng mga ilustrasyon para sa mga takdang-aralin at materyales sa pag-aaral.

## Mga layunin sa pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Ipaliwanag kung ano ang image generation at kung saan ito kapaki-pakinabang.
- Unawain ang pamilya ng mga modelo na `gpt-image` at kung paano ito naiiba sa mga legacy na modelo ng DALL·E.
- Bumuo ng app para sa image generation sa Python (at TypeScript / .NET).
- Mag-edit ng mga larawan at magtakda ng mga pananggalang sa kaligtasan gamit ang mga metaprompt.

## Ano ang image generation?

Gumagawa ng mga larawan mula sa text prompt ang mga modelo ng image generation. Ang mga makabagong modelo gaya ng `gpt-image` ay binuo gamit ang mga teknik na transformer + diffusion: natututuhan ng modelo ang ugnayan ng teksto at mga larawan habang nagsasanay, at pagkatapos, kapag binigyan ng prompt, paulit-ulit nitong inaalis ang ingay sa random na noise upang makabuo ng larawang tumutugma sa paglalarawan.

Dalawa sa mga kilalang pamilya ng mga modelong panglarawan ang:

- **`gpt-image` (OpenAI)** —ang pinakabagong henerasyon na gagamitin sa araling ito. Sinusuportahan nito ang pagbuo ng larawan mula sa teksto at pag-edit ng larawan (pagpinta sa mga bahaging nilagyan ng mask).
- **Midjourney** —isang sikat na modelo mula sa third party na may sarili nitong serbisyo at workflow na nakabatay sa Discord.

> Mga lumang modelo ng larawan ng OpenAI— **DALL·E 2** at **DALL·E 3** —ay legacy na. Hindi na available ang DALL·E 3 para sa mga bagong deployment, at sa DALL·E 2 lang umiral ang mga feature gaya ng `create_variation` Gamitin ang mga `gpt-image` modelo para sa mga bagong application.

### Aling `gpt-image` modelo ang dapat kong gamitin?

**Pagsusuri sa lifecycle, 11 Disyembre 2026:** Gumagamit na ngayon ang mga sample sa Python at TypeScript ng **`gpt-image-2.5-flare`**, kasama ang mga format ng kahilingan para sa generation at editing na inilalarawan sa ibaba. Ang Flare ang mabilis at pang-araw-araw na opsyon para sa mga larawan; medium quality ang gagamitin natin sa halip na mas mahal na maximum setting. Inaalis ng paglipat na ito ang direktang OpenAI `gpt-image-2` pagsasara, ngunit hindi nito **ginagarantiya na walang paghinto sa suporta hanggang 11 Hunyo 2027**. Magkakaiba ang iskedyul ng Azure at direktang OpenAI.

| Modelo | Mga tala |
| --- | --- |
| **`gpt-image-2.5-flare`** | Bagong pinili para sa sample. Nakasaad sa pangkalahatang iskedyul ng Azure na bersyon `2026-09-09`, GA, na magtatapos sa suporta sa 9 Setyembre 2027; nakasaad naman sa sanggunian ng Images API nito ang snapshot `2026-09-08`. Tingnan ang eksaktong deployment version at SKU sa halip na ituring na magkapareho ang mga petsang iyon. Gumagamit ang direktang OpenAI ng snapshot `gpt-image-2.5-flare-2026-09-08`, at walang inanunsyong pagsasara sa iskedyul na sinuri; hindi ito garantiya ng anim na buwan. |
| `gpt-image-2` | Dating pinili para sa sample. Magtatapos ang suporta sa bersyon `2026-04-21` ng Azure sa 21 Oktubre 2027. Hindi na ito sinusuportahan ng direktang OpenAI at isasara ito sa 10 Pebrero 2027. |
| `gpt-image-2.5-sunburst` | Isa pang opsyon ng Azure GA sa iskedyul. Hindi ito kailangan para sa pagsasanay na ito; suriin ang gastos at kalidad nito bago lumipat. |
| `gpt-image-1.5` | Ang pagtatapos ng suporta ng Azure sa 16 Hunyo 2027 ay limang araw lang lampas sa cutoff, hindi garantiya laban sa paghinto ng suporta. Isinara ito ng direktang OpenAI noong 1 Disyembre 2026. |
| `gpt-image-1-mini` | Magtatapos ang suporta ng Azure sa 7 Abril 2027; isinara ito ng direktang OpenAI noong 1 Disyembre 2026. Hindi ito kapalit para sa panahong ito. |
| `gpt-image-1` | Nagtapos ang preview offer ng Azure noong 28 Oktubre 2026. Huwag itong i-deploy. |

Inilalarawan ng Azure ang Flare sa v1 [endpoint para sa generation](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) at sa [endpoint para sa editing](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Tumatanggap ang dalawa ng `1024x1024`, `quality="medium"` at `output_format="png"` at nagbabalik ng image data na base64. Huwag ipadala ang legacy na parameter na `response_format` . Kinukumpirma ng [model card ng OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) na sinusuportahan ng snapshot ng direktang OpenAI ang generation, editing, at inpainting.

Bago maglaan ng mga resource, kumpletuhin ang [pagsusuri sa lifecycle ng provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), kasama ang mga petsa ng paghinto ng suporta para sa mga bagong customer, availability sa rehiyon, at gastos. Sinuri ang mga format ng API batay sa dokumentasyon at mga offline na test, hindi sa live na image deployment.

**Nananatiling naka-block ang live na lab sa panahong saklaw ng pagsusuring ito.** Walang Flare entry na
lumabas sa regional catalog ng test resource na sinuri, at walang image model na
na-deploy. Nagbibigay ang image policy ng direktang OpenAI ng minimum na tatlong buwang abiso bago magtapos ang suporta,
hindi anim na buwan. Pinananatili ng mga tagubilin sa ibaba ang pagsasanay sa generation at
editing para sa hiwalay na naaprubahang deployment; hindi bineberipika ng mga mock na PNG byte
ni ng text generation sa Foundry Local ang image lab na ito.

> **Mahalaga:** `gpt-image` ibinabalik ng mga modelo ang nalikhang larawan bilang **base64** (`b64_json`), hindi bilang URL. Dine-decode ng iyong code ang base64 string bilang mga byte at sine-save ito—walang image URL na ida-download.

## Pag-setup

Maaari mong patakbuhin ang mga sample gamit ang **Azure OpenAI sa Microsoft Foundry** (ang `aoai-*` mga sample) o ang **OpenAI platform** (ang `oai-*` mga sample).

### 1. Gumawa at mag-deploy ng modelo

Para sa Azure, pumili ng `gpt-image-2.5-flare` deployment matapos suriin ang eksaktong bersyon, rehiyon, at lifecycle sa itaas. Gamitin ang gabay na [gumawa ng resource](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) kung wala ka pang compatible na resource. Para sa direktang OpenAI, tiyaking may access ka sa `gpt-image-2.5-flare-2026-09-08`. May bayad ang mga image request; isang generation request at isang editing request ang ginagawa ng direktang OpenAI script.

### 2. I-configure ang iyong `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Makikita ang mga value na ito sa pahinang **Deployments** ng iyong resource sa [Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Panatilihing hiwalay ang image deployment sa `AZURE_OPENAI_DEPLOYMENT`, na ginagamit ng ibang mga aralin para sa teksto. Tumatanggap pa rin ang mga standalone na Azure script at TypeScript app ng lumang variable bilang fallback para sa mga dati nang image-only setup.

Para sa direktang OpenAI, itakda ang `OPENAI_API_KEY`. Nakatakda ang script bilang default sa Flare snapshot na may petsa; itakda lang ang `OPENAI_IMAGE_MODEL` kapag sinasadya mong pumili ng ibang compatible na image model na nasuri na ang lifecycle.

### 3. I-install ang mga library

Gumawa ng `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Pagkatapos, gumawa at mag-activate ng virtual environment at i-install ang:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Buuin ang app

Gumawa ng `app.py` gamit ang sumusunod na code. Bubuo ito ng larawan at ise-save ito bilang PNG.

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

Patakbuhin ito gamit ang `python app.py`. May makukuha kang PNG na naka-save sa `images/`.

> Bawat tawag sa `images.generate` ay gumagawa ng ibang larawan para sa parehong prompt—hindi tumatanggap ang mga image model ng parameter na `temperature` parameter (na kumokontrol sa pagbuo ng teksto). Para makakuha ng iba-ibang resulta, tawagin lang ulit ang API; para mabawasan ang pagkakaiba-iba, gawing mas tiyak ang prompt mo.

## Pag-edit ng mga larawan

`gpt-image` Kayang **mag-edit** ng mga umiiral na larawan ang mga modelo: ibigay ang larawan, isang opsyonal na **mask** (na nagmamarka sa bahaging babaguhin), at prompt na naglalarawan sa pagbabago. Gaya ng generation, ibinabalik ang mga edit bilang base64. Dapat PNG na mas maliit sa 4 MB ang mask, kapareho ng sukat ng input image, at may mga transparent na pixel sa bahaging babaguhin.

Patakbuhin ang halimbawang ito mula sa direktoryo ng aralin para gamitin ang larawan ng lounge at katugmang mask sa `images/`. Pareho ang client at deployment na ginagamit nito sa halimbawa ng generation. Gamitin ang `images.edit`, hindi ang hindi na sinusuportahang operasyon ng DALL-E `images.create_variation` .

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
  <img src="../../../translated_images/tl/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/tl/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/tl/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Pagtatakda ng mga hangganan gamit ang mga metaprompt

Kapag kaya mo nang bumuo ng mga larawan, kailangan mo ng mga pananggalang para hindi makagawa ang app mo ng hindi ligtas o hindi akma sa brand na nilalaman. Ang **metaprompt** ay tekstong idinadagdag bago ang prompt ng user upang limitahan ang output ng modelo.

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

Bubuuin na ngayon ang bawat larawan alinsunod sa mga hangganang itinakda ng metaprompt. Isama ito sa mga filter ng nilalamang nakapaloob sa Microsoft Foundry para sa mas malawak na depensa.

## Takdang-aralin—bigyang-kakayahan natin ang mga estudyante

Kailangan ng mga estudyante ng Edu4All ng mga larawan para sa kanilang mga pagtatasa. Bumuo ng app na lumilikha ng mga larawan ng **mga monumento** (ikaw ang bahalang pumili kung aling mga monumento) na inilalagay sa iba-iba at malikhaing konteksto—halimbawa, isang tanyag na landmark sa dapithapon habang pinagmamasdan ito ng isang bata.

Subukan mo muna, pagkatapos ay ihambing ang resulta sa mga reference solution:

- **Python (Azure) solution:** Ihambing ang ginawa mo sa [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) app:** Tingnan ang buong halimbawa ng generation sa [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) app:** Tingnan ang halimbawa para sa direktang OpenAI sa [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) app:** Tingnan ang [proyekto sa image-generation](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **..NET (Azure) notebook:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) ay gumagamit pa rin ng mas lumang SDK path. Kailangan pang patunayan ang Flare request contract at runtime nito; gamitin ang halimbawa ng Python o TypeScript v1 para sa paglipat na ito.

Para sa may gabay na pagsasanay, gawin ang mga notebook sa [folder ng Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` para sa Azure o `oai-assignment.ipynb` para sa OpenAI.

## Magaling!! Ipagpatuloy ang iyong pag-aaral

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon ng pag-aaral tungkol sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para patuloy na mapalawak ang kaalaman mo sa Generative AI!

Pumunta sa aralin 10 para magpatuloy sa pag-aaral.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->