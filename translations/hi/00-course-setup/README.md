# इस पाठ्यक्रम की शुरुआत

हमें बहुत खुशी है कि आप यह पाठ्यक्रम शुरू कर रहे हैं। हम यह देखने के लिए उत्सुक हैं कि जनरेटिव AI से प्रेरित होकर आप क्या बनाते हैं!

आपकी सफलता सुनिश्चित करने के लिए, इस पृष्ठ पर सेटअप के चरण, तकनीकी ज़रूरतें और ज़रूरत पड़ने पर मदद पाने के तरीके दिए गए हैं।

## सेटअप के चरण

इस पाठ्यक्रम को शुरू करने के लिए, आपको नीचे दिए गए चरण पूरे करने होंगे।

### 1. इस रेपो को फ़ोर्क करें

[इस पूरे रेपो को फ़ोर्क करें](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) अपने GitHub खाते में, ताकि आप कोड में बदलाव कर सकें और चुनौतियाँ पूरी कर सकें। आप इस रेपो और इससे जुड़े रेपो को आसानी से ढूँढ़ने के लिए [स्टार (🌟) भी कर सकते हैं](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ।

### 2. एक codespace बनाएँ

कोड चलाते समय निर्भरता से जुड़ी समस्याओं से बचने के लिए, हम इस पाठ्यक्रम को [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

में चलाने की सलाह देते हैं। अपने फ़ोर्क में: **Code -> Codespaces -> New on main**

![codespace बनाने के बटन दिखाने वाला डायलॉग](../../../translated_images/hi/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI उदाहरणों के लिए एक सीक्रेट जोड़ें

1. ⚙️ गियर आइकन -> Command Pallete-> Codespaces : Manage user secret -> एक नया सीक्रेट जोड़ें।
2. Name OPENAI_API_KEY, अपनी कुंजी पेस्ट करें, और Save पर क्लिक करें।

पाठ [17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)के लिए, इस API-कुंजी वाले चरण को छोड़ दें। इसके Python और .NET नमूने, Foundry प्रोजेक्ट के साथ Microsoft Entra ID साइन-इन का उपयोग करते हैं। पाठ में दिए गए निर्भरता और परिवेश सेटअप के निर्देशों का पालन करें; इसमें Python 3.11+ या .NET 8 SDK या उसके बाद का संस्करण शामिल है।

### 3. अब आगे क्या?

| मैं चाहता/चाहती हूँ…          | यहाँ जाएँ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| पाठ 1 शुरू करें      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ऑफ़लाइन काम करें        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM प्रदाता सेटअप करें | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| अन्य शिक्षार्थियों से मिलें | [हमारे Discord से जुड़ें](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## समस्या निवारण


| समस्या                                   | समाधान                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| कंटेनर बिल्ड अटक गया > 10 मिनट            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | टर्मिनल अटैच नहीं हुआ; क्लिक करें **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI से            | गलत / समाप्त हो चुका `OPENAI_API_KEY`                                |
| VS Code में “Dev container mounting…” दिख रहा है   | ब्राउज़र टैब रीफ़्रेश करें—कभी-कभी Codespaces का कनेक्शन टूट जाता है   |
| Notebook kernel मौजूद नहीं है                   | Notebook मेनू ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-आधारित सिस्टम:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **यह संपादित करें `.env` फ़ाइल**: खोलें `.env` किसी टेक्स्ट एडिटर में फ़ाइल (उदाहरण के लिए, VS Code, Notepad++ या कोई अन्य एडिटर)। फ़ाइल में नीचे दी गई पंक्तियाँ जोड़ें और प्लेसहोल्डर की जगह अपने Microsoft Foundry Models endpoint और key डालें (इन्हें पाने का तरीका जानने के लिए देखें [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ।):

   > **ध्यान दें:** होस्ट किए गए मॉडल के लिए [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) का उपयोग करें। [पाठ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) में मॉडल API keys के बजाय Microsoft Entra ID का उपयोग होता है; इस पाठ के अपने सेटअप निर्देशों का पालन करें।

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फ़ाइल सेव करें**: बदलाव सेव करें और टेक्स्ट एडिटर बंद करें।

5. **इंस्टॉल करें `python-dotenv`**: अगर आपने अभी तक इंस्टॉल नहीं किया है, तो आपको `python-dotenv` पैकेज इंस्टॉल करना होगा, ताकि Python एप्लिकेशन में `.env` फ़ाइल से परिवेश चर लोड किए जा सकें। आप इसे इस कमांड से इंस्टॉल कर सकते हैं `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **अपनी Python स्क्रिप्ट में परिवेश चर लोड करें**: अपनी Python स्क्रिप्ट में, `python-dotenv` पैकेज का उपयोग करके `.env` फ़ाइल से परिवेश चर लोड करें:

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

बस, इतना ही! आपने सफलतापूर्वक एक `.env` फ़ाइल बनाई, उसमें अपने Microsoft Foundry Models के क्रेडेंशियल जोड़े और उन्हें अपने Python एप्लिकेशन में लोड किया।

## अपने कंप्यूटर पर स्थानीय रूप से कैसे चलाएँ

Python के उदाहरणों को स्थानीय रूप से चलाने के लिए, [Python इंस्टॉल करें](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) और अपने पाठ की ज़रूरतें जाँचें। पाठ 17 के लिए Python 3.11+ और उसकी अपनी निर्भरताएँ ज़रूरी हैं; .NET विकल्प के लिए .NET 8 SDK या उसके बाद का संस्करण चाहिए।

इसके बाद रेपो का उपयोग करने के लिए, आपको इसे क्लोन करना होगा:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

सभी फ़ाइलें चेक आउट हो जाने के बाद, आप शुरू कर सकते हैं!

## वैकल्पिक चरण

### Miniconda इंस्टॉल करना

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) इंस्टॉल करने के लिए एक हल्का इंस्टॉलर है [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python और कुछ पैकेज।
Conda एक पैकेज मैनेजर है, जिससे अलग-अलग Python [**वर्चुअल एनवायरनमेंट**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) और पैकेज सेटअप करना और उनके बीच स्विच करना आसान हो जाता है। यह उन पैकेजों को इंस्टॉल करने में भी मददगार है जो इनके ज़रिए उपलब्ध नहीं हैं `pip`.

आप इसे सेट अप करने के लिए [MiniConda इंस्टॉलेशन गाइड](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) का पालन कर सकते हैं।

Miniconda इंस्टॉल हो जाने पर, आपको रेपो क्लोन करना होगा [रेपो](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (अगर आपने इसे पहले से क्लोन नहीं किया है)

इसके बाद, आपको एक वर्चुअल एनवायरनमेंट बनाना होगा। Conda के साथ ऐसा करने के लिए, एक नई एनवायरनमेंट फ़ाइल बनाएँ (_environment.yml_)। अगर आप Codespaces का उपयोग कर रहे हैं, तो इसे `.devcontainer` डायरेक्टरी के भीतर बनाएँ; यानी `.devcontainer/environment.yml`.

अब नीचे दिए गए स्निपेट को अपनी एनवायरनमेंट फ़ाइल में जोड़ें:

```yml
name: <environment-name>
channels:
  - defaults
  - microsoft
dependencies:
  - python=<python-version>
  - openai
  - python-dotenv
  - pip
  - pip:
      - azure-ai-ml
```

अगर Conda का उपयोग करते समय त्रुटियाँ आती हैं, तो टर्मिनल में नीचे दिया गया कमांड चलाकर Microsoft AI Libraries को मैन्युअल रूप से इंस्टॉल कर सकते हैं।

```
conda install -c microsoft azure-ai-ml
```

एनवायरनमेंट फ़ाइल में वे निर्भरताएँ दी गई हैं जिनकी हमें ज़रूरत है। `<environment-name>` उस नाम को दर्शाता है जिसे आप अपने Conda एनवायरनमेंट के लिए रखना चाहते हैं, और `<python-version>` Python का वह संस्करण है जिसका आप उपयोग करना चाहते हैं। पाठ 17 के लिए, `3.11` या उसके बाद का संस्करण चुनें और इस सामान्य एनवायरनमेंट पर ही निर्भर रहने के बजाय उस पाठ की अपनी ज़रूरतें इंस्टॉल करें।

इसके बाद, कमांड लाइन में नीचे दिए गए कमांड चलाकर अपना Conda एनवायरनमेंट बनाएँ/टर्मिनल

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

अगर कोई समस्या आए, तो [Conda एनवायरनमेंट गाइड](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) देखें।

### Python सपोर्ट एक्सटेंशन के साथ Visual Studio Code का उपयोग करना

हम इस पाठ्यक्रम के लिए [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) एडिटर और [Python सपोर्ट एक्सटेंशन](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) इंस्टॉल करने की सलाह देते हैं। हालाँकि, यह केवल एक सुझाव है, अनिवार्य आवश्यकता नहीं।

> **ध्यान दें**: पाठ्यक्रम के रेपो को VS Code में खोलने पर, आपके पास प्रोजेक्ट को कंटेनर के भीतर सेट अप करने का विकल्प होता है। ऐसा इसलिए है क्योंकि पाठ्यक्रम के रेपो में [विशेष `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) डायरेक्टरी मौजूद है। इस बारे में आगे और जानकारी दी गई है।

> **ध्यान दें**: रेपो को क्लोन करके VS Code में खोलने पर, यह अपने-आप Python सपोर्ट एक्सटेंशन इंस्टॉल करने का सुझाव देगा।

> **ध्यान दें**: अगर VS Code आपको रेपो को कंटेनर में फिर से खोलने का सुझाव दे, तो इस अनुरोध को अस्वीकार करें, ताकि Python के स्थानीय रूप से इंस्टॉल किए गए संस्करण का उपयोग हो सके।

### ब्राउज़र में Jupyter का उपयोग करना

आप इस प्रोजेक्ट पर [Jupyter परिवेश](https://jupyter.org?WT.mc_id=academic-105485-koreyst) का उपयोग करके सीधे अपने ब्राउज़र में भी काम कर सकते हैं। क्लासिक Jupyter और [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) दोनों ही स्वतः पूर्णता, कोड हाइलाइटिंग आदि सुविधाओं वाला काफ़ी अच्छा डेवलपमेंट परिवेश देते हैं।

Jupyter को स्थानीय रूप से शुरू करने के लिए, टर्मिनल/कमांड लाइन खोलें, पाठ्यक्रम की डायरेक्टरी पर जाएँ और यह कमांड चलाएँ:

```bash
jupyter notebook
```

या

```bash
jupyterhub
```

इससे Jupyter इंस्टेंस शुरू होगा और उस तक पहुँचने का URL कमांड लाइन विंडो में दिखाई देगा।

URL खोलने पर, आपको पाठ्यक्रम की रूपरेखा दिखाई देनी चाहिए और आप किसी भी `*.ipynb` फ़ाइल पर जा सकते हैं। उदाहरण के लिए, `08-building-search-applications/python/oai-solution.ipynb`.

### कंटेनर में चलाना

अपने कंप्यूटर या Codespace पर सब कुछ सेट अप करने का एक विकल्प है [कंटेनर](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)का उपयोग करना। पाठ्यक्रम के रेपो में मौजूद विशेष `.devcontainer` फ़ोल्डर की मदद से VS Code प्रोजेक्ट को कंटेनर में सेट अप कर सकता है। Codespaces के बाहर इसके लिए Docker इंस्टॉल करना होगा और सच कहें तो इसमें थोड़ा काम लगता है, इसलिए हम इसकी सलाह केवल उन्हीं लोगों को देते हैं जिन्हें कंटेनर के साथ काम करने का अनुभव है।

GitHub Codespaces का उपयोग करते समय अपनी API keys को सुरक्षित रखने का एक बेहतरीन तरीका Codespace Secrets का उपयोग करना है। अधिक जानने के लिए [Codespaces secrets management](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) गाइड का पालन करें।


## पाठ और तकनीकी ज़रूरतें

इस पाठ्यक्रम में जनरेटिव AI की अवधारणाएँ समझाने वाले “Learn” पाठ और व्यावहारिक कोड उदाहरणों वाले “Build” पाठ शामिल हैं। जहाँ संभव हो, उदाहरण **Python** और **TypeScript** दोनों में दिए गए हैं।

कोडिंग वाले पाठों में, हम Microsoft Foundry में Azure OpenAI का उपयोग करते हैं। इसके लिए आपको Azure सदस्यता और एक API key चाहिए। पहुँच सभी के लिए खुली है—किसी आवेदन की ज़रूरत नहीं—इसलिए आप [अपना Microsoft Foundry संसाधन बना सकते हैं और एक मॉडल डिप्लॉय कर सकते हैं](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ताकि आपको अपना endpoint और key मिल जाएँ।

हर कोडिंग पाठ में एक `README.md` फ़ाइल भी होती है, जिसमें आप बिना कुछ चलाए कोड और आउटपुट देख सकते हैं।

## पहली बार Azure OpenAI Service का उपयोग करना

अगर आप पहली बार Azure OpenAI Service के साथ काम कर रहे हैं, तो यह जानने के लिए इस गाइड का पालन करें कि कैसे [Azure OpenAI Service संसाधन बनाएँ और डिप्लॉय करें।](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## पहली बार OpenAI API का उपयोग करना

अगर आप पहली बार OpenAI API का उपयोग कर रहे हैं, तो इसे बनाने और इस्तेमाल करने का तरीका जानने के लिए इस गाइड का पालन करें [इंटरफ़ेस बनाएँ और उसका उपयोग करें।](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## अन्य शिक्षार्थियों से मिलें

हमने अपने आधिकारिक [AI Community Discord server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) पर अन्य शिक्षार्थियों से मिलने के लिए चैनल बनाए हैं। समान सोच वाले उद्यमियों, निर्माताओं, विद्यार्थियों और जनरेटिव AI में आगे बढ़ने की चाह रखने वाले लोगों से जुड़ने का यह एक शानदार तरीका है।

[![Discord चैनल से जुड़ें](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

परियोजना की टीम भी इस Discord सर्वर पर शिक्षार्थियों की मदद के लिए मौजूद रहेगी।

## योगदान करें

यह पाठ्यक्रम एक ओपन-सोर्स पहल है। अगर आपको सुधार की गुंजाइश या कोई समस्या दिखे, तो कृपया एक [पुल रिक्वेस्ट](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) बनाएँ या एक [GitHub इश्यू](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

दर्ज करें। परियोजना की टीम सभी योगदानों पर नज़र रखेगी। ओपन सोर्स में योगदान देना जनरेटिव AI में अपना करियर बनाने का एक शानदार तरीका है।

अधिकांश योगदानों के लिए, आपको Contributor License Agreement से सहमत होना होगा (CLA) में यह घोषित किया जाता है कि आपके पास अपने योगदान के उपयोग के अधिकार हमें देने का अधिकार है और आप वास्तव में वे अधिकार हमें देते हैं। अधिक जानकारी के लिए यहाँ जाएँ [CLA, Contributor License Agreement वेबसाइट](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

महत्वपूर्ण: इस रेपो में पाठ का अनुवाद करते समय, कृपया मशीन अनुवाद का उपयोग न करें। हम समुदाय के ज़रिए अनुवादों की जाँच करेंगे, इसलिए कृपया केवल उन्हीं भाषाओं में अनुवाद करने के लिए आगे आएँ जिनमें आप दक्ष हैं।

पुल रिक्वेस्ट सबमिट करने पर, CLA-बॉट अपने-आप तय करेगा कि आपको CLA देना है या नहीं और उसी के अनुसार PR को चिह्नित करेगा (उदाहरण के लिए, लेबल या टिप्पणी)। बस बॉट के दिए गए निर्देशों का पालन करें। हमारे CLA का उपयोग करने वाले सभी रेपो में आपको यह केवल एक बार करना होगा।

इस परियोजना ने [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)अपनाया है। अधिक जानकारी के लिए, Code of Conduct FAQ पढ़ें या संपर्क करें [Email opencode](mailto:opencode@microsoft.com) अगर आपके कोई और सवाल या टिप्पणियाँ हों।

## आइए शुरू करें

अब जब आपने इस पाठ्यक्रम को पूरा करने के लिए ज़रूरी चरण पूरे कर लिए हैं, तो आइए शुरुआत करें और जानें [जनरेटिव AI और LLMs का परिचय](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->