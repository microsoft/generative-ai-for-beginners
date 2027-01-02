# பட உருவாக்கப் பயன்பாடுகளை உருவாக்குதல்

[![பட உருவாக்கப் பயன்பாடுகளை உருவாக்குதல்](../../../translated_images/ta/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM-கள் உரையை உருவாக்குவதைத் தாண்டியும் பலவற்றைச் செய்கின்றன. உரை விளக்கங்களிலிருந்து படங்களையும் உருவாக்கலாம். மருத்துவத் தொழில்நுட்பம், கட்டிடக்கலை, சுற்றுலா, விளையாட்டு மேம்பாடு, சந்தைப்படுத்தல் உள்ளிட்ட பல துறைகளில் படங்கள் பயனுள்ள ஊடகமாக உள்ளன. இந்தப் பாடத்தில், இன்றைய **GPT Image** மாதிரிகளைப் பார்த்து, பட உருவாக்கப் பயன்பாட்டை உருவாக்குவோம்.

## அறிமுகம்

பட உருவாக்கம் இயல்பான மொழியில் உள்ள ஒரு அறிவுறுத்தலைப் படமாக மாற்றுகிறது. இந்தப் பாடத்தில், OpenAI-இன் **`gpt-image`** மாதிரிக் குடும்பத்துடன் பணிபுரிவோம். இவை தற்போது **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** மற்றும் OpenAI தளத்தில் கிடைக்கும் பட மாதிரிகளின் தலைமுறை. இம்மாதிரிகள் பழைய DALL·E மாதிரிகளுக்குப் பதிலாக வந்துள்ளன (DALL·E 2/மற்றும் 3 ஆகியவை மரபுவழி மாதிரிகள்).

இந்தப் பாடம் முழுவதும், கற்பனையான **Edu4All**, என்ற கற்றல் கருவிகளை உருவாக்கும் புதிய நிறுவனத்தைப் பயன்படுத்துவோம். பணிகள் மற்றும் படிப்புப் பொருட்களுக்கான விளக்கப்படங்களை உருவாக்க அக்குழு விரும்புகிறது.

## கற்றல் இலக்குகள்

இந்தப் பாடத்தின் முடிவில் உங்களால் முடியும்:

- பட உருவாக்கம் என்றால் என்ன, அது எங்கு பயன்படுகிறது என்பதை விளக்குதல்.
- மாதிரிக் குடும்பத்தையும் `gpt-image` அது மரபுவழி DALL·E மாதிரிகளிலிருந்து எவ்வாறு வேறுபடுகிறது என்பதையும் புரிந்துகொள்ளுதல்.
- Python-இல் பட உருவாக்கப் பயன்பாட்டை உருவாக்குதல் (மற்றும் TypeScript-இல் / .NET-இல்).
- படங்களைத் திருத்தி, metaprompt-களைக் கொண்டு பாதுகாப்பு வரம்புகளைப் பயன்படுத்துதல்.

## பட உருவாக்கம் என்றால் என்ன?

பட உருவாக்க மாதிரிகள், உரை அறிவுறுத்தலிலிருந்து படங்களை உருவாக்குகின்றன. இன்றைய மாதிரிகளான `gpt-image` உரை மற்றும் படங்களுக்கு இடையிலான தொடர்பை பயிற்சியின்போது கற்றுக்கொள்கின்றன; பின்னர், அறிவுறுத்தல் கொடுக்கப்பட்டதும், அதற்குப் பொருந்தும் படமாக சீரற்ற இரைச்சலைப் படிப்படியாக “இரைச்சல் நீக்கி” உருவாக்க, மின்மாற்றி + பரவல் நுட்பங்களைப் பயன்படுத்துகின்றன.

பட மாதிரிகளின் நன்கு அறியப்பட்ட இரண்டு குடும்பங்கள்:

- **`gpt-image` (OpenAI)** - இந்தப் பாடத்தில் பயன்படுத்தப்படும் தற்போதைய தலைமுறை. இது உரையிலிருந்து பட உருவாக்கத்தையும் படத் திருத்தத்தையும் ஆதரிக்கிறது (முகமூடியைப் பயன்படுத்திய படப்பகுதி நிரப்புதல்).
- **Midjourney** - தனக்கெனச் சேவையும் Discord-ஐ அடிப்படையாகக் கொண்ட செயல்முறையும் கொண்ட பிரபலமான மூன்றாம் தரப்பு மாதிரி.

> OpenAI-இன் பழைய பட மாதிரிகளான **DALL·E 2** மற்றும் **DALL·E 3** ஆகியவை மரபுவழி மாதிரிகள். புதிய பயன்பாட்டுப் பதிப்புகளுக்கு DALL·E 3 இனி கிடைக்காது; மேலும் `create_variation` போன்ற அம்சங்கள் DALL·E 2-இல் மட்டுமே இருந்தன. புதிய பயன்பாடுகளுக்கு `gpt-image` மாதிரிகளைப் பயன்படுத்துங்கள்.

### எந்த `gpt-image` மாதிரியைப் பயன்படுத்த வேண்டும்?

**வாழ்நாள் சுழற்சி மறுஆய்வு, 11 டிசம்பர் 2026:** கீழே விவரிக்கப்பட்டுள்ள உருவாக்கம் மற்றும் திருத்தக் கோரிக்கை வடிவங்களுடன், Python மற்றும் TypeScript மாதிரிகள் இப்போது **`gpt-image-2.5-flare`**, ஐப் பயன்படுத்துகின்றன. Flare விரைவான, அன்றாடப் பயன்பாட்டுக்கான படத் தேர்வாகும்; அதிகச் செலவுள்ள அதிகபட்ச அமைப்புக்குப் பதிலாக நடுத்தரத் தரத்தைப் பயன்படுத்துகிறோம். இந்த இடமாற்றம் நேரடி OpenAI-இன் `gpt-image-2` நிறுத்தத்தைத் தவிர்க்கிறது; ஆனால் 11 ஜூன் 2027 வரை நிறுத்தப்படாது என்பதற்கு **உத்தரவாதம் அளிக்காது**. Azure மற்றும் நேரடி OpenAI ஆகியவற்றின் அட்டவணைகள் வேறுபடுகின்றன.

| மாதிரி | குறிப்புகள் |
| --- | --- |
| **`gpt-image-2.5-flare`** | புதிய மாதிரி தேர்வு. Azure-இன் பொதுவான அட்டவணையில் பதிப்பு `2026-09-09`பொதுப் பயன்பாட்டுக்கு வந்ததாகவும், 9 செப்டம்பர் 2027 அன்று ஓய்வுபெறுவதாகவும் குறிப்பிடப்பட்டுள்ளது; அதன் Images API குறிப்பில் snapshot `2026-09-08`எனக் குறிப்பிடப்பட்டுள்ளது. அந்தத் தேதிகளை ஒன்றுக்கொன்று மாற்றிப் பயன்படுத்தாமல், சரியான deployment பதிப்பையும் SKU-வையும் சரிபார்க்கவும். நேரடி OpenAI, சரிபார்க்கப்பட்ட அட்டவணையில் அறிவிக்கப்பட்ட நிறுத்தத் தேதி இல்லாத snapshot `gpt-image-2.5-flare-2026-09-08`ஐப் பயன்படுத்துகிறது; இதை ஆறு மாத உத்தரவாதமாகக் கருதக்கூடாது. |
| `gpt-image-2` | முந்தைய மாதிரி தேர்வு. Azure பதிப்பு `2026-04-21` 21 அக்டோபர் 2027 அன்று ஓய்வுபெறுகிறது. நேரடி OpenAI இதன் பயன்பாட்டை நிறுத்தி, 10 பிப்ரவரி 2027 அன்று சேவையையும் முடிக்கிறது. |
| `gpt-image-2.5-sunburst` | அட்டவணையில் உள்ள மற்றொரு Azure பொதுப் பயன்பாட்டுத் தேர்வு. இந்தப் பயிற்சிக்கு இது தேவையில்லை; மாறுவதற்கு முன் இதன் செலவையும் தரத்தையும் மதிப்பிடுங்கள். |
| `gpt-image-1.5` | Azure-இன் 16 ஜூன் 2027 ஓய்வுத் தேதி, காலக்கெடுவைக் கடந்த ஐந்து நாட்கள் மட்டுமே வழங்குகிறது; நிறுத்தப்படாது என்பதற்கான உத்தரவாதம் அல்ல. நேரடி OpenAI இதன் சேவையை 1 டிசம்பர் 2026 அன்று நிறுத்தியது. |
| `gpt-image-1-mini` | Azure இதன் சேவையை 7 ஏப்ரல் 2027 அன்று நிறுத்துகிறது; நேரடி OpenAI 1 டிசம்பர் 2026 அன்று இதன் சேவையை நிறுத்தியது. இந்தக் காலவரம்புக்கு மாற்றாக இது பொருந்தாது. |
| `gpt-image-1` | Azure முன்னோட்டச் சலுகை 28 அக்டோபர் 2026 அன்று ஓய்வுபெற்றது. இதை deploy செய்ய வேண்டாம். |

Azure, Flare-ஐ v1 [உருவாக்க endpoint-இல்](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) மற்றும் [திருத்த endpoint-இல்](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst)ஆவணப்படுத்துகிறது. இரண்டும் `1024x1024`, `quality="medium"` மற்றும் `output_format="png"` ஐ ஏற்றுக்கொண்டு, base64 படத் தரவைத் திருப்பி அளிக்கின்றன. மரபுவழி `response_format` அளவுருவை அனுப்ப வேண்டாம். நேரடி OpenAI snapshot-இல் உருவாக்கம், திருத்தம் மற்றும் படப்பகுதி நிரப்புதல் இருப்பதை [OpenAI மாதிரி அட்டை](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) உறுதிப்படுத்துகிறது.

வளங்களை வழங்குவதற்கு முன், புதிய வாடிக்கையாளர்களுக்கான நிறுத்தத் தேதிகள், பிராந்தியக் கிடைப்புத்தன்மை மற்றும் செலவு ஆகியவற்றை உள்ளடக்கிய [வழங்குநர் வாழ்நாள் சுழற்சி மறுஆய்வை](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)முடிக்கவும். API வடிவங்கள் ஆவணங்கள் மற்றும் ஆஃப்லைன் சோதனைகளுடன் சரிபார்க்கப்பட்டன; நேரடி பட deployment மூலம் அல்ல.

**இந்த மறுஆய்வுக் காலத்திற்கு நேரடி ஆய்வகப் பயிற்சி தடைசெய்யப்பட்டுள்ளது.** சரிபார்க்கப்பட்ட சோதனை வளத்தின் பிராந்தியப் பட்டியலில் Flare பதிவு
கிடைக்கவில்லை; எந்தப் பட மாதிரியும்
deploy செய்யப்படவில்லை. நேரடி OpenAI-இன் படக் கொள்கை, மூன்று மாதங்களுக்கான குறைந்தபட்ச ஓய்வு அறிவிப்பையே வழங்குகிறது; ஆறு மாதங்களை அல்ல. கீழே உள்ள வழிமுறைகள், தனியாக அங்கீகரிக்கப்பட்ட deployment-இல் உருவாக்கம் மற்றும்
திருத்தப் பயிற்சியைத் தொடர உதவுகின்றன. போலி PNG பைட்டுகளோ Foundry Local உரை உருவாக்கமோ இந்தப் பட ஆய்வகத்தைச் சரிபார்க்காது.
பயிற்சியைத் தொடர உதவுகின்றன. போலி PNG பைட்டுகளோ Foundry Local உரை உருவாக்கமோ இந்தப் பட ஆய்வகத்தைச் சரிபார்க்காது.
பயிற்சியைத் தொடர உதவுகின்றன. போலி PNG பைட்டுகளோ Foundry Local உரை உருவாக்கமோ இந்தப் பட ஆய்வகத்தைச் சரிபார்க்காது.

> **முக்கியம்:** `gpt-image` மாதிரிகள், உருவாக்கப்பட்ட படத்தை **base64** (`b64_json`)வடிவில் திருப்பி அளிக்கின்றன; URL ஆக அல்ல. உங்கள் குறியீடு base64 சரத்தை பைட்டுகளாக decode செய்து சேமிக்கிறது — பதிவிறக்குவதற்கு பட URL எதுவும் இல்லை.

## அமைவு

மாதிரிகளைப் பின்வருவனவற்றில் இயக்கலாம்: **Microsoft Foundry-இல் உள்ள Azure OpenAI** (க்கான `aoai-*` மாதிரிகள்) அல்லது **OpenAI தளம்** (க்கான `oai-*` மாதிரிகள்).

### 1. ஒரு மாதிரியை உருவாக்கி deploy செய்யுங்கள்

Azure-க்கு, மேலே உள்ள சரியான பதிப்பு, பிராந்தியம் மற்றும் வாழ்நாள் சுழற்சியைச் சரிபார்த்த பிறகு `gpt-image-2.5-flare` deployment-ஐத் தேர்ந்தெடுக்கவும். இணக்கமான வளம் ஏற்கெனவே இல்லையெனில், [வளத்தை உருவாக்குவதற்கான வழிகாட்டியைப்](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) பயன்படுத்தவும். நேரடி OpenAI-க்கு, அணுகல் இருப்பதை உறுதிப்படுத்தவும் `gpt-image-2.5-flare-2026-09-08`. படக் கோரிக்கைகளுக்குக் கட்டணம் விதிக்கப்படும்; நேரடி OpenAI ஸ்கிரிப்ட் ஒரு உருவாக்கக் கோரிக்கையையும் ஒரு திருத்தக் கோரிக்கையையும் அனுப்புகிறது.

### 2. உங்கள் `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

மதிப்புகளைக் கண்டறிய, உங்கள் வளத்தின் **Deployments** பக்கத்தை [Foundry போர்ட்டலில்](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)திறக்கவும். பட deployment-ஐ, உரைக்காக மற்ற பாடங்களில் பயன்படுத்தப்படும் `AZURE_OPENAI_DEPLOYMENT`இலிருந்து தனியாக வைத்திருக்கவும். தனித்த Azure ஸ்கிரிப்ட்களும் TypeScript பயன்பாடும், படங்களை மட்டும் பயன்படுத்தும் பழைய அமைப்புகளுடன் இணக்கத்திற்காக, பழைய மாறியை மாற்று மதிப்பாக இன்னும் ஏற்கின்றன.

நேரடி OpenAI-க்கு, `OPENAI_API_KEY`ஐ அமைக்கவும். தேதி குறிப்பிடப்பட்ட Flare snapshot-ஐ ஸ்கிரிப்ட் இயல்புநிலையாகப் பயன்படுத்தும்; வேறொரு இணக்கமான, வாழ்நாள் சுழற்சி மதிப்பாய்வு செய்யப்பட்ட பட மாதிரியைத் திட்டமிட்டு தேர்ந்தெடுக்கும்போது மட்டுமே `OPENAI_IMAGE_MODEL` ஐ அமைக்கவும்.

### 3. நூலகங்களை நிறுவுங்கள்

ஒன்றை உருவாக்குங்கள் `requirements.txt`:

```text
python-dotenv
openai
pillow
```

பின்னர் மெய்நிகர் சூழலை உருவாக்கி செயல்படுத்தி, பின்வருவனவற்றை நிறுவுங்கள்:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## பயன்பாட்டை உருவாக்குதல்

ஐ உருவாக்கி `app.py` பின்வரும் குறியீட்டைப் பயன்படுத்துங்கள். இது ஒரு படத்தை உருவாக்கி PNG கோப்பாகச் சேமிக்கும்.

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

இதை `python app.py`பயன்படுத்தி இயக்குங்கள். PNG கோப்பு `images/`.

> என்ற இடத்தில் சேமிக்கப்படும் `images.generate` ஒவ்வொரு அழைப்பும் ஒரே அறிவுறுத்தலுக்கு வெவ்வேறு படத்தை உருவாக்கும் — பட மாதிரிகள் `temperature` அளவுருவை (ஏற்காது; அது உரை உருவாக்கத்திற்கான கட்டுப்பாடு)ஆகும். பல்வகைமை பெற, API-ஐ மீண்டும் அழைக்கவும்; பல்வகைமையைக் குறைக்க, அறிவுறுத்தலை மேலும் குறிப்பிட்டதாக எழுதவும்.

## படங்களைத் திருத்துதல்

`gpt-image` மாதிரிகள் ஏற்கெனவே உள்ள ஒரு படத்தை **திருத்த** முடியும்: படத்தையும் விருப்பமான **முகமூடியையும்** (கொடுக்க வேண்டும்; மாற்ற வேண்டிய பகுதியை அது குறிக்கும்); மேலும் மாற்றத்தை விவரிக்கும் அறிவுறுத்தலையும் வழங்க வேண்டும். உருவாக்கத்தைப் போலவே, திருத்தப்பட்ட படங்களும் base64 வடிவில் திருப்பி அளிக்கப்படும். முகமூடி 4 MB-க்கும் குறைவான PNG ஆகவும், உள்ளீட்டுப் படத்தின் அதே பரிமாணங்களைக் கொண்டதாகவும் இருக்க வேண்டும்; மாற்ற வேண்டிய பகுதிக்கு வெளிப்படையான பிக்சல்கள் பயன்படுத்தப்பட வேண்டும்.

இந்த எடுத்துக்காட்டை, பாடக் கோப்பகத்திலிருந்து இயக்கி, lounge படத்தையும் அதற்குப் பொருந்தும் முகமூடியையும் `images/`இல் பயன்படுத்துங்கள். இது உருவாக்க எடுத்துக்காட்டின் அதே client மற்றும் deployment-ஐப் பயன்படுத்துகிறது. ஓய்வுபெற்ற DALL-E `images.edit`செயல்பாட்டுக்குப் பதிலாக `images.create_variation` ஐப் பயன்படுத்துங்கள்.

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
  <img src="../../../translated_images/ta/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ta/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ta/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Metaprompt-களுடன் வரம்புகளை அமைத்தல்

படங்களை உருவாக்கத் தெரிந்ததும், பாதுகாப்பற்ற அல்லது பிராண்டுக்குப் பொருந்தாத உள்ளடக்கத்தை உங்கள் பயன்பாடு உருவாக்காமல் தடுக்கப் பாதுகாப்பு வரம்புகள் தேவை. ஒரு **metaprompt** என்பது, மாதிரியின் வெளியீட்டைக் கட்டுப்படுத்த பயனரின் அறிவுறுத்தலுக்கு முன் சேர்க்கப்படும் உரையாகும்.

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

இப்போது ஒவ்வொரு படமும் metaprompt அமைத்த வரம்புகளுக்குள் உருவாக்கப்படுகிறது. முழுமையான பாதுகாப்பிற்காக, இதை Microsoft Foundry-யில் உள்ளமைக்கப்பட்ட உள்ளடக்க வடிகட்டிகளுடன் இணைக்கவும்.

## பணி — மாணவர்களுக்கு உதவுவோம்

Edu4All மாணவர்களுக்கு மதிப்பீடுகளுக்கான படங்கள் தேவை. பின்வருவனவற்றின் படங்களை உருவாக்கும் ஒரு பயன்பாட்டை உருவாக்குங்கள்: **நினைவுச் சின்னங்கள்** (எந்த நினைவுச் சின்னங்கள் என்பதை நீங்களே தேர்ந்தெடுக்கலாம்) பல்வேறு ஆக்கபூர்வமான சூழல்களில் வைக்கப்பட்டவை — எடுத்துக்காட்டாக, பிரபலமான ஓர் அடையாளச் சின்னத்தைச் சூரிய அஸ்தமனத்தில், ஒரு குழந்தை பார்த்துக்கொண்டிருக்கும் காட்சி.

முதலில் நீங்களே முயற்சி செய்து, பின்னர் குறிப்புத் தீர்வுகளுடன் ஒப்பிடுங்கள்:

- **Python (Azure) தீர்வு:** உங்கள் வேலையை இதனுடன் ஒப்பிடுங்கள்: [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) பயன்பாடு:** முழுமையான உருவாக்க எடுத்துக்காட்டை இதில் பாருங்கள்: [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) பயன்பாடு:** நேரடி OpenAI எடுத்துக்காட்டை இதில் பாருங்கள்: [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) பயன்பாடு:** ஆராயுங்கள்: [பட உருவாக்கத் திட்டம்](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **..NET (Azure) குறிப்பேடு:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) இதில் பழைய SDK பாதை தொடர்ந்து உள்ளது. இதன் Flare கோரிக்கை ஒப்பந்தமும் இயக்கநேரமும் இன்னும் சரிபார்க்கப்பட வேண்டும்; இந்த இடமாற்றத்துக்கு Python அல்லது TypeScript v1 எடுத்துக்காட்டைப் பயன்படுத்துங்கள்.

வழிகாட்டப்பட்ட பயிற்சிக்கு, [Python கோப்புறையில் உள்ள](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Azure-க்கான குறிப்பேடுகளை `oai-assignment.ipynb` அல்லது OpenAI-க்கான குறிப்பேடுகளைப் பயன்படுத்துங்கள்.

## மிகச் சிறப்பாகச் செய்தீர்கள்! உங்கள் கற்றலைத் தொடருங்கள்

இந்தப் பாடத்தை முடித்த பிறகு, எங்கள் [உருவாக்கநிலை AI கற்றல் தொகுப்பைப்](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) பார்த்து, உருவாக்கநிலை AI பற்றிய உங்கள் அறிவை மேலும் வளர்த்துக்கொள்ளுங்கள்!!

தொடர்ந்து கற்க, பாடம் 10-க்குச் செல்லுங்கள்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->