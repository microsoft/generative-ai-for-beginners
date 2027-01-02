# यस पाठ्यक्रमको सुरुवात

तपाईंले यो पाठ्यक्रम सुरु गरेर जेनेरेटिभ AI बाट प्रेरित भएर के बनाउनुहुन्छ भन्ने हेर्न हामी निकै उत्साहित छौँ!

तपाईंलाई सफल बनाउन, यस पृष्ठमा सेटअपका चरणहरू, प्राविधिक आवश्यकताहरू र आवश्यक परे मद्दत कहाँ पाउने भन्ने जानकारी दिइएको छ।

## सेटअपका चरणहरू

यो पाठ्यक्रम सुरु गर्न, तपाईंले निम्न चरणहरू पूरा गर्नुपर्नेछ।

पहिले तपाईंको **मोडेल** कहाँ चल्नेछ भनेर छान्नुहोस्। आफ्नो ल्यापटपमा Python चलाउँदैमा लेसन
आफैँ अफलाइन हुँदैन: क्लाउडका नमुनाहरूले अझै पनि अनुरोधहरू
तिनका कन्फिगर गरिएका प्रदायकलाई पठाउँछन्। मोडेल छान्नुअघि वा डिप्लोयमेन्टका लागि भुक्तानी गर्नुअघि [प्रदायक र जीवनचक्रसम्बन्धी मार्गदर्शिका](./03-providers.md?WT.mc_id=academic-105485-koreyst)
हेर्नुहोस्।

| तपाईंको उद्देश्य | सुरुआती बिन्दु |
| --- | --- |
| Microsoft Foundry का क्लाउड मोडेलहरू प्रयोग गर्ने | अनुसरण गर्नुहोस्: [क्लाउड प्रदायक सेटअप](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal)। प्रत्येक मोडेलका लागि डिप्लोयमेन्ट, अनुमति दिइएको प्रमाणीकरण विधि र जीवनचक्र जाँच आवश्यक हुन्छ। |
| API कुञ्जीहरू निष्क्रिय गरिएको Foundry स्रोत प्रयोग गर्ने | प्रयोग गर्नुहोस् [कुञ्जीविहीन Lesson 06 Python नमुना](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) वा Lesson 17 को आफ्नै सेटअप। अन्य कुञ्जीमा आधारित नमुनाहरूलाई अनुकूलन गर्नुपर्छ; CLI मा साइन इन गर्दैमा तिनको प्रमाणीकरण विधि परिवर्तन हुँदैन। |
| डाउनलोड गरिएको मोडेल आफ्नै उपकरणमा जाँच्ने | अनुसरण गर्नुहोस्: [Foundry Local पाठ निदान](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)। यो वैकल्पिक पूर्वावलोकन जाँच हो, छ महिनाका लागि स्वीकृत क्लाउड प्रयोगशालाहरूको विकल्प होइन। यसलाई Codespaces बाहिर, सिधै आफ्नो प्रणालीमा चलाउनुहोस्। |

### १. यो रिपो फोर्क गर्नुहोस्

[यो पूरै रिपो फोर्क गर्नुहोस्](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) कोड परिवर्तन गर्न र चुनौतीहरू पूरा गर्न आफ्नो GitHub खातामा। तपाईं [तारा पनि दिन (🌟) सक्नुहुन्छ](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ताकि यो र यससँग सम्बन्धित रिपोहरू सजिलै भेट्न सकियोस्।

### २. एउटा codespace सिर्जना गर्नुहोस्

कोड चलाउँदा निर्भरतासम्बन्धी समस्याहरूबाट बच्न, हामी यो पाठ्यक्रम [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

मा चलाउन सिफारिस गर्छौँ। आफ्नो फोर्कमा: **कोड -> Codespaces -> मुख्य शाखामा नयाँ**

![codespace सिर्जना गर्ने बटनहरू देखाइएको संवाद](../../../translated_images/ne/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### २.१ OpenAI का उदाहरणहरूका लागि एउटा गोप्य मान थप्नुहोस्

1. ⚙️ गियर आइकन -> कमाण्ड प्यालेट-> Codespaces : प्रयोगकर्ता गोप्य मानहरू व्यवस्थापन गर्नुहोस् -> नयाँ गोप्य मान थप्नुहोस्।
2. नाम OPENAI_API_KEY, आफ्नो कुञ्जी टाँस्नुहोस् र Save थिच्नुहोस्।

का लागि [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), यो API-कुञ्जी चरण छोड्नुहोस्। यसका Python र .NET नमुनाहरूले Foundry परियोजनामा Microsoft Entra ID साइन-इन प्रयोग गर्छन्। Python 3.12+ सहित, लेसनको आफ्नै निर्भरता र वातावरण सेटअपका निर्देशनहरू पालना गर्नुहोस् (३.१४.११ सिफारिस गरिन्छ) वा .NET 8 SDK अथवा पछिल्लो संस्करण।

### ३. अब के गर्ने?

| म यो गर्न चाहन्छु…          | यहाँ जानुहोस्…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| पाठ १ सुरु गर्ने      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| अफलाइन काम गर्ने        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM प्रदायक सेटअप गर्ने | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| अन्य शिक्षार्थीहरूसँग भेट्ने | [हाम्रो Discord मा सामेल हुनुहोस्](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## समस्या समाधान


| लक्षण                                   | समाधान                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| कन्टेनर निर्माण अड्कियो > १० मिनेट            | **Codespaces ➜ “कन्टेनर पुनर्निर्माण गर्नुहोस्”**                            |
| `python: command not found`               | टर्मिनल जडान भएन; क्लिक गर्नुहोस् **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI बाट            | गलत / म्याद सकिएको `OPENAI_API_KEY`                                |
| VS Code मा “Dev container mounting…” देखिन्छ   | ब्राउजर ट्याब रिफ्रेस गर्नुहोस्—कहिलेकाहीँ Codespaces को जडान टुट्छ   |
| नोटबुक कर्नेल भेटिएन                   | नोटबुक मेनु ➜ **कर्नेल ▸ कर्नेल छान्नुहोस् ▸ Python 3**           |

   Unix-आधारित प्रणालीहरू:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **सम्पादन गर्नुहोस् `.env` फाइल**: खोल्नुहोस् `.env` फाइललाई पाठ सम्पादकमा ((जस्तै, VS Code, Notepad++ वा कुनै अन्य सम्पादक))। फाइलमा निम्न पङ्क्तिहरू थप्नुहोस् र ठाउँधारकहरूलाई आफ्नो Microsoft Foundry Models endpoint र key ले प्रतिस्थापन गर्नुहोस् (हेर्नुहोस् [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) यी कसरी प्राप्त गर्ने भन्ने जानकारीका लागि):

   > **नोट:** प्रयोग गर्नुहोस् [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) होस्ट गरिएका मोडेलहरूका लागि। [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ले मोडेल API कुञ्जीको सट्टा Microsoft Entra ID प्रयोग गर्छ; त्यसका लागि लेसनमै दिइएको सेटअप पालना गर्नुहोस्।

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फाइल सुरक्षित गर्नुहोस्**: परिवर्तनहरू सुरक्षित गर्नुहोस् र पाठ सम्पादक बन्द गर्नुहोस्।

5. **स्थापना गर्नुहोस् `python-dotenv`**: यदि तपाईंले अहिलेसम्म गर्नुभएको छैन भने, तपाईंले `python-dotenv` प्याकेज स्थापना गर्नुपर्नेछ, जसले वातावरणका भेरिएबलहरू `.env` फाइलबाट तपाईंको Python अनुप्रयोगमा लोड गर्छ। यसलाई निम्न आदेश प्रयोग गरेर स्थापना गर्न सक्नुहुन्छ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **आफ्नो Python स्क्रिप्टमा वातावरणका भेरिएबलहरू लोड गर्नुहोस्**: आफ्नो Python स्क्रिप्टमा `python-dotenv` प्याकेज प्रयोग गरी वातावरणका भेरिएबलहरू `.env` फाइलबाट लोड गर्नुहोस्:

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

यत्ति हो! तपाईंले सफलतापूर्वक `.env` फाइल सिर्जना गर्नुभयो, Microsoft Foundry Models का प्रमाणपत्रहरू थप्नुभयो र तिनलाई आफ्नो Python अनुप्रयोगमा लोड गर्नुभयो।

## आफ्नो कम्प्युटरमा स्थानीय रूपमा कसरी चलाउने

Python का उदाहरणहरू स्थानीय रूपमा चलाउन, [Python 3.14.11 स्थापना गर्नुहोस्](https://www.python.org/downloads/release/python-31411/) र [स्थानीय सेटअप मार्गदर्शिका](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)पालना गर्नुहोस्। Python 3.12 पाठ्यक्रमको न्यूनतम आवश्यकता हो। Lesson 17 का आफ्नै निर्भरताहरू छन्; यसको .NET विकल्पका लागि .NET 8 SDK वा पछिल्लो संस्करण चाहिन्छ।

त्यसपछि रिपो प्रयोग गर्न, तपाईंले यसलाई क्लोन गर्नुपर्छ:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

सबै कुरा चेकआउट गरिसकेपछि, तपाईं सुरु गर्न सक्नुहुन्छ!

## वैकल्पिक चरणहरू

### Miniconda स्थापना गर्ने

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) स्थापना गर्नका लागि हलुका इन्स्टलर हो [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python र केही प्याकेजहरू।
Conda आफैँ प्याकेज व्यवस्थापक हो, जसले विभिन्न Python [**भर्चुअल वातावरणहरू**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) र प्याकेजहरू सेटअप गर्न र तिनबीच बदल्न सजिलो बनाउँछ। यसले मार्फत उपलब्ध नभएका प्याकेजहरू स्थापना गर्न पनि मद्दत गर्छ `pip`.

तपाईं [MiniConda स्थापना मार्गदर्शिका](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) अनुसरण गरेर यसलाई सेटअप गर्न सक्नुहुन्छ।

Miniconda स्थापना गरेपछि, तपाईंले [रिपो](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (पहिले नै क्लोन नगरेको भए)

दिइएको `.devcontainer/environment.yml` फाइल प्रयोग गर्नुहोस्। यसले Conda को
сувгийн хүрээнд उपलब्ध पछिल्लो Python `defaults` 3.14 प्याच संस्करण छान्छ:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda का रिलिजहरू Python.org भन्दा хоцорч उपलब्ध हुन सक्छन्। Python 3.14.11 को ठ्याक्कै संस्करण प्रयोग गर्न,
मूल Python विकल्प [स्थानीय सेटअप मार्गदर्शिका](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
पालना गर्नुहोस्। आफ्नै आवश्यकतासम्बन्धी फाइल भएको लेसनका लागि छुट्टै वातावरण सिर्जना गरी
SDK का स्ट्याकहरू नमिसाई ती आवश्यकताहरू स्थापना गर्नुहोस्।

त्यसपछि, कमान्ड लाइनमा तलका आदेशहरू चलाएर आफ्नो Conda वातावरण सिर्जना गर्न सक्नुहुन्छ/टर्मिनलमा

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

कुनै समस्या आएमा [Conda वातावरणसम्बन्धी मार्गदर्शिका](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) हेर्नुहोस्।

### Python सपोर्ट एक्स्टेन्सनसहित Visual Studio Code प्रयोग गर्ने

हामी यो पाठ्यक्रमका लागि [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) सम्पादकमा [Python सपोर्ट एक्स्टेन्सन](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) स्थापना गरेर प्रयोग गर्न सिफारिस गर्छौँ। तर, यो अनिवार्य आवश्यकता नभई सिफारिस मात्र हो।

> **नोट**: VS Code मा पाठ्यक्रमको रिपो खोल्दा, तपाईंलाई परियोजना कन्टेनरभित्र सेटअप गर्ने विकल्प हुन्छ। यसको कारण पाठ्यक्रम रिपोभित्र रहेको [विशेष `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) डाइरेक्टरी हो। यसबारे पछि थप जानकारी दिइनेछ।

> **नोट**: रिपो क्लोन गरी VS Code मा खोलेपछि, यसले Python सपोर्ट एक्स्टेन्सन स्थापना गर्न स्वचालित रूपमा सुझाव दिनेछ।

> **नोट**: यदि VS Code ले रिपोलाई कन्टेनरमा फेरि खोल्न सुझाव दिन्छ भने, स्थानीय रूपमा स्थापना गरिएको Python संस्करण प्रयोग गर्न यो अनुरोध अस्वीकार गर्नुहोस्।

### ब्राउजरमा Jupyter प्रयोग गर्ने

तपाईं परियोजनामा काम गर्न [Jupyter वातावरण](https://jupyter.org?WT.mc_id=academic-105485-koreyst) आफ्नै ब्राउजरमा पनि प्रयोग गर्न सक्नुहुन्छ। क्लासिक Jupyter र [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) दुवैले स्वतः पूर्णता, कोड हाइलाइट गर्ने जस्ता सुविधासहित निकै सहज विकास वातावरण उपलब्ध गराउँछन्।

स्थानीय रूपमा Jupyter सुरु गर्न, टर्मिनल/कमान्ड लाइनमा जानुहोस्, पाठ्यक्रमको डाइरेक्टरीमा पुग्नुहोस् र यो आदेश चलाउनुहोस्:

```bash
jupyter notebook
```

वा

```bash
jupyterhub
```

यसले Jupyter को एउटा इन्स्ट्यान्स सुरु गर्नेछ र त्यसमा पहुँच गर्ने URL कमान्ड लाइन विन्डोमा देखाउनेछ।

URL मा गएपछि, तपाईंले पाठ्यक्रमको रूपरेखा देख्न र कुनै पनि `*.ipynb` फाइलमा जान सक्नुहुनेछ। उदाहरणका लागि, `08-building-search-applications/python/oai-solution.ipynb`.

### कन्टेनरमा चलाउने

आफ्नो कम्प्युटर वा Codespace मा सबै कुरा सेटअप गर्नुको अर्को विकल्प भनेको [कन्टेनर](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)प्रयोग गर्नु हो। विशेष `.devcontainer` फोल्डरले VS Code लाई परियोजना कन्टेनरभित्र सेटअप गर्न सम्भव बनाउँछ। Codespaces बाहिर यो गर्न Docker स्थापना गर्नुपर्छ र, स्पष्ट भन्नुपर्दा, केही मिहिनेत लाग्छ। त्यसैले कन्टेनरमा काम गर्ने अनुभव भएकाहरूलाई मात्र हामी यो विकल्प सिफारिस गर्छौँ।

GitHub Codespaces प्रयोग गर्दा आफ्ना API कुञ्जीहरू सुरक्षित राख्ने उत्तम उपायमध्ये एक Codespace Secrets प्रयोग गर्नु हो। थप जान्न [Codespaces गोप्य मान व्यवस्थापन](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) सम्बन्धी मार्गदर्शिका पालना गर्नुहोस्।


## पाठहरू र प्राविधिक आवश्यकताहरू

यस पाठ्यक्रममा जेनेरेटिभ AI का अवधारणा बुझाउने “Learn” पाठहरू र सम्भव भएसम्म **Python** तथा **TypeScript** मा हातैले कोड गर्ने उदाहरणसहितका “Build” पाठहरू छन्।

धेरैजसो कोडिङ पाठहरूले Microsoft Foundry मा Azure OpenAI प्रयोग गर्छन्। तपाईंलाई Azure
सब्स्क्रिप्सन, प्रयोग गर्न योग्य मोडेल डिप्लोयमेन्ट र नमुनाले समर्थन गर्ने प्रमाणीकरण विधि चाहिन्छ।
मोडेलमा पहुँच, क्षेत्र, कोटा र जीवनचक्र फरक-फरक हुन्छन्।
[प्रदायक सेटअप](./03-providers.md?WT.mc_id=academic-105485-koreyst) पालना गर्नुहोस्;
हरेक स्रोतले API कुञ्जी अनुमति दिन्छ वा क्याटलगका सबै मोडेल डिप्लोय गर्न सकिन्छ भनेर नमान्नुहोस्।

प्रत्येक कोडिङ पाठमा एउटा `README.md` फाइल पनि हुन्छ, जहाँ केही पनि नचलाइकन कोड र आउटपुट हेर्न सक्नुहुन्छ।

## पहिलो पटक Azure OpenAI सेवा प्रयोग गर्दै

यदि तपाईंले पहिलो पटक Azure OpenAI सेवा प्रयोग गर्दै हुनुहुन्छ भने, Azure OpenAI सेवा स्रोत [कसरी सिर्जना र डिप्लोय गर्ने भन्ने यस मार्गदर्शिकाका निर्देशनहरू पालना गर्नुहोस्।](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## पहिलो पटक OpenAI API प्रयोग गर्दै

यदि तपाईंले पहिलो पटक OpenAI API प्रयोग गर्दै हुनुहुन्छ भने, इन्टरफेस कसरी [सिर्जना र प्रयोग गर्ने भन्ने मार्गदर्शिका पालना गर्नुहोस्।](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## अन्य शिक्षार्थीहरूसँग भेट्नुहोस्

हामीले हाम्रो आधिकारिक [AI Community Discord सर्भर](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) मा अन्य शिक्षार्थीहरूसँग भेट्न च्यानलहरू बनाएका छौँ। समान रुचि भएका उद्यमी, निर्माताहरू, विद्यार्थीहरू र जेनेरेटिभ AI मा आफ्नो सीप बढाउन चाहने जो कोहीसँग सञ्जाल बनाउन यो उत्कृष्ट माध्यम हो।

[![Discord च्यानलमा सामेल हुनुहोस्](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

परियोजनाको टोली पनि शिक्षार्थीहरूलाई मद्दत गर्न यस Discord सर्भरमा हुनेछ।

## योगदान गर्नुहोस्

यो पाठ्यक्रम खुला स्रोतको पहल हो। सुधार गर्नुपर्ने पक्ष वा समस्याहरू भेट्नुभयो भने, कृपया एउटा [पुल अनुरोध](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) बनाउनुहोस् वा [GitHub समस्या](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

दर्ता गर्नुहोस्। परियोजनाको टोलीले सबै योगदानको अनुगमन गर्नेछ। खुला स्रोतमा योगदान गर्नु जेनेरेटिभ AI क्षेत्रमा आफ्नो करियर निर्माण गर्ने उत्कृष्ट उपाय हो।

धेरैजसो योगदानका लागि तपाईंले योगदानकर्ता इजाजतपत्र सम्झौतामा सहमति जनाउनुपर्छ (CLA) जसमा तपाईंले आफ्नो योगदान प्रयोग गर्ने अधिकार हामीलाई दिन पाउने र वास्तवमै दिनुभएको घोषणा गरिन्छ। विस्तृत जानकारीका लागि यहाँ जानुहोस्: [CLA, Contributor License Agreement वेबसाइट](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

महत्त्वपूर्ण: यो रिपोमा पाठ अनुवाद गर्दा, कृपया मेसिन अनुवाद प्रयोग नगर्नुहोस्। हामी समुदायमार्फत अनुवादहरू जाँच गर्नेछौँ, त्यसैले तपाईं दक्ष भएको भाषामा मात्र अनुवाद गर्न स्वयंसेवा गर्नुहोस्।

तपाईंले पुल अनुरोध पेश गर्दा, CLA उपलब्ध गराउनुपर्ने हो वा होइन भनेर CLA-bot ले स्वचालित रूपमा निर्धारण गर्नेछ र PR मा उपयुक्त जानकारी थप्नेछ ((जस्तै, लेबल वा टिप्पणी))। बटले दिएको निर्देशन मात्र पालना गर्नुहोस्। हाम्रो CLA प्रयोग गर्ने सबै रिपोका लागि तपाईंले यो प्रक्रिया एक पटक मात्र गर्नुपर्नेछ।

यो परियोजनाले [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)अपनाएको छ। थप जानकारीका लागि Code of Conduct FAQ पढ्नुहोस् वा [opencode इमेल गर्नुहोस्](mailto:opencode@microsoft.com) थप प्रश्न वा टिप्पणी भएमा।

## सुरु गरौँ

अब तपाईंले यो पाठ्यक्रम पूरा गर्न आवश्यक चरणहरू पूरा गरिसक्नुभएको छ, आउनुहोस्, सुरु गरौँ एउटा [जनरेटिभ एआई र एलएलएमहरूको परिचय](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->