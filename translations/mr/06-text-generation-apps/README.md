# मजकूर निर्मिती ॲप्लिकेशन्स तयार करणे

[![मजकूर निर्मिती ॲप्लिकेशन्स तयार करणे](../../../translated_images/mr/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(या धड्याचा व्हिडिओ पाहण्यासाठी वरील प्रतिमेवर क्लिक करा)_

या अभ्यासक्रमात आतापर्यंत तुम्ही प्रॉम्प्टसारख्या मूलभूत संकल्पना आणि अगदी "प्रॉम्प्ट इंजिनिअरिंग" नावाची एक संपूर्ण शाखा पाहिली आहे. ChatGPT, Office 365, Microsoft Power Platform यांसारखी अनेक साधने कामे पूर्ण करण्यासाठी प्रॉम्प्ट वापरण्यास मदत करतात.

ॲपमध्ये असा अनुभव जोडण्यासाठी तुम्हाला प्रॉम्प्ट आणि कम्प्लीशन यांसारख्या संकल्पना समजून घेणे आणि वापरण्यासाठी लायब्ररी निवडणे आवश्यक आहे. या प्रकरणात तुम्ही नेमके तेच शिकाल.

## परिचय

या प्रकरणात तुम्ही:

- openai लायब्ररी आणि तिच्या मूलभूत संकल्पनांबद्दल शिकाल.
- openai वापरून मजकूर निर्मिती ॲप तयार कराल.
- मजकूर निर्मिती ॲप तयार करण्यासाठी प्रॉम्प्ट, तापमान आणि टोकन यांसारख्या संकल्पना कशा वापरायच्या ते समजून घ्याल.

## शिकण्याची उद्दिष्टे

हा धडा पूर्ण झाल्यावर तुम्ही:

- मजकूर निर्मिती ॲप म्हणजे काय ते स्पष्ट करू शकाल.
- openai वापरून मजकूर निर्मिती ॲप तयार करू शकाल.
- विविध प्रकारचे आउटपुट मिळवण्यासाठी ॲपमध्ये कमी किंवा जास्त टोकन वापरण्याची आणि तापमान बदलण्याची संरचना करू शकाल.

## मजकूर निर्मिती ॲप म्हणजे काय?

साधारणपणे तुम्ही ॲप तयार करता तेव्हा त्यात पुढीलप्रमाणे काही प्रकारचा इंटरफेस असतो:

- कमांड-आधारित. कन्सोल ॲप्स ही अशी नेहमीची ॲप्स आहेत ज्यात तुम्ही कमांड टाइप करता आणि ती एखादे कार्य करतात. उदाहरणार्थ, `git` हे कमांड-आधारित ॲप आहे.
- वापरकर्ता इंटरफेस (UI). काही ॲप्समध्ये ग्राफिकल वापरकर्ता इंटरफेस असतात (GUIs) ज्यात तुम्ही बटणे क्लिक करता, मजकूर प्रविष्ट करता, पर्याय निवडता आणि बरेच काही करता.

### कन्सोल आणि UI ॲप्स मर्यादित असतात

तुम्ही कमांड टाइप करता अशा कमांड-आधारित ॲपशी याची तुलना करा:

- **ते मर्यादित असते**. तुम्ही कोणतीही कमांड टाइप करू शकत नाही, तर फक्त ॲप समर्थन देत असलेल्या कमांडच वापरू शकता.
- **भाषा-विशिष्ट**. काही ॲप्स अनेक भाषांना समर्थन देतात, पण आणखी भाषांचे समर्थन जोडता येत असले तरी ॲप मूलतः एका विशिष्ट भाषेसाठी तयार केलेले असते.

### मजकूर निर्मिती ॲप्सचे फायदे

मग मजकूर निर्मिती ॲप वेगळे कसे असते?

मजकूर निर्मिती ॲपमध्ये तुम्हाला अधिक लवचिकता असते; तुम्ही ठराविक कमांड किंवा विशिष्ट इनपुट भाषेपुरते मर्यादित नसता. त्याऐवजी तुम्ही ॲपशी संवाद साधण्यासाठी नैसर्गिक भाषा वापरू शकता. आणखी एक फायदा म्हणजे तुम्ही माहितीच्या विशाल संग्रहावर प्रशिक्षित केलेल्या डेटा स्रोताशी संवाद साधत असता, तर पारंपरिक ॲप डेटाबेसमध्ये असलेल्या माहितीपुरते मर्यादित असू शकते.

### मजकूर निर्मिती ॲप वापरून मी काय तयार करू शकतो?

तुम्ही अनेक गोष्टी तयार करू शकता. उदाहरणार्थ:

- **चॅटबॉट**. तुमची कंपनी आणि तिची उत्पादने यांसारख्या विषयांवरील प्रश्नांची उत्तरे देणारा चॅटबॉट हा एक चांगला पर्याय असू शकतो.
- **मदतनीस**. मजकुराचा सारांश तयार करणे, त्यातून महत्त्वाची माहिती मिळवणे, रेझ्युमेसारखा मजकूर तयार करणे आणि इतर अनेक गोष्टींमध्ये LLMs उत्कृष्ट असतात.
- **कोड सहाय्यक**. तुम्ही वापरत असलेल्या भाषा मॉडेलनुसार, कोड लिहिण्यास मदत करणारा कोड सहाय्यक तयार करू शकता. उदाहरणार्थ, कोड लिहिण्यासाठी तुम्ही GitHub Copilot तसेच ChatGPT सारखे उत्पादन वापरू शकता.

## मी सुरुवात कशी करू शकतो?

तुम्हाला LLM सोबत एकत्रीकरण करण्याचा मार्ग शोधावा लागेल. यासाठी साधारणपणे पुढील दोन पद्धती असतात:

- API वापरा. यात तुम्ही तुमच्या प्रॉम्प्टसह वेब रिक्वेस्ट तयार करता आणि प्रतिसादात तयार केलेला मजकूर मिळवता.
- लायब्ररी वापरा. लायब्ररी API कॉल्स एकत्रित करून त्यांचा वापर सोपा करतात.

Microsoft Foundry साठी, डिप्लॉय करण्यापूर्वी या सूचनांचे पालन करा: [प्रदाता आणि जीवनचक्र सेटअप](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
स्वतंत्र [Python रेसिपी नमुना](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
अनुमत रिसोर्स की किंवा [कीलेस Microsoft Entra ID प्रमाणीकरणाला समर्थन देतो](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
प्रमाणीकरणातील हा बदल फक्त या स्क्रिप्टला लागू होतो; notebooks आणि
TypeScript उदाहरणांमध्ये दस्तऐवजीकरणात नमूद केलेला की-आधारित सेटअपच कायम आहे.

## लायब्ररी/SDKs

LLMs सोबत काम करण्यासाठी काही प्रसिद्ध लायब्ररी आहेत, जसे की:

- **openai**, ही लायब्ररी तुमच्या मॉडेलशी कनेक्ट होणे आणि प्रॉम्प्ट पाठवणे सोपे करते.

त्यानंतर उच्च स्तरावर काम करणाऱ्या लायब्ररी आहेत, जसे की:

- **Langchain**. Langchain प्रसिद्ध आहे आणि Python ला समर्थन देते.
- **Semantic Kernel**. Semantic Kernel ही Microsoft ची लायब्ररी असून ती C#, Python आणि Java या भाषांना समर्थन देते.

## openai वापरून पहिले ॲप

आपण आपले पहिले ॲप कसे तयार करू शकतो, कोणत्या लायब्ररी लागतील, किती काम करावे लागेल इत्यादी पाहूया.

### openai इन्स्टॉल करा

OpenAI किंवा Azure OpenAI शी संवाद साधण्यासाठी अनेक लायब्ररी उपलब्ध आहेत. C#, Python, JavaScript, Java आणि इतर अनेक प्रोग्रामिंग भाषाही वापरता येतात. आपण `openai` Python लायब्ररी वापरण्याचे निवडले आहे, म्हणून ती इन्स्टॉल करण्यासाठी `pip` वापरू.

```bash
pip install openai
```

### रिसोर्स तयार करा

तुम्हाला पुढील पायऱ्या पूर्ण कराव्या लागतील:

- Azure वर खाते तयार करा [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI साठी प्रवेश मिळवा. येथे जा: [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) आणि प्रवेशासाठी विनंती करा.

  > [!NOTE]
  > हे लिहिताना, Azure OpenAI साठी प्रवेश मिळवण्यासाठी अर्ज करावा लागतो.

- Python इन्स्टॉल करा <https://www.python.org/>
- Azure OpenAI Service रिसोर्स तयार केलेला असावा. कसा तयार करायचा यासाठी हे मार्गदर्शन पाहा: [रिसोर्स तयार करा](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API की आणि एंडपॉइंट शोधा

या टप्प्यावर तुम्हाला तुमच्या `openai` लायब्ररीला कोणती API की वापरायची ते सांगावे लागेल. API की शोधण्यासाठी तुमच्या Azure OpenAI रिसोर्सच्या "Keys and Endpoint" विभागात जा आणि "Key 1" चे मूल्य कॉपी करा.

![Azure Portal मधील Keys and Endpoint रिसोर्स ब्लेड](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

आता ही माहिती कॉपी केली आहे, त्यामुळे ती वापरण्याची सूचना लायब्ररींना देऊया.

> [!NOTE]
> API की तुमच्या कोडपासून वेगळी ठेवणे योग्य आहे. तुम्ही पर्यावरण व्हेरिएबल्स वापरून हे करू शकता.
>
> - पर्यावरण व्हेरिएबल सेट करा: `OPENAI_API_KEY` त्याचे मूल्य तुमची API की ठेवा.
>   `export OPENAI_API_KEY='sk-...'`

### Azure संरचना सेट करा

तुम्ही Azure OpenAI वापरत असल्यास (आता Microsoft Foundry चा भाग), संरचना पुढीलप्रमाणे सेट करा. आपण मानक `OpenAI` क्लायंट Azure OpenAI च्या `/openai/v1/` एंडपॉइंटकडे निर्देशित करून वापरतो. तो Responses API सोबत काम करतो आणि त्याला याची गरज नसते: `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

वर आपण पुढील गोष्टी सेट करत आहोत:

- `api_key`, ही Azure Portal किंवा Microsoft Foundry पोर्टलमध्ये मिळणारी तुमची API की आहे.
- `base_url`, हा तुमच्या Foundry रिसोर्सचा एंडपॉइंट आहे, ज्याला `/openai/v1/` जोडलेले आहे. स्थिर v1 एंडपॉइंट OpenAI आणि Azure OpenAI या दोन्हींवर काम करतो आणि त्याला याचे व्यवस्थापन आवश्यक नसते: `api_version` .

> [!NOTE] > `os.environ` पर्यावरण व्हेरिएबल्स वाचते. तुम्ही त्याचा वापर करून यांसारखी पर्यावरण व्हेरिएबल्स वाचू शकता: `AZURE_OPENAI_API_KEY` आणि `AZURE_OPENAI_ENDPOINT`. तुमच्या टर्मिनलमध्ये किंवा यासारखी लायब्ररी वापरून ही पर्यावरण व्हेरिएबल्स सेट करा: `dotenv`.

## मजकूर तयार करा

मजकूर तयार करण्यासाठी Responses API ही `responses.create` मेथड वापरून वापरायची असते. हे एक उदाहरण आहे:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

वरील कोडमध्ये आपण प्रतिसाद तयार करतो आणि वापरायचे मॉडेल व प्रॉम्प्ट देतो. त्यानंतर तयार केलेला मजकूर याच्या मदतीने प्रिंट करतो: `response.output_text`.

### अनेक फेऱ्यांचे संवाद

Responses API एकाच फेरीत मजकूर तयार करणे आणि अनेक फेऱ्यांच्या चॅटबॉट्ससाठी चांगली आहे. संवाद तयार करण्यासाठी तुम्ही `input` मध्ये संदेशांची यादी देता:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

या कार्यक्षमतेबद्दल पुढील प्रकरणात अधिक माहिती मिळेल.

## सराव - तुमचे पहिले मजकूर निर्मिती ॲप

आता आपण openai चा सेटअप आणि संरचना कशी करायची ते शिकलो आहोत, त्यामुळे तुमचे पहिले मजकूर निर्मिती ॲप तयार करण्याची वेळ आली आहे. ॲप तयार करण्यासाठी या पायऱ्या पाळा:

1. व्हर्च्युअल वातावरण तयार करा आणि openai इन्स्टॉल करा:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > तुम्ही Windows वापरत असल्यास `venv\Scripts\activate` ऐवजी हे टाइप करा: `source venv/bin/activate`.

   > [!NOTE]
   > तुमची Azure OpenAI की शोधण्यासाठी येथे जा: [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) आणि शोधा: `Open AI` नंतर निवडा: `Open AI resource` आणि त्यानंतर निवडा: `Keys and Endpoint` आणि कॉपी करा: `Key 1` याचे मूल्य.

1. एक _app.py_ फाइल तयार करा आणि तिला पुढील कोड द्या:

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
   > तुम्ही थेट OpenAI वापरत असल्यास (Azure नाही), हे वापरा: `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (याशिवाय: `base_url`) आणि डिप्लॉयमेंटच्या नावाऐवजी यासारखे मॉडेल नाव द्या: `gpt-6-luna` . हे तपासा: [प्रदाता-विशिष्ट जीवनचक्र आढावा](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure आणि थेट OpenAI यांची वेळापत्रके वेगवेगळी आहेत.

   तुम्हाला पुढीलप्रमाणे आउटपुट दिसले पाहिजे:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## वेगवेगळ्या कामांसाठी वेगवेगळ्या प्रकारचे प्रॉम्प्ट

आता तुम्ही प्रॉम्प्ट वापरून मजकूर कसा तयार करायचा ते पाहिले आहे. वेगवेगळ्या प्रकारचा मजकूर तयार करण्यासाठी बदल करता येईल असा एक प्रोग्रामही तुम्ही चालू केला आहे.

प्रॉम्प्ट सर्व प्रकारच्या कामांसाठी वापरता येतात. उदाहरणार्थ:

- **विशिष्ट प्रकारचा मजकूर तयार करा**. उदाहरणार्थ, तुम्ही कविता, प्रश्नमंजुषेसाठी प्रश्न इत्यादी तयार करू शकता.
- **माहिती शोधा**. पुढील उदाहरणाप्रमाणे माहिती शोधण्यासाठी तुम्ही प्रॉम्प्ट वापरू शकता: 'वेब डेव्हलपमेंटमध्ये CORS म्हणजे काय?'.
- **कोड तयार करा**. कोड तयार करण्यासाठी तुम्ही प्रॉम्प्ट वापरू शकता. उदाहरणार्थ, ईमेलची वैधता तपासण्यासाठी रेग्युलर एक्सप्रेशन तयार करणे किंवा अगदी वेब ॲपसारखा संपूर्ण प्रोग्रामही तयार करणे शक्य आहे.

## अधिक व्यावहारिक उपयोग: रेसिपी जनरेटर

कल्पना करा की तुमच्याकडे घरी काही साहित्य आहे आणि तुम्हाला काहीतरी शिजवायचे आहे. त्यासाठी तुम्हाला रेसिपी हवी आहे. रेसिपी शोधण्यासाठी तुम्ही सर्च इंजिन किंवा LLM वापरू शकता.

तुम्ही असा प्रॉम्प्ट लिहू शकता:

> "पुढील साहित्य वापरून बनवता येतील अशा 5 पदार्थांच्या रेसिपी दाखवा: चिकन, बटाटे आणि गाजरे. प्रत्येक रेसिपीसाठी वापरलेल्या सर्व साहित्याची यादी द्या"

वरील प्रॉम्प्ट दिल्यावर तुम्हाला पुढीलप्रमाणे प्रतिसाद मिळू शकतो:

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

हा परिणाम छान आहे; काय शिजवायचे ते मला कळले. या टप्प्यावर पुढील सुधारणा उपयुक्त ठरू शकतात:

- मला आवडत नसलेले किंवा ज्यांची मला ॲलर्जी आहे असे पदार्थ वगळणे.
- घरी सर्व साहित्य उपलब्ध नसल्यास खरेदीची यादी तयार करणे.

वरील परिस्थितींसाठी आणखी एक प्रॉम्प्ट जोडूया:

> "मला लसणाची ॲलर्जी असल्याने कृपया लसूण असलेल्या रेसिपी काढून टाका आणि त्याऐवजी दुसरे काहीतरी वापरा. तसेच, माझ्याकडे घरी चिकन, बटाटे आणि गाजरे आधीच आहेत हे लक्षात घेऊन रेसिपींसाठी खरेदीची यादी तयार करा."

आता तुम्हाला पुढीलप्रमाणे नवीन निकाल मिळेल:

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

या आहेत तुमच्या पाच रेसिपी, ज्यांत लसणाचा उल्लेख नाही. तसेच तुमच्याकडे आधीच घरी काय आहे हे लक्षात घेऊन तयार केलेली खरेदीची यादीही आहे.

## सराव - रेसिपी जनरेटर तयार करा

आता आपण एक परिस्थिती पाहिली आहे, त्यामुळे दाखवलेल्या परिस्थितीनुसार कोड लिहूया. त्यासाठी या पायऱ्या पाळा:

1. सुरुवात करण्यासाठी विद्यमान _app.py_ फाइल वापरा
1. पुढील व्हेरिएबल शोधा: `prompt` आणि त्याचा कोड पुढीलप्रमाणे बदला:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   आता कोड चालवल्यास तुम्हाला पुढीलप्रमाणे आउटपुट दिसले पाहिजे:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > टीप: तुमचा LLM अदृढनिश्चयी आहे, त्यामुळे प्रत्येक वेळी प्रोग्राम चालवल्यावर तुम्हाला वेगवेगळे निकाल मिळू शकतात.

   छान, आता आपण आणखी सुधारणा कशा करू शकतो ते पाहूया. त्यासाठी कोड लवचिक असला पाहिजे, जेणेकरून साहित्य आणि रेसिपींची संख्या सुधारता व बदलता येईल.

1. कोड पुढीलप्रमाणे बदलूया:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   कोडची चाचणी घेताना पुढीलप्रमाणे दिसू शकते:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### फिल्टर आणि खरेदीची यादी जोडून सुधारणा करा

आता आपल्याकडे रेसिपी तयार करू शकणारे कार्यरत ॲप आहे. ते लवचिक आहे कारण रेसिपींची संख्या आणि वापरलेले साहित्य या दोन्हींसाठी ते वापरकर्त्याच्या इनपुटवर अवलंबून आहे.

ते आणखी सुधारण्यासाठी आपल्याला पुढील गोष्टी जोडायच्या आहेत:

- **साहित्य वगळा**. आपल्याला न आवडणारे किंवा ज्यांची ॲलर्जी आहे असे पदार्थ वगळता आले पाहिजेत. हा बदल करण्यासाठी आपण विद्यमान प्रॉम्प्ट संपादित करून त्याच्या शेवटी पुढीलप्रमाणे फिल्टर अट जोडू शकतो:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  वर आपण `{filter}` प्रॉम्प्टच्या शेवटी जोडतो आणि वापरकर्त्याकडून फिल्टरचे मूल्यही घेतो.

  प्रोग्राम चालवताना इनपुटचे उदाहरण आता पुढीलप्रमाणे असू शकते:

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

  तुम्ही पाहू शकता की दूध असलेल्या सर्व रेसिपी वगळल्या गेल्या आहेत. मात्र, तुम्हाला लॅक्टोज सहन होत नसेल, तर चीज असलेल्या रेसिपीही वगळाव्या लागतील; म्हणून स्पष्टपणे सांगणे आवश्यक आहे.

- **खरेदीची यादी तयार करा**. आपल्याकडे घरी आधीच काय आहे हे लक्षात घेऊन आपल्याला खरेदीची यादी तयार करायची आहे.

  या कार्यासाठी आपण सर्व काही एका प्रॉम्प्टमध्ये सोडवण्याचा प्रयत्न करू शकतो किंवा ते दोन प्रॉम्प्टमध्ये विभागू शकतो. दुसरी पद्धत वापरून पाहूया. येथे आपण आणखी एक प्रॉम्प्ट जोडण्याचे सुचवत आहोत, पण ते काम करण्यासाठी पहिल्या प्रॉम्प्टचा निकाल दुसऱ्या प्रॉम्प्टमध्ये संदर्भ म्हणून जोडावा लागेल.

  पहिल्या प्रॉम्प्टचा निकाल प्रिंट करणारा कोडमधील भाग शोधा आणि त्याखाली पुढील कोड जोडा:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  पुढील गोष्टी लक्षात घ्या:

  1. पहिल्या प्रॉम्प्टमधील परिणाम नव्या प्रॉम्प्टमध्ये जोडून आपण एक नवीन प्रॉम्प्ट तयार करत आहोत:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. आपण नवीन विनंती करतो, पण पहिल्या प्रॉम्प्टमध्ये मागितलेल्या टोकनची संख्याही लक्षात घेतो. त्यामुळे यावेळी आपण असे म्हणतो `max_output_tokens` 1200 आहे.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     हा कोड वापरून पाहिल्यावर, आता आपल्याला पुढील आउटपुट मिळते:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## तुमचा सेटअप सुधारा

आतापर्यंत आपल्याकडे कार्यरत कोड आहे, पण आणखी सुधारणा करण्यासाठी काही बदल करायला हवेत. आपण पुढील गोष्टी करू शकतो:

- **गुपिते कोडपासून वेगळी ठेवा**, उदाहरणार्थ, API की. गुपिते कोडमध्ये ठेवू नयेत; ती सुरक्षित ठिकाणी साठवली पाहिजेत. गुपिते कोडपासून वेगळी ठेवण्यासाठी, आपण पर्यावरणीय चल आणि `python-dotenv` यांसारख्या लायब्ररी वापरून ती फाइलमधून लोड करू शकतो. कोडमध्ये हे असे दिसेल:

  1. खालील मजकूर असलेली `.env` फाइल तयार करा:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > लक्षात घ्या, Microsoft Foundry मधील Azure OpenAI साठी त्याऐवजी तुम्हाला पुढील पर्यावरणीय चल सेट करावे लागतील:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     कोडमध्ये, तुम्ही पर्यावरणीय चल अशा प्रकारे लोड कराल:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **टोकनच्या संख्येबद्दल थोडेसे**. आपल्याला हवा असलेला मजकूर तयार करण्यासाठी किती टोकन लागतील, याचा विचार केला पाहिजे. टोकनसाठी पैसे मोजावे लागतात, त्यामुळे शक्य असेल तेव्हा वापरल्या जाणाऱ्या टोकनची संख्या कमी ठेवण्याचा प्रयत्न केला पाहिजे. उदाहरणार्थ, कमी टोकन वापरता येतील अशा प्रकारे आपण प्रॉम्प्ट मांडू शकतो का?

  वापरली जाणारी टोकनची संख्या बदलण्यासाठी, तुम्ही `max_output_tokens` पॅरामीटर वापरू शकता. उदाहरणार्थ, तुम्हाला 100 टोकन वापरायचे असल्यास, असे करा:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **तापमानासह प्रयोग करणे**. तापमानाचा आतापर्यंत उल्लेख केलेला नाही, पण आपला प्रोग्राम कसा काम करतो यासाठी तो महत्त्वाचा घटक आहे. तापमानाचे मूल्य जितके जास्त, तितके आउटपुट अधिक यादृच्छिक असेल. याउलट, तापमानाचे मूल्य जितके कमी, तितके आउटपुट अधिक अंदाज करता येण्यासारखे असेल. तुम्हाला आउटपुटमध्ये विविधता हवी आहे की नाही, याचा विचार करा.

  तापमान बदलण्यासाठी, तुम्ही `temperature` पॅरामीटर वापरू शकता. उदाहरणार्थ, तुम्हाला तापमान 0.5 ठेवायचे असल्यास, असे करा:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > लक्षात घ्या, मूल्य 1.0 च्या जितके जवळ असेल, तितके आउटपुट अधिक विविध असेल.

- **सॅम्पलिंग मॉडेल आणि रिझनिंग सेटिंगवर अवलंबून असते**. या उदाहरणांमध्ये `gpt-6-luna` रिझनिंग बंद केलेले वापरले आहे. `githubmodels-*` टेम्परेचर नोटबुक आणि JavaScript नमुन्यात Chat Completions वापरले आहे, त्यामुळे त्यात `reasoning_effort="none"` आणि `max_completion_tokens` ऐवजी हे सेट केले आहे. तापमानांची तुलना करताना हे सेटिंग तसेच ठेवा. जुन्या `gpt-5-mini` नमुन्यांमध्ये हे सॅम्पलिंग नियंत्रण उपलब्ध नव्हते, आणि Llama चा आधीचा होस्टेड पर्याय आमच्या पुनरावलोकनाच्या अंतिम तारखेपूर्वी निवृत्त होणार आहे. रिझनिंग सक्षम असलेल्या मॉडेलसाठी, हे वापरा:
  - **प्रॉम्प्ट अभियांत्रिकी** - स्पष्ट सूचना, उदाहरणे आणि संरचित आउटपुट (पाठ पहा [04 - प्रॉम्प्ट अभियांत्रिकी](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) सॅम्पलिंगच्या सेटिंग्ज पूर्वी करत असलेले काम करतात.
  - **रिझनिंग नियंत्रणे** - रिझनिंगच्या प्रयत्नांसारखे पॅरामीटर/आणि verbosity यांच्यात रिझनिंगची खोली, प्रतिसादाचा विलंब आणि खर्च यांचा समतोल साधला जातो.

  मॉडेल बदलण्यापूर्वी [GPT-6 पॅरामीटर मार्गदर्शन](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) आणि [Azure मधील रिझनिंग समर्थन](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) पहा. रिझनिंग-सक्षम मॉडेल सॅम्पलिंग नियंत्रणे स्वीकारेलच असे नाही. टोकनची मर्यादा कमी असल्यास त्यात रिझनिंग टोकनही समाविष्ट होतात; त्यामुळे प्रत्यक्ष दिसणाऱ्या आउटपुटसाठी जागा ठेवण्यासाठी या छोट्या सरावांमध्ये रिझनिंग बंद केले आहे.

## असाइनमेंट

या असाइनमेंटसाठी, तुम्ही काय तयार करायचे ते निवडू शकता.

येथे काही सूचना दिल्या आहेत:

- रेसिपी जनरेटर अॅपमध्ये बदल करून ते आणखी सुधारा. तापमानाची वेगवेगळी मूल्ये आणि प्रॉम्प्ट वापरून पाहा आणि काय तयार करता येते ते पाहा.
- “अभ्यासाचा सोबती” तयार करा. हे अॅप एखाद्या विषयाबद्दल, उदाहरणार्थ Python, प्रश्नांची उत्तरे देऊ शकले पाहिजे. “Python मधील एखादा विशिष्ट विषय काय आहे?” असे प्रॉम्प्ट वापरता येतील किंवा एखाद्या विशिष्ट विषयाचा कोड दाखवण्यास सांगणारा प्रॉम्प्ट वापरता येईल.
- इतिहास बॉट तयार करा. बॉटला एखादे ऐतिहासिक व्यक्तिमत्त्व साकारण्यास सांगा आणि त्याच्या जीवनाबद्दल व काळाबद्दल प्रश्न विचारा, म्हणजे इतिहास जिवंत होईल.

## उपाय

### अभ्यासाचा सोबती

खाली एक सुरुवातीचा प्रॉम्प्ट दिला आहे. तो कसा वापरता आणि आपल्या आवडीनुसार बदलता येईल ते पाहा.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### इतिहास बॉट

तुम्ही वापरू शकता असे काही प्रॉम्प्ट येथे दिले आहेत:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## ज्ञानाची चाचणी

तापमान ही संकल्पना काय करते?

1. ते आउटपुट किती यादृच्छिक असेल हे नियंत्रित करते.
1. ते प्रतिसाद किती मोठा असेल हे नियंत्रित करते.
1. ते किती टोकन वापरले जातील हे नियंत्रित करते.

## 🚀 आव्हान

असाइनमेंट करताना तापमान बदलून पाहा; ते 0, 0.5 आणि 1 वर सेट करून पाहा. लक्षात ठेवा, 0 म्हणजे सर्वात कमी विविधता आणि 1 म्हणजे सर्वाधिक. तुमच्या अॅपसाठी कोणते मूल्य उत्तम काम करते?

## छान काम! तुमचे शिकणे सुरू ठेवा

हा पाठ पूर्ण केल्यानंतर, पुढील गोष्टी पाहा: [जनरेटिव्ह AI शिक्षण संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) आणि जनरेटिव्ह AI विषयीचे तुमचे ज्ञान आणखी वाढवत राहा!

पाठ 7 कडे जा; तिथे आपण [चॅट अॅप्लिकेशन्स तयार करणे](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->