# टेक्स्ट जनरेशन एप्लिकेशन बनाना

[![टेक्स्ट जनरेशन एप्लिकेशन बनाना](../../../translated_images/hi/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(इस पाठ का वीडियो देखने के लिए ऊपर दी गई छवि पर क्लिक करें)_

इस पाठ्यक्रम में आपने अब तक देखा है कि प्रॉम्प्ट जैसी मूल अवधारणाएँ हैं और यहाँ तक कि "प्रॉम्प्ट इंजीनियरिंग" नाम का एक पूरा अनुशासन भी है। ChatGPT, Office 365, Microsoft Power Platform और अन्य कई टूल आपको प्रॉम्प्ट के ज़रिए काम पूरा करने में मदद करते हैं।

अपने ऐप में ऐसा अनुभव जोड़ने के लिए आपको प्रॉम्प्ट और कंप्लीशन जैसी अवधारणाएँ समझनी होंगी और काम करने के लिए एक लाइब्रेरी चुननी होगी। इस अध्याय में आप यही सीखेंगे।

## परिचय

इस अध्याय में आप:

- openai लाइब्रेरी और उसकी मूल अवधारणाओं के बारे में जानेंगे।
- openai का उपयोग करके एक टेक्स्ट जनरेशन ऐप बनाएँगे।
- समझेंगे कि टेक्स्ट जनरेशन ऐप बनाने के लिए प्रॉम्प्ट, टेम्परेचर और टोकन जैसी अवधारणाओं का उपयोग कैसे करें।

## सीखने के लक्ष्य

इस पाठ के अंत तक आप:

- समझा सकेंगे कि टेक्स्ट जनरेशन ऐप क्या है।
- openai का उपयोग करके एक टेक्स्ट जनरेशन ऐप बना सकेंगे।
- अलग-अलग आउटपुट पाने के लिए अपने ऐप में टोकन की संख्या और टेम्परेचर बदल सकेंगे।

## टेक्स्ट जनरेशन ऐप क्या है?

आम तौर पर जब आप कोई ऐप बनाते हैं, तो उसका इंटरफ़ेस निम्न में से किसी प्रकार का होता है:

- कमांड-आधारित। कंसोल ऐप ऐसे सामान्य ऐप हैं जिनमें आप एक कमांड टाइप करते हैं और वे कोई काम करते हैं। उदाहरण के लिए, `git` एक कमांड-आधारित ऐप है।
- यूज़र इंटरफ़ेस (UI)। कुछ ऐप में ग्राफ़िकल यूज़र इंटरफ़ेस होते हैं (GUI) जिनमें आप बटन क्लिक करते हैं, टेक्स्ट दर्ज करते हैं, विकल्प चुनते हैं और अन्य काम करते हैं।

### कंसोल और UI ऐप सीमित हैं

इसकी तुलना ऐसे कमांड-आधारित ऐप से करें जिसमें आप कमांड टाइप करते हैं:

- **यह सीमित है**. आप कोई भी कमांड टाइप नहीं कर सकते, केवल वे कमांड इस्तेमाल कर सकते हैं जिन्हें ऐप सपोर्ट करता है।
- **भाषा-विशिष्ट**. कुछ ऐप कई भाषाओं को सपोर्ट करते हैं, लेकिन डिफ़ॉल्ट रूप से ऐप किसी खास भाषा के लिए बनाया जाता है, भले ही आप उसमें और भाषाओं का सपोर्ट जोड़ सकें।

### टेक्स्ट जनरेशन ऐप के लाभ

तो टेक्स्ट जनरेशन ऐप किस तरह अलग है?

टेक्स्ट जनरेशन ऐप में आपको अधिक लचीलापन मिलता है; आप कुछ तय कमांड या किसी खास इनपुट भाषा तक सीमित नहीं होते। इसके बजाय, आप ऐप से बातचीत करने के लिए प्राकृतिक भाषा का उपयोग कर सकते हैं। एक और लाभ यह है कि आप ऐसे डेटा स्रोत से बातचीत कर रहे होते हैं जिसे जानकारी के विशाल भंडार पर प्रशिक्षित किया गया है, जबकि पारंपरिक ऐप डेटाबेस में मौजूद जानकारी तक सीमित हो सकता है।

### मैं टेक्स्ट जनरेशन ऐप से क्या बना सकता हूँ?

आप कई चीज़ें बना सकते हैं। उदाहरण के लिए:

- **चैटबॉट**. आपकी कंपनी और उसके उत्पादों जैसे विषयों पर सवालों के जवाब देने वाला चैटबॉट एक अच्छा विकल्प हो सकता है।
- **सहायक**. LLM टेक्स्ट का सारांश बनाने, उससे उपयोगी जानकारी निकालने और रिज़्यूमे जैसे टेक्स्ट तैयार करने सहित कई कामों में बहुत अच्छे हैं।
- **कोड सहायक**. आप जिस भाषा मॉडल का उपयोग करते हैं, उसके आधार पर आप कोड लिखने में मदद करने वाला कोड सहायक बना सकते हैं। उदाहरण के लिए, आप कोड लिखने में मदद के लिए GitHub Copilot जैसे उत्पाद और ChatGPT का उपयोग कर सकते हैं।

## मैं शुरुआत कैसे कर सकता हूँ?

आपको LLM के साथ इंटीग्रेट करने का तरीका खोजना होगा, जिसके लिए आम तौर पर निम्न दो तरीके होते हैं:

- API का उपयोग करें। इसमें आप अपने प्रॉम्प्ट के साथ वेब अनुरोध बनाते हैं और जवाब में जनरेट किया गया टेक्स्ट प्राप्त करते हैं।
- लाइब्रेरी का उपयोग करें। लाइब्रेरी API कॉल को समाहित करती हैं और उनका उपयोग आसान बनाती हैं।

Microsoft Foundry के लिए, डिप्लॉय करने से पहले यह प्रक्रिया अपनाएँ: [प्रोवाइडर और लाइफ़साइकल सेटअप](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
। [स्टैंडअलोन Python रेसिपी सैंपल](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
या तो अनुमत रिसोर्स कुंजी या [कुंजी-रहित Microsoft Entra ID प्रमाणीकरण को सपोर्ट करता है](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
प्रमाणीकरण का यह बदलाव केवल इस स्क्रिप्ट पर लागू होता है; नोटबुक और
TypeScript उदाहरणों में उनके दस्तावेज़ में बताया गया कुंजी-आधारित सेटअप ही बना रहता है।

## लाइब्रेरी/SDK

LLM के साथ काम करने के लिए कुछ प्रसिद्ध लाइब्रेरी हैं, जैसे:

- **openai**, यह लाइब्रेरी आपके मॉडल से जुड़ना और उसे प्रॉम्प्ट भेजना आसान बनाती है।

इसके अलावा उच्च स्तर पर काम करने वाली लाइब्रेरी भी हैं, जैसे:

- **Langchain**. Langchain प्रसिद्ध है और Python को सपोर्ट करती है।
- **Semantic Kernel**. Semantic Kernel Microsoft की एक लाइब्रेरी है, जो C#, Python और Java भाषाओं को सपोर्ट करती है।

## openai का उपयोग करके पहला ऐप

आइए देखें कि हम अपना पहला ऐप कैसे बना सकते हैं, हमें किन लाइब्रेरी की ज़रूरत है, कितना काम करना होगा और ऐसी अन्य बातें।

### openai इंस्टॉल करें

OpenAI या Azure OpenAI के साथ काम करने के लिए कई लाइब्रेरी उपलब्ध हैं। C#, Python, JavaScript, Java और अन्य कई प्रोग्रामिंग भाषाओं का भी उपयोग किया जा सकता है। हमने `openai` Python लाइब्रेरी का उपयोग चुना है, इसलिए इसे इंस्टॉल करने के लिए हम `pip` का उपयोग करेंगे।

```bash
pip install openai
```

### रिसोर्स बनाएँ

आपको निम्न चरण पूरे करने होंगे:

- Azure पर एक खाता बनाएँ [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI का एक्सेस प्राप्त करें। यहाँ जाएँ: [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) और एक्सेस का अनुरोध करें।

  > [!NOTE]
  > यह लिखे जाने के समय, Azure OpenAI के एक्सेस के लिए आवेदन करना आवश्यक है।

- Python इंस्टॉल करें <https://www.python.org/>
- Azure OpenAI Service रिसोर्स बनाया हुआ हो। यह जानने के लिए यह गाइड देखें कि [रिसोर्स कैसे बनाएँ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API कुंजी और एंडपॉइंट ढूँढ़ें

अब आपको अपनी `openai` लाइब्रेरी को बताना होगा कि किस API कुंजी का उपयोग करना है। अपनी API कुंजी ढूँढ़ने के लिए अपने Azure OpenAI रिसोर्स के "Keys and Endpoint" सेक्शन पर जाएँ और "Key 1" का मान कॉपी करें।

![Azure Portal में Keys and Endpoint रिसोर्स ब्लेड](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

अब जब आपने यह जानकारी कॉपी कर ली है, तो आइए लाइब्रेरी को इसका उपयोग करने का निर्देश दें।

> [!NOTE]
> अपनी API कुंजी को कोड से अलग रखना बेहतर है। इसके लिए आप एनवायरनमेंट वेरिएबल का उपयोग कर सकते हैं।
>
> - एनवायरनमेंट वेरिएबल `OPENAI_API_KEY` को अपनी API कुंजी पर सेट करें।
>   `export OPENAI_API_KEY='sk-...'`

### Azure कॉन्फ़िगरेशन सेट करें

यदि आप Azure OpenAI का उपयोग कर रहे हैं (जो अब Microsoft Foundry का हिस्सा है), तो कॉन्फ़िगरेशन इस तरह सेट करें। हम मानक `OpenAI` क्लाइंट का उपयोग करते हैं, जिसे Azure OpenAI के `/openai/v1/` एंडपॉइंट की ओर निर्देशित किया जाता है। यह Responses API के साथ काम करता है और इसे आवश्यकता नहीं होती `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

ऊपर हम निम्न सेट कर रहे हैं:

- `api_key`, यह आपकी API कुंजी है जो Azure Portal या Microsoft Foundry पोर्टल में मिलती है।
- `base_url`, यह आपके Foundry रिसोर्स का एंडपॉइंट है जिसके अंत में `/openai/v1/` जोड़ा गया है। स्थिर v1 एंडपॉइंट OpenAI और Azure OpenAI दोनों पर काम करता है और इसमें ज़रूरत नहीं होती `api_version` प्रबंधन की।

> [!NOTE] > `os.environ` पर्यावरण चर पढ़ता है। आप इसका उपयोग पर्यावरण चर पढ़ने के लिए कर सकते हैं, जैसे `AZURE_OPENAI_API_KEY` और `AZURE_OPENAI_ENDPOINT`। इन पर्यावरण चरों को अपने टर्मिनल में या किसी लाइब्रेरी का उपयोग करके सेट करें, जैसे `dotenv`.

## टेक्स्ट जनरेट करें

टेक्स्ट जनरेट करने का तरीका है Responses API का उपयोग करना, इसके `responses.create` मेथड के ज़रिए। इसका एक उदाहरण यहाँ है:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

ऊपर दिए गए कोड में, हम एक रिस्पॉन्स बनाते हैं और उसमें वह मॉडल देते हैं जिसका हम उपयोग करना चाहते हैं, साथ ही प्रॉम्प्ट भी। फिर हम जनरेट किया गया टेक्स्ट इसके ज़रिए प्रिंट करते हैं `response.output_text`.

### बहु-टर्न बातचीत

Responses API एकल-टर्न टेक्स्ट जनरेशन और बहु-टर्न चैटबॉट, दोनों के लिए उपयुक्त है—बातचीत को आगे बढ़ाने के लिए आप इसमें संदेशों की एक सूची देते हैं `input` में:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

इस सुविधा के बारे में आगे आने वाले अध्याय में और जानकारी दी जाएगी।

## अभ्यास - अपना पहला टेक्स्ट जनरेशन ऐप

अब जब हमने openai को सेट अप और कॉन्फ़िगर करना सीख लिया है, तो अपना पहला टेक्स्ट जनरेशन ऐप बनाने का समय है। अपना ऐप बनाने के लिए, इन चरणों का पालन करें:

1. वर्चुअल एनवायरनमेंट बनाएँ और openai इंस्टॉल करें:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > यदि आप Windows का उपयोग कर रहे हैं, तो टाइप करें `venv\Scripts\activate` के बजाय `source venv/bin/activate`.

   > [!NOTE]
   > यहाँ जाकर अपनी Azure OpenAI कुंजी ढूँढ़ें [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) और खोजें `Open AI` और चुनें `Open AI resource` और फिर चुनें `Keys and Endpoint` और कॉपी करें `Key 1` मान।

1. एक _app.py_ फ़ाइल बनाएँ और उसमें यह कोड लिखें:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > यदि आप साधारण OpenAI का उपयोग कर रहे हैं (Azure का नहीं), तो उपयोग करें `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (नहीं `base_url`) और डिप्लॉयमेंट नाम के बजाय ऐसा मॉडल नाम दें `gpt-6-luna` । देखें [प्रदाता-विशिष्ट जीवनचक्र समीक्षा](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure और सीधे OpenAI के शेड्यूल अलग-अलग हैं।

   आपको नीचे दिए गए जैसा आउटपुट दिखना चाहिए:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## अलग-अलग कामों के लिए अलग-अलग तरह के प्रॉम्प्ट

अब आपने देखा कि प्रॉम्प्ट का उपयोग करके टेक्स्ट कैसे जनरेट किया जाता है। आपके पास एक ऐसा प्रोग्राम भी चल रहा है, जिसे अलग-अलग तरह के टेक्स्ट जनरेट करने के लिए संशोधित और बदला जा सकता है।

प्रॉम्प्ट का उपयोग कई तरह के कामों के लिए किया जा सकता है। उदाहरण के लिए:

- **किसी प्रकार का टेक्स्ट जनरेट करें**. उदाहरण के लिए, आप कोई कविता, क्विज़ के प्रश्न आदि जनरेट कर सकते हैं।
- **जानकारी खोजें**. आप नीचे दिए गए उदाहरण जैसे प्रश्नों की जानकारी खोजने के लिए प्रॉम्प्ट का उपयोग कर सकते हैं: 'वेब डेवलपमेंट में CORS का क्या अर्थ है?'
- **कोड जनरेट करें**. आप कोड जनरेट करने के लिए प्रॉम्प्ट का उपयोग कर सकते हैं, उदाहरण के लिए ईमेल की पुष्टि के लिए रेगुलर एक्सप्रेशन बनाना या पूरा प्रोग्राम, जैसे वेब ऐप, जनरेट करना।

## एक अधिक व्यावहारिक उपयोग: रेसिपी जनरेटर

कल्पना करें कि आपके घर में कुछ सामग्री है और आप कुछ पकाना चाहते हैं। इसके लिए आपको एक रेसिपी चाहिए। रेसिपी खोजने का एक तरीका सर्च इंजन का उपयोग करना है, या आप इसके लिए LLM का उपयोग कर सकते हैं।

आप इस तरह का प्रॉम्प्ट लिख सकते हैं:

> "मुझे इन सामग्रियों से बनने वाले किसी व्यंजन की 5 रेसिपी दिखाएँ: चिकन, आलू और गाजर। हर रेसिपी में इस्तेमाल की गई सभी सामग्रियों की सूची दें"

ऊपर दिए गए प्रॉम्प्ट के आधार पर, आपको इससे मिलता-जुलता जवाब मिल सकता है:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

यह नतीजा बढ़िया है, अब मुझे पता है कि क्या पकाना है। इस बिंदु पर, ये सुधार उपयोगी हो सकते हैं:

- वे सामग्रियाँ हटाना जो मुझे पसंद नहीं हैं या जिनसे मुझे एलर्जी है।
- खरीदारी की सूची बनाना, अगर घर में सभी सामग्रियाँ उपलब्ध न हों।

ऊपर दिए गए मामलों के लिए, एक अतिरिक्त प्रॉम्प्ट जोड़ें:

> "कृपया लहसुन वाली रेसिपी हटा दें, क्योंकि मुझे इससे एलर्जी है, और इसकी जगह कोई दूसरी चीज़ डालें। साथ ही, इन रेसिपियों के लिए खरीदारी की सूची बनाएँ, यह ध्यान में रखते हुए कि मेरे पास पहले से घर में चिकन, आलू और गाजर हैं।"

अब आपके पास एक नया परिणाम है, यानी:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

ये आपकी पाँच रेसिपी हैं, जिनमें लहसुन का ज़िक्र नहीं है। साथ ही, आपके पास खरीदारी की एक सूची भी है, जिसमें घर पर पहले से मौजूद चीज़ों का ध्यान रखा गया है।

## अभ्यास - रेसिपी जनरेटर बनाएँ

अब जब हमने एक परिदृश्य आज़मा लिया है, तो आइए उस परिदृश्य के अनुरूप कोड लिखें। ऐसा करने के लिए, इन चरणों का पालन करें:

1. मौजूदा _app.py_ फ़ाइल को शुरुआती बिंदु के रूप में इस्तेमाल करें
1. ढूँढ़ें `prompt` वेरिएबल और उसके कोड को बदलकर यह करें:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   यदि आप अब कोड चलाते हैं, तो आपको इससे मिलता-जुलता आउटपुट दिखना चाहिए:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ध्यान दें, आपका LLM नियतात्मक नहीं है, इसलिए हर बार प्रोग्राम चलाने पर आपको अलग-अलग परिणाम मिल सकते हैं।

   बढ़िया, आइए देखें कि हम चीज़ों को कैसे बेहतर बना सकते हैं। सुधार के लिए, हम यह सुनिश्चित करना चाहते हैं कि कोड लचीला हो, ताकि सामग्रियों और रेसिपी की संख्या को बदला जा सके।

1. आइए कोड को इस तरह बदलें:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   परीक्षण के लिए कोड चलाने पर कुछ ऐसा दिख सकता है:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### फ़िल्टर और खरीदारी की सूची जोड़कर सुधार करें

अब हमारे पास एक काम करने वाला ऐप है, जो रेसिपी बना सकता है और लचीला भी है, क्योंकि यह उपयोगकर्ता से मिले इनपुट पर निर्भर करता है—रेसिपी की संख्या और इस्तेमाल की जाने वाली सामग्री, दोनों के लिए।

इसे और बेहतर बनाने के लिए, हम निम्नलिखित जोड़ना चाहते हैं:

- **सामग्रियों को फ़िल्टर करें**. हम उन सामग्रियों को फ़िल्टर करने में सक्षम होना चाहते हैं जो हमें पसंद नहीं हैं या जिनसे हमें एलर्जी है। यह बदलाव करने के लिए, हम अपने मौजूदा प्रॉम्प्ट को संपादित करके उसके अंत में फ़िल्टर की शर्त जोड़ सकते हैं, जैसे:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  ऊपर, हम जोड़ते हैं `{filter}` प्रॉम्प्ट के अंत में और उपयोगकर्ता से फ़िल्टर का मान भी लेते हैं।

  अब प्रोग्राम चलाने के लिए इनपुट का एक उदाहरण कुछ इस तरह दिख सकता है:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  जैसा कि आप देख सकते हैं, दूध वाली सभी रेसिपी फ़िल्टर कर दी गई हैं। लेकिन यदि आपको लैक्टोज़ से परेशानी है, तो आप चीज़ वाली रेसिपी भी फ़िल्टर करना चाह सकते हैं, इसलिए स्पष्ट होना ज़रूरी है।

- **खरीदारी की सूची बनाएँ**. हम घर में पहले से मौजूद चीज़ों को ध्यान में रखते हुए खरीदारी की सूची बनाना चाहते हैं।

  इस सुविधा के लिए, हम सब कुछ एक ही प्रॉम्प्ट में हल करने की कोशिश कर सकते हैं, या इसे दो प्रॉम्प्ट में बाँट सकते हैं। आइए दूसरा तरीका आज़माएँ। यहाँ हम एक अतिरिक्त प्रॉम्प्ट जोड़ने का सुझाव दे रहे हैं, लेकिन इसे काम करने के लिए, हमें पहले प्रॉम्प्ट का परिणाम दूसरे प्रॉम्प्ट में संदर्भ के रूप में जोड़ना होगा।

  कोड में वह हिस्सा ढूँढ़ें जो पहले प्रॉम्प्ट का परिणाम प्रिंट करता है और उसके नीचे यह कोड जोड़ें:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  निम्नलिखित पर ध्यान दें:

  1. हम पहले प्रॉम्प्ट से मिले परिणाम को नए प्रॉम्प्ट में जोड़कर एक नया प्रॉम्प्ट बना रहे हैं:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. हम एक नया अनुरोध करते हैं, लेकिन पहले प्रॉम्प्ट में माँगे गए टोकन की संख्या को भी ध्यान में रखते हैं, इसलिए इस बार हम कहते हैं `max_output_tokens` 1200 है।

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     इस कोड को आज़माने पर अब हमें यह आउटपुट मिलता है:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## अपना सेटअप बेहतर बनाएँ

अब तक हमारे पास काम करने वाला कोड है, लेकिन चीज़ों को और बेहतर बनाने के लिए हमें कुछ बदलाव करने चाहिए। हमें ये काम करने चाहिए:

- **सीक्रेट कोड से अलग रखें**, जैसे API key। सीक्रेट कोड में नहीं होने चाहिए और उन्हें किसी सुरक्षित जगह पर संग्रहीत किया जाना चाहिए। सीक्रेट को कोड से अलग रखने के लिए, हम पर्यावरण चर और ऐसी लाइब्रेरी का उपयोग कर सकते हैं `python-dotenv` ताकि उन्हें किसी फ़ाइल से लोड किया जा सके। कोड में यह कुछ ऐसा दिखेगा:

  1. एक `.env` फ़ाइल बनाएँ जिसमें यह सामग्री हो:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > ध्यान दें, Microsoft Foundry में Azure OpenAI के लिए, आपको इसके बजाय निम्नलिखित पर्यावरण चर सेट करने होंगे:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     कोड में, आप पर्यावरण चरों को इस तरह लोड करेंगे:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **टोकन की लंबाई पर एक बात**. हमें इस बात पर विचार करना चाहिए कि मनचाहा टेक्स्ट बनाने के लिए हमें कितने टोकन चाहिए। टोकन पर पैसे खर्च होते हैं, इसलिए जहाँ संभव हो, हमें इस्तेमाल किए जाने वाले टोकन की संख्या कम रखने की कोशिश करनी चाहिए। उदाहरण के लिए, क्या हम प्रॉम्प्ट को इस तरह लिख सकते हैं कि कम टोकन इस्तेमाल हों?

  इस्तेमाल किए जाने वाले टोकन बदलने के लिए, आप `max_output_tokens` पैरामीटर का उपयोग कर सकते हैं। उदाहरण के लिए, अगर आप 100 टोकन इस्तेमाल करना चाहते हैं, तो आप यह करेंगे:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **तापमान के साथ प्रयोग करना**. तापमान ऐसी चीज़ है जिसका हमने अब तक ज़िक्र नहीं किया है, लेकिन यह हमारे प्रोग्राम के प्रदर्शन के संदर्भ में महत्वपूर्ण है। तापमान का मान जितना अधिक होगा, आउटपुट उतना ही अधिक यादृच्छिक होगा। इसके विपरीत, तापमान का मान जितना कम होगा, आउटपुट उतना ही अधिक पूर्वानुमेय होगा। विचार करें कि आप अपने आउटपुट में विविधता चाहते हैं या नहीं।

  तापमान बदलने के लिए, आप `temperature` पैरामीटर का उपयोग कर सकते हैं। उदाहरण के लिए, अगर आप तापमान 0.5 रखना चाहते हैं, तो आप यह करेंगे:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > ध्यान दें, मान 1.0 के जितना करीब होगा, आउटपुट में उतनी ही अधिक विविधता होगी।

- **सैंपलिंग मॉडल और रीजनिंग सेटिंग पर निर्भर करती है**. इन उदाहरणों में `gpt-6-luna` रीजनिंग बंद रखकर इस्तेमाल किया गया है। `githubmodels-*` तापमान नोटबुक और JavaScript सैंपल Chat Completions का उपयोग करते हैं, इसलिए वे इसके बजाय `reasoning_effort="none"` और `max_completion_tokens` सेट करते हैं। तापमानों की तुलना करते समय यही सेटिंग रखें। पुराने `gpt-5-mini` सैंपल इन सैंपलिंग नियंत्रणों का समर्थन नहीं करते थे, और पहले इस्तेमाल किया गया होस्टेड Llama विकल्प हमारी समीक्षा की अंतिम तारीख से पहले बंद हो जाएगा। रीजनिंग चालू करके चलाए जा रहे मॉडल के लिए, इसका उपयोग करें:
  - **प्रॉम्प्ट इंजीनियरिंग** - स्पष्ट निर्देश, उदाहरण और संरचित आउटपुट (देखें पाठ [04 - प्रॉम्प्ट इंजीनियरिंग](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) वही काम करते हैं जो पहले सैंपलिंग नियंत्रण करते थे।
  - **रीजनिंग नियंत्रण** - रीजनिंग प्रयास जैसे पैरामीटर/और विस्तार, रीजनिंग की गहराई और लेटेंसी तथा लागत के बीच संतुलन बनाते हैं।

  देखें [GPT-6 पैरामीटर संबंधी मार्गदर्शन](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) और [Azure में रीजनिंग का समर्थन](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) मॉडल बदलने से पहले। रीजनिंग-सक्षम मॉडल अपने-आप सैंपलिंग नियंत्रणों को स्वीकार नहीं करता। टोकन की छोटी सीमा में रीजनिंग टोकन भी शामिल होते हैं, इसलिए इन छोटे अभ्यासों में दिखने वाले आउटपुट के लिए जगह बनाने हेतु रीजनिंग बंद रखी गई है।

## असाइनमेंट

इस असाइनमेंट के लिए, आप चुन सकते हैं कि क्या बनाना है।

यहाँ कुछ सुझाव दिए गए हैं:

- रेसिपी जनरेटर ऐप में बदलाव करके उसे और बेहतर बनाएँ। तापमान के अलग-अलग मानों और प्रॉम्प्ट के साथ प्रयोग करके देखें कि आप क्या बना सकते हैं।
- एक "स्टडी बडी" बनाएँ। यह ऐप किसी विषय के बारे में सवालों के जवाब दे सके, उदाहरण के लिए Python। आप ऐसे प्रॉम्प्ट दे सकते हैं, जैसे "Python में कोई खास विषय क्या है?", या आप ऐसा प्रॉम्प्ट दे सकते हैं जिसमें किसी खास विषय का कोड दिखाने के लिए कहा गया हो।
- हिस्ट्री बॉट—इतिहास को जीवंत बनाएँ। बॉट को किसी खास ऐतिहासिक पात्र की भूमिका निभाने का निर्देश दें और उससे उसके जीवन तथा समय के बारे में सवाल पूछें।

## समाधान

### स्टडी बडी

नीचे एक शुरुआती प्रॉम्प्ट दिया गया है। देखें कि आप इसका उपयोग कैसे कर सकते हैं और इसे अपनी पसंद के अनुसार कैसे बदल सकते हैं।

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### हिस्ट्री बॉट

यहाँ कुछ प्रॉम्प्ट दिए गए हैं जिनका आप उपयोग कर सकते हैं:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## ज्ञान की जाँच

तापमान की अवधारणा क्या करती है?

1. यह नियंत्रित करता है कि आउटपुट कितना यादृच्छिक होगा।
1. यह नियंत्रित करता है कि जवाब कितना बड़ा होगा।
1. यह नियंत्रित करता है कि कितने टोकन इस्तेमाल किए जाएँगे।

## 🚀 चुनौती

असाइनमेंट पर काम करते समय, तापमान में बदलाव करके देखें; इसे 0, 0.5 और 1 पर सेट करके देखें। याद रखें कि 0 में सबसे कम और 1 में सबसे अधिक विविधता होती है। आपके ऐप के लिए कौन-सा मान सबसे अच्छा काम करता है?

## बहुत बढ़िया! अपनी सीख जारी रखें

यह पाठ पूरा करने के बाद, हमारी [जनरेटिव AI लर्निंग संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) देखें, ताकि जनरेटिव AI के बारे में अपना ज्ञान और बढ़ा सकें!

पाठ 7 पर जाएँ, जहाँ हम देखेंगे कि कैसे [चैट एप्लिकेशन बनाएँ](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->