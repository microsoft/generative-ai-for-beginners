# छवि निर्माण अनुप्रयोग बनाना

[![छवि निर्माण अनुप्रयोग बनाना](../../../translated_images/hi/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLMs सिर्फ़ पाठ निर्माण तक सीमित नहीं हैं। आप पाठ वर्णनों से छवियाँ भी बना सकते हैं। छवियाँ एक माध्य के रूप में चिकित्सा प्रौद्योगिकी, वास्तुकला, पर्यटन, गेम विकास, विपणन, और अन्य क्षेत्रों में उपयोगी हैं। इस पाठ में हम आज के **GPT Image** मॉडलों को देखते हैं और एक छवि निर्माण अनुप्रयोग बनाते हैं।

## परिचय

छवि निर्माण आपको प्राकृतिक भाषा प्रॉम्प्ट को एक चित्र में बदलने की अनुमति देता है। इस पाठ में हम OpenAI के **`gpt-image`** मॉडल परिवार के साथ काम करते हैं - जो Microsoft Foundry और OpenAI प्लेटफ़ॉर्म पर उपलब्ध वर्तमान पीढ़ी के छवि मॉडल हैं। ये मॉडल पुराने DALL·E मॉडल (DALL·E 2/3 विरासत हैं) की जगह लेते हैं।

पूरे पाठ में हम एक कल्पित स्टार्टअप, **Edu4All**, का उपयोग करते हैं जो सीखने के उपकरण बनाता है। टीम असाइनमेंट और अध्ययन सामग्री के लिए चित्र तैयार करना चाहती है।

## सीखने के लक्ष्य

इस पाठ के अंत तक आप सक्षम होंगे:

- यह समझाएं कि छवि निर्माण क्या है और यह कहाँ उपयोगी है।
- `gpt-image` मॉडल परिवार को समझें और यह पुराने DALL·E मॉडलों से कैसे भिन्न है।
- Python (और TypeScript / .NET) में एक छवि निर्माण अनुप्रयोग बनाएं।
- छवियों को संपादित करें और मेटाप्रॉम्प्ट्स के साथ सुरक्षा गार्डरेल लगाएं।

## छवि निर्माण क्या है?

छवि निर्माण मॉडल एक टेक्स्ट प्रॉम्प्ट से छवियाँ बनाते हैं। आधुनिक मॉडल जैसे `gpt-image` ट्रांसफॉर्मर + डिफ्यूजन तकनीकों पर आधारित हैं: मॉडल प्रशिक्षण के दौरान टेक्स्ट और छवियों के बीच संबंध सीखता है, फिर प्रॉम्प्ट मिलने पर वह यादृच्छिक शोर को चरणबद्ध तरीके से "डिनोइस" करता है ताकि वर्णन के अनुरूप छवि बने।

दो प्रसिद्ध छवि मॉडल परिवार हैं:

- **`gpt-image` (OpenAI)** - वर्तमान पीढ़ी, जिसका इस पाठ में उपयोग होता है। यह टेक्स्ट-से-छवि निर्माण और छवि संपादन (मास्क के साथ इनपेंटिंग) का समर्थन करता है।
- **Midjourney** - एक लोकप्रिय तृतीय-पक्ष मॉडल है जिसकी अपनी सेवा और Discord-आधारित वर्कफ़्लो है।

> पुराने OpenAI छवि मॉडल - **DALL·E 2** और **DALL·E 3** - विरासत हैं। DALL·E 3 नए परिनियोजन के लिए उपलब्ध नहीं है, और `create_variation` जैसी विशेषताएँ केवल DALL·E 2 में थीं। नए अनुप्रयोगों के लिए `gpt-image` मॉडल का उपयोग करें।

### मुझे कौन सा `gpt-image` मॉडल उपयोग करना चाहिए?

**जीवनचक्र समीक्षा, 11 दिसंबर 2026:** Python और TypeScript के नमूने अब इस्तेमाल करते हैं **`gpt-image-2.5-flare`**, नीचे वर्णित जनरेशन और संपादन अनुरोध प्रारूपों के साथ। Flare तेज़, रोज़मर्रा के उपयोग के लिए छवि विकल्प है; हम अधिक महंगी अधिकतम सेटिंग के बजाय मध्यम गुणवत्ता का उपयोग करते हैं। यह माइग्रेशन सीधे OpenAI के `gpt-image-2` शटडाउन को हटाता है, लेकिन इससे **11 जून 2027 तक डिप्रिकेशन न होने की गारंटी नहीं मिलती**. Azure और सीधे OpenAI के शेड्यूल अलग-अलग हैं।

| मॉडल | टिप्पणियाँ |
| --- | --- |
| **`gpt-image-2.5-flare`** | नमूने के लिए नया विकल्प। Azure का सामान्य शेड्यूल संस्करण `2026-09-09`, GA, और 9 सितंबर 2027 की सेवानिवृत्ति तिथि बताता है; इसके Images API संदर्भ में snapshot `2026-09-08`दिया गया है। इन तिथियों को एक-दूसरे के समान मानने के बजाय, सटीक डिप्लॉयमेंट संस्करण और SKU जाँचें। Direct OpenAI में snapshot `gpt-image-2.5-flare-2026-09-08`है, और जाँचे गए शेड्यूल में इसे बंद करने की कोई घोषणा नहीं है; यह छह महीने की गारंटी नहीं है। |
| `gpt-image-2` | नमूने के लिए पिछला विकल्प। Azure संस्करण `2026-04-21` 21 अक्टूबर 2027 को सेवानिवृत्त होगा। Direct OpenAI ने इसे अप्रचलित घोषित कर दिया है और 10 फ़रवरी 2027 को बंद कर देगा। |
| `gpt-image-2.5-sunburst` | शेड्यूल में Azure का एक और GA विकल्प। इस अभ्यास के लिए इसकी आवश्यकता नहीं है; स्विच करने से पहले इसकी लागत और गुणवत्ता का आकलन करें। |
| `gpt-image-1.5` | Azure की 16 जून 2027 की सेवानिवृत्ति तिथि कटऑफ़ के बाद केवल पाँच दिन देती है, यह गैर-अप्रचलन की गारंटी नहीं है। Direct OpenAI ने इसे 1 दिसंबर 2026 को बंद कर दिया। |
| `gpt-image-1-mini` | Azure इसे 7 अप्रैल 2027 को सेवानिवृत्त करेगा; Direct OpenAI ने इसे 1 दिसंबर 2026 को बंद कर दिया। इस अवधि के लिए इसका उपयोग विकल्प के रूप में न करें। |
| `gpt-image-1` | Azure का प्रीव्यू ऑफ़र 28 अक्टूबर 2026 को सेवानिवृत्त हो गया। इसे डिप्लॉय न करें। |

Azure, v1 पर Flare के [जनरेशन एंडपॉइंट](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) और [एडिटिंग एंडपॉइंट](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). दोनों स्वीकार करते हैं `1024x1024`, `quality="medium"` और `output_format="png"` और base64 इमेज डेटा लौटाते हैं। पुराने `response_format` पैरामीटर न भेजें। [OpenAI मॉडल कार्ड](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) प्रत्यक्ष OpenAI snapshot के लिए जनरेशन, एडिटिंग और इनपेंटिंग की पुष्टि करता है।

प्रावधान से पहले, पूरी करें [प्रदाता जीवनचक्र की समीक्षा](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), जिसमें नए ग्राहकों के लिए अप्रचलन की तिथियाँ, क्षेत्रीय उपलब्धता और लागत शामिल हैं। API फ़ॉर्मैट को दस्तावेज़ीकरण और ऑफ़लाइन परीक्षणों के आधार पर जाँचा गया था, लाइव इमेज डिप्लॉयमेंट के आधार पर नहीं।

**इस समीक्षा अवधि के लिए लाइव लैब अभी भी अवरुद्ध है.** कोई Flare प्रविष्टि
जाँचे गए परीक्षण संसाधन की क्षेत्रीय सूची में नहीं मिली, और कोई इमेज मॉडल
तैनात नहीं किया गया। Direct OpenAI की इमेज नीति न्यूनतम तीन महीने की सेवा-समाप्ति सूचना
प्रदान करती है, छह महीने की नहीं। नीचे दिए गए निर्देश जनरेशन और
संपादन अभ्यास को अलग से स्वीकृत डिप्लॉयमेंट के लिए सुरक्षित रखते हैं; न तो नकली PNG बाइट्स
और न ही Foundry Local का टेक्स्ट जनरेशन इस इमेज लैब को सत्यापित करता है।

> **महत्वपूर्ण:** `gpt-image` मॉडल उत्पन्न छवि को **base64** (`b64_json`) के रूप में लौटाते हैं, URL के रूप में नहीं। आपका कोड base64 स्ट्रिंग को बाइट्स में डीकोड करता है और सहेजता है - डाउनलोड करने के लिए कोई छवि URL नहीं होता।

## सेटअप

आप नमूनों को **Microsoft Foundry में Azure OpenAI** (`aoai-*` नमूने) या **OpenAI प्लेटफ़ॉर्म** (`oai-*` नमूने) के विरुद्ध चला सकते हैं।

### 1. एक मॉडल बनाएं और तैनात करें

Azure के लिए, एक `gpt-image-2.5-flare` परिनियोजन चुनें, ऊपर दिए गए सटीक संस्करण, क्षेत्र और जीवनचक्र की जाँच करने के बाद। इसका उपयोग करें [संसाधन बनाने की मार्गदर्शिका](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) यदि आपके पास पहले से कोई संगत संसाधन नहीं है। सीधे OpenAI के लिए, तक पहुँच की पुष्टि करें `gpt-image-2.5-flare-2026-09-08`. छवि अनुरोधों पर शुल्क लगता है; सीधे OpenAI की स्क्रिप्ट एक जनरेशन अनुरोध और एक संपादन अनुरोध करती है।

### 2. अपना `.env` कॉन्फ़िगर करें

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

इन मानों को अपने संसाधन के **डिप्लॉयमेंट्स** पेज पर खोजें [Foundry पोर्टल में](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). इमेज डिप्लॉयमेंट को इससे अलग रखें `AZURE_OPENAI_DEPLOYMENT`, जिसका उपयोग अन्य पाठों में टेक्स्ट के लिए किया जाता है। स्टैंडअलोन Azure स्क्रिप्ट और TypeScript ऐप मौजूदा केवल-इमेज सेटअप के लिए पुराने वेरिएबल को फ़ॉलबैक के रूप में अब भी स्वीकार करते हैं।

सीधे OpenAI के उपयोग के लिए, सेट करें `OPENAI_API_KEY`. स्क्रिप्ट डिफ़ॉल्ट रूप से दिनांकित Flare स्नैपशॉट का उपयोग करती है; सेट करें `OPENAI_IMAGE_MODEL` केवल तभी जब जानबूझकर किसी अन्य संगत, जीवनचक्र-समीक्षित इमेज मॉडल को चुना जा रहा हो।

### 3. लाइब्रेरीज़ स्थापित करें

`requirements.txt` बनाएं:

```text
python-dotenv
openai
pillow
```

फिर एक वर्चुअल एनवायरनमेंट बनाएं और सक्रिय करें तथा निम्न स्थापित करें:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## एप्लिकेशन बनाएं

निम्न कोड के साथ `app.py` बनाएं। यह एक छवि उत्पन्न करता है और उसे PNG के रूप में सहेजता है।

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

इसे `python app.py` से चलाएं। `images/` में एक PNG सहेजा जाएगा।

> `images.generate` को हर कॉल में एक ही प्रॉम्प्ट के लिए अलग छवि मिलती है - छवि मॉडल में `temperature` पैरामीटर नहीं होता (यह टेक्स्ट निर्माण नियंत्रण है)। विविधता पाने के लिए API को फिर से कॉल करें; विविधता कम करने के लिए अपने प्रॉम्प्ट को अधिक विशिष्ट बनाएं।

## छवि संपादन

`gpt-image` मॉडल **संपादित कर सकते हैं** किसी मौजूदा छवि को: छवि दें, वैकल्पिक **मास्क** (जो बदलाव किए जाने वाले क्षेत्र को चिह्नित करता है), और बदलाव का वर्णन करने वाला प्रॉम्प्ट। जनरेशन की तरह, संपादन base64 के रूप में लौटाए जाते हैं। मास्क PNG होना चाहिए, 4 MB से छोटा होना चाहिए, इनपुट छवि के समान आयामों का होना चाहिए और बदलाव किए जाने वाले क्षेत्र में पारदर्शी पिक्सेल होने चाहिए।

लाउंज की छवि और उससे मेल खाता मास्क इस्तेमाल करने के लिए इस उदाहरण को पाठ निर्देशिका से चलाएँ `images/`। यह generation example वाले ही client और deployment का उपयोग करता है। उपयोग करें `images.edit`, न कि अब अप्रचलित DALL-E `images.create_variation` ऑपरेशन।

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
  <img src="../../../translated_images/hi/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/hi/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/hi/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## मेटाप्रॉम्प्ट्स के साथ सीमाएँ निर्धारित करना

एक बार जब आप छवियाँ बना सकते हैं, तो आपको गार्डरेल की जरूरत होती है ताकि आपका ऐप असुरक्षित या ऑफ-ब्रांड सामग्री न उत्पन्न करे। एक **मेटाप्रॉम्प्ट** वह पाठ है जिसे आप उपयोगकर्ता के प्रॉम्प्ट से पहले जोड़ते हैं ताकि मॉडल के आउटपुट को सीमित किया जा सके।

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# `prompt` को client.images.generate(...) में पास करें
```

प्रत्येक छवि अब मेटाप्रॉम्प्ट द्वारा निर्धारित सीमाओं के भीतर उत्पन्न होती है। इसे Microsoft Foundry में अंतर्निहित सामग्री फिल्टरों के साथ मिलाएं ताकि सुरक्षा को गहरा किया जा सके।

## असाइनमेंट - छात्रों के लिए सक्षम बनाएं

Edu4All के छात्रों को उनके आकलनों के लिए छवियों की जरूरत है। एक ऐसा ऐप बनाएं जो **स्मारकों** की छवियाँ उत्पन्न करे (कौन से स्मारक आप तय करें) विभिन्न और रचनात्मक संदर्भों में - उदाहरण के लिए, सूर्यास्त पर एक प्रसिद्ध स्थलाकृति और एक बच्चा उसे देख रहा हो।

स्वयं प्रयास करें, फिर संदर्भ समाधानों से तुलना करें:

- **Python (Azure) समाधान:** अपने काम की तुलना करें [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) ऐप:** पूरा जनरेशन उदाहरण देखें [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) ऐप:** सीधा OpenAI उदाहरण देखें [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) ऐप:** देखें [इमेज-जनरेशन प्रोजेक्ट](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) नोटबुक:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) पुराना SDK पथ बनाए रखता है। इसके Flare अनुरोध अनुबंध और रनटाइम को अभी भी मान्य करने की आवश्यकता है; इस माइग्रेशन के लिए Python या TypeScript v1 उदाहरण का उपयोग करें।

निर्देशित अभ्यास के लिए, नोटबुक्स को [Python फ़ोल्डर में चलाएँ](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Azure के लिए या `oai-assignment.ipynb` OpenAI के लिए।

## शानदार काम! अपनी सीख जारी रखें

इस पाठ को पूरा करने के बाद, हमारे [Generative AI Learning संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) को देखें ताकि आप अपने जनरेटिव AI ज्ञान को और बढ़ा सकें!

आगे के सीखने के लिए पाठ 10 पर जाएँ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->