# टेक्स्ट जनरेशन एप्लिकेशन बनाना

[![टेक्स्ट जनरेशन एप्लिकेशन बनाना](../../../translated_images/hi/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(इस पाठ का वीडियो देखने के लिए ऊपर दी गई छवि पर क्लिक करें)_

इस पाठ्यक्रम में आपने अब तक देखा है कि प्रॉम्प्ट जैसी मूल अवधारणाएँ और यहाँ तक कि "प्रॉम्प्ट इंजीनियरिंग" नाम का एक पूरा विषय भी है। ChatGPT, Office 365, Microsoft Power Platform और अन्य कई टूल काम पूरा करने के लिए प्रॉम्प्ट का उपयोग करने में आपकी मदद करते हैं।

किसी ऐप में ऐसा अनुभव जोड़ने के लिए आपको प्रॉम्प्ट और कम्प्लीशन जैसी अवधारणाएँ समझनी होंगी और काम करने के लिए एक लाइब्रेरी चुननी होगी। इस अध्याय में आप यही सीखेंगे।

## परिचय

इस अध्याय में आप:

- openai लाइब्रेरी और उसकी मूल अवधारणाओं के बारे में जानेंगे।
- openai का उपयोग करके एक टेक्स्ट जनरेशन ऐप बनाएँगे।
- समझेंगे कि टेक्स्ट जनरेशन ऐप बनाने के लिए प्रॉम्प्ट, टेम्परेचर और टोकन जैसी अवधारणाओं का उपयोग कैसे करें।

## सीखने के लक्ष्य

इस पाठ के अंत तक आप:

- समझा सकेंगे कि टेक्स्ट जनरेशन ऐप क्या है।
- openai का उपयोग करके टेक्स्ट जनरेशन ऐप बना सकेंगे।
- अलग-अलग आउटपुट पाने के लिए अपने ऐप में अधिक या कम टोकन इस्तेमाल करने का कॉन्फ़िगरेशन कर सकेंगे और टेम्परेचर भी बदल सकेंगे।

## टेक्स्ट जनरेशन ऐप क्या है?

आमतौर पर जब आप कोई ऐप बनाते हैं, तो उसका किसी न किसी तरह का इंटरफ़ेस होता है, जैसे:

- कमांड-आधारित। कंसोल ऐप ऐसे सामान्य ऐप हैं जिनमें आप कमांड टाइप करते हैं और वे कोई काम करते हैं। उदाहरण के लिए, `git` एक कमांड-आधारित ऐप है।
- यूज़र इंटरफ़ेस (UI)। कुछ ऐप में ग्राफ़िकल यूज़र इंटरफ़ेस होते हैं (GUIs) जहाँ आप बटन क्लिक करते हैं, टेक्स्ट डालते हैं, विकल्प चुनते हैं और अन्य काम करते हैं।

### कंसोल और UI ऐप सीमित होते हैं

इसकी तुलना ऐसे कमांड-आधारित ऐप से करें जिसमें आप कमांड टाइप करते हैं:

- **यह सीमित होता है**। आप कोई भी कमांड टाइप नहीं कर सकते, केवल वे कमांड जो ऐप सपोर्ट करता है।
- **भाषा-विशिष्ट**। कुछ ऐप कई भाषाओं को सपोर्ट करते हैं, लेकिन डिफ़ॉल्ट रूप से ऐप किसी खास भाषा के लिए बनाया जाता है, भले ही आप और भाषाओं का सपोर्ट जोड़ सकते हों।

### टेक्स्ट जनरेशन ऐप के फायदे

तो टेक्स्ट जनरेशन ऐप अलग कैसे है?

टेक्स्ट जनरेशन ऐप में आपको अधिक लचीलापन मिलता है; आप कुछ तय कमांड या किसी खास इनपुट भाषा तक सीमित नहीं होते। इसके बजाय, आप ऐप से बातचीत करने के लिए प्राकृतिक भाषा का उपयोग कर सकते हैं। एक और फायदा यह है कि आप ऐसे डेटा स्रोत से बातचीत कर रहे होते हैं जिसे जानकारी के विशाल संग्रह पर प्रशिक्षित किया गया है, जबकि पारंपरिक ऐप डेटाबेस में मौजूद जानकारी तक सीमित हो सकता है।

### मैं टेक्स्ट जनरेशन ऐप से क्या बना सकता हूँ?

आप कई चीज़ें बना सकते हैं। उदाहरण के लिए:

- **चैटबॉट**। आपकी कंपनी और उसके उत्पादों जैसे विषयों पर सवालों के जवाब देने वाला चैटबॉट एक अच्छा विकल्प हो सकता है।
- **सहायक**। LLMs टेक्स्ट का सारांश बनाने, उससे जानकारी निकालने और रिज़्यूमे जैसे टेक्स्ट तैयार करने सहित कई कामों में बहुत अच्छे हैं।
- **कोड असिस्टेंट**। आप जिस लैंग्वेज मॉडल का उपयोग करते हैं, उसके आधार पर आप कोड लिखने में मदद करने वाला कोड असिस्टेंट बना सकते हैं। उदाहरण के लिए, कोड लिखने में मदद के लिए आप GitHub Copilot और ChatGPT जैसे उत्पादों का उपयोग कर सकते हैं।

## मैं शुरुआत कैसे कर सकता हूँ?

आपको किसी LLM के साथ एकीकरण का तरीका ढूँढ़ना होगा, जिसके लिए आमतौर पर दो तरीके होते हैं:

- API का उपयोग करें। इसमें आप अपने प्रॉम्प्ट के साथ वेब अनुरोध बनाते हैं और जवाब में जनरेट किया गया टेक्स्ट प्राप्त करते हैं।
- लाइब्रेरी का उपयोग करें। लाइब्रेरी API कॉल को समाहित करके उनका उपयोग आसान बनाती हैं।

## लाइब्रेरी/SDKs

LLMs के साथ काम करने के लिए कुछ प्रसिद्ध लाइब्रेरी हैं, जैसे:

- **openai**, यह लाइब्रेरी आपके मॉडल से जुड़ना और प्रॉम्प्ट भेजना आसान बनाती है।

इसके अलावा अधिक उच्च स्तर पर काम करने वाली लाइब्रेरी भी हैं, जैसे:

- **Langchain**। Langchain एक प्रसिद्ध लाइब्रेरी है और Python को सपोर्ट करती है।
- **Semantic Kernel**। Semantic Kernel, Microsoft की एक लाइब्रेरी है जो C#, Python और Java भाषाओं को सपोर्ट करती है।

## openai का उपयोग करके पहला ऐप

आइए देखें कि हम अपना पहला ऐप कैसे बना सकते हैं, हमें किन लाइब्रेरी की ज़रूरत है, कितना काम करना होगा और अन्य बातें।

### openai इंस्टॉल करें

OpenAI या Azure OpenAI के साथ काम करने के लिए कई लाइब्रेरी उपलब्ध हैं। C#, Python, JavaScript, Java और अन्य कई प्रोग्रामिंग भाषाओं का उपयोग भी संभव है। हमने `openai` Python लाइब्रेरी का उपयोग चुना है, इसलिए हम इसे इंस्टॉल करने के लिए `pip` का उपयोग करेंगे।

```bash
pip install openai
```

### रिसोर्स बनाएँ

आपको निम्नलिखित चरण पूरे करने होंगे:

- Azure पर एक अकाउंट बनाएँ [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI का एक्सेस प्राप्त करें। यहाँ जाएँ: [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) और एक्सेस का अनुरोध करें।

  > [!NOTE]
  > लिखे जाने के समय, Azure OpenAI का एक्सेस पाने के लिए आवेदन करना आवश्यक है।

- Python इंस्टॉल करें <https://www.python.org/>
- Azure OpenAI Service रिसोर्स बनाया हो। इसके लिए यह गाइड देखें: [रिसोर्स बनाना](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API कुंजी और एंडपॉइंट ढूँढ़ें

अब आपको अपनी `openai` लाइब्रेरी को बताना होगा कि कौन-सी API कुंजी इस्तेमाल करनी है। अपनी API कुंजी ढूँढ़ने के लिए, अपने Azure OpenAI रिसोर्स के "Keys and Endpoint" सेक्शन में जाएँ और "Key 1" का मान कॉपी करें।

![Azure Portal में Keys and Endpoint रिसोर्स ब्लेड](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

अब जब आपने यह जानकारी कॉपी कर ली है, तो आइए लाइब्रेरी को इसका उपयोग करने के निर्देश दें।

> [!NOTE]
> अपनी API कुंजी को कोड से अलग रखना अच्छा है। आप एनवायरनमेंट वेरिएबल का उपयोग करके ऐसा कर सकते हैं।
>
> - एनवायरनमेंट वेरिएबल `OPENAI_API_KEY` को अपनी API कुंजी पर सेट करें।
>   `export OPENAI_API_KEY='sk-...'`

### Azure का कॉन्फ़िगरेशन सेट करें

यदि आप Azure OpenAI का उपयोग कर रहे हैं (अब Microsoft Foundry का हिस्सा), तो कॉन्फ़िगरेशन इस तरह सेट करें। हम मानक `OpenAI` क्लाइंट को Azure OpenAI के `/openai/v1/` एंडपॉइंट की ओर निर्देशित करके उपयोग करते हैं, जो Responses API के साथ काम करता है और जिसे इसकी ज़रूरत नहीं होती: `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

ऊपर हम निम्नलिखित सेट कर रहे हैं:

- `api_key`, यह आपकी API कुंजी है जो Azure Portal या Microsoft Foundry पोर्टल में मिलती है।
- `base_url`, यह आपका Foundry रिसोर्स एंडपॉइंट है जिसके अंत में `/openai/v1/` जोड़ा गया है। स्थिर v1 एंडपॉइंट OpenAI और Azure OpenAI दोनों पर काम करता है और इसमें प्रबंधन की ज़रूरत नहीं होती: `api_version` ।

> [!NOTE] > `os.environ` एनवायरनमेंट वेरिएबल पढ़ता है। आप इसका उपयोग ऐसे एनवायरनमेंट वेरिएबल पढ़ने के लिए कर सकते हैं जैसे `AZURE_OPENAI_API_KEY` और `AZURE_OPENAI_ENDPOINT`। इन एनवायरनमेंट वेरिएबल को अपने टर्मिनल में या ऐसी लाइब्रेरी का उपयोग करके सेट करें जैसे `dotenv`.

## टेक्स्ट जनरेट करें

टेक्स्ट जनरेट करने के लिए Responses API का उपयोग इस मेथड के ज़रिए किया जाता है: `responses.create` । यहाँ एक उदाहरण है:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

ऊपर दिए गए कोड में हम एक रिस्पॉन्स बनाते हैं और उसमें वह मॉडल और प्रॉम्प्ट पास करते हैं जिसका उपयोग करना चाहते हैं। फिर हम जनरेट किया गया टेक्स्ट इसके ज़रिए प्रिंट करते हैं: `response.output_text`.

### कई चरणों वाली बातचीत

Responses API एकल-चरण टेक्स्ट जनरेशन और कई चरणों वाले चैटबॉट, दोनों के लिए उपयुक्त है। बातचीत बनाने के लिए आप इसमें संदेशों की एक सूची देते हैं: `input` ।

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

इस कार्यक्षमता के बारे में आगे आने वाले अध्याय में और जानकारी मिलेगी।

## अभ्यास - आपका पहला टेक्स्ट जनरेशन ऐप

अब जब हमने openai को सेट अप और कॉन्फ़िगर करना सीख लिया है, तो अपना पहला टेक्स्ट जनरेशन ऐप बनाने का समय है। अपना ऐप बनाने के लिए इन चरणों का पालन करें:

1. एक वर्चुअल एनवायरनमेंट बनाएँ और openai इंस्टॉल करें:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > यदि आप Windows का उपयोग कर रहे हैं, तो इसे टाइप करें: `venv\Scripts\activate` इसके बजाय: `source venv/bin/activate`.

   > [!NOTE]
   > अपनी Azure OpenAI कुंजी ढूँढ़ने के लिए यहाँ जाएँ: [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) और इसे खोजें: `Open AI` और इसे चुनें: `Open AI resource` और फिर इसे चुनें: `Keys and Endpoint` और इसका मान कॉपी करें: `Key 1` ।

1. एक _app.py_ फ़ाइल बनाएँ और उसमें निम्नलिखित कोड डालें:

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
   > यदि आप सामान्य OpenAI का उपयोग कर रहे हैं (Azure नहीं), तो इसका उपयोग करें: `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (बिना `base_url`) और डिप्लॉयमेंट नाम के बजाय ऐसा मॉडल नाम पास करें जैसे `gpt-5-mini` ।

   आपको निम्नलिखित जैसा आउटपुट दिखना चाहिए:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## अलग-अलग कामों के लिए अलग-अलग तरह के प्रॉम्प्ट

अब आपने देख लिया है कि प्रॉम्प्ट का उपयोग करके टेक्स्ट कैसे जनरेट किया जाता है। आपके पास एक चालू प्रोग्राम भी है जिसे आप अलग-अलग तरह का टेक्स्ट जनरेट करने के लिए संशोधित और परिवर्तित कर सकते हैं।

प्रॉम्प्ट का उपयोग हर तरह के काम के लिए किया जा सकता है। उदाहरण के लिए:

- **किसी प्रकार का टेक्स्ट जनरेट करना**। उदाहरण के लिए, आप कविता, क्विज़ के लिए प्रश्न आदि जनरेट कर सकते हैं।
- **जानकारी खोजना**। आप जानकारी खोजने के लिए प्रॉम्प्ट का उपयोग कर सकते हैं, जैसे यह उदाहरण: 'वेब डेवलपमेंट में CORS का क्या अर्थ है?'।
- **कोड जनरेट करना**। आप कोड जनरेट करने के लिए प्रॉम्प्ट का उपयोग कर सकते हैं, जैसे ईमेल की वैधता जाँचने के लिए रेगुलर एक्सप्रेशन बनाना या फिर वेब ऐप जैसा पूरा प्रोग्राम ही जनरेट करना।

## एक अधिक व्यावहारिक उपयोग: रेसिपी जनरेटर

कल्पना करें कि आपके घर में कुछ सामग्री है और आप कुछ पकाना चाहते हैं। इसके लिए आपको एक रेसिपी चाहिए। रेसिपी खोजने का एक तरीका सर्च इंजन का उपयोग करना है या आप इसके लिए किसी LLM का उपयोग कर सकते हैं।

आप ऐसा प्रॉम्प्ट लिख सकते हैं:

> "मुझे निम्नलिखित सामग्री से बनने वाले व्यंजनों की 5 रेसिपी दिखाएँ: चिकन, आलू और गाजर। हर रेसिपी के लिए उपयोग की गई सारी सामग्री की सूची दें"

ऊपर दिए गए प्रॉम्प्ट के आधार पर आपको ऐसा जवाब मिल सकता है:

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

यह परिणाम अच्छा है, अब मुझे पता है कि क्या पकाना है। इस स्तर पर ये सुधार उपयोगी हो सकते हैं:

- उन सामग्रियों को हटाना जो मुझे पसंद नहीं हैं या जिनसे मुझे एलर्जी है।
- यदि घर में सारी सामग्री न हो, तो खरीदारी की सूची बनाना।

ऊपर दी गई स्थितियों के लिए आइए एक अतिरिक्त प्रॉम्प्ट जोड़ें:

> "कृपया लहसुन वाली रेसिपी हटा दें क्योंकि मुझे उससे एलर्जी है और उसकी जगह कोई दूसरी रेसिपी दें। साथ ही, रेसिपी के लिए खरीदारी की सूची बनाएँ, यह ध्यान में रखते हुए कि मेरे घर में चिकन, आलू और गाजर पहले से हैं।"

अब आपके पास एक नया परिणाम है, अर्थात:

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

ये आपकी पाँच रेसिपी हैं, जिनमें लहसुन का ज़िक्र नहीं है। साथ ही, घर में पहले से मौजूद सामग्री को ध्यान में रखते हुए आपके पास खरीदारी की सूची भी है।

## अभ्यास - रेसिपी जनरेटर बनाएँ

अब जब हमने एक परिदृश्य देखा है, तो उसके अनुसार कोड लिखते हैं। ऐसा करने के लिए इन चरणों का पालन करें:

1. मौजूदा _app.py_ फ़ाइल को शुरुआती बिंदु के रूप में उपयोग करें
1. इस वेरिएबल को ढूँढ़ें: `prompt` और उसका कोड निम्नलिखित में बदलें:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   यदि आप अब कोड चलाते हैं, तो आपको ऐसा आउटपुट दिखना चाहिए:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ध्यान दें, आपका LLM गैर-नियतात्मक है, इसलिए हर बार प्रोग्राम चलाने पर आपको अलग परिणाम मिल सकते हैं।

   बढ़िया, आइए देखें कि हम इसे कैसे बेहतर बना सकते हैं। इसके लिए हम यह सुनिश्चित करना चाहते हैं कि कोड लचीला हो, ताकि सामग्री और रेसिपी की संख्या को बेहतर बनाया और बदला जा सके।

1. आइए कोड को इस तरह बदलें:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   कोड को जाँचने के लिए चलाने पर परिणाम कुछ ऐसा दिख सकता है:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### फ़िल्टर और खरीदारी की सूची जोड़कर सुधार करें

अब हमारे पास रेसिपी बनाने में सक्षम एक चालू ऐप है। यह लचीला भी है क्योंकि यह रेसिपी की संख्या और इस्तेमाल होने वाली सामग्री, दोनों के लिए उपयोगकर्ता के इनपुट पर निर्भर करता है।

इसे और बेहतर बनाने के लिए हम निम्नलिखित जोड़ना चाहते हैं:

- **सामग्री फ़िल्टर करके हटाना**। हम उन सामग्रियों को हटाना चाहते हैं जो हमें पसंद नहीं हैं या जिनसे हमें एलर्जी है। यह बदलाव करने के लिए हम अपने मौजूदा प्रॉम्प्ट को संपादित करके उसके अंत में इस तरह फ़िल्टर की शर्त जोड़ सकते हैं:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  ऊपर हम प्रॉम्प्ट के अंत में इसे जोड़ते हैं: `{filter}` और उपयोगकर्ता से फ़िल्टर का मान भी लेते हैं।

  अब प्रोग्राम चलाते समय इनपुट का एक उदाहरण ऐसा दिख सकता है:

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

  जैसा कि आप देख सकते हैं, दूध वाली सभी रेसिपी फ़िल्टर करके हटा दी गई हैं। लेकिन यदि आपको लैक्टोज से परेशानी है, तो आप चीज़ वाली रेसिपी भी हटाना चाहेंगे, इसलिए स्पष्ट होना ज़रूरी है।

- **खरीदारी की सूची बनाना**। हम घर में पहले से मौजूद सामग्री को ध्यान में रखते हुए खरीदारी की सूची बनाना चाहते हैं।

  इस कार्यक्षमता के लिए हम या तो सब कुछ एक ही प्रॉम्प्ट में हल करने की कोशिश कर सकते हैं या इसे दो प्रॉम्प्ट में बाँट सकते हैं। आइए दूसरा तरीका आज़माएँ। यहाँ हम एक अतिरिक्त प्रॉम्प्ट जोड़ने का सुझाव दे रहे हैं, लेकिन इसे काम करने के लिए हमें पहले प्रॉम्प्ट का परिणाम दूसरे प्रॉम्प्ट में संदर्भ के रूप में जोड़ना होगा।

  कोड में वह हिस्सा ढूँढ़ें जो पहले प्रॉम्प्ट का परिणाम प्रिंट करता है और उसके नीचे निम्नलिखित कोड जोड़ें:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  निम्नलिखित बातों पर ध्यान दें:

  1. हम पहले प्रॉम्प्ट का परिणाम नए प्रॉम्प्ट में जोड़कर एक नया प्रॉम्प्ट बना रहे हैं:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. हम एक नया अनुरोध करते हैं, लेकिन पहले प्रॉम्प्ट में माँगे गए टोकन की संख्या को भी ध्यान में रखते हैं, इसलिए इस बार हम कहते हैं कि `max_output_tokens` 1200 है।

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     इस कोड को चलाने पर अब हमें निम्नलिखित आउटपुट मिलता है:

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

अब तक हमारे पास ऐसा कोड है जो काम करता है, लेकिन चीज़ों को और बेहतर बनाने के लिए हमें कुछ बदलाव करने चाहिए। हमें ये काम करने चाहिए:

- **सीक्रेट को कोड से अलग रखें**जैसे API key। सीक्रेट कोड में नहीं होने चाहिए और उन्हें किसी सुरक्षित जगह पर संग्रहीत करना चाहिए। सीक्रेट को कोड से अलग रखने के लिए, हम एनवायरनमेंट वेरिएबल और ऐसी लाइब्रेरी का उपयोग कर सकते हैं `python-dotenv` जो उन्हें फ़ाइल से लोड करती हैं। कोड में यह कुछ ऐसा दिखेगा:

  1. एक `.env` फ़ाइल बनाएँ, जिसमें यह सामग्री हो:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > ध्यान दें, Microsoft Foundry में Azure OpenAI के लिए, आपको इसके बजाय ये एनवायरनमेंट वेरिएबल सेट करने होंगे:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     कोड में, आप एनवायरनमेंट वेरिएबल इस तरह लोड करेंगे:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **टोकन की लंबाई पर एक बात**. हमें इस बात पर विचार करना चाहिए कि मनचाहा टेक्स्ट बनाने के लिए हमें कितने टोकन चाहिए। टोकन की कीमत चुकानी पड़ती है, इसलिए जहाँ संभव हो, हमें इस्तेमाल किए जाने वाले टोकनों की संख्या कम रखने की कोशिश करनी चाहिए। उदाहरण के लिए, क्या हम प्रॉम्प्ट को इस तरह लिख सकते हैं कि कम टोकन इस्तेमाल हों?

  इस्तेमाल किए जाने वाले टोकन बदलने के लिए, आप `max_output_tokens` पैरामीटर का उपयोग कर सकते हैं। उदाहरण के लिए, अगर आप 100 टोकन इस्तेमाल करना चाहते हैं, तो यह करेंगे:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **टेम्परेचर के साथ प्रयोग करना**. टेम्परेचर ऐसी चीज़ है जिसका हमने अब तक ज़िक्र नहीं किया है, लेकिन यह हमारे प्रोग्राम के प्रदर्शन को समझने के लिए एक अहम संदर्भ है। टेम्परेचर का मान जितना ज़्यादा होगा, आउटपुट उतना ही यादृच्छिक होगा। इसके उलट, टेम्परेचर का मान जितना कम होगा, आउटपुट उतना ही अनुमानित होगा। विचार करें कि आप अपने आउटपुट में विविधता चाहते हैं या नहीं।

  टेम्परेचर बदलने के लिए, आप `temperature` पैरामीटर का उपयोग कर सकते हैं। उदाहरण के लिए, अगर आप 0.5 का टेम्परेचर इस्तेमाल करना चाहते हैं, तो यह करेंगे:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > ध्यान दें, मान 1.0 के जितना करीब होगा, आउटपुट में उतनी ही ज़्यादा विविधता होगी।

- **रीज़निंग मॉडल `temperature`**. 2026 में यह एक अहम बदलाव है। Microsoft Foundry पर मौजूदा, जिन मॉडल की अवधि समाप्त नहीं हुई है, वे हैं **रीज़निंग मॉडल** (GPT-5 परिवार, o-series) - और वे **समर्थन नहीं करते `temperature` या `top_p`** (और न ही `max_tokens`; इनका उपयोग करें `max_output_tokens`)अगर आप `temperature` को `gpt-5-mini` भेजेंगे, तो आपको "parameter not supported" त्रुटि मिलेगी। इसलिए ऊपर दिए गए टेम्परेचर उदाहरण को आज़माने के लिए, ऐसा मॉडल चुनें जो अब भी सैंपलिंग नियंत्रणों का समर्थन करता हो - उदाहरण के लिए, कोई ओपन **Llama** मॉडल, जैसे `Llama-3.3-70B-Instruct` से [Microsoft Foundry मॉडल कैटलॉग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)जिसे Foundry Models के ज़रिए कॉल किया जाता है / Azure AI Inference एंडपॉइंट (उसी तरह जैसे `githubmodels-*` सैंपल)। GPT-5 जैसे रीज़निंग मॉडल के लिए, आप आउटपुट को दूसरे तरीक़े से निर्देशित करते हैं:
  - **प्रॉम्प्ट इंजीनियरिंग** - स्पष्ट निर्देश, उदाहरण और संरचित आउटपुट (पाठ देखें [04 - प्रॉम्प्ट इंजीनियरिंग](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) वही काम करते हैं, जो पहले सैंपलिंग नियंत्रणों से किया जाता था।
  - **रीज़निंग नियंत्रण** - रीज़निंग प्रयास जैसे पैरामीटर/और जवाब की लंबाई, रीज़निंग की गहराई और विलंब तथा लागत के बीच संतुलन बनाते हैं।

  संक्षेप में: `temperature`/`top_p` अब भी कई मॉडलों में मान्य हैं (Llama, Mistral, Phi और GPT-4.x परिवार - हालाँकि GPT-4.x का समर्थन समाप्त किया जा रहा है)लेकिन आगे की दिशा प्रॉम्प्ट इंजीनियरिंग + GPT-5 जैसे रीज़निंग मॉडल पर रीज़निंग नियंत्रणों की ओर है।

## असाइनमेंट

इस असाइनमेंट के लिए, आप तय कर सकते हैं कि क्या बनाना है।

यहाँ कुछ सुझाव दिए गए हैं:

- रेसिपी जनरेटर ऐप में बदलाव करके इसे और बेहतर बनाएँ। टेम्परेचर के मानों और प्रॉम्प्ट के साथ प्रयोग करें और देखें कि आप क्या बना पाते हैं।
- एक "स्टडी बडी" बनाएँ। यह ऐप किसी विषय, जैसे Python, के बारे में सवालों के जवाब दे सके। उदाहरण के लिए, आप "Python में कोई खास विषय क्या है?" जैसे प्रॉम्प्ट दे सकते हैं, या ऐसा प्रॉम्प्ट दे सकते हैं जिसमें किसी खास विषय का कोड दिखाने को कहा गया हो।
- इतिहास बॉट बनाएँ और इतिहास को जीवंत करें। बॉट को किसी खास ऐतिहासिक व्यक्ति की भूमिका निभाने का निर्देश दें और उससे उसके जीवन और समय के बारे में सवाल पूछें।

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

### इतिहास बॉट

यहाँ कुछ प्रॉम्प्ट दिए गए हैं जिनका आप उपयोग कर सकते हैं:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## ज्ञान जाँच

टेम्परेचर की अवधारणा क्या करती है?

1. यह नियंत्रित करता है कि आउटपुट कितना यादृच्छिक होगा।
1. यह नियंत्रित करता है कि जवाब कितना बड़ा होगा।
1. यह नियंत्रित करता है कि कितने टोकन इस्तेमाल होंगे।

## 🚀 चुनौती

असाइनमेंट पर काम करते समय, टेम्परेचर को अलग-अलग करके देखें। इसे 0, 0.5 और 1 पर सेट करके देखें। याद रखें कि 0 में सबसे कम और 1 में सबसे ज़्यादा विविधता होती है। आपके ऐप के लिए कौन-सा मान सबसे अच्छा काम करता है?

## बहुत बढ़िया काम! अपनी सीख जारी रखें

इस पाठ को पूरा करने के बाद, अपनी जनरेटिव AI की जानकारी को और बेहतर बनाने के लिए [जनरेटिव AI लर्निंग संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) देखें!

पाठ 7 पर जाएँ, जहाँ हम देखेंगे कि कैसे [चैट ऐप्लिकेशन बनाएँ](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->