# पाठ उत्पादन अनुप्रयोगहरू निर्माण

[![पाठ उत्पादन अनुप्रयोगहरू निर्माण](../../../translated_images/ne/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(यो पाठको भिडियो हेर्न माथिको तस्बिरमा क्लिक गर्नुहोस्)_

यस पाठ्यक्रममा अहिलेसम्म तपाईंले प्रम्प्टजस्ता आधारभूत अवधारणाहरू र “प्रम्प्ट इन्जिनियरिङ” भनिने एउटा सम्पूर्ण विधा पनि देख्नुभएको छ। ChatGPT, Office 365, Microsoft Power Platform लगायत तपाईंले प्रयोग गर्न सक्ने धेरै उपकरणहरूले कुनै काम पूरा गर्न प्रम्प्ट प्रयोग गर्न मद्दत गर्छन्।

आफ्नो एपमा यस्तो अनुभव थप्नका लागि, तपाईंले प्रम्प्ट, पूरा गरिएका उत्तरजस्ता अवधारणाहरू बुझ्नुपर्छ र काम गर्न एउटा लाइब्रेरी छान्नुपर्छ। यसैबारे तपाईंले यस अध्यायमा सिक्नुहुनेछ।

## परिचय

यस अध्यायमा तपाईंले:

- openai लाइब्रेरी र यसका आधारभूत अवधारणाहरूबारे सिक्नुहुनेछ।
- openai प्रयोग गरेर पाठ उत्पादन गर्ने एप बनाउनुहुनेछ।
- पाठ उत्पादन गर्ने एप बनाउन प्रम्प्ट, तापक्रम र टोकनजस्ता अवधारणाहरू कसरी प्रयोग गर्ने भनेर बुझ्नुहुनेछ।

## सिकाइका लक्ष्यहरू

यो पाठको अन्त्यमा, तपाईंले:

- पाठ उत्पादन गर्ने एप भनेको के हो भनेर व्याख्या गर्न सक्नुहुनेछ।
- openai प्रयोग गरेर पाठ उत्पादन गर्ने एप बनाउन सक्नुहुनेछ।
- आफ्नो एपलाई कम वा बढी टोकन प्रयोग गर्न कन्फिगर गर्न र विविध आउटपुटका लागि तापक्रम पनि परिवर्तन गर्न सक्नुहुनेछ।

## पाठ उत्पादन गर्ने एप भनेको के हो?

सामान्यतया, एप बनाउँदा यसमा निम्नजस्तो कुनै न कुनै प्रकारको इन्टरफेस हुन्छ:

- आदेशमा आधारित। कन्सोल एपहरू सामान्यतया त्यस्ता एप हुन् जहाँ तपाईं आदेश टाइप गर्नुहुन्छ र त्यसले कुनै काम गर्छ। उदाहरणका लागि, `git` आदेशमा आधारित एप हो।
- प्रयोगकर्ता इन्टरफेस (प्रयोगकर्ता इन्टरफेस)। केही एपहरूमा ग्राफिकल प्रयोगकर्ता इन्टरफेस हुन्छन् (ग्राफिकल प्रयोगकर्ता इन्टरफेसहरू) जहाँ तपाईं बटनहरू क्लिक गर्नुहुन्छ, पाठ इनपुट गर्नुहुन्छ, विकल्पहरू छान्नुहुन्छ र अरू काम गर्नुहुन्छ।

### कन्सोल र UI एपहरू सीमित छन्

यसलाई तपाईंले आदेश टाइप गर्ने आदेशमा आधारित एपसँग तुलना गर्नुहोस्:

- **यो सीमित छ**. तपाईंले जुनसुकै आदेश टाइप गर्न सक्नुहुन्न, एपले समर्थन गर्ने आदेशहरू मात्र टाइप गर्न सक्नुहुन्छ।
- **भाषा-विशेष**. केही एपहरूले धेरै भाषाहरू समर्थन गर्छन्, तर थप भाषाहरूको समर्थन थप्न सकिए पनि पूर्वनिर्धारित रूपमा एप एउटा निश्चित भाषाका लागि बनाइएको हुन्छ।

### पाठ उत्पादन गर्ने एपका फाइदाहरू

त्यसोभए पाठ उत्पादन गर्ने एप कसरी फरक हुन्छ?

पाठ उत्पादन गर्ने एपमा तपाईंलाई अझ बढी लचिलोपन हुन्छ; तपाईं आदेशहरूको कुनै निश्चित सेट वा इनपुटको कुनै खास भाषामा सीमित हुनुहुन्न। यसको सट्टा, एपसँग संवाद गर्न तपाईं प्राकृतिक भाषा प्रयोग गर्न सक्नुहुन्छ। अर्को फाइदा भनेको, तपाईंले पहिल्यै धेरै ठूलो जानकारीको सङ्ग्रहमा तालिम दिइएको डेटा स्रोतसँग अन्तरक्रिया गरिरहनुभएको हुन्छ, जबकि परम्परागत एप डेटाबेसमा भएका कुरामा सीमित हुन सक्छ।

### पाठ उत्पादन गर्ने एपबाट म के बनाउन सक्छु?

तपाईंले धेरै कुरा बनाउन सक्नुहुन्छ। उदाहरणका लागि:

- **च्याटबोट**. तपाईंको कम्पनी र यसका उत्पादनहरूजस्ता विषयबारे प्रश्नहरूको जवाफ दिने च्याटबोट उपयुक्त हुन सक्छ।
- **सहायक**. LLM हरू पाठको सारांश बनाउने, पाठबाट जानकारी निकाल्ने, बायोडाटा जस्ता पाठ तयार गर्ने लगायतका काममा निकै उपयोगी हुन्छन्।
- **कोड सहायक**. तपाईंले प्रयोग गर्ने भाषा मोडेलका आधारमा, कोड लेख्न मद्दत गर्ने कोड सहायक बनाउन सक्नुहुन्छ। उदाहरणका लागि, कोड लेख्न मद्दत लिन GitHub Copilot जस्तो उत्पादनका साथै ChatGPT पनि प्रयोग गर्न सक्नुहुन्छ।

## म कसरी सुरु गर्न सक्छु?

त्यसका लागि तपाईंले LLM सँग एकीकरण गर्ने उपाय खोज्नुपर्छ, जसमा सामान्यतया निम्न दुईमध्ये एउटा तरिका अपनाइन्छ:

- API प्रयोग गर्नुहोस्। यसमा तपाईं आफ्नो प्रम्प्टसहित वेब अनुरोधहरू बनाउनुहुन्छ र त्यसको जवाफमा उत्पन्न गरिएको पाठ प्राप्त गर्नुहुन्छ।
- लाइब्रेरी प्रयोग गर्नुहोस्। लाइब्रेरीहरूले API कलहरू समेटेर तिनलाई प्रयोग गर्न सजिलो बनाउँछन्।

## लाइब्रेरीहरू/SDK हरू

LLM हरूसँग काम गर्न केही प्रख्यात लाइब्रेरीहरू छन्, जस्तै:

- **openai**, यो लाइब्रेरीले तपाईंको मोडेलमा जडान गर्न र त्यसमा प्रम्प्टहरू पठाउन सजिलो बनाउँछ।

त्यसपछि उच्च तहमा काम गर्ने लाइब्रेरीहरू छन्, जस्तै:

- **Langchain**. Langchain प्रख्यात छ र Python लाई समर्थन गर्छ।
- **Semantic Kernel**. Semantic Kernel Microsoft को लाइब्रेरी हो, जसले C#, Python र Java भाषाहरूलाई समर्थन गर्छ।

## openai प्रयोग गरेर पहिलो एप

हाम्रो पहिलो एप कसरी बनाउने, कुन लाइब्रेरीहरू चाहिन्छ, कति आवश्यक पर्छ र यस्तै कुरा हेरौँ।

### openai स्थापना गर्नुहोस्

OpenAI वा Azure OpenAI सँग अन्तरक्रिया गर्न धेरै लाइब्रेरीहरू उपलब्ध छन्। C#, Python, JavaScript, Java लगायतका विभिन्न प्रोग्रामिङ भाषाहरू पनि प्रयोग गर्न सकिन्छ। हामीले प्रयोग गर्न `openai` Python लाइब्रेरी रोजेका छौँ, त्यसैले यसलाई स्थापना गर्न `pip` प्रयोग गर्नेछौँ।

```bash
pip install openai
```

### स्रोतसाधन सिर्जना गर्नुहोस्

तपाईंले निम्न चरणहरू पूरा गर्नुपर्छ:

- Azure मा खाता सिर्जना गर्नुहोस् [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI मा पहुँच प्राप्त गर्नुहोस्। यहाँ जानुहोस् [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) र पहुँचका लागि अनुरोध गर्नुहोस्।

  > [!NOTE]
  > यो सामग्री लेख्दाको समयमा, Azure OpenAI मा पहुँचका लागि तपाईंले आवेदन दिनुपर्छ।

- Python स्थापना गर्नुहोस् <https://www.python.org/>
- Azure OpenAI Service स्रोतसाधन सिर्जना गर्नुहोस्। स्रोतसाधन कसरी [सिर्जना गर्ने](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API कुञ्जी र एन्डपोइन्ट पत्ता लगाउनुहोस्

यस चरणमा, तपाईंले आफ्नो `openai` लाइब्रेरीलाई कुन API कुञ्जी प्रयोग गर्ने भनेर बताउनुपर्छ। आफ्नो API कुञ्जी पत्ता लगाउन, Azure OpenAI स्रोतसाधनको “Keys and Endpoint” खण्डमा जानुहोस् र “Key 1” को मान प्रतिलिपि गर्नुहोस्।

![Azure Portal मा रहेको Keys and Endpoint स्रोतसाधन प्यानल](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

अब तपाईंले यो जानकारी प्रतिलिपि गरिसकेपछि, लाइब्रेरीहरूलाई यसलाई प्रयोग गर्न लगाऔँ।

> [!NOTE]
> आफ्नो API कुञ्जीलाई कोडबाट अलग राख्नु राम्रो हुन्छ। तपाईं वातावरण चरहरू प्रयोग गरेर त्यसो गर्न सक्नुहुन्छ।
>
> - वातावरण चर सेट गर्नुहोस् `OPENAI_API_KEY` आफ्नो API कुञ्जीमा।
>   `export OPENAI_API_KEY='sk-...'`

### Azure कन्फिगरेसन सेटअप गर्नुहोस्

यदि तपाईं Azure OpenAI (जुन अहिले Microsoft Foundry को हिस्सा हो)प्रयोग गर्दै हुनुहुन्छ भने, कन्फिगरेसन यसरी सेटअप गर्नुहोस्। हामी Azure OpenAI `OpenAI` तर्फ निर्देशित मानक `/openai/v1/` क्लाइन्ट प्रयोग गर्छौँ। यसले Responses API सँग काम गर्छ र कुनै `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

माथि हामी निम्न कुरा सेट गर्दैछौँ:

- `api_key`, यो Azure Portal वा Microsoft Foundry पोर्टलमा पाइने तपाईंको API कुञ्जी हो।
- `base_url`, यो तपाईंको Foundry स्रोतसाधनको एन्डपोइन्ट हो, जसमा `/openai/v1/` थपिएको हुन्छ। स्थिर v1 एन्डपोइन्ट OpenAI र Azure OpenAI दुवैमा काम गर्छ र कुनै `api_version` व्यवस्थापन आवश्यक पर्दैन।

> [!NOTE] > `os.environ` ले वातावरण चरहरू पढ्छ। तपाईं यसलाई `AZURE_OPENAI_API_KEY` र `AZURE_OPENAI_ENDPOINT`जस्ता वातावरण चरहरू पढ्न प्रयोग गर्न सक्नुहुन्छ। यी वातावरण चरहरू आफ्नो टर्मिनलमा वा `dotenv`.

## जस्तो लाइब्रेरी प्रयोग गरेर सेट गर्नुहोस्।

पाठ उत्पादन गर्ने तरिका `responses.create` विधिमार्फत Responses API प्रयोग गर्नु हो। यहाँ एउटा उदाहरण छ:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

माथिको कोडमा, हामी एउटा प्रतिक्रिया सिर्जना गर्छौँ र प्रयोग गर्न चाहेको मोडेल तथा प्रम्प्ट त्यसमा पठाउँछौँ। त्यसपछि हामी उत्पन्न भएको पाठलाई यसमार्फत प्रिन्ट गर्छौँ `response.output_text`.

### बहु-चरणीय कुराकानीहरू

Responses API एकल-चरणीय पाठ उत्पादन र बहु-चरणीय च्याटबोट दुवैका लागि उपयुक्त छ—तपाईं सन्देशहरूको सूची `input` मा दिएर कुराकानी अघि बढाउनुहुन्छ:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

यस कार्यक्षमताबारे थप जानकारी आगामी अध्यायमा दिइनेछ।

## अभ्यास - तपाईंको पहिलो पाठ उत्पादन गर्ने एप

अब हामीले openai कसरी सेटअप र कन्फिगर गर्ने भनेर सिकिसकेका छौँ, त्यसैले अब तपाईंको पहिलो पाठ उत्पादन गर्ने एप बनाउने बेला भएको छ। आफ्नो एप बनाउन यी चरणहरू पालना गर्नुहोस्:

1. भर्चुअल वातावरण सिर्जना गरी openai इन्स्टल गर्नुहोस्:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > यदि तपाईं Windows प्रयोग गर्दै हुनुहुन्छ भने, यसो लेख्नुहोस् `venv\Scripts\activate` को सट्टा `source venv/bin/activate`.

   > [!NOTE]
   > यहाँ गएर आफ्नो Azure OpenAI कुञ्जी खोज्नुहोस् [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) र खोज्नुहोस् `Open AI` र चयन गर्नुहोस् `Open AI resource` र त्यसपछि चयन गर्नुहोस् `Keys and Endpoint` र प्रतिलिपि गर्नुहोस् `Key 1` मान।

1. एउटा _app.py_ फाइल सिर्जना गर्नुहोस् र त्यसमा निम्न कोड राख्नुहोस्:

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
   > यदि तपाईं Azure होइन, साधारण OpenAI प्रयोग गर्दै हुनुहुन्छ भने (Azure)प्रयोग गर्नुहोस् `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (होइन `base_url`) र डिप्लोयमेन्टको नामको सट्टा यस्तो मोडेलको नाम पठाउनुहोस् `gpt-5-mini` .

   तपाईंले निम्नजस्तै आउटपुट देख्नुपर्छ:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## फरक कामका लागि विभिन्न प्रकारका प्रम्प्टहरू

अब तपाईंले प्रम्प्ट प्रयोग गरेर पाठ कसरी उत्पन्न गर्ने भनेर देख्नुभएको छ। तपाईंसँग चलिरहेको एउटा प्रोग्राम पनि छ, जसलाई परिमार्जन गरेर विभिन्न प्रकारका पाठ उत्पन्न गर्न सक्नुहुन्छ।

प्रम्प्टहरू अनेक प्रकारका कामका लागि प्रयोग गर्न सकिन्छ। उदाहरणका लागि:

- **कुनै प्रकारको पाठ उत्पन्न गर्नुहोस्**. उदाहरणका लागि, तपाईं कविता, क्विजका प्रश्नहरू आदि उत्पन्न गर्न सक्नुहुन्छ।
- **जानकारी खोज्नुहोस्**. तपाईं निम्न उदाहरणजस्तै जानकारी खोज्न प्रम्प्ट प्रयोग गर्न सक्नुहुन्छ: ‘वेब विकासमा CORS को अर्थ के हो?’
- **कोड उत्पन्न गर्नुहोस्**. तपाईं कोड उत्पन्न गर्न प्रम्प्टहरू प्रयोग गर्न सक्नुहुन्छ। उदाहरणका लागि, इमेलहरू मान्य छन् कि छैनन् जाँच्न प्रयोग हुने नियमित अभिव्यक्ति बनाउन सक्नुहुन्छ, वा किन एउटा वेब एपजस्तो सम्पूर्ण प्रोग्राम नै उत्पन्न नगर्ने?

## थप व्यावहारिक प्रयोग: रेसिपी जनरेटर

कल्पना गर्नुहोस्, तपाईंसँग घरमा केही सामग्री छन् र तपाईं केही पकाउन चाहनुहुन्छ। त्यसका लागि तपाईंलाई रेसिपी चाहिन्छ। रेसिपी खोज्ने एउटा उपाय सर्च इन्जिन प्रयोग गर्नु हो, वा त्यसका लागि LLM प्रयोग गर्न सक्नुहुन्छ।

तपाईं यसरी प्रम्प्ट लेख्न सक्नुहुन्छ:

> “मलाई निम्न सामग्री भएका परिकारका ५ वटा रेसिपी देखाउनुहोस्: कुखुराको मासु, आलु र गाजर। प्रत्येक रेसिपीमा प्रयोग भएका सबै सामग्रीको सूची दिनुहोस्।”

माथिको प्रम्प्ट दिँदा, तपाईंले यस्तो जवाफ पाउन सक्नुहुन्छ:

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

यो नतिजा उत्कृष्ट छ, अब मलाई के पकाउने भन्ने थाहा भयो। यस अवस्थामा, निम्न सुधारहरू उपयोगी हुन सक्छन्:

- मलाई मन नपर्ने वा एलर्जी भएका सामग्रीहरू हटाउने।
- घरमा सबै सामग्री नभएको अवस्थामा किनमेलको सूची बनाउने।

माथिका परिस्थितिका लागि, एउटा थप प्रम्प्ट थपौँ:

> “मलाई लसुनबाट एलर्जी भएकाले लसुन भएका रेसिपीहरू हटाएर त्यसको सट्टा अरू केही राख्नुहोस्। साथै, घरमा कुखुराको मासु, आलु र गाजर पहिले नै भएको कुरालाई ध्यानमा राखेर रेसिपीहरूका लागि किनमेलको सूची बनाउनुहोस्।”

अब तपाईंसँग नयाँ नतिजा छ, त्यो हो:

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

ती तपाईंका पाँचवटा रेसिपी हुन्। तिनमा लसुन छैन, र घरमा तपाईंसँग पहिले नै भएका सामग्रीलाई ध्यानमा राखेर किनमेलको सूची पनि छ।

## अभ्यास - रेसिपी जनरेटर बनाउनुहोस्

अब हामीले एउटा परिदृश्य अभ्यास गरिसकेका छौँ, त्यसैले देखाइएको परिदृश्यअनुसारको कोड लेखौँ। त्यसका लागि यी चरणहरू पालना गर्नुहोस्:

1. पहिलेबाट रहेको _app.py_ फाइललाई सुरुवाती बिन्दुका रूपमा प्रयोग गर्नुहोस्
1. खोज्नुहोस् `prompt` भेरिएबल र यसको कोडलाई निम्नअनुसार परिवर्तन गर्नुहोस्:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   अब कोड चलाउँदा, तपाईंले निम्नजस्तै आउटपुट देख्नुपर्छ:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ध्यान दिनुहोस्, तपाईंको LLM को नतिजा निश्चित हुँदैन, त्यसैले प्रोग्राम चलाउँदा हरेक पटक फरक नतिजा आउन सक्छ।

   राम्रो, अब चीजहरू कसरी सुधार्न सकिन्छ हेरौँ। सुधारका लागि, सामग्री र रेसिपीहरूको सङ्ख्या परिवर्तन गर्न मिल्ने गरी कोडलाई लचिलो बनाउनुपर्छ।

1. कोडलाई निम्न तरिकाले परिवर्तन गरौँ:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   कोडलाई परीक्षणका लागि चलाउँदा, यस्तो देखिन सक्छ:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### फिल्टर र किनमेलको सूची थपेर सुधार गर्नुहोस्

अब हामीसँग रेसिपीहरू बनाउन सक्ने एउटा चल्ने एप छ। प्रयोगकर्ताले रेसिपीहरूको सङ्ख्या र प्रयोग हुने सामग्री दुवैको इनपुट दिन सक्ने भएकाले यो लचिलो पनि छ।

यसलाई थप सुधार गर्न, हामी निम्न कुरा थप्न चाहन्छौँ:

- **सामग्रीहरू फिल्टर गर्नुहोस्**. हामीलाई मन नपर्ने वा एलर्जी भएका सामग्रीहरू हटाउन सक्ने हुनुपर्छ। यो परिवर्तन गर्न, हामीले आफ्नो विद्यमान प्रम्प्ट सम्पादन गरेर अन्त्यमा यसरी फिल्टर सर्त थप्न सक्छौँ:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  माथि, हामी थप्छौँ `{filter}` प्रम्प्टको अन्त्यमा, र प्रयोगकर्ताबाट फिल्टर मान पनि लिन्छौँ।

  अब प्रोग्राम चलाउँदा इनपुटको एउटा उदाहरण यस्तो देखिन सक्छ:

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

  तपाईंले देख्न सक्नुहुनेछ, दूध भएका सबै रेसिपीहरू हटाइएका छन्। तर, यदि तपाईंलाई ल्याक्टोज पच्दैन भने, चिज भएका रेसिपीहरू पनि हटाउन चाहन सक्नुहुन्छ। त्यसैले स्पष्ट रूपमा बताउनु आवश्यक छ।

- **किनमेलको सूची बनाउनुहोस्**. हामी घरमा पहिले नै भएका सामग्रीलाई ध्यानमा राखेर किनमेलको सूची बनाउन चाहन्छौँ।

  यो कार्यक्षमताका लागि, हामी सबै कुरा एउटै प्रम्प्टमा समाधान गर्ने प्रयास गर्न सक्छौँ वा यसलाई दुईवटा प्रम्प्टमा छुट्याउन सक्छौँ। दोस्रो तरिका अपनाएर हेरौँ। यहाँ हामी एउटा थप प्रम्प्ट थप्न सुझाव दिँदैछौँ, तर त्यसो गर्न, पहिलेको प्रम्प्टको नतिजालाई पछिल्लो प्रम्प्टको सन्दर्भका रूपमा थप्नुपर्छ।

  कोडमा पहिलो प्रम्प्टको नतिजा प्रिन्ट गर्ने भाग खोज्नुहोस् र त्यसको तल निम्न कोड थप्नुहोस्:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  निम्न कुरामा ध्यान दिनुहोस्:

  1. पहिलो प्रम्प्टको नतिजा नयाँ प्रम्प्टमा थपेर हामी नयाँ प्रम्प्ट बनाउँदैछौँ:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. हामी नयाँ अनुरोध गर्छौँ, र पहिलो प्रम्प्टमा मागेका टोकनहरूको सङ्ख्यालाई पनि ध्यानमा राख्छौँ। त्यसैले यस पटक हामी भन्छौँ `max_output_tokens` १२०० हो।

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     यो कोड चलाएर हेर्दा, अब हामीले निम्न आउटपुट पाउँछौँ:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## आफ्नो सेटअप सुधार्नुहोस्

अहिलेसम्म हामीसँग काम गर्ने कोड छ, तर यसलाई अझ सुधार गर्न केही परिमार्जन गर्नुपर्छ। हामीले गर्नुपर्ने केही कामहरू यस्ता छन्:

- **गोप्य जानकारीलाई कोडबाट अलग राख्नुहोस्**, जस्तै API key। गोप्य जानकारी कोडमा राख्नु हुँदैन र सुरक्षित स्थानमा भण्डारण गर्नुपर्छ। गोप्य जानकारीलाई कोडबाट अलग राख्न हामी environment variables र यस प्रकारका लाइब्रेरीहरू प्रयोग गर्न सक्छौं: `python-dotenv` तिनलाई फाइलबाट लोड गर्न। कोडमा यो यस्तो देखिन्छ:

  1. एउटा `.env` फाइल निम्न सामग्रीसहित बनाउनुहोस्:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > ध्यान दिनुहोस्, Microsoft Foundry मा Azure OpenAI का लागि यसको सट्टा निम्न environment variables सेट गर्नुपर्छ:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     कोडमा environment variables यसरी लोड गर्न सकिन्छ:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **टोकनको लम्बाइबारे केही कुरा**. हामीले चाहेको पाठ उत्पन्न गर्न कति टोकन चाहिन्छ भनेर विचार गर्नुपर्छ। टोकनको पैसा लाग्छ, त्यसैले सम्भव भएसम्म प्रयोग गर्ने टोकनको संख्या कम राख्ने प्रयास गर्नुपर्छ। उदाहरणका लागि, के हामी प्रम्प्टलाई कम टोकन प्रयोग हुने गरी लेख्न सक्छौं?

  प्रयोग हुने टोकनको संख्या परिवर्तन गर्न तपाईं `max_output_tokens` प्यारामिटर प्रयोग गर्न सक्नुहुन्छ। उदाहरणका लागि, 100 टोकन प्रयोग गर्न चाहनुहुन्छ भने यसो गर्नुहोस्:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Temperature सँग प्रयोग**. Temperature का बारेमा हामीले अहिलेसम्म उल्लेख गरेका छैनौं, तर हाम्रो प्रोग्रामले कस्तो काम गर्छ भन्ने सन्दर्भमा यो महत्त्वपूर्ण छ। Temperature को मान जति बढी हुन्छ, आउटपुट त्यति नै अनियमित हुन्छ। यसको विपरीत, temperature को मान जति कम हुन्छ, आउटपुट त्यति नै पूर्वानुमान गर्न सकिने हुन्छ। तपाईं आउटपुटमा विविधता चाहनुहुन्छ वा चाहनुहुन्न भनेर विचार गर्नुहोस्।

  Temperature परिवर्तन गर्न तपाईं `temperature` प्यारामिटर प्रयोग गर्न सक्नुहुन्छ। उदाहरणका लागि, 0.5 को temperature प्रयोग गर्न चाहनुहुन्छ भने यसो गर्नुहोस्:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > ध्यान दिनुहोस्, मान 1.0 को जति नजिक हुन्छ, आउटपुटमा त्यति नै विविधता हुन्छ।

- **Reasoning models ले यो प्रयोग गर्दैनन्: `temperature`**. यो 2026 को महत्त्वपूर्ण परिवर्तन हो। Microsoft Foundry मा हाल उपलब्ध, अप्रचलित नभएका मोडेलहरू **reasoning models** (GPT-5 परिवार, o-series) हुन् - र तिनले **समर्थन गर्दैनन् `temperature` वा `top_p`** (न त `max_tokens`; यसको सट्टा प्रयोग गर्नुहोस् `max_output_tokens`)। `temperature` लाई `gpt-5-mini` मा पठाउनुभयो भने तपाईंले "parameter not supported" त्रुटि पाउनुहुनेछ। त्यसैले माथिको temperature उदाहरण प्रयोग गर्न, sampling controls लाई अझै समर्थन गर्ने मोडेल रोज्नुहोस् - उदाहरणका लागि, एउटा खुला **Llama** मोडेल, जस्तै `Llama-3.3-70B-Instruct` जुन यहाँ उपलब्ध छ: [Microsoft Foundry मोडेल क्याटलग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), र जसलाई Foundry Models / Azure AI Inference endpoint मार्फत कल गरिन्छ (यी `githubmodels-*` नमुनाहरूमा जस्तै)। GPT-5 जस्ता reasoning models का लागि तपाईं आउटपुटलाई फरक तरिकाले निर्देशित गर्नुहुन्छ:
  - **प्रम्प्ट इन्जिनियरिङ** - स्पष्ट निर्देशन, उदाहरण र संरचित आउटपुटले (पाठ हेर्नुहोस्: [04 - प्रप्ट इन्जिनियरिङ](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) पहिले sampling का नियन्त्रणहरूले गर्ने काम गर्छन्।
  - **Reasoning controls** - reasoning effort जस्ता प्यारामिटरहरू/verbosity ले तर्कको गहिराइ र विलम्ब तथा लागतबीच सन्तुलन मिलाउँछन्।

  छोटकरीमा: `temperature`/`top_p` अझै पनि धेरै मोडेलहरूमा मान्य छन् (Llama, Mistral, Phi र GPT-4.x परिवार - यद्यपि GPT-4.x अप्रचलित हुँदै छ), तर प्रवृत्ति भने GPT-5 जस्ता reasoning models मा प्रप्ट इन्जिनियरिङ र reasoning controls प्रयोग गर्ने दिशामा छ।

## असाइनमेन्ट

यस असाइनमेन्टका लागि तपाईं के बनाउने भनेर छनोट गर्न सक्नुहुन्छ।

यहाँ केही सुझावहरू छन्:

- रेसिपी जेनेरेटर एपलाई अझ सुधार गर्न परिमार्जन गर्नुहोस्। Temperature का मानहरू र प्रम्प्टहरूसँग प्रयोग गरेर तपाईं के बनाउन सक्नुहुन्छ हेर्नुहोस्।
- एउटा "अध्ययन साथी" बनाउनुहोस्। यो एपले Python जस्ता कुनै विषयका प्रश्नहरूको जवाफ दिन सक्नुपर्छ। तपाईं "Python मा कुनै निश्चित विषय के हो?" जस्ता प्रम्प्ट राख्न सक्नुहुन्छ, वा कुनै विषयको कोड देखाउन अनुरोध गर्ने प्रम्प्ट राख्न सक्नुहुन्छ।
- इतिहास बट बनाएर इतिहासलाई जीवन्त बनाउनुहोस्। बटलाई कुनै ऐतिहासिक व्यक्तिको भूमिका निर्वाह गर्न निर्देशन दिनुहोस् र उसको जीवन तथा समयबारे प्रश्न सोध्नुहोस्।

## समाधान

### अध्ययन साथी

तल एउटा प्रारम्भिक प्रम्प्ट छ। यसलाई कसरी प्रयोग गर्न र आफ्नो रुचिअनुसार परिमार्जन गर्न सकिन्छ हेर्नुहोस्।

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### इतिहास बट

तपाईंले प्रयोग गर्न सक्ने केही प्रम्प्टहरू यहाँ छन्:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## ज्ञान परीक्षण

Temperature को अवधारणाले के गर्छ?

1. यसले आउटपुट कति अनियमित हुन्छ भन्ने नियन्त्रण गर्छ।
1. यसले प्रतिक्रिया कति ठूलो हुन्छ भन्ने नियन्त्रण गर्छ।
1. यसले कति टोकन प्रयोग हुन्छन् भन्ने नियन्त्रण गर्छ।

## 🚀 चुनौती

असाइनमेन्टमा काम गर्दा temperature फरक-फरक राख्ने प्रयास गर्नुहोस्: यसलाई 0, 0.5 र 1 मा सेट गरेर हेर्नुहोस्। याद राख्नुहोस्, 0 मा सबैभन्दा कम र 1 मा सबैभन्दा बढी विविधता हुन्छ। तपाईंको एपका लागि कुन मान सबैभन्दा राम्रो काम गर्छ?

## उत्कृष्ट काम! आफ्नो सिकाइ जारी राख्नुहोस्

यो पाठ पूरा गरेपछि, हाम्रो [Generative AI सिकाइ संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) हेर्नुहोस् र Generative AI सम्बन्धी आफ्नो ज्ञान अझ बढाउनुहोस्!

हामी कसरी [च्याट एप्लिकेसनहरू बनाउने भनेर हेर्ने पाठ 7 मा जानुहोस्](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->