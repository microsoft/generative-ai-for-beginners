# Kutengeneza Programu za Uzalishaji wa Picha

[![Kutengeneza Programu za Uzalishaji wa Picha](../../../translated_images/sw/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM zina uwezo zaidi ya kutengeneza maandishi. Pia unaweza kutengeneza picha kutokana na maelezo ya maandishi. Picha kama aina ya maudhui zina manufaa katika MedTech, usanifu majengo, utalii, utengenezaji wa michezo, uuzaji na maeneo mengine. Katika somo hili tunaangalia miundo ya sasa ya **GPT Image** na kujenga programu ya kutengeneza picha.

## Utangulizi

Uzalishaji wa picha hukuwezesha kubadilisha agizo la lugha ya kawaida kuwa picha. Katika somo hili tunatumia familia ya miundo ya **`gpt-image`** ya OpenAI — kizazi cha sasa cha miundo ya picha inayopatikana kwenye **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** na mfumo wa OpenAI. Miundo hii inachukua nafasi ya miundo ya zamani ya DALL·E (DALL·E 2/3 ni ya zamani).

Katika somo lote tunatumia kampuni changa ya kubuni inayoitwa **Edu4All**, inayotengeneza zana za kujifunzia. Timu inataka kutengeneza vielelezo vya kazi za shule na nyenzo za kujisomea.

## Malengo ya kujifunza

Mwisho wa somo hili utaweza:

- Kueleza uzalishaji wa picha ni nini na unafaa kutumika wapi.
- Kuelewa familia ya miundo ya `gpt-image` na jinsi inavyotofautiana na miundo ya zamani ya DALL·E.
- Kujenga programu ya kutengeneza picha kwa kutumia Python (na TypeScript / .NET).
- Kuhariri picha na kutumia vizuizi vya usalama kwa kutumia metaprompt.

## Uzalishaji wa picha ni nini?

Miundo ya uzalishaji wa picha hutengeneza picha kutokana na agizo la maandishi. Miundo ya kisasa kama vile `gpt-image` imejengwa kwa kutumia mbinu za transformer + diffusion: wakati wa mafunzo, modeli hujifunza uhusiano kati ya maandishi na picha; kisha, ikipewa agizo, huondoa kelele hatua kwa hatua kutoka kwenye kelele nasibu ili kutengeneza picha inayolingana na maelezo.

Familia mbili zinazojulikana za miundo ya picha ni:

- **`gpt-image` (OpenAI)** — kizazi cha sasa, kinachotumika katika somo hili. Kinaweza kutengeneza picha kutoka kwa maandishi na kuhariri picha (ujazaji wa sehemu zilizofutwa kwa kutumia barakoa).
- **Midjourney** — modeli maarufu ya kampuni nyingine yenye huduma na mtiririko wake wa kazi unaotumia Discord.

> Miundo ya zamani ya picha ya OpenAI — **DALL·E 2** na **DALL·E 3** — ni ya zamani. DALL·E 3 haipatikani tena kwa usambazaji mpya, na vipengele kama vile `create_variation` vilikuwepo kwenye DALL·E 2 pekee. Tumia miundo ya `gpt-image` kwa programu mpya.

### Ni `gpt-image` modeli gani ninayopaswa kutumia?

**Tathmini ya mzunguko wa maisha, 11 Desemba 2026:** Mifano ya Python na TypeScript sasa inatumia **`gpt-image-2.5-flare`**, pamoja na miundo ya maombi ya uzalishaji na uhariri iliyoelezwa hapa chini. Flare ndiyo chaguo la haraka na la matumizi ya kila siku kwa picha; tunatumia ubora wa wastani badala ya mipangilio ya kiwango cha juu ambayo ni ghali zaidi. Uhamishaji huu unaondoa kuzimwa kwa moja kwa moja kwa OpenAI `gpt-image-2` lakini **hauhakikishi kutokuwepo kwa kuondolewa kwa huduma kabla ya 11 Juni 2027**. Azure na OpenAI ya moja kwa moja zina ratiba tofauti.

| Modeli | Maelezo |
| --- | --- |
| **`gpt-image-2.5-flare`** | Chaguo jipya la mfano. Ratiba ya jumla ya Azure inaonyesha kuwa toleo `2026-09-09`, lililotolewa rasmi, litastaafishwa tarehe 9 Septemba 2027; rejeleo la Images API linaonyesha snapshot `2026-09-08`. Kagua toleo na SKU halisi ya deployment badala ya kuchukulia tarehe hizo kuwa sawa. OpenAI ya moja kwa moja hutumia snapshot `gpt-image-2.5-flare-2026-09-08`, ambayo haina tarehe iliyotangazwa ya kuzimwa katika ratiba iliyokaguliwa; hilo si hakikisho la miezi sita. |
| `gpt-image-2` | Chaguo la awali la mfano. Toleo la Azure `2026-04-21` litastaafishwa tarehe 21 Oktoba 2027. OpenAI ya moja kwa moja imeliondoa na italizima tarehe 10 Februari 2027. |
| `gpt-image-2.5-sunburst` | Chaguo jingine la Azure lililotolewa rasmi kwenye ratiba. Halihitajiki kwa zoezi hili; tathmini gharama na ubora wake kabla ya kulibadilisha. |
| `gpt-image-1.5` | Kustaafishwa kwa Azure tarehe 16 Juni 2027 ni siku tano tu baada ya tarehe ya mwisho, si hakikisho la kutokuondolewa kwa huduma. OpenAI ya moja kwa moja ililizima tarehe 1 Desemba 2026. |
| `gpt-image-1-mini` | Azure italistaafisha tarehe 7 Aprili 2027; OpenAI ya moja kwa moja ililizima tarehe 1 Desemba 2026. Si mbadala wa kipindi hiki. |
| `gpt-image-1` | Ofa ya majaribio ya Azure ilistaafishwa tarehe 28 Oktoba 2026. Usiisambaze. |

Azure inaeleza Flare kwenye sehemu ya mwisho ya uzalishaji ya v1 [mwisho wa uzalishaji](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) na [mwisho wa uhariri](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Zote mbili zinakubali `1024x1024`, `quality="medium"` na `output_format="png"` na kurejesha data ya picha ya base64. Usitume kigezo cha zamani cha `response_format` . Kadi ya modeli ya [OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) inathibitisha uzalishaji, uhariri na ujazaji wa sehemu zilizofutwa kwa snapshot ya OpenAI ya moja kwa moja.

Kabla ya kuandaa rasilimali, kamilisha [tathmini ya mzunguko wa maisha ya mtoa huduma](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), ikijumuisha tarehe za kuondolewa kwa huduma kwa wateja wapya, upatikanaji katika maeneo mbalimbali na gharama. Miundo ya API ilikaguliwa kwa kutumia nyaraka na majaribio ya nje ya mtandao, si deployment hai ya picha.

**Mazingira ya maabara ya moja kwa moja bado hayajaidhinishwa katika kipindi hiki cha ukaguzi.** Hakuna kipengee cha Flare kilicho
patikana kwenye katalogi ya maeneo ya rasilimali ya majaribio iliyokaguliwa, na hakuna modeli ya picha iliyokuwa
imesambazwa. Sera ya picha ya OpenAI ya moja kwa moja hutoa notisi ya chini kabisa ya miezi mitatu kabla ya kustaafisha huduma,
si miezi sita. Maelekezo yaliyo hapa chini yanahifadhi zoezi la uzalishaji na
uhariri kwa deployment iliyoidhinishwa kando; wala baiti za PNG za kuigiza
wala uzalishaji wa maandishi wa Foundry Local hauhakikishi maabara hii ya picha.

> **Muhimu:** `gpt-image` miundo ya **base64** (`b64_json`)hurejesha picha iliyotengenezwa kama data ya base64, wala si kama URL. Msimbo wako husimbua mfuatano wa base64 kuwa baiti na kuzihifadhi — hakuna URL ya picha ya kupakua.

## Usanidi

Unaweza kuendesha mifano kwa kutumia **Azure OpenAI katika Microsoft Foundry** (mifano ya `aoai-*` hapa) au **jukwaa la OpenAI** (mifano ya `oai-*` hapa).

### 1. Unda na usambaze modeli

Kwa Azure, chagua `gpt-image-2.5-flare` deployment baada ya kukagua toleo halisi, eneo na mzunguko wa maisha ulioelezwa hapo juu. Tumia mwongozo wa [kuunda rasilimali](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ikiwa bado huna rasilimali inayooana. Kwa OpenAI ya moja kwa moja, thibitisha kuwa una ruhusa ya kutumia `gpt-image-2.5-flare-2026-09-08`. Maombi ya picha yana gharama; hati ya OpenAI ya moja kwa moja hutuma ombi moja la uzalishaji na ombi moja la uhariri.

### 2. Sanidi yako `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Pata thamani hizi kwenye ukurasa wa **Deployments** wa rasilimali yako katika [tovuti ya Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Weka deployment ya picha kando na `AZURE_OPENAI_DEPLOYMENT`, ambayo masomo mengine hutumia kwa maandishi. Hati huru za Azure na programu ya TypeScript bado zinakubali kigezo cha zamani kama mbadala kwa usanidi uliopo unaotumia picha pekee.

Kwa OpenAI ya moja kwa moja, weka `OPENAI_API_KEY`. Hati hutumia snapshot ya Flare yenye tarehe maalum kwa chaguomsingi; weka `OPENAI_IMAGE_MODEL` tu unapochagua kwa makusudi modeli nyingine ya picha inayooana na ambayo mzunguko wake wa maisha umekaguliwa.

### 3. Sakinisha maktaba

Unda `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Kisha unda na uwashe mazingira pepe na usakinishe:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Jenga programu

Unda `app.py` kwa msimbo ufuatao. Hutengeneza picha na kuihifadhi kama PNG.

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

Iendeshe kwa `python app.py`. Utapata PNG iliyohifadhiwa kwenye `images/`.

> Kila mwito wa `images.generate` hutengeneza picha tofauti kwa agizo lilelile — miundo ya picha haitumii kigezo cha `temperature` parameter (ambacho ni kidhibiti cha uzalishaji wa maandishi). Ili kupata matokeo mbalimbali, iite API tena tu; ili kupunguza utofauti, fafanua agizo lako kwa undani zaidi.

## Kuhariri picha

`gpt-image` miundo ya **inaweza kuhariri** picha iliyopo: toa picha, barakoa ya hiari ya **sehemu** (inayoonyesha eneo la kubadilisha), na agizo linaloeleza mabadiliko. Kama ilivyo kwa uzalishaji, matokeo ya uhariri hurejeshwa kama base64. Barakoa lazima iwe PNG iliyo chini ya MB 4, iwe na vipimo sawa na picha ya ingizo, na itumie pikseli zenye uwazi kwa eneo linalopaswa kubadilishwa.

Endesha mfano huu kutoka kwenye saraka ya somo ili kutumia picha ya sebule na barakoa inayolingana iliyomo kwenye `images/`. Unatumia mteja na deployment sawa na mfano wa uzalishaji. Tumia `images.edit`, si operesheni ya zamani ya DALL-E ya `images.create_variation` .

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
  <img src="../../../translated_images/sw/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/sw/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/sw/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Kuweka mipaka kwa kutumia metaprompt

Baada ya kujifunza kutengeneza picha, unahitaji vizuizi vya usalama ili programu yako isitoe maudhui yasiyo salama au yasiyolingana na chapa yako. A **metaprompt** ni maandishi unayoweka kabla ya agizo la mtumiaji ili kuwekea mipaka matokeo ya modeli.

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

Kila picha sasa inatengenezwa ndani ya mipaka iliyowekwa na metaprompt. Changanya hili na vichujio vya maudhui vilivyojengewa ndani ya Microsoft Foundry kwa ulinzi wa tabaka nyingi.

## Kazi — tuwawezeshe wanafunzi

Wanafunzi wa Edu4All wanahitaji picha kwa ajili ya tathmini zao. Jenga programu inayotengeneza picha za **makaburi** (ni makaburi gani utakayoamua wewe) yaliyowekwa katika miktadha tofauti na bunifu — kwa mfano, alama maarufu ya kihistoria wakati wa machweo huku mtoto akiitazama.

Jaribu mwenyewe, kisha linganisha na suluhisho za marejeleo:

- **Python (Azure) suluhisho:** Linganisha kazi yako na [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) programu:** Chunguza mfano kamili wa uzalishaji katika [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) programu:** Tazama mfano wa OpenAI ya moja kwa moja katika [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) programu:** Chunguza [mradi wa kutengeneza picha](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) daftari:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) inahifadhi njia yake ya zamani ya SDK. Mkataba wake wa maombi ya Flare na mazingira ya utekelezaji bado yanahitaji kuthibitishwa; tumia mfano wa Python au TypeScript wa v1 kwa uhamishaji huu.

Kwa mazoezi yanayoongozwa, pitia madaftari yaliyomo kwenye [folda ya Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` kwa Azure au `oai-assignment.ipynb` kwa OpenAI.

## Hongera kwa kazi nzuri! Endelea kujifunza

Baada ya kukamilisha somo hili, angalia [mkusanyiko wetu wa kujifunza Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili kuendelea kukuza maarifa yako ya Generative AI!

Nenda kwenye somo la 10 ili uendelee kujifunza.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->