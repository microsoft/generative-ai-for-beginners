# इस पाठ्यक्रम की शुरुआत करें

हमें बहुत खुशी है कि आप यह पाठ्यक्रम शुरू कर रहे हैं और देखेंगे कि जनरेटिव AI से क्या बनाने की प्रेरणा मिलती है!

आपकी सफलता सुनिश्चित करने के लिए, इस पृष्ठ पर सेटअप के चरण, तकनीकी आवश्यकताएँ और ज़रूरत पड़ने पर सहायता पाने के तरीके दिए गए हैं।

## सेटअप के चरण

इस पाठ्यक्रम को शुरू करने के लिए, आपको निम्नलिखित चरण पूरे करने होंगे।

पहले चुनें कि आपका **मॉडल** कहाँ चलेगा। अपने लैपटॉप पर Python चलाने से
यह अपने-आप पाठ को ऑफ़लाइन नहीं बना देता: क्लाउड के नमूने अब भी अनुरोध भेजते हैं
अपने कॉन्फ़िगर किए गए प्रदाता को। मॉडल चुनने या डिप्लॉयमेंट के लिए भुगतान करने से पहले [प्रदाता और जीवनचक्र मार्गदर्शिका देखें](./03-providers.md?WT.mc_id=academic-105485-koreyst)
।

| आपका लक्ष्य | शुरुआती विकल्प |
| --- | --- |
| Microsoft Foundry क्लाउड मॉडल का उपयोग करें | इन निर्देशों का पालन करें: [क्लाउड प्रदाता सेटअप](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal)। हर मॉडल के लिए डिप्लॉयमेंट, अनुमत प्रमाणीकरण विधि और जीवनचक्र जाँच आवश्यक है। |
| API कुंजियाँ अक्षम किए गए Foundry संसाधन का उपयोग करें | इसका उपयोग करें: [बिना कुंजी वाला Lesson 06 Python नमूना](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) या Lesson 17 का अपना सेटअप। कुंजी-आधारित अन्य नमूनों को अनुकूलित करना होगा; केवल CLI में साइन इन करने से उनका प्रमाणीकरण नहीं बदलता। |
| अपने डिवाइस पर डाउनलोड किए गए मॉडल का निरीक्षण करें | इन निर्देशों का पालन करें: [Foundry Local टेक्स्ट डायग्नोस्टिक](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)। यह वैकल्पिक पूर्वावलोकन जाँच है, छह महीने के लिए अनुमोदित क्लाउड लैब का विकल्प नहीं। इसे Codespaces के बाहर, सीधे अपने डिवाइस पर चलाएँ। |

### 1. इस रिपॉज़िटरी को फ़ोर्क करें

[इस पूरी रिपॉज़िटरी को फ़ोर्क करें](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ताकि आप अपने GitHub खाते में कोड बदल सकें और चुनौतियाँ पूरी कर सकें। आप इस रिपॉज़िटरी को ढूँढ़ना और इससे जुड़ी अन्य रिपॉज़िटरी ढूँढ़ना आसान बनाने के लिए इसे [स्टार भी कर सकते हैं (🌟) इस रिपॉज़िटरी को](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ।

### 2. Codespace बनाएँ

कोड चलाते समय निर्भरता संबंधी समस्याओं से बचने के लिए, हमारा सुझाव है कि यह पाठ्यक्रम यहाँ चलाएँ: [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

अपने फ़ोर्क में: **Code -> Codespaces -> main पर नया**

![Codespace बनाने के बटन दिखाने वाला डायलॉग](../../../translated_images/hi/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI उदाहरणों के लिए सीक्रेट जोड़ें

1. ⚙️ गियर आइकन -> Command Palette-> Codespaces : Manage user secret -> नया सीक्रेट जोड़ें।
2. नाम OPENAI_API_KEY, अपनी कुंजी पेस्ट करें और Save पर क्लिक करें।

के लिए [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), यह API कुंजी वाला चरण छोड़ दें। इसके Python और .NET नमूनों में Foundry प्रोजेक्ट के साथ Microsoft Entra ID साइन-इन का उपयोग होता है। पाठ के अपने निर्भरता और परिवेश सेटअप का पालन करें, जिसमें Python 3.12+ शामिल है (3.14.11 का सुझाव दिया जाता है) या .NET 8 SDK अथवा उसका बाद का संस्करण।

### 3. अब आगे क्या?

| मैं चाहता/चाहती हूँ…          | यहाँ जाएँ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| पाठ 1 शुरू करें      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ऑफ़लाइन काम करें        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM प्रदाता सेटअप करें | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| अन्य शिक्षार्थियों से मिलें | [हमारे Discord से जुड़ें](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## समस्या निवारण


| लक्षण                                   | समाधान                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| कंटेनर बिल्ड अटक गया > 10 मिनट            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | टर्मिनल कनेक्ट नहीं हुआ; क्लिक करें **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI से            | गलत / समाप्त हो चुकी `OPENAI_API_KEY`                                |
| VS Code में “Dev container mounting…” दिखता है   | ब्राउज़र टैब रीफ़्रेश करें—कभी-कभी Codespaces का कनेक्शन टूट जाता है   |
| नोटबुक कर्नेल उपलब्ध नहीं                   | नोटबुक मेनू ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-आधारित सिस्टम:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **संपादित करें `.env` फ़ाइल**: खोलें `.env` फ़ाइल को टेक्स्ट एडिटर में (जैसे VS Code, Notepad++ या किसी अन्य एडिटर में)। फ़ाइल में निम्नलिखित पंक्तियाँ जोड़ें और प्लेसहोल्डर की जगह अपने Microsoft Foundry Models एंडपॉइंट और कुंजी डालें (देखें [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) इन्हें पाने का तरीका जानने के लिए):

   > **ध्यान दें:** इस्तेमाल करें [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) होस्ट किए गए मॉडलों के लिए। [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) मॉडल API कुंजियों के बजाय Microsoft Entra ID का उपयोग करता है; उस पाठ के अपने सेटअप निर्देशों का पालन करें।

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फ़ाइल सहेजें**: बदलाव सहेजें और टेक्स्ट एडिटर बंद करें।

5. **इंस्टॉल करें `python-dotenv`**: अगर आपने अभी तक इंस्टॉल नहीं किया है, तो आपको यह इंस्टॉल करना होगा: `python-dotenv` परिवेश चर को `.env` फ़ाइल से अपने Python एप्लिकेशन में लोड करने वाला पैकेज। आप इसे इस कमांड से इंस्टॉल कर सकते हैं: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **अपनी Python स्क्रिप्ट में परिवेश चर लोड करें**: अपनी Python स्क्रिप्ट में इसका उपयोग करें: `python-dotenv` पैकेज, ताकि परिवेश चर `.env` फ़ाइल से लोड हो सकें:

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

बस इतना ही! आपने सफलतापूर्वक `.env` फ़ाइल बनाई, उसमें Microsoft Foundry Models के क्रेडेंशियल जोड़े और उन्हें अपने Python एप्लिकेशन में लोड किया।

## अपने कंप्यूटर पर स्थानीय रूप से कैसे चलाएँ

Python के उदाहरणों को स्थानीय रूप से चलाने के लिए, [Python 3.14.11 इंस्टॉल करें](https://www.python.org/downloads/release/python-31411/) और [स्थानीय सेटअप मार्गदर्शिका](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)का पालन करें। पाठ्यक्रम के लिए Python 3.12 न्यूनतम आवश्यक संस्करण है। Lesson 17 की निर्भरताएँ अलग हैं; उसके .NET विकल्प के लिए .NET 8 SDK या बाद का संस्करण चाहिए।

इसके बाद रिपॉज़िटरी का उपयोग करने के लिए, आपको इसे क्लोन करना होगा:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

सब कुछ चेक आउट करने के बाद, आप शुरुआत कर सकते हैं!

## वैकल्पिक चरण

### Miniconda इंस्टॉल करना

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) एक हल्का इंस्टॉलर है, जिससे आप इंस्टॉल कर सकते हैं [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python और कुछ पैकेज भी।
Conda एक पैकेज मैनेजर है, जो अलग-अलग Python [**वर्चुअल परिवेशों**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) और पैकेजों के बीच सेटअप करना और स्विच करना आसान बनाता है। यह ऐसे पैकेज इंस्टॉल करने के लिए भी उपयोगी है जो इनके ज़रिए उपलब्ध नहीं हैं: `pip`.

आप [MiniConda इंस्टॉलेशन गाइड](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) का पालन करके इसे सेटअप कर सकते हैं।

Miniconda इंस्टॉल करने के बाद, आपको [रिपॉज़िटरी](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (को क्लोन करना होगा, अगर आपने पहले से ऐसा नहीं किया है)

दी गई `.devcontainer/environment.yml` फ़ाइल का उपयोग करें। यह Conda के
चैनल में उपलब्ध नवीनतम Python `defaults` 3.14 पैच चुनती है:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda रिलीज़, Python.org से पीछे हो सकती हैं। Python 3.14.11 का सटीक संस्करण उपयोग करने के लिए,
स्थानीय सेटअप मार्गदर्शिका में दिए गए [स्थानीय सेटअप मार्गदर्शिका](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
के नेटिव Python विकल्प का पालन करें। अपनी आवश्यकताओं वाली फ़ाइल वाले पाठ के लिए अलग परिवेश बनाएँ और
SDK के अलग-अलग स्टैक को मिलाने के बजाय, उसकी आवश्यकताएँ इंस्टॉल करें।

यह हो जाने पर, आप कमांड लाइन में नीचे दिए गए कमांड चलाकर अपना Conda परिवेश बना सकते हैं/टर्मिनल

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

समस्या आने पर [Conda परिवेश मार्गदर्शिका](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) देखें।

### Python सपोर्ट एक्सटेंशन के साथ Visual Studio Code का उपयोग करना

हमारा सुझाव है कि इस पाठ्यक्रम के लिए [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) एडिटर में [Python सपोर्ट एक्सटेंशन](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) इंस्टॉल करके उपयोग करें। हालाँकि, यह केवल एक सुझाव है, कोई अनिवार्य आवश्यकता नहीं।

> **ध्यान दें**: VS Code में पाठ्यक्रम की रिपॉज़िटरी खोलने पर, आपके पास प्रोजेक्ट को कंटेनर के भीतर सेटअप करने का विकल्प होता है। ऐसा इसलिए है क्योंकि पाठ्यक्रम की रिपॉज़िटरी में [विशेष `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) डायरेक्टरी मौजूद है। इस बारे में आगे और जानकारी दी गई है।

> **ध्यान दें**: VS Code में डायरेक्टरी क्लोन करके खोलने पर, यह अपने-आप Python सपोर्ट एक्सटेंशन इंस्टॉल करने का सुझाव देगा।

> **ध्यान दें**: अगर VS Code रिपॉज़िटरी को कंटेनर में फिर से खोलने का सुझाव दे, तो स्थानीय रूप से इंस्टॉल किए गए Python संस्करण का उपयोग करने के लिए इस अनुरोध को अस्वीकार करें।

### ब्राउज़र में Jupyter का उपयोग करना

आप प्रोजेक्ट पर काम करने के लिए [Jupyter परिवेश](https://jupyter.org?WT.mc_id=academic-105485-koreyst) का उपयोग सीधे अपने ब्राउज़र में भी कर सकते हैं। क्लासिक Jupyter और [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) दोनों ही ऑटो-कम्प्लीशन, कोड हाइलाइटिंग आदि सुविधाओं वाला अच्छा विकास परिवेश देते हैं।

Jupyter को स्थानीय रूप से शुरू करने के लिए, टर्मिनल/कमांड लाइन खोलें, पाठ्यक्रम की डायरेक्टरी पर जाएँ और यह कमांड चलाएँ:

```bash
jupyter notebook
```

या

```bash
jupyterhub
```

इससे Jupyter इंस्टेंस शुरू होगा और उसे खोलने का URL कमांड लाइन विंडो में दिखेगा।

URL खोलने के बाद, आपको पाठ्यक्रम की रूपरेखा दिखनी चाहिए और आप किसी भी `*.ipynb` फ़ाइल पर जा सकेंगे। उदाहरण के लिए, `08-building-search-applications/python/oai-solution.ipynb`.

### कंटेनर में चलाना

अपने कंप्यूटर या Codespace पर सब कुछ सेटअप करने के बजाय, एक और विकल्प है [कंटेनर](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)का उपयोग करना। पाठ्यक्रम की रिपॉज़िटरी में मौजूद विशेष `.devcontainer` फ़ोल्डर की मदद से VS Code प्रोजेक्ट को कंटेनर के भीतर सेटअप कर सकता है। Codespaces के बाहर इसके लिए Docker इंस्टॉल करना होगा और सच कहें तो इसमें थोड़ा काम लगता है, इसलिए हमारा सुझाव है कि इसका उपयोग केवल वही लोग करें जिन्हें कंटेनर के साथ काम करने का अनुभव है।

GitHub Codespaces का उपयोग करते समय अपनी API कुंजियों को सुरक्षित रखने का एक बेहतरीन तरीका Codespace Secrets का उपयोग करना है। इसके बारे में और जानने के लिए [Codespaces सीक्रेट प्रबंधन](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) मार्गदर्शिका का पालन करें।


## पाठ और तकनीकी आवश्यकताएँ

इस पाठ्यक्रम में जनरेटिव AI की अवधारणाएँ समझाने वाले “Learn” पाठ और व्यावहारिक कोड उदाहरणों वाले “Build” पाठ शामिल हैं, जहाँ संभव हो वहाँ **Python** और **TypeScript** दोनों में।

कोडिंग के कई पाठ Microsoft Foundry में Azure OpenAI का उपयोग करते हैं। आपको Azure
सब्सक्रिप्शन, योग्य मॉडल डिप्लॉयमेंट और नमूने द्वारा समर्थित प्रमाणीकरण विधि की आवश्यकता होगी।
मॉडल की उपलब्धता, क्षेत्र, कोटा और जीवनचक्र अलग-अलग होते हैं। इनका पालन करें:
[प्रदाता सेटअप](./03-providers.md?WT.mc_id=academic-105485-koreyst) यह मानने के बजाय कि
हर संसाधन API कुंजियों की अनुमति देता है या कैटलॉग के हर मॉडल को डिप्लॉय किया जा सकता है।

हर कोडिंग पाठ में एक `README.md` फ़ाइल भी शामिल है, जिसमें आप बिना कुछ चलाए कोड और आउटपुट देख सकते हैं।

## पहली बार Azure OpenAI Service का उपयोग करना

अगर आप पहली बार Azure OpenAI सेवा का उपयोग कर रहे हैं, तो Azure OpenAI Service संसाधन [बनाने और डिप्लॉय करने के तरीके की इस मार्गदर्शिका का पालन करें।](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## पहली बार OpenAI API का उपयोग करना

अगर आप पहली बार OpenAI API का उपयोग कर रहे हैं, तो इसे [बनाने और इस्तेमाल करने का तरीका जानने के लिए इस मार्गदर्शिका का पालन करें।](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## अन्य शिक्षार्थियों से मिलें

हमने अपने आधिकारिक [AI Community Discord सर्वर](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) में अन्य शिक्षार्थियों से मिलने के लिए चैनल बनाए हैं। यह ऐसे उद्यमियों, निर्माताओं, विद्यार्थियों और जनरेटिव AI में अपने कौशल को बेहतर बनाने के इच्छुक अन्य लोगों से जुड़ने का बेहतरीन तरीका है।

[![Discord चैनल से जुड़ें](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

प्रोजेक्ट टीम भी इस Discord सर्वर पर शिक्षार्थियों की मदद के लिए मौजूद रहेगी।

## योगदान करें

यह पाठ्यक्रम एक ओपन-सोर्स पहल है। अगर आपको सुधार की गुंजाइश या कोई समस्या दिखे, तो कृपया [Pull Request बनाएँ](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) या [GitHub इश्यू दर्ज करें](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

प्रोजेक्ट टीम सभी योगदानों पर नज़र रखेगी। ओपन सोर्स में योगदान देना जनरेटिव AI में अपना करियर बनाने का शानदार तरीका है।

अधिकांश योगदानों के लिए आपको Contributor License Agreement से सहमत होना होगा (CLA) में यह घोषणा करनी होती है कि आपको अपने योगदान का उपयोग करने के अधिकार देने का अधिकार है और आप वास्तव में हमें वे अधिकार देते हैं। विवरण के लिए यहाँ जाएँ: [CLA, Contributor License Agreement वेबसाइट](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

महत्वपूर्ण: इस रिपॉज़िटरी में पाठ का अनुवाद करते समय, कृपया मशीन अनुवाद का उपयोग न करें। हम समुदाय के ज़रिए अनुवादों की जाँच करेंगे, इसलिए कृपया उन्हीं भाषाओं में अनुवाद के लिए स्वयंसेवा करें जिनमें आप दक्ष हैं।

जब आप पुल अनुरोध सबमिट करेंगे, तो CLA-bot अपने-आप पता लगाएगा कि आपको CLA देने की ज़रूरत है या नहीं और PR को उचित रूप से चिह्नित करेगा (जैसे, लेबल या टिप्पणी)। बॉट के निर्देशों का पालन करें। CLA का उपयोग करने वाली सभी रिपॉज़िटरी में आपको यह केवल एक बार करना होगा।

इस प्रोजेक्ट ने अपनाया है [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)। अधिक जानकारी के लिए Code of Conduct FAQ पढ़ें या संपर्क करें [Email opencode](mailto:opencode@microsoft.com) और अपने अन्य सवाल या टिप्पणियाँ साझा करें।

## चलिए शुरू करें

अब जब आपने इस पाठ्यक्रम को पूरा करने के लिए आवश्यक चरण पूरे कर लिए हैं, तो आइए शुरुआत करते हैं— [जनरेटिव AI और LLMs के परिचय से](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->