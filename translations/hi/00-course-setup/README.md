# इस कोर्स की शुरुआत करें

हमें बहुत खुशी है कि आप यह कोर्स शुरू कर रहे हैं। हमें यह देखने की उत्सुकता है कि जनरेटिव AI से प्रेरित होकर आप क्या बनाते हैं!

आपकी सफलता सुनिश्चित करने के लिए, इस पेज पर सेटअप के चरण, तकनीकी आवश्यकताएँ और ज़रूरत पड़ने पर सहायता पाने के तरीके दिए गए हैं।

## सेटअप के चरण

इस कोर्स को शुरू करने के लिए, आपको नीचे दिए गए चरण पूरे करने होंगे।

### 1. इस रिपॉज़िटरी को फ़ोर्क करें

[इस पूरी रिपॉज़िटरी को फ़ोर्क करें](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) अपने GitHub खाते में, ताकि आप किसी भी कोड को बदल सकें और चुनौतियाँ पूरी कर सकें। आप इस रिपॉज़िटरी और इससे जुड़ी अन्य रिपॉज़िटरी को आसानी से ढूँढ़ने के लिए इसे [स्टार (🌟) भी कर सकते हैं](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) .

### 2. एक codespace बनाएँ

कोड चलाते समय निर्भरता संबंधी समस्याओं से बचने के लिए, हमारा सुझाव है कि आप यह कोर्स [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

में चलाएँ। अपने फ़ोर्क में: **Code -> Codespaces -> मुख्य शाखा पर नया**

![codespace बनाने के लिए बटन दिखाता डायलॉग](../../../translated_images/hi/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI उदाहरणों के लिए एक सीक्रेट जोड़ें

1. ⚙️ गियर आइकन -> Command Pallete-> Codespaces : उपयोगकर्ता के सीक्रेट प्रबंधित करें -> एक नया सीक्रेट जोड़ें।
2. नाम OPENAI_API_KEY, अपनी कुंजी पेस्ट करें और Save चुनें।

Lesson 17 [के लिए, API कुंजी वाला यह चरण छोड़ दें। इसके Python और .NET नमूनों में Foundry प्रोजेक्ट के साथ Microsoft Entra ID साइन-इन का उपयोग किया जाता है। Python 3.12+ सहित, पाठ के अपने निर्भरता और परिवेश सेटअप निर्देशों का पालन करें](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)3.14.11 की अनुशंसा की जाती है (या .NET 8 SDK या बाद के संस्करण का उपयोग करें।) 3. आगे क्या करें?

### मैं करना चाहता/चाहती हूँ…

| यहाँ जाएँ…          | पाठ 1 शुरू करें                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ऑफ़लाइन काम करें      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM प्रदाता सेटअप करें        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| अन्य शिक्षार्थियों से मिलें | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| हमारे Discord से जुड़ें | [समस्या निवारण](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## लक्षण


| समाधान                                   | कंटेनर बिल्ड अटका हुआ है                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| 10 मिनट > Codespaces ➜ “कंटेनर फिर से बनाएँ”            | **टर्मिनल कनेक्ट नहीं हुआ; क्लिक करें”**                            |
| `python: command not found`               | bash **+** ➜ *OpenAI से*                    |
| `401 Unauthorized` गलत            | समाप्त हो चुकी / VS Code में “Dev container mounting…” दिख रहा है `OPENAI_API_KEY`                                |
| ब्राउज़र टैब रीफ़्रेश करें—कभी-कभी Codespaces का कनेक्शन टूट जाता है   | Notebook kernel मौजूद नहीं है   |
| Notebook मेन्यू ➜                   | Kernel ▸ Select Kernel ▸ Python 3 **Unix-आधारित सिस्टम:**           |

   Windows:

   ```bash
   touch .env
   ```

   इसे संपादित करें

   ```cmd
   echo . > .env
   ```

3. **फ़ाइल `.env` खोलें**: फ़ाइल को किसी टेक्स्ट एडिटर में `.env` जैसे VS Code, Notepad++ या किसी अन्य एडिटर में (। फ़ाइल में नीचे दी गई पंक्तियाँ जोड़ें और प्लेसहोल्डर की जगह अपने Microsoft Foundry Models endpoint और कुंजी डालें)इन्हें पाने का तरीका जानने के लिए (देखें [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) नोट):

   > **होस्ट किए गए मॉडल के लिए:** Microsoft Foundry Models [का उपयोग करें।](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) Lesson 17 [में मॉडल API कुंजियों के बजाय Microsoft Entra ID का उपयोग होता है; उस पाठ के अपने सेटअप निर्देशों का पालन करें।](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) फ़ाइल सहेजें

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **बदलाव सहेजें और टेक्स्ट एडिटर बंद करें।**: इंस्टॉल करें

5. **अगर आपने अभी तक ऐसा नहीं किया है, तो आपको `python-dotenv`**: पैकेज इंस्टॉल करना होगा, ताकि फ़ाइल से परिवेश वेरिएबल आपके Python ऐप्लिकेशन में लोड किए जा सकें। इसे इंस्टॉल करने के लिए `python-dotenv` का उपयोग करें `.env` अपने Python स्क्रिप्ट में परिवेश वेरिएबल लोड करें `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **अपनी Python स्क्रिप्ट में, फ़ाइल से परिवेश वेरिएबल लोड करने के लिए**: पैकेज का उपयोग करें `python-dotenv` फ़ाइल: `.env` बस, इतना ही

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

आपने सफलतापूर्वक एक! फ़ाइल बनाई, उसमें अपने Microsoft Foundry Models क्रेडेंशियल जोड़े और उन्हें अपने Python ऐप्लिकेशन में लोड किया। `.env` अपने कंप्यूटर पर स्थानीय रूप से कैसे चलाएँ

## Python के उदाहरणों को स्थानीय रूप से चलाने के लिए,

Python 3.14.11 इंस्टॉल करें [और](https://www.python.org/downloads/release/python-31411/) स्थानीय सेटअप गाइड [का पालन करें। कोर्स के लिए Python 3.12 न्यूनतम आवश्यक संस्करण है। Lesson 17 की अपनी निर्भरताएँ हैं; उसके .NET विकल्प के लिए .NET 8 SDK या बाद का संस्करण आवश्यक है।](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)इसके बाद रिपॉज़िटरी का उपयोग करने के लिए, आपको इसे क्लोन करना होगा:

सभी फ़ाइलें प्राप्त हो जाने पर, आप शुरू कर सकते हैं

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

वैकल्पिक चरण!

## Miniconda इंस्टॉल करना

### Miniconda

[एक हल्का इंस्टॉलर है, जिसका उपयोग](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) Conda [, Python और कुछ पैकेज इंस्टॉल करने के लिए किया जाता है।](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)Conda एक पैकेज मैनेजर है, जो अलग-अलग Python
वर्चुअल परिवेशों [**और पैकेजों के बीच सेटअप करना और स्विच करना आसान बनाता है। यह उन पैकेजों को इंस्टॉल करने में भी मददगार है जो इनके ज़रिए उपलब्ध नहीं हैं**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) इसे सेटअप करने के लिए आप `pip`.

MiniConda इंस्टॉलेशन गाइड [का पालन कर सकते हैं।](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) Miniconda इंस्टॉल करने के बाद, आपको

रिपॉज़िटरी [क्लोन करनी होगी, अगर आपने पहले से ऐसा नहीं किया है](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (दिए गए)

फ़ाइल का उपयोग करें। यह Conda के `.devcontainer/environment.yml` चैनल में उपलब्ध Python के नवीनतम
3.14 पैच संस्करण का चयन करती है: `defaults` Conda के रिलीज़, Python.org से देर से उपलब्ध हो सकते हैं। Python 3.14.11 का सटीक संस्करण इस्तेमाल करने के लिए,

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

स्थानीय सेटअप गाइड में दिए गए Python के मूल विकल्प का
पालन करें [जिस पाठ की अपनी आवश्यकताओं वाली फ़ाइल हो, उसके लिए अलग परिवेश बनाएँ और](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
SDK के अलग-अलग स्टैक को मिलाने के बजाय, उसी की आवश्यकताएँ इंस्टॉल करें।
इतना करने के बाद, नीचे दिए गए कमांड अपनी कमांड लाइन

टर्मिनल/में चलाकर अपना Conda परिवेश बना सकते हैं

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

अगर कोई समस्या आए, तो [Conda परिवेश गाइड](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) देखें।

### Python सपोर्ट एक्सटेंशन के साथ Visual Studio Code का उपयोग करना

हम इस कोर्स के लिए [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) एडिटर और इंस्टॉल किए हुए [Python सपोर्ट एक्सटेंशन](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) का उपयोग करने की सलाह देते हैं। हालाँकि, यह केवल एक सुझाव है, अनिवार्य आवश्यकता नहीं।

> **ध्यान दें**: कोर्स की रिपॉज़िटरी को VS Code में खोलने पर, आपके पास प्रोजेक्ट को कंटेनर के भीतर सेटअप करने का विकल्प होगा। ऐसा इसलिए है क्योंकि कोर्स रिपॉज़िटरी में [एक विशेष `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) डायरेक्टरी मौजूद है। इसके बारे में आगे और बताया जाएगा।

> **ध्यान दें**: VS Code में डायरेक्टरी को क्लोन करके खोलने के बाद, यह अपने आप Python सपोर्ट एक्सटेंशन इंस्टॉल करने का सुझाव देगा।

> **ध्यान दें**: अगर VS Code आपको रिपॉज़िटरी को कंटेनर में फिर से खोलने का सुझाव दे, तो स्थानीय रूप से इंस्टॉल किए गए Python संस्करण का उपयोग करने के लिए इस अनुरोध को अस्वीकार करें।

### ब्राउज़र में Jupyter का उपयोग करना

आप इस प्रोजेक्ट पर सीधे अपने ब्राउज़र में [Jupyter परिवेश](https://jupyter.org?WT.mc_id=academic-105485-koreyst) का उपयोग करके भी काम कर सकते हैं। क्लासिक Jupyter और [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) दोनों ऑटो-कम्प्लीशन, कोड हाइलाइटिंग जैसी सुविधाओं के साथ अच्छा डेवलपमेंट परिवेश उपलब्ध कराते हैं।

Jupyter को स्थानीय रूप से शुरू करने के लिए, टर्मिनल/कमांड लाइन खोलें, कोर्स डायरेक्टरी पर जाएँ और यह कमांड चलाएँ:

```bash
jupyter notebook
```

या

```bash
jupyterhub
```

इससे Jupyter इंस्टेंस शुरू होगा और उस तक पहुँचने का URL कमांड लाइन विंडो में दिखाई देगा।

URL पर जाने के बाद, आपको कोर्स की रूपरेखा दिखनी चाहिए और आप किसी भी `*.ipynb` फ़ाइल पर जा सकेंगे। उदाहरण के लिए, `08-building-search-applications/python/oai-solution.ipynb`.

### कंटेनर में चलाना

अपने कंप्यूटर या Codespace पर सब कुछ सेटअप करने के बजाय, एक [कंटेनर](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)का उपयोग किया जा सकता है। कोर्स रिपॉज़िटरी का विशेष `.devcontainer` फ़ोल्डर VS Code को प्रोजेक्ट को कंटेनर में सेटअप करने की सुविधा देता है। Codespaces के बाहर इसके लिए Docker इंस्टॉल करना होगा, और सच कहें तो इसमें कुछ मेहनत लगती है, इसलिए हम इसकी सलाह केवल उन लोगों को देते हैं जिन्हें कंटेनर के साथ काम करने का अनुभव हो।

GitHub Codespaces का उपयोग करते समय अपनी API कुंजियों को सुरक्षित रखने के बेहतरीन तरीकों में से एक है Codespace Secrets का उपयोग करना। अधिक जानने के लिए कृपया [Codespaces सीक्रेट प्रबंधन](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) गाइड देखें।


## पाठ और तकनीकी आवश्यकताएँ

इस कोर्स में जनरेटिव AI की अवधारणाएँ समझाने वाले “Learn” पाठ हैं और व्यावहारिक कोड उदाहरणों वाले “Build” पाठ हैं, जिनमें जहाँ संभव हो **Python** और **TypeScript** का उपयोग किया गया है।

कोडिंग पाठों में, हम Microsoft Foundry में Azure OpenAI का उपयोग करते हैं। इसके लिए आपको Azure सदस्यता और API कुंजी चाहिए। पहुँच सभी के लिए खुली है—किसी आवेदन की आवश्यकता नहीं—इसलिए आप [Microsoft Foundry संसाधन बना सकते हैं और मॉडल डिप्लॉय कर सकते हैं](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ताकि अपना endpoint और कुंजी प्राप्त कर सकें।

हर कोडिंग पाठ में एक `README.md` फ़ाइल भी शामिल है, जिसमें आप कुछ भी चलाए बिना कोड और आउटपुट देख सकते हैं।

## पहली बार Azure OpenAI Service का उपयोग करना

अगर आप पहली बार Azure OpenAI Service का उपयोग कर रहे हैं, तो Azure OpenAI Service संसाधन [बनाने और डिप्लॉय करने का तरीका जानने के लिए इस गाइड का पालन करें।](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## पहली बार OpenAI API का उपयोग करना

अगर आप पहली बार OpenAI API का उपयोग कर रहे हैं, तो इंटरफ़ेस [बनाने और इस्तेमाल करने का तरीका जानने के लिए इस गाइड का पालन करें।](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## अन्य शिक्षार्थियों से मिलें

हमने अपने आधिकारिक [AI Community Discord सर्वर](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) में अन्य शिक्षार्थियों से मिलने के लिए चैनल बनाए हैं। समान विचारों वाले उद्यमियों, निर्माताओं, विद्यार्थियों और जनरेटिव AI में अपना कौशल बढ़ाने के इच्छुक किसी भी व्यक्ति से जुड़ने का यह एक शानदार तरीका है।

[![Discord चैनल से जुड़ें](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

प्रोजेक्ट टीम भी इस Discord सर्वर पर शिक्षार्थियों की मदद के लिए मौजूद होगी।

## योगदान करें

यह कोर्स एक ओपन-सोर्स पहल है। अगर आपको सुधार की गुंजाइश या कोई समस्या दिखे, तो कृपया [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) बनाएँ या [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

दर्ज करें। प्रोजेक्ट टीम सभी योगदानों पर नज़र रखेगी। ओपन सोर्स में योगदान देना जनरेटिव AI में अपना करियर बनाने का शानदार तरीका है।

अधिकांश योगदानों के लिए आपको Contributor License Agreement से सहमत होना होगा (CLA) में यह घोषित किया जाता है कि आपके पास अपने योगदान के उपयोग के अधिकार देने का अधिकार है और आप वास्तव में हमें ये अधिकार देते हैं। विवरण के लिए देखें [CLA, Contributor License Agreement वेबसाइट](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

महत्वपूर्ण: इस रिपॉज़िटरी में पाठ का अनुवाद करते समय, कृपया मशीन अनुवाद का उपयोग न करें। हम समुदाय के ज़रिए अनुवादों की पुष्टि करेंगे, इसलिए कृपया केवल उन्हीं भाषाओं के अनुवाद के लिए स्वयंसेवा करें जिनमें आप कुशल हैं।

पुल रिक्वेस्ट सबमिट करने पर, CLA-bot अपने आप पता लगाएगा कि आपको CLA देना है या नहीं और PR को उचित रूप से चिह्नित करेगा (जैसे, लेबल या टिप्पणी). बॉट द्वारा दिए गए निर्देशों का पालन करें। हमारे CLA का उपयोग करने वाली सभी रिपॉज़िटरी में आपको यह केवल एक बार करना होगा।

इस प्रोजेक्ट ने [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)को अपनाया है। अधिक जानकारी के लिए Code of Conduct FAQ पढ़ें या [opencode को ईमेल करें](mailto:opencode@microsoft.com) और कोई प्रश्न या टिप्पणी हो तो।

## चलिए शुरू करते हैं

अब जब आपने इस कोर्स के लिए ज़रूरी चरण पूरे कर लिए हैं, तो आइए [जनरेटिव AI और LLMs के परिचय से शुरुआत करें।](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->