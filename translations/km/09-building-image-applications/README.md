# ការសាងសង់កម្មវិធីបង្កើតរូបភាព

[![Building Image Generation Applications](../../../translated_images/km/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

មានច្រើនជាងការបង្កើតអត្ថបទតែម្ដងសម្រាប់ LLMs។ អ្នកក៏អាចបង្កើតរូបភាពពីការពិពណ៌នាអត្ថបទបានផងដែរ។ រូបភាពជារបៀបមួយមានប្រយោជន៍ទូលំទូលាយនៅក្នុងវិស័យមេឌិច, ស្ថាបត្យកម្ម, ទេសចរណ៍, ការអភិវឌ្ឍហ្គេម, ផ្សព្វផ្សាយ និងផ្សេងៗទៀត។ នៅក្នុងមេរៀននេះ យើងសំភារៈទៅលើម៉ូដែល **GPT Image** សព្វថ្ងៃ និងសាងសង់កម្មវិធីបង្កើតរូបភាព។

## សេចក្តីផ្តើម

ការបង្កើតរូបភាពអនុញ្ញាតឲ្យអ្នកបំលែងសំណើដោយភាសាធម្មតាទៅជារូបភាពមួយ។ នៅក្នុងមេរៀននេះ យើងប្រើម៉ូដែលគ្រួសារ **`gpt-image`** ពី OpenAI — ជាកំណើតសម័យបច្ចុប្បន្ននៃម៉ូដែលរូបភាពដែលអាចប្រើបានលើ **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** និងវេទិកា OpenAI។ ម៉ូដែលទាំងនេះជំនួសម៉ូដែល DALL·E ចាស់ៗ (DALL·E 2/3 គឺជារបស់ពន្លឺចាស់)។

ទាំងមូលមេរៀននេះ យើងប្រើចំណុចប្រទាក់ពីក្រុមហ៊ុនកំណត់រូបភាពប្រភេទមួយឈ្មោះ **Edu4All** ដែលបង្កើតឧបករណ៍រៀន។ ក្រុមការងារចង់បង្កើតរូបភាពឧទាហរណ៏សម្រាប់ភារកិច្ច និងសម្ភារៈសិក្សា។

## គោលដៅរៀន

នៅចុងបញ្ចប់មេរៀននេះ អ្នកនឹងអាច៖

- សេចក្តីពិពណ៌នាថា ការបង្កើតរូបភាពគឺជាអ្វី និងពេលណាដែលវាមានប្រយោជន៍។
- យល់អំពីគ្រួសារម៉ូដែល `gpt-image` និងភាពខុសគ្នារវាងវានិងម៉ូដែល DALL·E ចាស់ៗ។
- សាងសង់កម្មវិធីបង្កើតរូបភាពក្នុងភាសា Python (និង TypeScript / .NET)។
- កែលម្អរូបភាព និងអនុវត្តការការពារសុវត្ថិភាពជាមួយ metaprompts។

## តើការបង្កើតរូបភាពជាអ្វី?

ម៉ូដែលបង្កើតរូបភាពបង្កើតរូបពីសំណើអត្ថបទមួយ។ ម៉ូដែលសម័យទំនើបដូចជា `gpt-image` ត្រូវបានបង្កើតដោយបច្ចេកទេស transformer + diffusion: ម៉ូដែលរៀនទំនាក់ទំនងរវាងអត្ថបទនិងរូបភាពនៅពេលបង្រៀន បន្ទាប់មក នៅពេលបានសំណើ វាគឺធ្វើការលុបសំលេងខ្នែងឆាប់ៗទៅជារូបភាពដែលស្របនឹងការពិពណ៌នា។

គ្រួសារម៉ូដែលរូបភាពពីរដែលមានឈ្មោះល្បីគឺ៖

- **`gpt-image` (OpenAI)** - កំណែបច្ចុប្បន្នក្នុងមេរៀននេះ។ វាគាំទ្រការបង្កើតរូបពីអត្ថបទ និងកែលម្អរូបភាព (inpainting ជាមួយម៉ាស់)។
- **Midjourney** - ម៉ូដែលមួយពេញនិយមពីភាគីទីបីដែលមានសេវាកម្មផ្ទាល់ខ្លួន និងដំណើរការពហុមេឌៀល Discord។

> ម៉ូដែលរូបភាព OpenAI ចាស់ៗ - **DALL·E 2** និង **DALL·E 3** - គឺជាផ្នែកមួយមុន។ DALL·E 3 មិនមានសម្រាប់ការដំឡើងថ្មីៗទៀតហើយ ហើយមុខងារដូចជា `create_variation` មាននៅក្នុង DALL·E 2 តែប៉ុណ្ណោះ។ ប្រើម៉ូដែល `gpt-image` សម្រាប់កម្មវិធីថ្មីៗ។

### តើត្រូវប្រើម៉ូដែល `gpt-image` ណាដែលខ្ញុំគួរតែប្រើ?

**ការពិនិត្យឡើងវិញអំពីវដ្តជីវិត ថ្ងៃទី ១១ ខែធ្នូ ឆ្នាំ ២០២៦:** ឥឡូវនេះ គំរូ Python និង TypeScript ប្រើ **`gpt-image-2.5-flare`**, ជាមួយទម្រង់សំណើសម្រាប់ការបង្កើត និងកែសម្រួលដែលបានពិពណ៌នាខាងក្រោម។ Flare គឺជាជម្រើសរូបភាពប្រចាំថ្ងៃដែលមានល្បឿនលឿន។ យើងប្រើគុណភាពមធ្យម ជំនួសឱ្យការកំណត់គុណភាពអតិបរមាដែលមានតម្លៃថ្លៃជាង។ ការផ្លាស់ប្តូរនេះលុបបំបាត់ការពឹងផ្អែកលើ OpenAI ដោយផ្ទាល់ `gpt-image-2` ការបិទដំណើរការ ប៉ុន្តែវា **មិនធានាថានឹងគ្មានការប្រកាសលែងគាំទ្ររហូតដល់ថ្ងៃទី ១១ ខែមិថុនា ឆ្នាំ ២០២៧**. Azure និង OpenAI ដោយផ្ទាល់មានកាលវិភាគខុសគ្នា។

| ម៉ូដែល | កំណត់ចំណាំ |
| --- | --- |
| **`gpt-image-2.5-flare`** | ជម្រើសគំរូថ្មី។ កាលវិភាគទូទៅរបស់ Azure រាយបញ្ជីកំណែ `2026-09-09`ដែលមានស្ថានភាព GA និងកាលបរិច្ឆេទបញ្ចប់ការប្រើប្រាស់នៅថ្ងៃទី 9 ខែកញ្ញា ឆ្នាំ 2027; ឯកសារយោង Images API របស់វារាយបញ្ជី snapshot `2026-09-08`។ សូមពិនិត្យកំណែ និង SKU សម្រាប់ការដាក់ឱ្យប្រើប្រាស់ជាក់លាក់ ជាជាងចាត់ទុកកាលបរិច្ឆេទទាំងនោះថាដូចគ្នា។ Direct OpenAI ប្រើ snapshot `gpt-image-2.5-flare-2026-09-08`ដោយមិនមានការប្រកាសបិទការប្រើប្រាស់ក្នុងកាលវិភាគដែលបានពិនិត្យនោះទេ; នេះមិនមែនជាការធានារយៈពេលប្រាំមួយខែទេ។ |
| `gpt-image-2` | ជម្រើសគំរូមុន។ កំណែ Azure `2026-04-21` នឹងបញ្ចប់ការប្រើប្រាស់នៅថ្ងៃទី 21 ខែតុលា ឆ្នាំ 2027។ Direct OpenAI បានដាក់វាជាកំណែដែលឈប់ប្រើ ហើយនឹងបិទវានៅថ្ងៃទី 10 ខែកុម្ភៈ ឆ្នាំ 2027។ |
| `gpt-image-2.5-sunburst` | ជម្រើស Azure GA មួយទៀតក្នុងកាលវិភាគ។ មិនចាំបាច់សម្រាប់លំហាត់នេះទេ; សូមវាយតម្លៃថ្លៃដើម និងគុណភាពរបស់វាមុនពេលប្តូរ។ |
| `gpt-image-1.5` | ការបញ្ចប់ការប្រើប្រាស់នៅ Azure នៅថ្ងៃទី 16 ខែមិថុនា ឆ្នាំ 2027 ទុកពេលលើសពីកាលកំណត់ត្រឹមតែប្រាំថ្ងៃប៉ុណ្ណោះ មិនមែនជាការធានាថានឹងមិនត្រូវដាក់ជាកំណែឈប់ប្រើទេ។ Direct OpenAI បានបិទវានៅថ្ងៃទី 1 ខែធ្នូ ឆ្នាំ 2026។ |
| `gpt-image-1-mini` | Azure នឹងបញ្ចប់ការប្រើប្រាស់នៅថ្ងៃទី 7 ខែមេសា ឆ្នាំ 2027; Direct OpenAI បានបិទវានៅថ្ងៃទី 1 ខែធ្នូ ឆ្នាំ 2026។ មិនមែនជាជម្រើសជំនួសសម្រាប់រយៈពេលនេះទេ។ |
| `gpt-image-1` | ការផ្តល់ជូន Azure ជាកំណែសាកល្បងត្រូវបានបញ្ចប់នៅថ្ងៃទី 28 ខែតុលា ឆ្នាំ 2026។ កុំដាក់ឱ្យប្រើប្រាស់វា។ |

Azure រៀបរាប់អំពី Flare នៅលើ v1 [ចំណុចបញ្ចប់សម្រាប់បង្កើត](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) និង [ចំណុចបញ្ចប់សម្រាប់កែសម្រួល](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst)។ ទាំងពីរទទួលយក `1024x1024`, `quality="medium"` និង `output_format="png"` ហើយត្រឡប់ទិន្នន័យរូបភាព base64។ កុំផ្ញើប៉ារ៉ាម៉ែត្រ legacy `response_format` ។ [កាតម៉ូដែល OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) បញ្ជាក់ពីការបង្កើត ការកែសម្រួល និងការលាបបំពេញរូបភាពសម្រាប់ snapshot OpenAI ដោយផ្ទាល់។

មុនពេលផ្តល់ធនធាន សូមបញ្ចប់ [ការពិនិត្យឡើងវិញអំពីវដ្តជីវិតរបស់អ្នកផ្តល់សេវា](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)រួមទាំងកាលបរិច្ឆេទលែងគាំទ្រសម្រាប់អតិថិជនថ្មី ភាពអាចប្រើបានក្នុងតំបន់ និងតម្លៃ។ ទម្រង់ API ត្រូវបានពិនិត្យផ្ទៀងផ្ទាត់ជាមួយឯកសារ និងការធ្វើតេស្តក្រៅបណ្តាញ មិនមែនតាមរយៈការដាក់ពង្រាយរូបភាពផ្ទាល់ទេ។

**មន្ទីរពិសោធន៍ផ្ទាល់នៅតែត្រូវបានរារាំងក្នុងអំឡុងពេលពិនិត្យឡើងវិញនេះ.** មិនមានធាតុ Flare ត្រូវបាន
រកឃើញនៅក្នុងកាតាឡុកតាមតំបន់របស់ធនធានសាកល្បងដែលបានពិនិត្យទេ ហើយក៏មិនមានម៉ូដែលរូបភាពណាមួយត្រូវបាន
ដាក់ឱ្យប្រើប្រាស់ដែរ។ គោលការណ៍រូបភាពរបស់ OpenAI ផ្ទាល់កំណត់ការជូនដំណឹងអប្បបរមាបីខែមុនពេលបញ្ឈប់ការគាំទ្រ
មិនមែនប្រាំមួយខែទេ។ សេចក្តីណែនាំខាងក្រោមរក្សាលំហាត់បង្កើត និង
កែសម្រួល សម្រាប់ការដាក់ឱ្យប្រើប្រាស់ដាច់ដោយឡែកដែលបានអនុម័ត។ ទាំងទិន្នន័យ PNG សាកល្បង
និងការបង្កើតអត្ថបទដោយ Foundry Local មិនអាចផ្ទៀងផ្ទាត់មន្ទីរពិសោធន៍រូបភាពនេះបានទេ។

> **សំខាន់ៈ** ម៉ូដែល `gpt-image` បញ្ចេញរូបភាពដែលបានបង្កើតជាទ្រង់ទ្រាយ **base64** (`b64_json`), មិនមែនជា URL ទេ។ កូដរបស់អ្នក decode សាច់អក្សរ base64 ទៅជាអុក្តេតហើយរក្សាទុក - គ្មាន URL រូបភាពសម្រាប់ទាញយក។

## ការតំឡើង

អ្នកអាចរំកិលគំរូទាំងនេះនៅលើ **Azure OpenAI ក្នុង Microsoft Foundry** (គំរូ `aoai-*`) ឬវេទិកា **OpenAI** (គំរូ `oai-*`)។

### 1. បង្កើតនិងដំឡើងម៉ូដែល

សម្រាប់ Azure សូមជ្រើសរើស `gpt-image-2.5-flare` ការដាក់ឱ្យប្រើប្រាស់ បន្ទាប់ពីពិនិត្យមើលកំណែ តំបន់ និងវដ្តជីវិតជាក់លាក់ខាងលើ។ សូមប្រើ [ការណែនាំអំពីការបង្កើតធនធាន](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ប្រសិនបើអ្នកមិនទាន់មានធនធានដែលត្រូវគ្នាទេ។ សម្រាប់ OpenAI ដោយផ្ទាល់ សូមបញ្ជាក់ថាអ្នកមានសិទ្ធិចូលប្រើ `gpt-image-2.5-flare-2026-09-08`. សំណើរូបភាពនឹងត្រូវគិតថ្លៃ; ស្គ្រីប OpenAI ដោយផ្ទាល់ធ្វើសំណើបង្កើតមួយដង និងសំណើកែសម្រួលមួយដង។

### 2. កំណត់ `.env` របស់អ្នក

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

ស្វែងរកតម្លៃទាំងនេះនៅលើ **ការដាក់ពង្រាយ** ទំព័រនៃធនធានរបស់អ្នកនៅក្នុង [វិបផតថល Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). រក្សាការដាក់ពង្រាយរូបភាពឱ្យដាច់ដោយឡែកពី `AZURE_OPENAI_DEPLOYMENT`, ដែលមេរៀនផ្សេងទៀតប្រើសម្រាប់អត្ថបទ។ ស្គ្រីប Azure ដាច់ដោយឡែក និងកម្មវិធី TypeScript នៅតែទទួលយកអថេរចាស់ជាជម្រើសបម្រុងសម្រាប់ការដំឡើងដែលប្រើតែរូបភាពដែលមានស្រាប់។

សម្រាប់ការប្រើ OpenAI ដោយផ្ទាល់ សូមកំណត់ `OPENAI_API_KEY`។ ស្គ្រីបកំណត់លំនាំដើមទៅកាន់ snapshot របស់ Flare ដែលមានកាលបរិច្ឆេទ; សូមកំណត់ `OPENAI_IMAGE_MODEL` តែនៅពេលដែលមានបំណងជ្រើសរើសម៉ូដែលរូបភាពផ្សេងទៀតដែលត្រូវគ្នា និងបានពិនិត្យវដ្តជីវិតប៉ុណ្ណោះ។

### 3. តំឡើងបណ្ណាល័យ

បង្កើតឯកសារ `requirements.txt`៖

```text
python-dotenv
openai
pillow
```

បន្ទាប់មកបង្កើតនិងដំណើរការបរិយាកាសវើឌួឡ៍ ហើយតំឡើង៖

```bash
python3 -m venv venv
source venv/bin/activate        # វីនโดوز៖ venv\Scripts\activate
pip install -r requirements.txt
```

## សង់កម្មវិធី

បង្កើតឯកសារ `app.py` ជាមួយកូដខាងក្រោម។ វាបង្កើតរូបភាពមួយ ហើយរក្សាទុកជាទ្រង់ទ្រាយ PNG។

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

បើកវាដោយ `python app.py`។ អ្នកនឹងទទួលបានអ្នករក្សាទុក PNG នៅក្នុង `images/`។

> ការហៅមួយទៅ `images.generate` នឹងបង្កើតរូបភាពខុសៗគ្នាក្នុងនាមសំណើដដដែល — ម៉ូដែលរូបភាពមិនបានបង្ហាញប៉ារ៉ាម៉ែត្រ `temperature` (ដែលជាការគ្រប់គ្រងបង្កើតអត្ថបទ)។ ដើម្បីទទួលបានភាពខុសគ្នា ចោលហៅ API ម្តងទៀត; ដើម្បីកាត់បន្ថយភាពខុសគ្នា ធ្វើអោយសំណើររបស់អ្នកច្បាស់លាស់ជាងមុន។

## កែលម្អរូបភាព

`gpt-image` ម៉ូដែលអាច **កែសម្រួល** រូបភាពដែលមានស្រាប់៖ ផ្តល់រូបភាព និងជាជម្រើស **របាំង** (ដែលសម្គាល់តំបន់ដែលត្រូវផ្លាស់ប្តូរ)និងសេចក្តីណែនាំដែលពិពណ៌នាអំពីការផ្លាស់ប្តូរ។ ដូចការបង្កើតរូបភាពដែរ ការកែសម្រួលត្រូវបានត្រឡប់ជាទម្រង់ base64។ របាំងត្រូវតែជាឯកសារ PNG ដែលមានទំហំតូចជាង 4 MB មានវិមាត្រដូចគ្នានឹងរូបភាពបញ្ចូល ហើយប្រើភីកសែលថ្លាសម្រាប់តំបន់ដែលត្រូវផ្លាស់ប្តូរ។

ដំណើរការឧទាហរណ៍នេះពីថតមេរៀន ដើម្បីប្រើរូបភាពបន្ទប់ទទួលភ្ញៀវ និងម៉ាស់ដែលត្រូវគ្នានៅក្នុង `images/`។ វាប្រើ client និង deployment ដូចគ្នានឹងឧទាហរណ៍បង្កើតរូបភាព។ ប្រើ `images.edit`, មិនមែន DALL-E ដែលលែងប្រើទៀតទេ `images.create_variation` ប្រតិបត្តិការ។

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
  <img src="../../../translated_images/km/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/km/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/km/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## កំណត់ដែនកំណត់ជាមួយ metaprompts

ពេលដែលអ្នកអាចបង្កើតរូបភាពបាន អ្នកត្រូវការសុវត្ថិភាពដើម្បីរក្សាឲ្យកម្មវិធីរបស់អ្នកមិនបញ្ចេញមាតិកាដែលគ្មានសុវត្ថិភាព ឬមិនសមរម្យ។ **metaprompt** គឺជាអត្ថបទដែលអ្នកបន្ថែមនៅចំពោះមុខសំណើររបស់ប្រើប្រាស់ ដើម្បីកំណត់ការចេញដំណើរការរបស់ម៉ូដែល។

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# ផ្ញើ `prompt` ទៅ client.images.generate(...)
```

រាល់រូបភាពឥឡូវនេះត្រូវបានបង្កើតក្នុងដែនកំណត់ដែលបានកំណត់ដោយ metaprompt។ ប្រមូលផ្ដុំវាជាមួយនឹងកម្មវិធីចម្រាញ់មាតិកាដែលបានបញ្ចូលចូល Microsoft Foundry សម្រាប់ការពារជាន់ខ្ពស់។

## ភារកិច្ច - អនុញ្ញាតឲ្យសិស្ស

សិស្ស Edu4All ត្រូវការរូបភាពសម្រាប់ការវាយតម្លៃរបស់ពួកគេ។ សាងសង់កម្មវិធីដែលបង្កើតរូបភាពពី **សំណាក់ទ្រី** (សំណាក់ទ្រីអ្វីនោះអ្នកកំណត់) ដែលមានទីតាំងនៅក្នុងបរិបទច្នៃប្រឌិតខុសៗគ្នា — ឧទាហរណ៍ ទីកន្លែងល្បីល្បាញនៅពេលលិចព្រះអាទិត្យក្មេងជាបុគ្គលម្នាក់កំពុងមើល។

សាកល្បងខ្លួនឯង រួចប្រៀបធៀបជាមួយដំណោះស្រាយយោង៖

- **Python (Azure) ដំណោះស្រាយ:** ប្រៀបធៀបការងាររបស់អ្នកជាមួយ [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) កម្មវិធី:** ស្វែងយល់ពីឧទាហរណ៍បង្កើតពេញលេញនៅក្នុង [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) កម្មវិធី:** មើលឧទាហរណ៍ OpenAI ផ្ទាល់នៅក្នុង [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) កម្មវិធី:** ស្វែងយល់អំពី [គម្រោងបង្កើតរូបភាព](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) សៀវភៅកត់ត្រា:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) នៅតែប្រើផ្លូវ SDK ចាស់ជាងនេះ។ កិច្ចសន្យាសំណើ Flare និងបរិស្ថានពេលដំណើរការរបស់វានៅតែត្រូវការការផ្ទៀងផ្ទាត់។ សម្រាប់ការផ្លាស់ប្តូរនេះ សូមប្រើឧទាហរណ៍ v1 របស់ Python ឬ TypeScript។

សម្រាប់ការអនុវត្តដោយមានការណែនាំ សូមអនុវត្តតាមសៀវភៅកត់ត្រានៅក្នុង [ថត Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` សម្រាប់ Azure ឬ `oai-assignment.ipynb` សម្រាប់ OpenAI។

## ធ្វើបានល្អ! សូមបន្តការរៀនរបស់អ្នក

បន្ទាប់ពីបញ្ចប់មេរៀននេះ សូមមើល [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) របស់យើងដើម្បីបន្តបង្កើនចំណេះដឹង Generative AI របស់អ្នក!

ទៅមេរៀនទី 10 ដើម្បីបន្តការសិក្សា។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->