# प्रतिमा निर्माण अनुप्रयोग तयार करणे

[![प्रतिमा निर्माण अनुप्रयोग तयार करणे](../../../translated_images/mr/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM फक्त मजकूर निर्मितीसाठीच नाहीत. तुम्ही मजकूर वर्णनांमधून प्रतिमा देखील तयार करू शकता. प्रतिमा एक माध्यम म्हणून MedTech, वास्तुकला, पर्यटन, गेम विकास, विपणन आणि अधिकमध्ये उपयुक्त आहेत. या धड्यात आपण आजच्या **GPT Image** मॉडेल्सकडे पाहतो आणि एक प्रतिमा निर्मिती अ‍ॅप तयार करतो.

## परिचय

प्रतिमा निर्मिती तुम्हाला नैसर्गिक-भाषेच्या प्रॉम्प्टमधून चित्रात रूपांतर करण्याची परवानगी देते. या धड्यात आपण OpenAI च्या **`gpt-image`** कुटुंबाच्या मॉडेल्ससह काम करतो - जे सध्या **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** आणि OpenAI प्लॅटफॉर्मवर उपलब्ध आहेत. ही मॉडेल्स जुने DALL·E मॉडेल्स (DALL·E 2/3 हे वारसाहक्काचे आहेत) बदलतात.

संपूर्ण धड्यात आपण एक काल्पनिक स्टार्टअप, **Edu4All**, वापरतो, जे शिक्षण साधने तयार करते. टीम असाइन्मेंट्स आणि अध्ययन साहित्यांसाठी चित्रे तयार करू इच्छिते.

## शिकण्याचे उद्दिष्टे

या धड्याच्या शेवटी तुम्ही सक्षम असाल:

- प्रतिमा निर्मिती काय आहे आणि ते कुठे उपयुक्त आहे हे समजावून सांगणे.
- `gpt-image` मॉडेल कुटुंब आणि ते जुने DALL·E मॉडेल्सपासून कसे वेगळे आहे हे समजणे.
- Python (आणि TypeScript / .NET) मध्ये प्रतिमा निर्मिती अ‍ॅप तयार करणे.
- प्रतिमा संपादित करणे आणि मेटाप्रॉम्प्टसह सुरक्षा गार्डरेलबाबत माहिती.

## प्रतिमा निर्मिती म्हणजे काय?

प्रतिमा निर्मिती मॉडेल्स मजकूर प्रॉम्प्टमधून प्रतिमा तयार करतात. आधुनिक मॉडेल्स जसे की `gpt-image` ट्रान्सफॉर्मर + डिफ्यूजन तंत्रांचा वापर करून तयार होतात: मॉडेल प्रशिक्षणादरम्यान मजकूर आणि प्रतिमांमधील नाता शिकतो, नंतर प्रॉम्प्ट दिल्यावर, पुनरावृत्तीने यादृच्छिक आवाज "दूर" करून प्रतिमा तयार करतो जी वर्णनाशी जुळते.

प्रतिमा मॉडेल्सचे दोन परिचित कुटुंब आहेत:

- **`gpt-image` (OpenAI)** - सध्याचे उत्पादन, हा धडा यात वापरिला आहे. हे मजकूर-प्रतिमा निर्मिती आणि प्रतिमा संपादन (मास्कसह इनपेंटिंग) दोन्ही समर्थित करते.
- **Midjourney** - लोकप्रिय तृतीय-पक्ष मॉडेल, स्वतःची सेवा आणि Discord-आधारित कार्यपद्धतीसह.

> जुने OpenAI प्रतिमा मॉडेल्स - **DALL·E 2** आणि **DALL·E 3** - हे वारसाहक्काचे आहेत. DALL·E 3 नवीन डिप्लॉयमेंटसाठी उपलब्ध नाही, आणि `create_variation` सारख्या वैशिष्ट्ये फक्त DALL·E 2 मध्ये होती. नवीन अनुप्रयोगांसाठी `gpt-image` मॉडेल्स वापरा.

### कोणते `gpt-image` मॉडेल वापरावे?

**जीवनचक्र आढावा, ११ डिसेंबर २०२६:** Python आणि TypeScript नमुने आता वापरतात **`gpt-image-2.5-flare`**, खाली वर्णन केलेल्या जनरेशन आणि संपादन विनंती स्वरूपांसह. Flare हा दैनंदिन वापरासाठीचा जलद प्रतिमा पर्याय आहे; अधिक महागड्या कमाल सेटिंगऐवजी आम्ही मध्यम गुणवत्ता वापरतो. हे स्थलांतर थेट OpenAI `gpt-image-2` बंद होण्याची गरज दूर करते, पण ते **११ जून २०२७ पर्यंत अवमूल्यन होणार नाही याची हमी देत नाही**. Azure आणि थेट OpenAI यांची वेळापत्रके वेगवेगळी आहेत.

| मॉडेल | टिपा |
| --- | --- |
| **`gpt-image-2.5-flare`** | नवीन नमुना निवड. Azure च्या सर्वसाधारण वेळापत्रकात आवृत्ती नमूद आहे `2026-09-09`, GA, 9 सप्टेंबर 2027 रोजी निवृत्ती; त्याच्या Images API संदर्भात स्नॅपशॉट `2026-09-08`. त्या तारखांना परस्पर अदलाबदलयोग्य मानण्याऐवजी तैनातीची अचूक आवृत्ती आणि SKU तपासा. Direct OpenAI स्नॅपशॉट वापरते `gpt-image-2.5-flare-2026-09-08`, तपासलेल्या वेळापत्रकात बंद करण्याची कोणतीही घोषणा नाही; याचा अर्थ सहा महिन्यांची हमी नाही. |
| `gpt-image-2` | मागील नमुना निवड. Azure आवृत्ती `2026-04-21` 21 ऑक्टोबर 2027 रोजी निवृत्त होते. Direct OpenAI ने ते अप्रचलित घोषित केले आहे आणि 10 फेब्रुवारी 2027 रोजी बंद करेल. |
| `gpt-image-2.5-sunburst` | वेळापत्रकातील Azure चा आणखी एक GA पर्याय. या सरावासाठी आवश्यक नाही; बदल करण्यापूर्वी त्याची किंमत आणि गुणवत्ता तपासा. |
| `gpt-image-1.5` | Azure ची निवृत्तीची तारीख 16 जून 2027 ही अंतिम तारखेनंतर केवळ पाच दिवसांची मुदत देते; ही अप्रचलित न होण्याची हमी नाही. Direct OpenAI ने ते 1 डिसेंबर 2026 रोजी बंद केले. |
| `gpt-image-1-mini` | Azure ते 7 एप्रिल 2027 रोजी निवृत्त करेल; Direct OpenAI ने ते 1 डिसेंबर 2026 रोजी बंद केले. या कालावधीसाठी हा पर्याय नाही. |
| `gpt-image-1` | Azure ची preview ऑफर 28 ऑक्टोबर 2026 रोजी निवृत्त झाली. ती तैनात करू नका. |

Azure v1 वरील Flare चे दस्तऐवजीकरण करते [जनरेशन एंडपॉइंट](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) आणि [संपादन एंडपॉइंट](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). दोन्ही स्वीकारतात `1024x1024`, `quality="medium"` आणि `output_format="png"` आणि base64 इमेज डेटा परत करतात. जुना `response_format` पॅरामीटर पाठवू नका. हे [OpenAI मॉडेल कार्ड](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) थेट OpenAI स्नॅपशॉटसाठी जनरेशन, संपादन आणि इनपेंटिंगची पुष्टी करते.

प्रोव्हिजनिंगपूर्वी पूर्ण करावयाचा [प्रदाता जीवनचक्राचा आढावा](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), ज्यामध्ये नवीन ग्राहकांसाठी सेवा बंद करण्याच्या तारखा, प्रादेशिक उपलब्धता आणि खर्च यांचा समावेश आहे. API स्वरूपांची पडताळणी दस्तऐवजीकरण आणि ऑफलाइन चाचण्यांच्या आधारे केली होती; प्रत्यक्ष लाइव्ह इमेज डिप्लॉयमेंटवर नाही.

**या पुनरावलोकन कालावधीत लाइव्ह लॅब अद्याप उपलब्ध नाही.** तपासलेल्या चाचणी संसाधनाच्या प्रादेशिक कॅटलॉगमध्ये Flare ची कोणतीही नोंद
आढळली नाही, आणि कोणतेही इमेज मॉडेल
तैनात केलेले नव्हते. OpenAI चे थेट इमेज धोरण सहा महिन्यांची नव्हे, तर किमान तीन महिन्यांची निवृत्ती
पूर्वसूचना देते. खालील सूचना स्वतंत्रपणे मंजूर केलेल्या तैनातीसाठी जनरेशन आणि
संपादनाचा सराव जतन करतात; मॉक PNG बाइट्स
किंवा Foundry Local मधील मजकूर जनरेशन यापैकी कशानेही ही इमेज लॅब सत्यापित होत नाही.

> **महत्त्वाचे:** `gpt-image` मॉडेल्स निर्मित प्रतिमा **base64** (`b64_json`) रूपात परत करतात, URL नाहिये. तुमचा कोड base64 स्ट्रिंग बायट्समध्ये डिकोड करतो आणि जतन करतो - डाउनलोड करण्यासाठी प्रतिमा URL नाही.

## सेटअप

तुम्ही **Microsoft Foundry मधील Azure OpenAI** (उदा. `aoai-*` नमुने) किंवा **OpenAI प्लॅटफॉर्म** (उदा. `oai-*` नमुने) विरुद्ध नमुने चालवू शकता.

### 1. मॉडेल तयार करा आणि डिप्लॉय करा

Azure साठी, एक `gpt-image-2.5-flare` तैनाती निवडा; त्यापूर्वी वर दिलेली अचूक आवृत्ती, प्रदेश आणि जीवनचक्र तपासा. वापरा [संसाधन तयार करण्याचे मार्गदर्शक](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) तुमच्याकडे आधीपासून सुसंगत संसाधन नसल्यास. थेट OpenAI साठी, याचा प्रवेश असल्याची खात्री करा `gpt-image-2.5-flare-2026-09-08`. प्रतिमा विनंत्यांसाठी शुल्क आकारले जाते; थेट OpenAI स्क्रिप्ट एक निर्मिती विनंती आणि एक संपादन विनंती करते.

### 2. तुमचा `.env` सेट करा

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

ही मूल्ये तुमच्या संसाधनाच्या **तैनाती** पृष्ठावर [Foundry पोर्टलमध्ये](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). प्रतिमेची तैनाती यापासून वेगळी ठेवा `AZURE_OPENAI_DEPLOYMENT`, ज्याचा इतर धडे मजकुरासाठी वापर करतात. स्वतंत्र Azure स्क्रिप्ट्स आणि TypeScript अॅप विद्यमान केवळ-प्रतिमा सेटअपसाठी जुने चल पर्याय म्हणून अजूनही स्वीकारतात.

थेट OpenAI वापरण्यासाठी, सेट करा `OPENAI_API_KEY`. स्क्रिप्टमध्ये दिनांकित Flare स्नॅपशॉट डीफॉल्ट आहे; सेट करा `OPENAI_IMAGE_MODEL` फक्त दुसरे सुसंगत, जीवनचक्र-पुनरावलोकन केलेले इमेज मॉडेल जाणीवपूर्वक निवडताना.

### 3. लायब्ररी इन्स्टॉल करा

`requirements.txt` तयार करा:

```text
python-dotenv
openai
pillow
```

मग एक व्हर्चुअल एन्व्हायर्नमेंट तयार करा आणि सक्रिय करा, आणि इन्स्टॉल करा:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## अ‍ॅप तयार करा

`app.py` तयार करा खालील कोडसहित. हे एक प्रतिमा तयार करते आणि PNG स्वरूपात जतन करते.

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

`python app.py` ने चालवा. तुम्हाला `images/` अंतर्गत PNG सापडेल.

> `images.generate` प्रत्येक कॉलसाठी त्याच प्रॉम्प्टसाठी वेगवेगळ्या प्रतिमा तयार होतात - प्रतिमा मॉडेल्सकडे `temperature` पॅरामीटर नाही (ते फक्त मजकूर निर्मितीसाठी उपयुक्त आहे). विविधता हवी असल्यास पुन्हा API कॉल करा; कमी करायची असल्यास प्रॉम्प्ट अधिक विशिष्ट करा.

## प्रतिमा संपादित करणे

`gpt-image` मॉडेल्स करू शकतात **संपादन** विद्यमान प्रतिमा: प्रतिमा द्या, पर्यायी **मास्क** (जो बदलायचा भाग दर्शवतो), आणि बदलाचे वर्णन करणारा प्रॉम्प्ट. जनरेशनप्रमाणे, संपादने base64 स्वरूपात परत केली जातात. मास्क PNG असणे आवश्यक आहे, 4 MB पेक्षा लहान असावा, इनपुट प्रतिमेइतकाच आकार असावा आणि बदलायच्या भागासाठी पारदर्शक पिक्सेल वापरावेत.

लाउंज प्रतिमा आणि तिच्याशी जुळणारा मास्क वापरण्यासाठी हे उदाहरण धड्याच्या निर्देशिकेतून चालवा, ज्यामध्ये `images/`. यात जनरेशनच्या उदाहरणाप्रमाणेच क्लायंट आणि डिप्लॉयमेंट वापरले आहेत. वापरा `images.edit`, निवृत्त DALL-E `images.create_variation` ऑपरेशन वापरू नका.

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
  <img src="../../../translated_images/mr/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/mr/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/mr/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## मेटाप्रॉम्प्टसह मर्यादा सेट करणे

एकदा तुम्ही प्रतिमा तयार करू शकलात, तुम्हाला गार्डरेलबाबत काळजी घेणे आवश्यक आहे जेणेकरून तुमचे अ‍ॅप असुरक्षित किंवा ब्रॅंड-विदुषक सामग्री तयार करणार नाही. **मेटाप्रॉम्प्ट** वापरकर्त्याच्या प्रॉम्प्टसाठी पूर्वी दिला जाणारा मजकूर असतो जो मॉडेलच्या आउटपुटवर मर्यादा घालतो.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# `prompt` ला client.images.generate(...) मध्ये पाठवा
```

आता प्रत्येक प्रतिमा मेटाप्रॉम्प्टने सेट केलेल्या बंधनांमध्ये तयार होते. याला Microsoft Foundry मधील सामग्री फिल्टर्ससह एकत्र करा ज्यामुळे अधिक सुरक्षा मिळते.

## असाइनमेंट - चला विद्यार्थ्यांना मदत करूया

Edu4All चे विद्यार्थी त्यांचे मूल्यमापनासाठी प्रतिमा आवश्यक आहेत. अशा अ‍ॅप तयार करा जे **स्मारके** ची प्रतिमा तयार करेल (कोणती स्मारके ते तुमच्यावर अवलंबून) जी विविध, सर्जनशील संदर्भात ठेवली जातील - उदाहरणार्थ, प्रसिद्ध ठिकाण सुर्यास्ताच्या वेळी, ज्याकडे एक मुले पहात आहेत.

स्वतः प्रयत्न करा, नंतर संदर्भ उपायांसोबत तुलना करा:

- **Python (Azure) सोल्यूशन:** तुमच्या कामाची याच्याशी तुलना करा [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) अॅप:** यामधील संपूर्ण जनरेशनचे उदाहरण पाहा [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) अॅप:** यामधील थेट OpenAI उदाहरण पाहा [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) अॅप:** एक्सप्लोर करा [प्रतिमा-निर्मिती प्रकल्प](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) नोटबुक:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) यात जुना SDK मार्ग कायम आहे. या स्थलांतरासाठी त्याचा Flare विनंती करार आणि रनटाइम अद्याप प्रमाणित करणे आवश्यक आहे; Python किंवा TypeScript v1 उदाहरण वापरा.

मार्गदर्शित सरावासाठी, नोटबुक्सचा सराव करा [Python फोल्डर](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Azure साठी किंवा `oai-assignment.ipynb` OpenAI साठी.

## छान काम! तुमचे शिक्षण सुरू ठेवा

हा धडा पूर्ण केल्यावर आमच्या [Generative AI शिकण्याच्या संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) मध्ये पहा जेणेकरून तुमचे जनरेटिव्ह AI ज्ञान वाढत राहील!

पुढील धडा 10 कडे जा आणि शिकत राहा.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->