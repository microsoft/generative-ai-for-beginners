# पाठ उत्पादन अनुप्रयोगहरू निर्माण गर्ने

[![पाठ उत्पादन अनुप्रयोगहरू निर्माण गर्ने](../../../translated_images/ne/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(यो पाठको भिडियो हेर्न माथिको तस्बिरमा क्लिक गर्नुहोस्)_

यस पाठ्यक्रममा अहिलेसम्म तपाईंले प्रॉम्प्टजस्ता आधारभूत अवधारणाहरू र “प्रॉम्प्ट इन्जिनियरिङ” भनिने छुट्टै विधासमेत देखिसक्नुभएको छ। ChatGPT, Office 365, Microsoft Power Platform लगायत तपाईंले प्रयोग गर्न सक्ने धेरै उपकरणहरूले कुनै काम गर्न प्रॉम्प्ट प्रयोग गर्न सहयोग गर्छन्।

आफ्नो अनुप्रयोगमा यस्तो अनुभव थप्न तपाईंले प्रॉम्प्ट, कम्प्लिसनजस्ता अवधारणाहरू बुझ्नुपर्छ र काम गर्न एउटा लाइब्रेरी छान्नुपर्छ। यसै अध्यायमा तपाईंले ठ्याक्कै यही कुरा सिक्नुहुनेछ।

## परिचय

यस अध्यायमा तपाईंले:

- openai लाइब्रेरी र यसका आधारभूत अवधारणाहरूबारे जान्नुहुनेछ।
- openai प्रयोग गरेर पाठ उत्पादन गर्ने अनुप्रयोग बनाउनुहुनेछ।
- पाठ उत्पादन गर्ने अनुप्रयोग बनाउन प्रॉम्प्ट, तापक्रम र टोकनजस्ता अवधारणाहरू कसरी प्रयोग गर्ने भन्ने बुझ्नुहुनेछ।

## सिकाइका लक्ष्यहरू

यो पाठको अन्त्यमा, तपाईंले:

- पाठ उत्पादन गर्ने अनुप्रयोग के हो भनेर व्याख्या गर्न सक्नुहुनेछ।
- openai प्रयोग गरेर पाठ उत्पादन गर्ने अनुप्रयोग बनाउन सक्नुहुनेछ।
- थप वा कम टोकन प्रयोग गर्न र फरक आउटपुट पाउन तापक्रम परिवर्तन गर्न आफ्नो अनुप्रयोग कन्फिगर गर्न सक्नुहुनेछ।

## पाठ उत्पादन गर्ने अनुप्रयोग भनेको के हो?

सामान्यतया, अनुप्रयोग बनाउँदा त्यसमा निम्नजस्तो कुनै न कुनै प्रकारको इन्टरफेस हुन्छ:

- आदेशमा आधारित। कन्सोल अनुप्रयोगहरू सामान्यतया त्यस्ता अनुप्रयोग हुन् जहाँ तपाईं आदेश टाइप गर्नुहुन्छ र त्यसले काम गर्छ। उदाहरणका लागि, `git` आदेशमा आधारित अनुप्रयोग हो।
- प्रयोगकर्ता इन्टरफेस (UI)। केही अनुप्रयोगहरूमा ग्राफिकल प्रयोगकर्ता इन्टरफेस हुन्छ (GUIs) जहाँ तपाईं बटनमा क्लिक गर्नुहुन्छ, पाठ इनपुट गर्नुहुन्छ, विकल्प छान्नुहुन्छ र अरू काम गर्नुहुन्छ।

### कन्सोल र UI अनुप्रयोगहरूका सीमितता

तपाईंले आदेश टाइप गर्ने आदेशमा आधारित अनुप्रयोगसँग यसको तुलना गर्नुहोस्:

- **यसका सीमितता छन्**. तपाईंले कुनै पनि आदेश टाइप गर्न सक्नुहुन्न, अनुप्रयोगले समर्थन गर्ने आदेशहरू मात्र टाइप गर्न सक्नुहुन्छ।
- **भाषा-विशेष**. केही अनुप्रयोगहरूले धेरै भाषालाई समर्थन गर्छन्, तर थप भाषाको समर्थन जोड्न सकिने भए पनि पूर्वनिर्धारित रूपमा अनुप्रयोग एउटा खास भाषाका लागि बनाइएको हुन्छ।

### पाठ उत्पादन गर्ने अनुप्रयोगका फाइदाहरू

त्यसो भए पाठ उत्पादन गर्ने अनुप्रयोग कसरी फरक हुन्छ?

पाठ उत्पादन गर्ने अनुप्रयोगमा तपाईंलाई बढी लचकता हुन्छ; तपाईं आदेशहरूको निश्चित सूची वा कुनै खास इनपुट भाषामा सीमित हुनुहुन्न। बरु, अनुप्रयोगसँग अन्तर्क्रिया गर्न तपाईं प्राकृतिक भाषा प्रयोग गर्न सक्नुहुन्छ। अर्को फाइदा के हो भने, तपाईं पहिले नै जानकारीको विशाल भण्डारमा प्रशिक्षित डेटा स्रोतसँग अन्तर्क्रिया गरिरहनुभएको हुन्छ, जबकि परम्परागत अनुप्रयोगमा डेटाबेसमा भएका कुराले मात्र सीमित हुन सक्छ।

### पाठ उत्पादन गर्ने अनुप्रयोगबाट म के बनाउन सक्छु?

तपाईंले बनाउन सक्ने धेरै कुरा छन्। उदाहरणका लागि:

- **च्याटबट**. तपाईंको कम्पनी र यसका उत्पादनजस्ता विषयमा प्रश्नहरूको जवाफ दिने च्याटबट उपयुक्त हुन सक्छ।
- **सहायक**. LLM हरू पाठको सारांश बनाउने, पाठबाट उपयोगी जानकारी निकाल्ने, बायोडाटा जस्ता पाठ तयार गर्ने र अन्य काममा निकै उपयोगी हुन्छन्।
- **कोड सहायक**. तपाईंले प्रयोग गर्ने भाषा मोडेलअनुसार, कोड लेख्न सहयोग गर्ने कोड सहायक बनाउन सक्नुहुन्छ। उदाहरणका लागि, कोड लेख्न सहयोग लिन GitHub Copilot जस्तो उत्पादन र ChatGPT प्रयोग गर्न सक्नुहुन्छ।

## म कसरी सुरु गर्न सक्छु?

यसका लागि तपाईंले LLM सँग एकीकरण गर्ने तरिका खोज्नुपर्छ। सामान्यतया यसका दुईवटा उपाय छन्:

- API प्रयोग गर्नुहोस्। यहाँ तपाईं आफ्नो प्रॉम्प्टसहित वेब अनुरोधहरू तयार गर्नुहुन्छ र त्यसको जवाफमा उत्पन्न पाठ प्राप्त गर्नुहुन्छ।
- लाइब्रेरी प्रयोग गर्नुहोस्। लाइब्रेरीहरूले API कलहरूलाई समेटेर प्रयोग गर्न सजिलो बनाउँछन्।

Microsoft Foundry का लागि, [प्रदायक र जीवनचक्र सेटअप](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
डिप्लोय गर्नुअघि अनुसरण गर्नुहोस्। [स्वतन्त्र Python रेसिपी नमुना](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
अनुमति प्राप्त स्रोत कुञ्जी वा [कुञ्जीविहीन Microsoft Entra ID प्रमाणीकरण](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
प्रमाणीकरणको यो विकल्प यो स्क्रिप्टमा मात्र लागू हुन्छ; नोटबुकहरू र
TypeScript उदाहरणहरूले तिनमा दस्तावेज गरिएको कुञ्जीमा आधारित सेटअप नै प्रयोग गर्छन्।

## लाइब्रेरीहरू/SDK हरू

LLM सँग काम गर्नका लागि केही प्रख्यात लाइब्रेरीहरू छन्, जस्तै:

- **openai**, यो लाइब्रेरीले तपाईंको मोडेलसँग जडान गर्न र प्रॉम्प्ट पठाउन सजिलो बनाउँछ।

त्यसपछि अझ उच्च तहमा काम गर्ने लाइब्रेरीहरू छन्, जस्तै:

- **Langchain**. Langchain प्रख्यात छ र Python लाई समर्थन गर्छ।
- **Semantic Kernel**. Semantic Kernel Microsoft को लाइब्रेरी हो, जसले C#, Python र Java भाषालाई समर्थन गर्छ।

## openai प्रयोग गरेर पहिलो अनुप्रयोग

हाम्रो पहिलो अनुप्रयोग कसरी बनाउन सकिन्छ, हामीलाई कुन लाइब्रेरी चाहिन्छ र कति आवश्यक पर्छ भन्ने हेरौँ।

### openai स्थापना गर्नुहोस्

OpenAI वा Azure OpenAI सँग अन्तर्क्रिया गर्न धेरै लाइब्रेरी उपलब्ध छन्। C#, Python, JavaScript, Java र अन्य धेरै प्रोग्रामिङ भाषाहरू पनि प्रयोग गर्न सकिन्छ। हामीले `openai` Python लाइब्रेरी प्रयोग गर्ने निर्णय गरेका छौँ, त्यसैले यसलाई स्थापना गर्न `pip` प्रयोग गर्नेछौँ।

```bash
pip install openai
```

### स्रोत सिर्जना गर्नुहोस्

तपाईंले निम्न चरणहरू पूरा गर्नुपर्छ:

- Azure मा खाता सिर्जना गर्नुहोस् [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI मा पहुँच प्राप्त गर्नुहोस्। यहाँ जानुहोस् [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) र पहुँचका लागि अनुरोध गर्नुहोस्।

  > [!NOTE]
  > यो लेख लेखिएको समयमा, Azure OpenAI मा पहुँचका लागि आवेदन दिनुपर्छ।

- Python स्थापना गर्नुहोस् <https://www.python.org/>
- Azure OpenAI Service स्रोत सिर्जना गर्नुहोस्। स्रोत कसरी सिर्जना गर्ने भन्ने जानकारीका लागि यो मार्गदर्शिका हेर्नुहोस् [स्रोत सिर्जना गर्नुहोस्](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API कुञ्जी र एन्डपोइन्ट पत्ता लगाउनुहोस्

यस चरणमा, तपाईंले आफ्नो `openai` लाइब्रेरीलाई कुन API कुञ्जी प्रयोग गर्ने भनेर बताउनुपर्छ। आफ्नो API कुञ्जी पत्ता लगाउन, Azure OpenAI स्रोतको “Keys and Endpoint” खण्डमा जानुहोस् र “Key 1” को मान प्रतिलिपि गर्नुहोस्।

![Azure Portal मा Keys and Endpoint स्रोतको पृष्ठ](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

अब तपाईंले यो जानकारी प्रतिलिपि गरिसक्नुभएको छ, लाइब्रेरीहरूलाई यसको प्रयोग गर्न निर्देशन दिऔँ।

> [!NOTE]
> आफ्नो API कुञ्जीलाई कोडबाट अलग राख्नु राम्रो हुन्छ। वातावरणीय चलहरू प्रयोग गरेर त्यसो गर्न सक्नुहुन्छ।
>
> - वातावरणीय चल `OPENAI_API_KEY` लाई आफ्नो API कुञ्जीमा सेट गर्नुहोस्।
>   `export OPENAI_API_KEY='sk-...'`

### Azure कन्फिगरेसन सेटअप गर्नुहोस्

यदि तपाईं Azure OpenAI प्रयोग गर्दै हुनुहुन्छ भने (जुन अहिले Microsoft Foundry को हिस्सा हो), कन्फिगरेसन यसरी सेटअप गर्नुहोस्। हामी मानक `OpenAI` क्लाइन्ट प्रयोग गर्छौँ, जसलाई Azure OpenAI `/openai/v1/` एन्डपोइन्टमा पोइन्ट गरिएको छ। यसले Responses API सँग काम गर्छ र कुनै `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

माथि हामी निम्न कुरा सेट गर्दैछौँ:

- `api_key`, यो Azure Portal वा Microsoft Foundry portal मा भेटिने तपाईंको API कुञ्जी हो।
- `base_url`, यो तपाईंको Foundry स्रोतको एन्डपोइन्ट हो, जसमा `/openai/v1/` थपिएको हुन्छ। स्थिर v1 एन्डपोइन्टले OpenAI र Azure OpenAI दुवैमा काम गर्छ र कुनै `api_version` व्यवस्थापन चाहिँदैन।

> [!NOTE] > `os.environ` ले वातावरणीय चलहरू पढ्छ। यसलाई वातावरणीय चलहरू पढ्न प्रयोग गर्न सक्नुहुन्छ, जस्तै `AZURE_OPENAI_API_KEY` र `AZURE_OPENAI_ENDPOINT`। यी वातावरणीय चलहरू आफ्नो टर्मिनलमा वा `dotenv`.

## पाठ उत्पन्न गर्नुहोस्

पाठ उत्पन्न गर्न, `responses.create` मेथडमार्फत Responses API प्रयोग गर्नुहोस्। यहाँ एउटा उदाहरण छ:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

माथिको कोडमा, हामीले प्रतिक्रिया सिर्जना गरेर प्रयोग गर्न चाहेको मोडेल र प्रॉम्प्ट पठाएका छौँ। त्यसपछि उत्पन्न पाठलाई `response.output_text`.

### धेरै चरणको कुराकानी

Responses API एउटै चरणको पाठ उत्पादन र धेरै चरणका च्याटबट दुवैका लागि उपयुक्त छ - कुराकानी तयार गर्न तपाईंले `input` मा सन्देशहरूको सूची उपलब्ध गराउनुहुन्छ:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

यस सुविधाबारे थप जानकारी आगामी अध्यायमा दिइनेछ।

## अभ्यास - तपाईंको पहिलो पाठ उत्पादन अनुप्रयोग

अब openai सेटअप र कन्फिगर गर्ने तरिका सिकिसकेपछि, आफ्नो पहिलो पाठ उत्पादन अनुप्रयोग बनाउने समय आएको छ। अनुप्रयोग बनाउन यी चरणहरू अनुसरण गर्नुहोस्:

1. भर्चुअल वातावरण सिर्जना गर्नुहोस् र openai स्थापना गर्नुहोस्:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Windows प्रयोग गर्दै हुनुहुन्छ भने, यसको सट्टा `venv\Scripts\activate` टाइप गर्नुहोस् `source venv/bin/activate`.

   > [!NOTE]
   > Azure OpenAI कुञ्जी पत्ता लगाउन [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) मा जानुहोस् र `Open AI` खोजेर छान्नुहोस् `Open AI resource` त्यसपछि छान्नुहोस् `Keys and Endpoint` र `Key 1` मान प्रतिलिपि गर्नुहोस्।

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
   > यदि तपाईं Azure नभई (साधारण OpenAI)प्रयोग गर्दै हुनुहुन्छ भने, `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (हुँदैन `base_url`) र डिप्लोयमेन्टको नामको सट्टा `gpt-6-luna` जस्तो मोडेलको नाम पठाउनुहोस्। [प्रदायकअनुसारको जीवनचक्र समीक्षा](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)हेर्नुहोस्; Azure र प्रत्यक्ष OpenAI का तालिका फरक छन्।

   तपाईंले निम्नजस्तो आउटपुट देख्नुपर्छ:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## विभिन्न प्रयोजनका लागि विभिन्न प्रकारका प्रॉम्प्ट

अब तपाईंले प्रॉम्प्ट प्रयोग गरेर पाठ कसरी उत्पन्न गर्ने देखिसक्नुभयो। तपाईंसँग एउटा चलिरहेको प्रोग्राम पनि छ, जसलाई परिमार्जन गरेर विभिन्न प्रकारका पाठ उत्पन्न गर्न सक्नुहुन्छ।

प्रॉम्प्टहरू अनेकौँ कामका लागि प्रयोग गर्न सकिन्छ। उदाहरणका लागि:

- **कुनै प्रकारको पाठ उत्पन्न गर्नुहोस्**. उदाहरणका लागि, तपाईं कविता वा क्विजका प्रश्नहरू उत्पन्न गर्न सक्नुहुन्छ।
- **जानकारी खोज्नुहोस्**. तपाईं निम्न उदाहरणजस्ता जानकारी खोज्न प्रॉम्प्ट प्रयोग गर्न सक्नुहुन्छ: “वेब विकासमा CORS को अर्थ के हो?”
- **कोड उत्पन्न गर्नुहोस्**. कोड उत्पन्न गर्न प्रॉम्प्ट प्रयोग गर्न सक्नुहुन्छ। उदाहरणका लागि, इमेल प्रमाणीकरणका लागि प्रयोग हुने नियमित अभिव्यक्ति विकास गर्न वा वेब अनुप्रयोगजस्तो पूरै प्रोग्राम उत्पन्न गर्न सक्नुहुन्छ।

## अझ व्यावहारिक प्रयोग: रेसिपी जनरेटर

कल्पना गर्नुहोस्, तपाईंसँग घरमा केही सामग्री छन् र तपाईं केही परिकार पकाउन चाहनुहुन्छ। त्यसका लागि तपाईंलाई रेसिपी चाहिन्छ। रेसिपी खोज्ने एउटा तरिका खोज इन्जिन प्रयोग गर्नु हो, वा त्यसका लागि LLM प्रयोग गर्न सक्नुहुन्छ।

तपाईंले यस्तो प्रॉम्प्ट लेख्न सक्नुहुन्छ:

> “निम्न सामग्री प्रयोग गरिएको परिकारका ५ वटा रेसिपी देखाउनुहोस्: कुखुरा, आलु र गाजर। प्रत्येक रेसिपीमा प्रयोग भएका सबै सामग्रीको सूची दिनुहोस्।”

माथिको प्रॉम्प्टमा आधारित जवाफ यस्तो байन सक्छ:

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

यो नतिजа राम्रो байна, अब मलाई के पकाउनेгээ थाहा छ। यस үед उपयोगी सुधारहरू हुन सक्छन्:

- मलाई मन नपर्ने वा जसबाट एलर्जी हुने सामग्री हटाउने।
- घरमा सबै सामग्री नभएको अवस्थामा किनमेलको सूची तयार गर्ने।

माथिका अवस्थाहरूका लागि, थप एउटा प्रॉम्प्ट थपौँ:

> “मलाई लसुनबाट एलर्जी हुने भएकाले लसुन भएका रेसिपीहरू हटाएर त्यसको सट्टा अरू केही राख्नुहोस्। साथै, घरमा कुखुरा, आलु र गाजर पहिल्यै भएको कुरा ध्यानमा राखेर रेसिपीहरूका लागि किनमेलको सूची तयार गर्नुहोस्।”

अब तपाईंले नयाँ नतिजा पाउनुहुन्छ, अर्थात्:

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

यी हुन् तपाईंका पाँचवटा रेसिपी; तिनमा लसुन छैन र घरमा पहिल्यै भएका सामग्रीलाई ध्यानमा राखेर किनमेलको सूची पनि तयार भएको छ।

## अभ्यास - रेसिपी जनरेटर बनाउनुहोस्

अब हामीले एउटा परिदृश्य अभ्यास गरिसकेका छौँ, त्यसैले देखाइएको परिदृश्यअनुसार कोड लेखौँ। त्यसका लागि यी चरणहरू अनुसरण गर्नुहोस्:

1. पहिल्यै रहेको _app.py_ फाइललाई सुरुवातको आधारका रूपमा प्रयोग गर्नुहोस्
1. चल `prompt` पत्ता लगाउनुहोस् र त्यसको कोड निम्नअनुसार परिवर्तन गर्नुहोस्:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   अब कोड चलाउनुभयो भने, तपाईंले यस्तो खालको आउटपुट देख्नुपर्छ:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ध्यान दिनुहोस्, तपाईंको LLM अनिश्चिततामूलक हुन्छ, त्यसैले प्रोग्राम चलाउँदा हरेक पटक फरक नतिजा आउन सक्छ।

   राम्रो, अब यसलाई कसरी सुधार्न सकिन्छ हेरौँ। सुधारका लागि, सामग्री र रेसिपीको सङ्ख्या परिवर्तन गर्न मिल्ने गरी कोडलाई लचिलो बनाउन चाहन्छौँ।

1. कोडलाई निम्न तरिकाले परिवर्तन गरौँ:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   परीक्षणका लागि कोड चलाउँदा, नतिजा यस्तो देखिन सक्छ:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### फिल्टर र किनमेलको सूची थपेर सुधार गर्नुहोस्

अब हामीसँग रेसिपी तयार गर्न सक्ने एउटा काम गर्ने अनुप्रयोग छ। यो लचिलो पनि छ, किनभने यसले रेसिपीको सङ्ख्या र प्रयोग गरिने सामग्री दुवैका लागि प्रयोगकर्ताले दिएको इनपुटमा भर पर्छ।

यसलाई अझ सुधार्न, हामी निम्न कुरा थप्न चाहन्छौँ:

- **सामग्रीहरू फिल्टर गर्नुहोस्**. हामीलाई मन नपर्ने वा जसबाट एलर्जी हुने सामग्री हटाउन सक्ने हुनुपर्छ। यो परिवर्तन गर्न, विद्यमान प्रॉम्प्ट सम्पादन गरेर अन्त्यमा यस्तो फिल्टर सर्त थप्न सक्छौँ:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  माथि हामी `{filter}` लाई प्रॉम्प्टको अन्त्यमा थप्छौँ र प्रयोगकर्ताबाट फिल्टर मान पनि लिन्छौँ।

  अब प्रोग्राम चलाउँदा इनपुटको उदाहरण यस्तो हुन सक्छ:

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

  तपाईंले देख्नुभएझैँ, दूध भएका सबै रेसिपी फिल्टर गरिएका छन्। तर यदि तपाईंलाई ल्याक्टोज सहन हुँदैन भने, चीज भएका रेसिपीहरू पनि फिल्टर गर्न चाहनुहोला; त्यसैले स्पष्ट हुनुपर्छ।

- **किनमेलको सूची तयार गर्नुहोस्**. घरमा पहिल्यै भएका सामग्रीलाई ध्यानमा राखेर किनमेलको सूची तयार गर्न चाहन्छौँ।

  यो सुविधा बनाउन, हामी सबै कुरा एउटै प्रॉम्प्टमा समाधान गर्न सक्छौँ वा दुईवटा प्रॉम्प्टमा बाँड्न सक्छौँ। पछिल्लो उपाय प्रयास गरौँ। यहाँ हामी थप एउटा प्रॉम्प्ट थप्ने सुझाव दिँदैछौँ, तर त्यसले काम गर्न पहिलो प्रॉम्प्टको नतिजालाई दोस्रो प्रॉम्प्टमा सन्दर्भका रूपमा थप्नुपर्छ।

  पहिलो प्रॉम्प्टको नतिजा प्रिन्ट गर्ने कोडको भाग पत्ता लगाउनुहोस् र त्यसको तल निम्न कोड थप्नुहोस्:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  निम्न कुरामा ध्यान दिनुहोस्:

  1. पहिलो prompt बाट आएको नतिजा नयाँ prompt मा थपेर हामी नयाँ prompt बनाउँदैछौँ:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. हामी नयाँ अनुरोध गर्छौँ, तर पहिलो prompt मा मागेका token को सङ्ख्यालाई पनि ध्यानमा राख्छौँ, त्यसैले यसपटक हामी भन्छौँ `max_output_tokens` १२०० हुन्छ।

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     यो कोड चलाएर हेर्दा, अब हामीलाई निम्न आउटपुट प्राप्त हुन्छ:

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

अहिलेसम्म हामीसँग काम गर्ने कोड छ, तर अझ सुधार गर्न केही परिवर्तन गर्नुपर्छ। हामीले गर्नुपर्ने केही कुरा यस्ता छन्:

- **गोप्य जानकारीलाई कोडबाट अलग राख्नुहोस्**, जस्तै API key। गोप्य जानकारी कोडमा राख्नु हुँदैन; यसलाई सुरक्षित स्थानमा भण्डारण गर्नुपर्छ। गोप्य जानकारीलाई कोडबाट अलग राख्न, हामी environment variables र तिनलाई फाइलबाट लोड गर्ने `python-dotenv` जस्ता library प्रयोग गर्न सक्छौँ। कोडमा यो यस्तो देखिन्छ:

  1. एउटा `.env` फाइल बनाउनुहोस् र त्यसमा निम्न सामग्री राख्नुहोस्:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > ध्यान दिनुहोस्, Microsoft Foundry मा Azure OpenAI प्रयोग गर्दा, यसको सट्टा निम्न environment variables सेट गर्नुपर्छ:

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

- **token को लम्बाइबारे केही कुरा**. हामीले चाहेको पाठ तयार गर्न कति token चाहिन्छ भन्नेबारे विचार गर्नुपर्छ। Token प्रयोग गर्दा पैसा लाग्छ, त्यसैले सम्भव भएसम्म token को प्रयोग किफायती बनाउनुपर्छ। उदाहरणका लागि, कम token प्रयोग हुने गरी prompt लेख्न सकिन्छ कि?

  प्रयोग हुने token परिवर्तन गर्न, तपाईंले `max_output_tokens` parameter प्रयोग गर्न सक्नुहुन्छ। उदाहरणका लागि, १०० token प्रयोग गर्न चाहनुहुन्छ भने, यसो गर्नुहोस्:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **temperature प्रयोग गरेर हेर्नुहोस्**. हामीले अहिलेसम्म temperature को कुरा गरेका छैनौँ, तर हाम्रो कार्यक्रमले कसरी काम गर्छ भन्ने सन्दर्भमा यो महत्त्वपूर्ण छ। temperature को मान जति उच्च हुन्छ, आउटपुट त्यति नै अनियमित हुन्छ। यसको विपरीत, temperature को मान जति कम हुन्छ, आउटपुट त्यति नै अनुमानयोग्य हुन्छ। तपाईंको आउटपुटमा विविधता चाहिन्छ कि चाहिँदैन, विचार गर्नुहोस्।

  temperature परिवर्तन गर्न, तपाईंले `temperature` parameter प्रयोग गर्न सक्नुहुन्छ। उदाहरणका लागि, temperature ०.५ राख्न चाहनुहुन्छ भने, यसो गर्नुहोस्:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > ध्यान दिनुहोस्, मान १.० को जति नजिक हुन्छ, आउटपुटमा त्यति नै धेरै विविधता हुन्छ।

- **स्याम्पलिङ मोडेल र reasoning सेटिङमा निर्भर गर्छ**. यी उदाहरणहरूले `gpt-6-luna` reasoning बन्द गरिएको प्रयोग गर्छन्। `githubmodels-*` temperature नोटबुकहरू र JavaScript नमुनाले Chat Completions प्रयोग गर्छन्, त्यसैले तिनले `reasoning_effort="none"` र `max_completion_tokens` को सट्टा प्रयोग गर्छन्। तापक्रमहरू तुलना गर्दा यही सेटिङ राख्नुहोस्। पहिलेका `gpt-5-mini` नमुनाहरूले यी sampling controls समर्थन गर्दैनथे, र पहिले प्रयोग गरिएको hosted Llama विकल्प हाम्रो समीक्षा समयसीमाअघि नै हटाइँदैछ। reasoning सक्षम भएको मोडेल चलाउँदा, यो प्रयोग गर्नुहोस्:
  - **Prompt engineering** - स्पष्ट निर्देशन, उदाहरण र संरचित आउटपुट (पाठ हेर्नुहोस् [०४ - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) पहिले sampling knobs ले गर्ने काम गर्छन्।
  - **Reasoning controls** - reasoning effort जस्ता parameter/ले reasoning को गहिराइलाई latency र लागतसँग सन्तुलित गर्छन्।

  मोडेल परिवर्तन गर्नुअघि [GPT-6 का parameter सम्बन्धी निर्देशन](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) र [Azure को reasoning समर्थन](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) हेर्नुहोस्। reasoning गर्न सक्ने मोडेलले sampling controls स्वतः स्वीकार गर्छ भन्ने हुँदैन। token को सानो सीमा राख्दा त्यसमा reasoning token पनि गनिन्छ, त्यसैले देखिने आउटपुटका लागि पर्याप्त ठाउँ छाड्न यी छोटा अभ्यासमा reasoning बन्द गरिएको छ।

## असाइनमेन्ट

यस असाइनमेन्टका लागि तपाईं आफूले बनाउन चाहेको कुरा रोज्न सक्नुहुन्छ।

यहाँ केही सुझाव छन्:

- रेसिपी जनरेटर एपलाई थप सुधार गर्नुहोस्। temperature का मान र prompt सँग खेल्दै हेर्नुहोस् र के बनाउन सकिन्छ पत्ता लगाउनुहोस्।
- एउटा "अध्ययन साथी" बनाउनुहोस्। यो एपले Python जस्ता विषयबारेका प्रश्नहरूको जवाफ दिन सक्नुपर्छ। उदाहरणका लागि, "Python मा कुनै खास विषय के हो?" जस्ता prompt राख्न सक्नुहुन्छ, वा कुनै खास विषयको कोड देखाउन अनुरोध गर्ने prompt बनाउन सक्नुहुन्छ।
- इतिहास बोट बनाउनुहोस्, इतिहासलाई जीवन्त बनाउनुहोस्। बोटलाई कुनै ऐतिहासिक पात्रको भूमिका खेल्न निर्देशन दिनुहोस् र त्यसको जीवन तथा समयबारे प्रश्न सोध्नुहोस्।

## समाधान

### अध्ययन साथी

तल सुरु गर्नका लागि एउटा prompt दिइएको छ। यसलाई प्रयोग गरेर आफ्नो रुचिअनुसार कसरी परिमार्जन गर्न सकिन्छ, हेर्नुहोस्।

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### इतिहास बोट

तपाईंले प्रयोग गर्न सक्ने केही prompt यहाँ छन्:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## ज्ञान जाँच

temperature अवधारणाले के गर्छ?

1. यसले आउटपुट कति अनियमित हुन्छ भन्ने नियन्त्रण गर्छ।
1. यसले जवाफ कति लामो हुन्छ भन्ने नियन्त्रण गर्छ।
1. यसले कति token प्रयोग हुन्छन् भन्ने नियन्त्रण गर्छ।

## 🚀 चुनौती

असाइनमेन्ट गर्दा temperature फरक–फरक राखेर हेर्नुहोस्; यसलाई ०, ०.५ र १ मा सेट गर्नुहोस्। ० मा सबैभन्दा कम र १ मा सबैभन्दा धेरै विविधता हुन्छ भन्ने कुरा सम्झनुहोस्। तपाईंको एपका लागि कुन मान उपयुक्त हुन्छ?

## उत्कृष्ट काम! आफ्नो सिकाइ जारी राख्नुहोस्

यो पाठ पूरा गरेपछि, आफ्नो Generative AI ज्ञानलाई अझ उन्नत बनाउन [Generative AI सिकाइ संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) हेर्नुहोस्!

पाठ ७ मा जानुहोस्, जहाँ हामी कसरी [च्याट एप्लिकेसनहरू बनाउने भन्नेबारे हेर्नेछौँ](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->