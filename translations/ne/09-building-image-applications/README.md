# छवि सिर्जना अनुप्रयोगहरू बनाउने

[![छवि सिर्जना अनुप्रयोगहरू बनाउने](../../../translated_images/ne/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM हरूमा पाठ सिर्जनाभन्दा बढी कुरा छ। तपाईंले पाठ विवरणबाट पनि छवि सिर्जना गर्न सक्नुहुन्छ। छवि माध्यम चिकित्सा प्रविधि, वास्तुकला, पर्यटन, खेल विकास, मार्केटिंग, र थप क्षेत्रमा उपयोगी छन्। यस पाठमा हामी आजको **GPT Image** मोडेलहरू हेर्छौं र एउटा छवि सिर्जना अनुप्रयोग बनाउँछौं।

## परिचय

छवि सिर्जना ले तपाईंलाई प्राकृतिक-भाषा प्रॉम्प्टलाई एउटा तस्वीरमा परिवर्तन गर्न अनुमति दिन्छ। यस पाठमा हामी OpenAI को **`gpt-image`** परिवारका मोडेलहरू प्रयोग गर्छौं - हाल उपलब्ध छवि मोडेलहरूको हालको पुस्ता जुन **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** र OpenAI प्लेटफर्ममा उपलब्ध छ। यी मोडेलहरूले पुराना DALL·E मोडेलहरू (DALL·E 2/3 लेगेसी हुन्) प्रतिस्थापन गर्छन्।

सम्पूर्ण पाठमा हामी एउटा काल्पनिक स्टार्टअप, **Edu4All**, जुन सिकाइ उपकरणहरू बनाउँछ प्रयोग गर्छौं। टोलीले असाइनमेन्ट र अध्ययन सामग्रीका लागि चित्रहरू सिर्जना गर्न चाहन्छ।

## सिक्ने लक्ष्यहरू

यस पाठको अन्त्यमा तपाईं सक्षम हुनुहुनेछ:

- छवि सिर्जना के हो र यो कहाँ उपयोगी छ बुझाउन।
- `gpt-image` मोडेल परिवार बुझ्न र यो लेगेसी DALL·E मोडेलहरूबाट कसरी फरक छ जान्न।
- Python (र TypeScript / .NET) मा छवि सिर्जना अनुप्रयोग बनाउने।
- छविहरू सम्पादन गर्ने र सुरक्षा गार्डरेलहरू metaprompt हरू संग लागू गर्ने।

## छवि सिर्जना के हो?

छवि सिर्जना मोडेलहरूले पाठ प्रॉम्प्टबाट छविहरू सिर्जना गर्छन्। आधुनिक मोडेलहरू जस्तै `gpt-image` ट्रान्सफर्मर + डिफ्युजन प्रविधिहरूमा आधारित छन्: मोडेलले प्रशिक्षणको क्रममा पाठ र छविहरूको सम्बन्ध सिक्छ, त्यसपछि प्रॉम्प्ट दिँदा क्रमिक रूपमा अनियमित धुवाँलाई एउटा वर्णनसँग मेल खाने छवि बनाउछ।

दुई प्रसिद्ध छवि मोडेल परिवारहरू हुन्:

- **`gpt-image` (OpenAI)** - हालको पुस्ता, यस पाठमा प्रयोग गरिने। यो पाठ-देखि-छवि सिर्जना र छवि सम्पादन (मास्कसहित इनपेन्टिंग) लाई समर्थन गर्दछ।
- **Midjourney** - अर्को लोकप्रिय तेस्रो-पक्षको मोडेल जसको आफ्नै सेवा र Discord-आधारित कार्यप्रवाह छ।

> पुराना OpenAI छवि मोडेलहरू - **DALL·E 2** र **DALL·E 3** - लेगेसी हुन्। DALL·E 3 नयाँ स्थापना लागि उपलब्ध छैन, र `create_variation` जस्ता सुविधाहरू केवल DALL·E 2 मा थिए। नयाँ अनुप्रयोगहरूको लागि `gpt-image` मोडेलहरू प्रयोग गर्नुहोस्।

### कुन `gpt-image` मोडेल प्रयोग गर्ने?

**जीवनचक्र समीक्षा, ११ डिसेम्बर २०२६:** Python र TypeScript नमुनाहरूले अब प्रयोग गर्छन् **`gpt-image-2.5-flare`**, तल वर्णन गरिएका सिर्जना र सम्पादन अनुरोधका ढाँचाहरूसहित। Flare छिटो, दैनिक प्रयोगको छवि विकल्प हो; हामी बढी महँगो अधिकतम सेटिङको सट्टा मध्यम गुणस्तर प्रयोग गर्छौं। यो माइग्रेसनले प्रत्यक्ष OpenAI `gpt-image-2` बन्द गर्छ, तर यसले **११ जुन २०२७ सम्म अप्रचलित हुने घोषणा नहुने ग्यारेन्टी गर्दैन**. Azure र प्रत्यक्ष OpenAI का समयतालिकाहरू फरक छन्।

| मोडेल | टिप्पणीहरू |
| --- | --- |
| **`gpt-image-2.5-flare`** | नयाँ नमुना विकल्प। Azure को सामान्य तालिकामा संस्करण `2026-09-09`, GA, अवकाश मिति 9 September 2027 उल्लेख छ; यसको Images API सन्दर्भमा snapshot `2026-09-08`। ती मितिहरूलाई एकअर्काको ठाउँमा लागू हुने ठानेर होइन, deployment को ठ्याक्कै संस्करण र SKU जाँच गर्नुहोस्। Direct OpenAI ले snapshot `gpt-image-2.5-flare-2026-09-08`प्रयोग गर्छ, जाँच गरिएको तालिकामा बन्द हुने कुनै मिति घोषणा गरिएको छैन; यसको अर्थ छ महिनाको प्रत्याभूति होइन। |
| `gpt-image-2` | अघिल्लो नमुना विकल्प। Azure संस्करण `2026-04-21` को सेवा 21 October 2027 मा समाप्त हुन्छ। Direct OpenAI ले यसलाई अप्रचलित घोषित गरेको छ र 10 February 2027 मा बन्द गर्छ। |
| `gpt-image-2.5-sunburst` | तालिकामा रहेको अर्को Azure GA विकल्प। यो अभ्यासका लागि आवश्यक छैन; यसमा स्विच गर्नुअघि यसको लागत र गुणस्तर मूल्याङ्कन गर्नुहोस्। |
| `gpt-image-1.5` | Azure मा 16 June 2027 को अवकाश मितिले कटअफपछि पाँच दिन मात्र दिन्छ, अप्रचलित नहुने प्रत्याभूति होइन। Direct OpenAI ले यसलाई 1 December 2026 मा बन्द गर्‍यो। |
| `gpt-image-1-mini` | Azure ले यसलाई 7 April 2027 मा अवकाश दिन्छ; Direct OpenAI ले 1 December 2026 मा बन्द गर्‍यो। यो अवधिका लागि प्रतिस्थापन होइन। |
| `gpt-image-1` | Azure को पूर्वावलोकन प्रस्ताव 28 October 2026 मा अवकाश लिइसकेको छ। यसलाई डिप्लोय नगर्नुहोस्। |

Azure को दस्तावेजमा v1 [जेनेरेसन एन्डपोइन्ट](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) र [सम्पादन एन्डपोइन्ट](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst)। दुवैले स्वीकार गर्छन् `1024x1024`, `quality="medium"` र `output_format="png"` र base64 छवि डेटा फर्काउँछन्। पुरानो `response_format` प्यारामिटर। [OpenAI मोडेल कार्डले](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) प्रत्यक्ष OpenAI स्न्यापसटमा जेनेरेसन, सम्पादन र इनपेन्टिङको पुष्टि गर्छ।

प्रावधानअघि पूरा गर्नुपर्ने [प्रदायकको जीवनचक्र समीक्षा](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), जसमा नयाँ ग्राहकका लागि सेवा बन्द हुने मितिहरू, क्षेत्रीय उपलब्धता र लागत समावेश छन्। API ढाँचाहरूलाई प्रत्यक्ष image deployment मा होइन, कागजात र अफलाइन परीक्षणहरूमा जाँचिएको थियो।

**यो समीक्षा अवधिमा लाइभ ल्याब अझै अवरुद्ध छ.** कुनै Flare प्रविष्टि
जाँच गरिएको परीक्षण स्रोतको क्षेत्रीय सूचीमा फेला परेन, र कुनै छवि मोडेल
डिप्लोय गरिएको थिएन। Direct OpenAI को छवि नीतिले छ महिनाको होइन, कम्तीमा तीन महिनाको अवकाश सूचना
प्रदान गर्छ। तलका निर्देशनहरूले छुट्टै स्वीकृत डिप्लोयमेन्टका लागि सिर्जना र
सम्पादन अभ्यासलाई कायम राख्छन्; नक्कली PNG बाइटहरू
न त Foundry Local को पाठ सिर्जनाले नै यो छवि ल्याबको पुष्टि गर्छ।

> **महत्त्वपूर्ण:** `gpt-image` मोडेलहरू सिर्जना गरिएका छविलाई **base64** (`b64_json`) रूपमा फिर्ता गर्छन्, URL को रूपमा होइन। तपाईंको कोडले base64 स्ट्रिङलाई बाइट्समा डिकोड गरेर बचत गर्छ - डाउनलोड गर्नको लागि कुनै छवि URL हुँदैन।

## सेटअप

तपाईं नमूनाहरूलाई **Azure OpenAI Microsoft Foundry** ( `aoai-*` नमूना) वा **OpenAI प्लेटफर्म** ( `oai-*` नमूना) मा चलाउन सक्नुहुन्छ।

### 1. मोडेल सिर्जना र डिप्लोय गर्नुहोस्

Azure का लागि, एउटा `gpt-image-2.5-flare` माथि उल्लेख गरिएको सटीक संस्करण, क्षेत्र र जीवनचक्र जाँच गरेपछि डिप्लोयमेन्ट चयन गर्नुहोस्। यदि तपाईंसँग पहिले नै मिल्दो स्रोत छैन भने [स्रोत सिर्जना गर्ने मार्गदर्शिका](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) । प्रत्यक्ष OpenAI का लागि, पहुँच पुष्टि गर्नुहोस् `gpt-image-2.5-flare-2026-09-08`. छवि अनुरोधहरूमा शुल्क लाग्छ; प्रत्यक्ष OpenAI स्क्रिप्टले एउटा जेनेरेसन अनुरोध र एउटा सम्पादन अनुरोध गर्छ।

### 2. `.env` कन्फिगर गर्नुहोस्

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

यी मानहरू फेला पार्नुहोस्: **डिप्लोयमेन्टहरू** तपाईंको स्रोतको [Foundry पोर्टल](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)पृष्ठमा। छवि डिप्लोयमेन्टलाई अलग राख्नुहोस् `AZURE_OPENAI_DEPLOYMENT`, जसलाई अन्य पाठका लागि प्रयोग गरिन्छ। स्ट्यान्डअलोन Azure स्क्रिप्टहरू र TypeScript एपले अझै पनि पहिलेको चरलाई, केवल-छविका सेटअपहरूका लागि, fallback का रूपमा स्वीकार गर्छन्।

प्रत्यक्ष OpenAI का लागि, सेट गर्नुहोस् `OPENAI_API_KEY`. स्क्रिप्टले पूर्वनिर्धारित रूपमा मिति उल्लेख गरिएको Flare स्न्यापसट प्रयोग गर्छ; सेट गर्नुहोस् `OPENAI_IMAGE_MODEL` अन्य कुनै मिल्दो, जीवनचक्र-समीक्षा गरिएको छवि मोडेल जानाजानी छनोट गर्दा मात्र।

### 3. पुस्तकालयहरू स्थापना गर्नुहोस्

`requirements.txt` बनाउनुहोस्:

```text
python-dotenv
openai
pillow
```

त्यसपछि एउटा भर्चुअल वातावरण सृजना र सक्रिय गरी स्थापना गर्नुहोस्:

```bash
python3 -m venv venv
source venv/bin/activate        # विंडोज: venv\Scripts\activate
pip install -r requirements.txt
```

## अनुप्रयोग बनाउने

`app.py` निम्न कोडका साथ सिर्जना गर्नुहोस्। यसले एउटा छवि सिर्जना गर्छ र PNG को रूपमा बचत गर्छ।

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

यसलाई `python app.py` ले चलाउनुहोस्। तपाईंले `images/` मा PNG फाइल पाउनुहुनेछ।

> `images.generate` मा हरेक कलले उस्तै प्रॉम्प्टका लागि फरक छवि उत्पादन गर्दछ - छवि मोडेलहरूमा `temperature` प्यारामिटर हुँदैन (त्यो पाठ-सिर्जना नियन्त्रण हो)। विविधता प्राप्त गर्न, API लाई फेरि कल गर्नुहोस्; विविधता कम गर्न आफ्नो प्रॉम्प्ट थप निश्चित बनाउनुहोस्।

## छवि सम्पादन

`gpt-image` मोडेलहरूले सक्छन् **सम्पादन गर्न** अवस्थित तस्बिर: तस्बिर र वैकल्पिक **मास्क** (जसले परिवर्तन गर्नुपर्ने क्षेत्र चिनाउँछ), र परिवर्तनको वर्णन गर्ने prompt। जेनेरेसनमा जस्तै, सम्पादनका नतिजाहरू base64 को रूपमा फर्काइन्छन्। मास्क 4 MB भन्दा सानो PNG हुनुपर्छ, इनपुट तस्बिरकै आयामको हुनुपर्छ, र परिवर्तन गर्नुपर्ने क्षेत्रका लागि पारदर्शी पिक्सेल प्रयोग गर्नुपर्छ।

लाउन्ज छवि र त्यससँग मिल्ने मास्क प्रयोग गर्न यो उदाहरण पाठको डाइरेक्टरीबाट चलाउनुहोस् मा `images/`। यसले generation उदाहरणमा प्रयोग गरिएको उही client र deployment प्रयोग गर्छ। प्रयोग गर्नुहोस् `images.edit`, हटाइएको DALL-E `images.create_variation` अपरेसन।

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
  <img src="../../../translated_images/ne/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ne/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ne/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## मेटाप्रॉम्प्टसँग सिमाना तोक्ने

छवि सिर्जना गर्न सक्ने भएपछि, तपाईंको अनुप्रयोगले सुरक्षित वा अनब्रांड गरिएको सामग्री उत्पादन नगर्ने गार्डरेलहरू आवश्यक हुन्छन्। **मेटाप्रॉम्प्ट** भनेको प्रयोगकर्ताको प्रॉम्प्टको अगाडि थपिएको पाठ हो जसले मोडेलको आउटपुट सीमित गर्दछ।

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# `prompt` लाई client.images.generate(...) मा पठाउनुहोस्
```

प्रत्येक छवि अब मेटाप्रॉम्प्टले सेट गरेको सीमाभित्र सिर्जना हुन्छ। Microsoft Foundry मा निर्मित सामग्री फिल्टरहरूलाई गहिराइमा सुरक्षा को लागि यससँग संयोजन गर्नुहोस्।

## असाइनमेन्ट - हामी विद्यार्थीहरूलाई सक्षम पारौं

Edu4All का विद्यार्थीहरूलाई मूल्याङ्कनका लागि छविहरू आवश्यक छन्। एउटा अनुप्रयोग बनाउनुहोस् जसले **स्मारक** को छविहरू सिर्जना गर्छ (कुन स्मारकहरू छान्ने तपाईंले गर्नुपर्छ), जुन विभिन्न सिर्जनात्मक सन्दर्भहरूमा राखिएको छ - उदाहरणका लागि, एउटा प्रसिद्ध चिन्ह झन्डै सूर्यास्त समयमा र एक बच्चा हेर्दै।

आफैं प्रयास गर्नुहोस्, त्यसपछि सन्दर्भ समाधानहरूसँग तुलना गर्नुहोस्:

- **Python (Azure) समाधान:** आफ्नो कामसँग तुलना गर्नुहोस् [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) एप:** पूर्ण सामग्री सिर्जना गर्ने उदाहरण हेर्नुहोस् [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) एप:** प्रत्यक्ष OpenAI उदाहरण हेर्नुहोस् [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) एप:** अन्वेषण गर्नुहोस् [छवि सिर्जना परियोजना](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) नोटबुक:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) यसले पुरानो SDK मार्गलाई कायम राख्छ। यसको Flare अनुरोध करार र रनटाइमलाई अझै प्रमाणीकरण गर्न आवश्यक छ; यो माइग्रेसनका लागि Python वा TypeScript v1 उदाहरण प्रयोग गर्नुहोस्।

निर्देशित अभ्यासका लागि, नोटबुकहरू अभ्यास गर्नुहोस् [Python फोल्डरमा](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Azure का लागि वा `oai-assignment.ipynb` OpenAI का लागि।

## उत्कृष्ट काम! आफ्नो सिकाइ जारी राख्नुहोस्

यो पाठ समाप्त गरेपछि, हाम्रो [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) जाँच गर्नुहोस् र आफ्नो Generative AI ज्ञानलाई बढाइरहनुहोस्!

सिकाइ जारी राख्न पाठ १० मा जानुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->