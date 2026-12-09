# मजकूर निर्मिती अनुप्रयोग तयार करणे

[![मजकूर निर्मिती अनुप्रयोग तयार करणे](../../../translated_images/mr/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(हा धडा व्हिडिओमध्ये पाहण्यासाठी वरील प्रतिमेवर क्लिक करा)_

या अभ्यासक्रमात आतापर्यंत तुम्ही पाहिले आहे की प्रॉम्प्टसारख्या मूलभूत संकल्पना आहेत आणि “प्रॉम्प्ट इंजिनिअरिंग” नावाचे संपूर्ण शास्त्रही आहे. ChatGPT, Office 365, Microsoft Power Platform यांसारखी अनेक साधने प्रॉम्प्ट वापरून कामे पूर्ण करण्याची सुविधा देतात.

असा अनुभव अॅपमध्ये जोडण्यासाठी, तुम्हाला प्रॉम्प्ट, प्रतिसाद आणि त्यासाठी वापरायची लायब्ररी निवडणे यांसारख्या संकल्पना समजून घ्याव्या लागतील. या प्रकरणात तुम्ही नेमके हेच शिकणार आहात.

## परिचय

या प्रकरणात तुम्ही:

- openai लायब्ररी आणि तिच्या मूलभूत संकल्पनांबद्दल जाणून घ्याल.
- openai वापरून मजकूर निर्मिती अॅप तयार कराल.
- मजकूर निर्मिती अॅप तयार करण्यासाठी प्रॉम्प्ट, temperature आणि tokens यांसारख्या संकल्पना कशा वापरायच्या ते समजून घ्याल.

## अभ्यासाची उद्दिष्टे

या धड्याच्या शेवटी, तुम्ही हे करू शकाल:

- मजकूर निर्मिती अॅप म्हणजे काय ते स्पष्ट करणे.
- openai वापरून मजकूर निर्मिती अॅप तयार करणे.
- अॅपमध्ये कमी-अधिक tokens वापरण्यासाठी तसेच वेगवेगळे आउटपुट मिळवण्यासाठी temperature बदलण्यासाठी कॉन्फिगर करणे.

## मजकूर निर्मिती अॅप म्हणजे काय?

सामान्यतः, अॅप तयार करताना त्यात खालीलप्रमाणे काही प्रकारचा इंटरफेस असतो:

- कमांड-आधारित. कन्सोल अॅप्स ही कमांड टाइप केल्यावर काम करणारी ठरावीक अॅप्स असतात. उदाहरणार्थ, `git` हे कमांड-आधारित अॅप आहे.
- वापरकर्ता इंटरफेस (UI). काही अॅप्समध्ये ग्राफिकल वापरकर्ता इंटरफेस असतात (GUIs) जिथे तुम्ही बटणांवर क्लिक करता, मजकूर टाकता, पर्याय निवडता आणि बरेच काही करता.

### कन्सोल आणि UI अॅप्स मर्यादित असतात

कमांड टाइप कराव्या लागणाऱ्या कमांड-आधारित अॅपशी याची तुलना करा:

- **ते मर्यादित असते**. तुम्ही कोणतीही कमांड टाइप करू शकत नाही; फक्त अॅपला समर्थन असलेल्या कमांडच टाइप करू शकता.
- **विशिष्ट भाषा**. काही अॅप्स अनेक भाषांना समर्थन देतात, पण अधिक भाषांचे समर्थन जोडता येत असले तरी, डीफॉल्टनुसार अॅप विशिष्ट भाषेसाठी तयार केलेले असते.

### मजकूर निर्मिती अॅप्सचे फायदे

मग मजकूर निर्मिती अॅप वेगळे कसे असते?

मजकूर निर्मिती अॅपमध्ये तुम्हाला अधिक लवचिकता असते; तुम्ही कमांडच्या ठरावीक संचापुरते किंवा विशिष्ट इनपुट भाषेपुरते मर्यादित नसता. त्याऐवजी, अॅपशी संवाद साधण्यासाठी तुम्ही नैसर्गिक भाषा वापरू शकता. आणखी एक फायदा म्हणजे, माहितीच्या विशाल संग्रहावर प्रशिक्षित केलेल्या डेटा स्रोताशी तुम्ही आधीपासून संवाद साधत असता; याउलट, पारंपरिक अॅपमध्ये डेटाबेसमधील माहितीपुरती मर्यादा असू शकते.

### मजकूर निर्मिती अॅप वापरून मी काय तयार करू शकतो?

तुम्ही अनेक गोष्टी तयार करू शकता. उदाहरणार्थ:

- **चॅटबॉट**. तुमची कंपनी आणि तिची उत्पादने यांसारख्या विषयांवरील प्रश्नांची उत्तरे देणारा चॅटबॉट उपयुक्त ठरू शकतो.
- **मदतनीस**. LLMs मजकूराचा सारांश करणे, मजकूरातून माहिती मिळवणे, रेझ्युमेसारखा मजकूर तयार करणे आणि अशा कामांत उत्तम असतात.
- **कोड सहाय्यक**. तुम्ही वापरत असलेल्या भाषा मॉडेलनुसार, कोड लिहिण्यास मदत करणारा कोड सहाय्यक तयार करू शकता. उदाहरणार्थ, कोड लिहिण्यासाठी मदतीकरिता GitHub Copilot किंवा ChatGPT सारखे उत्पादन वापरू शकता.

## सुरुवात कशी करावी?

यासाठी तुम्हाला LLM शी जोडण्याचा मार्ग शोधावा लागेल. त्यासाठी सहसा खालीलपैकी एक मार्ग वापरला जातो:

- API वापरा. या मार्गात, तुम्ही प्रॉम्प्टसह वेब विनंत्या तयार करता आणि तयार झालेला मजकूर परत मिळवता.
- लायब्ररी वापरा. लायब्ररी API कॉल्सना एकत्रित स्वरूप देतात आणि ते वापरणे सोपे करतात.

## लायब्ररी/SDKs

LLMs सोबत काम करण्यासाठी काही सुप्रसिद्ध लायब्ररी आहेत, जसे की:

- **openai**, ही लायब्ररी तुमच्या मॉडेलशी जोडणे आणि त्याला प्रॉम्प्ट पाठवणे सोपे करते.

याशिवाय, उच्च स्तरावर काम करणाऱ्या लायब्ररी आहेत, जसे की:

- **Langchain**. Langchain सुप्रसिद्ध आहे आणि Python ला समर्थन देते.
- **Semantic Kernel**. Semantic Kernel ही Microsoft ची लायब्ररी आहे; ती C#, Python आणि Java या भाषांना समर्थन देते.

## openai वापरून पहिले अॅप

आपले पहिले अॅप कसे तयार करायचे, कोणत्या लायब्ररींची गरज आहे, किती आवश्यक आहे वगैरे पाहूया.

### openai इंस्टॉल करा

OpenAI किंवा Azure OpenAI शी संवाद साधण्यासाठी अनेक लायब्ररी उपलब्ध आहेत. C#, Python, JavaScript, Java आणि इतर अनेक प्रोग्रामिंग भाषा वापरणेही शक्य आहे. आम्ही वापरण्यासाठी निवडले आहे `openai` Python लायब्ररी; म्हणून ती इंस्टॉल करण्यासाठी `pip` वापरू.

```bash
pip install openai
```

### संसाधन तयार करा

तुम्हाला खालील पायऱ्या पूर्ण कराव्या लागतील:

- Azure वर खाते तयार करा [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI वापरण्याची परवानगी मिळवा. येथे जा [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) आणि प्रवेशासाठी विनंती करा.

  > [!NOTE]
  > हे लिहिताना, Azure OpenAI वापरण्यासाठी प्रवेशाची विनंती करणे आवश्यक आहे.

- Python इंस्टॉल करा <https://www.python.org/>
- Azure OpenAI Service संसाधन तयार केलेले असावे. संसाधन कसे तयार करायचे यासाठी हे मार्गदर्शक पाहा [संसाधन तयार करणे](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API key आणि endpoint शोधा

या टप्प्यावर, तुम्हाला तुमच्या `openai` लायब्ररीला कोणती API key वापरायची ते सांगावे लागेल. API key शोधण्यासाठी, तुमच्या Azure OpenAI संसाधनातील “Keys and Endpoint” विभागात जा आणि “Key 1” चे मूल्य कॉपी करा.

![Azure Portal मधील Keys and Endpoint संसाधन पॅन](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

आता ही माहिती कॉपी केल्यानंतर, लायब्ररींना ती वापरण्यास सांगूया.

> [!NOTE]
> तुमची API key कोडपासून वेगळी ठेवणे योग्य ठरेल. हे करण्यासाठी तुम्ही पर्यावरणीय चल वापरू शकता.
>
> - पर्यावरणीय चल `OPENAI_API_KEY` तुमच्या API key वर सेट करा.
>   `export OPENAI_API_KEY='sk-...'`

### Azure साठी कॉन्फिगरेशन सेट करा

तुम्ही Azure OpenAI (जो आता Microsoft Foundry चा भाग आहे,)वापरत असल्यास, कॉन्फिगरेशन कसे सेट करायचे ते येथे दिले आहे. आम्ही मानक `OpenAI` क्लायंट Azure OpenAI `/openai/v1/` endpoint कडे निर्देशित करतो; हे Responses API सोबत कार्य करते आणि यासाठी `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

वर आम्ही खालील गोष्टी सेट करत आहोत:

- `api_key`, ही तुमची Azure Portal किंवा Microsoft Foundry portal मध्ये मिळणारी API key आहे.
- `base_url`, हा तुमचा Foundry संसाधनाचा endpoint आहे, ज्याच्या शेवटी `/openai/v1/` जोडले आहे. स्थिर v1 endpoint OpenAI आणि Azure OpenAI या दोन्हींसाठी कार्य करतो आणि त्यासाठी `api_version` व्यवस्थापनाची गरज नाही.

> [!NOTE] > `os.environ` पर्यावरणीय चल वाचते. याचा वापर करून तुम्ही यांसारखी पर्यावरणीय चल वाचू शकता `AZURE_OPENAI_API_KEY` आणि `AZURE_OPENAI_ENDPOINT`. ही पर्यावरणीय चल तुमच्या टर्मिनलमध्ये किंवा `dotenv`.

## मजकूर तयार करा

मजकूर तयार करण्यासाठी `responses.create` पद्धतीद्वारे Responses API वापरा. येथे एक उदाहरण दिले आहे:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

वरील कोडमध्ये, आम्ही प्रतिसाद तयार करतो आणि वापरायचे मॉडेल व प्रॉम्प्ट त्यात देतो. त्यानंतर तयार झालेला मजकूर छापण्यासाठी `response.output_text`.

### अनेक टप्प्यांतील संभाषणे

Responses API एकाच टप्प्यात मजकूर तयार करण्यासाठी आणि अनेक टप्प्यांच्या चॅटबॉटसाठीही उपयुक्त आहे — संभाषण पुढे चालू ठेवण्यासाठी तुम्ही संदेशांची यादी `input` मध्ये देता:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

या कार्यक्षमतेबद्दल अधिक माहिती आगामी प्रकरणात दिली जाईल.

## सराव — तुमचे पहिले मजकूर निर्मिती अॅप

आता openai कसे सेट अप आणि कॉन्फिगर करायचे हे शिकल्यानंतर, तुमचे पहिले मजकूर निर्मिती अॅप तयार करण्याची वेळ आली आहे. तुमचे अॅप तयार करण्यासाठी, पुढील पायऱ्या अनुसरा:

1. व्हर्च्युअल एन्व्हायर्नमेंट तयार करा आणि openai इन्स्टॉल करा:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > तुम्ही Windows वापरत असल्यास, टाइप करा `venv\Scripts\activate` ऐवजी `source venv/bin/activate`.

   > [!NOTE]
   > येथे जाऊन तुमची Azure OpenAI की शोधा [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) आणि शोधा `Open AI` आणि निवडा `Open AI resource` आणि नंतर निवडा `Keys and Endpoint` आणि कॉपी करा `Key 1` मूल्य.

1. एक _app.py_ फाइल तयार करा आणि त्यात पुढील कोड लिहा:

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
   > तुम्ही साधे OpenAI वापरत असल्यास (Azure नव्हे)तर, वापरा `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ऐवजी `base_url`) आणि डिप्लॉयमेंटच्या नावाऐवजी `gpt-5-mini` सारखे मॉडेलचे नाव द्या.

   तुम्हाला पुढीलप्रमाणे आउटपुट दिसायला हवे:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## वेगवेगळ्या कामांसाठी वेगवेगळ्या प्रकारचे प्रॉम्प्ट

आता तुम्ही प्रॉम्प्ट वापरून मजकूर कसा तयार करायचा हे पाहिले आहे. तुमच्याकडे एक चालणारा प्रोग्रामही आहे, ज्यात बदल करून वेगवेगळ्या प्रकारचा मजकूर तयार करता येईल.

प्रॉम्प्टचा वापर अनेक प्रकारच्या कामांसाठी करता येतो. उदाहरणार्थ:

- **मजकूराचा एखादा प्रकार तयार करा**. उदाहरणार्थ, तुम्ही कविता, क्विझसाठी प्रश्न इत्यादी तयार करू शकता.
- **माहिती शोधा**. पुढील उदाहरणाप्रमाणे, माहिती शोधण्यासाठी तुम्ही प्रॉम्प्ट वापरू शकता: ‘वेब डेव्हलपमेंटमध्ये CORS म्हणजे काय?’
- **कोड तयार करा**. ईमेलची वैधता तपासण्यासाठी रेग्युलर एक्स्प्रेशन तयार करणे किंवा संपूर्ण प्रोग्राम, उदाहरणार्थ वेब अॅप, तयार करणे यांसारख्या कामांसाठी तुम्ही प्रॉम्प्ट वापरू शकता.

## अधिक व्यावहारिक उपयोग: रेसिपी जनरेटर

कल्पना करा की तुमच्या घरी काही साहित्य आहे आणि तुम्हाला काहीतरी शिजवायचे आहे. त्यासाठी तुम्हाला रेसिपी हवी. रेसिपी शोधण्याचा एक मार्ग म्हणजे सर्च इंजिन वापरणे; किंवा त्यासाठी LLM वापरता येईल.

तुम्ही असा प्रॉम्प्ट लिहू शकता:

> “पुढील साहित्य वापरून बनवता येतील अशा 5 पदार्थांच्या रेसिपी दाखवा: चिकन, बटाटे आणि गाजर. प्रत्येक रेसिपीसाठी वापरलेले सर्व साहित्य सूचीबद्ध करा.”

वरील प्रॉम्प्ट दिल्यावर, तुम्हाला यासारखा प्रतिसाद मिळू शकतो:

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

हा परिणाम छान आहे; काय शिजवायचे हे मला कळले. या टप्प्यावर, पुढील सुधारणा उपयोगी ठरू शकतात:

- मला न आवडणारे किंवा ज्यांची मला अॅलर्जी आहे असे साहित्य वगळणे.
- घरी सर्व साहित्य नसल्यास, खरेदीची यादी तयार करणे.

वरील बाबींसाठी, आणखी एक प्रॉम्प्ट जोडूया:

> “मला लसणाची अॅलर्जी असल्यामुळे लसूण असलेल्या रेसिपी काढून टाका आणि त्याऐवजी दुसरे काही वापरा. तसेच, माझ्या घरी चिकन, बटाटे आणि गाजर आधीपासून आहेत हे लक्षात घेऊन रेसिपींसाठी खरेदीची यादी तयार करा.”

आता तुम्हाला एक नवीन परिणाम मिळेल, म्हणजे:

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

या तुमच्या पाच रेसिपी आहेत; त्यांत लसणाचा उल्लेख नाही आणि घरी आधीपासून असलेले साहित्य लक्षात घेऊन खरेदीची यादीही दिली आहे.

## सराव — रेसिपी जनरेटर तयार करा

आता आपण एक प्रसंग पाहिला आहे; त्यानुसार कोड लिहूया. त्यासाठी, पुढील पायऱ्या अनुसरा:

1. आधीची _app.py_ फाइल सुरुवातीसाठी वापरा
1. शोधा `prompt` व्हेरिएबल आणि त्यातील कोड पुढीलप्रमाणे बदला:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   आता कोड चालवल्यास, तुम्हाला यासारखे आउटपुट दिसायला हवे:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > टीप: तुमचा LLM निर्धारवादी नाही, त्यामुळे प्रोग्राम प्रत्येक वेळी चालवल्यावर वेगवेगळे परिणाम मिळू शकतात.

   छान, आता यात सुधारणा कशी करता येईल ते पाहूया. कोड लवचिक असावा, म्हणजे साहित्य आणि रेसिपींची संख्या बदलता यावी, याची खात्री करायची आहे.

1. कोडमध्ये पुढीलप्रमाणे बदल करूया:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   चाचणीसाठी कोड चालवल्यास, असे दिसू शकते:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### फिल्टर आणि खरेदीची यादी जोडून सुधारणा करा

आता आपल्याकडे रेसिपी तयार करू शकणारे कार्यरत अॅप आहे. वापरकर्त्याने दिलेल्या इनपुटवर — रेसिपींची संख्या आणि वापरलेले साहित्य या दोन्हींवर — ते अवलंबून असल्याने ते लवचिक आहे.

यात आणखी सुधारणा करण्यासाठी, पुढील गोष्टी जोडायच्या आहेत:

- **साहित्य फिल्टर करा**. आपल्याला न आवडणारे किंवा ज्यांची अॅलर्जी आहे असे साहित्य वगळता यायला हवे. हे करण्यासाठी, आपण सध्याच्या प्रॉम्प्टमध्ये बदल करून त्याच्या शेवटी फिल्टरची अट जोडू शकतो:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  वर, आम्ही `{filter}` प्रॉम्प्टच्या शेवटी जोडतो आणि वापरकर्त्याकडून फिल्टरचे मूल्यही घेतो.

  आता प्रोग्राम चालवताना इनपुटचे उदाहरण असे दिसू शकते:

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

  तुम्ही पाहू शकता की, दूध असलेल्या सर्व रेसिपी फिल्टर करून काढल्या आहेत. पण तुम्हाला लॅक्टोजची असहिष्णुता असल्यास, चीज असलेल्या रेसिपीही फिल्टर करून काढायच्या असतील; त्यामुळे स्पष्ट सूचना देणे गरजेचे आहे.

- **खरेदीची यादी तयार करा**. घरी आधीपासून असलेले साहित्य लक्षात घेऊन खरेदीची यादी तयार करायची आहे.

  या कार्यक्षमतेसाठी, एका प्रॉम्प्टमध्ये सर्वकाही करण्याचा प्रयत्न करू शकतो किंवा काम दोन प्रॉम्प्टमध्ये विभागू शकतो. दुसरा मार्ग वापरून पाहूया. येथे आणखी एक प्रॉम्प्ट जोडण्याची सूचना आहे; पण ते कार्य करण्यासाठी, पहिल्या प्रॉम्प्टचा परिणाम दुसऱ्या प्रॉम्प्टसाठी संदर्भ म्हणून जोडावा लागेल.

  पहिल्या प्रॉम्प्टचा परिणाम छापणारा कोडमधील भाग शोधा आणि त्याखाली पुढील कोड जोडा:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  पुढील गोष्टी लक्षात घ्या:

  1. पहिल्या प्रॉम्प्टचा परिणाम नवीन प्रॉम्प्टमध्ये जोडून आपण तो तयार करत आहोत:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. आपण नवीन विनंती करतो; तसेच पहिल्या प्रॉम्प्टसाठी मागितलेल्या टोकनच्या संख्येचाही विचार करतो, म्हणून यावेळी सांगतो `max_output_tokens` चे मूल्य 1200 आहे.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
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

## तुमचे सेटअप सुधारा

आतापर्यंत आपल्याकडे काम करणारा कोड आहे, पण गोष्टी आणखी सुधारण्यासाठी काही बदल करायला हवेत. आपण पुढील गोष्टी करू शकतो:

- **गुपिते कोडपासून वेगळी ठेवा**, उदाहरणार्थ API key. गुपिते कोडमध्ये ठेवू नयेत; ती सुरक्षित ठिकाणी साठवावीत. गुपिते कोडपासून वेगळी ठेवण्यासाठी आपण environment variables आणि `python-dotenv` फाइलमधून ती लोड करण्यासाठी या लायब्ररीसारख्या लायब्ररी वापरू शकतो. कोडमध्ये हे असे दिसेल:

  1. खालील मजकूर असलेली `.env` फाइल तयार करा:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > लक्षात घ्या, Microsoft Foundry मधील Azure OpenAI साठी त्याऐवजी तुम्हाला खालील environment variables सेट करावे लागतील:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     कोडमध्ये, तुम्ही environment variables अशा प्रकारे लोड कराल:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **टोकनच्या लांबीविषयी**. आपल्याला हवा असलेला मजकूर तयार करण्यासाठी किती टोकन्स लागतील, याचा विचार केला पाहिजे. टोकन्ससाठी पैसे मोजावे लागतात, त्यामुळे शक्य असेल तेव्हा वापरल्या जाणाऱ्या टोकन्सची संख्या कमी ठेवण्याचा प्रयत्न करायला हवा. उदाहरणार्थ, कमी टोकन्स वापरता येतील अशा प्रकारे आपण prompt मांडू शकतो का?

  वापरल्या जाणाऱ्या टोकन्सची संख्या बदलण्यासाठी तुम्ही `max_output_tokens` पॅरामीटर वापरू शकता. उदाहरणार्थ, तुम्हाला 100 टोकन्स वापरायचे असल्यास, असे कराल:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **temperature वापरून प्रयोग**. आतापर्यंत आपण temperature बद्दल बोललो नाही, पण आपल्या प्रोग्रामच्या कामगिरीसाठी तो महत्त्वाचा संदर्भ आहे. temperature चे मूल्य जितके जास्त, तितका आउटपुट अधिक यादृच्छिक असेल. उलट, temperature चे मूल्य जितके कमी, तितका आउटपुट अधिक अंदाज करता येण्यासारखा असेल. तुम्हाला आउटपुटमध्ये विविधता हवी आहे की नाही, याचा विचार करा.

  temperature बदलण्यासाठी तुम्ही `temperature` पॅरामीटर वापरू शकता. उदाहरणार्थ, तुम्हाला temperature 0.5 ठेवायचे असल्यास, असे कराल:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > लक्षात घ्या, मूल्य 1.0 च्या जितके जवळ असेल, तितका आउटपुट अधिक विविध असेल.

- **Reasoning मॉडेल्स `temperature`**. 2026 मधील हा एक महत्त्वाचा बदल आहे. Microsoft Foundry वरील सध्याची, deprecated नसलेली मॉडेल्स म्हणजे **reasoning मॉडेल्स** (GPT-5 कुटुंब आणि o-series) — आणि ती **समर्थन करत नाहीत `temperature` किंवा `top_p`** (तसेच `max_tokens`; वापरा `max_output_tokens`). तुम्ही `temperature` ला `gpt-5-mini` पाठवल्यास तुम्हाला “parameter not supported” ही त्रुटी मिळेल. त्यामुळे वरील temperature उदाहरण वापरून पाहण्यासाठी, sampling controls ला अजूनही समर्थन देणाऱ्या मॉडेलकडे निर्देश करा — उदाहरणार्थ, Microsoft Foundry model catalog मधील खुले **Llama** मॉडेल, जसे की `Llama-3.3-70B-Instruct` मधील [Microsoft Foundry मॉडेल कॅटलॉग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)मॉडेल, ज्याला Foundry Models / Azure AI Inference endpoint (द्वारे, `githubmodels-*` नमुन्यांप्रमाणे)पद्धतीने कॉल केले जाते. GPT-5 सारख्या reasoning मॉडेल्समध्ये आउटपुटला वेगळ्या प्रकारे दिशा देता येते:
  - **Prompt engineering** — स्पष्ट सूचना, उदाहरणे आणि संरचित आउटपुट (पाठ पहा [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) यांच्या मदतीने sampling knobs पूर्वी जे काम करत, ते करता येते.
  - **Reasoning नियंत्रणे** — reasoning effort सारखे पॅरामीटर्स आणि/verbosity यांद्वारे reasoning ची खोली, प्रतिसाद वेळ आणि खर्च यांच्यात समतोल साधता येतो.

  थोडक्यात: `temperature`/`top_p` अनेक मॉडेल्सवर अजूनही लागू होतात (Llama, Mistral, Phi आणि GPT-4.x कुटुंब — मात्र GPT-4.x चे समर्थन बंद केले जात आहे), पण reasoning मॉडेल्स, जसे की GPT-5, यांच्यासाठी prompt engineering आणि reasoning controls यांच्याकडे वाटचाल सुरू आहे.

## असाइनमेंट

या असाइनमेंटसाठी, तुम्ही काय तयार करायचे ते निवडू शकता.

येथे काही सूचना दिल्या आहेत:

- रेसिपी जनरेटर अॅपमध्ये आणखी सुधारणा करा. temperature ची वेगवेगळी मूल्ये आणि prompts वापरून पाहा आणि काय करता येईल ते बघा.
- “स्टडी बडी” तयार करा. या अॅपला एखाद्या विषयाबद्दल, उदाहरणार्थ Python बद्दल, प्रश्नांची उत्तरे देता आली पाहिजेत. “Python मधील अमुक विषय काय आहे?” अशा prompts वापरता येतील किंवा एखाद्या विषयाचा कोड दाखवण्यास सांगणारा prompt वापरता येईल.
- इतिहास बॉट तयार करा. इतिहास जिवंत करा: बॉटला एखाद्या ऐतिहासिक व्यक्तीची भूमिका करायला सांगा आणि तिच्या जीवनाबद्दल व काळाबद्दल प्रश्न विचारा.

## उपाय

### स्टडी बडी

खाली एक सुरुवातीचा prompt दिला आहे. तो वापरून पाहा आणि तुम्हाला हवा तसा बदल करा.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### इतिहास बॉट

तुम्ही वापरू शकता असे काही prompts येथे दिले आहेत:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## ज्ञानाची चाचणी

temperature ही संकल्पना काय करते?

1. आउटपुट किती यादृच्छिक असेल हे ती नियंत्रित करते.
1. प्रतिसाद किती मोठा असेल हे ती नियंत्रित करते.
1. किती टोकन्स वापरले जातील हे ती नियंत्रित करते.

## 🚀 आव्हान

असाइनमेंटवर काम करताना temperature वेगवेगळे करून पाहा; ते 0, 0.5 आणि 1 वर सेट करून बघा. लक्षात ठेवा, 0 मध्ये सर्वात कमी विविधता असते आणि 1 मध्ये सर्वाधिक. तुमच्या अॅपसाठी कोणते मूल्य उत्तम काम करते?

## छान काम! तुमचे शिक्षण पुढे सुरू ठेवा

हा धडा पूर्ण केल्यानंतर, Generative AI विषयीचे तुमचे ज्ञान आणखी वाढवण्यासाठी आमचा [Generative AI Learning संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) पहा!!

धडा 7 वर जा. तिथे आपण [चॅट अॅप्लिकेशन्स तयार करण्याबद्दल पाहू.](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->