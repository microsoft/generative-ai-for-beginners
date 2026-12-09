# यस पाठ्यक्रमको सुरुवात

तपाईंले यो पाठ्यक्रम सुरु गर्न लाग्नुभएकोमा हामी निकै उत्साहित छौँ। जेनेरेटिभ AI बाट प्रेरित भएर तपाईंले के निर्माण गर्नुहुन्छ भनेर हेर्न आतुर छौँ!

तपाईंको सफलताका लागि, यस पृष्ठमा सेटअपका चरणहरू, प्राविधिक आवश्यकताहरू र आवश्यक परे सहयोग कहाँ पाउने भन्ने जानकारी दिइएको छ।

## सेटअपका चरणहरू

यो पाठ्यक्रम सुरु गर्न तपाईंले निम्न चरणहरू पूरा गर्नुपर्नेछ।

### १. यो रिपो फोर्क गर्नुहोस्

[यो पूरा रिपो फोर्क गर्नुहोस्](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) कुनै पनि कोड परिवर्तन गर्न र चुनौतीहरू पूरा गर्न आफ्नो GitHub खातामा। तपाईं यो रिपोलाई सजिलै फेला पार्न र यससँग सम्बन्धित अन्य रिपोहरू भेट्टाउन [स्टार (🌟) यो रिपो](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) पनि गर्न सक्नुहुन्छ।

### २. Codespace बनाउनुहोस्

कोड चलाउँदा निर्भरता सम्बन्धी समस्या नआओस् भनेर, हामी यो पाठ्यक्रम [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

आफ्नो fork मा: **कोड -> Codespaces -> main मा नयाँ**

![Codespace बनाउने बटनहरू देखाइएको संवाद बाकस](../../../translated_images/ne/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### २.१ OpenAI उदाहरणहरूका लागि secret थप्नुहोस्

1. ⚙️ गियर आइकन -> Command Palette-> Codespaces : प्रयोगकर्ताको secret व्यवस्थापन गर्नुहोस् -> नयाँ secret थप्नुहोस्।
2. नाम OPENAI_API_KEY, आफ्नो key टाँस्नुहोस्, Save थिच्नुहोस्।

का लागि [पाठ १७](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), यो API key को चरण छोड्नुहोस्। यसका Python र .NET नमुनाहरूले Foundry project मा साइन इन गर्न Microsoft Entra ID प्रयोग गर्छन्। Python 3.11+ वा .NET 8 SDK वा पछिल्लो संस्करणसहित, पाठमा दिइएका निर्भरता र वातावरण सेटअपका आफ्नै निर्देशनहरू पालना गर्नुहोस्।

### ३. अब के गर्ने?

| म चाहन्छु…          | यहाँ जानुहोस्…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| पाठ १ सुरु गर्नुहोस्      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| अफलाइन काम गर्नुहोस्        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM प्रदायक सेटअप गर्नुहोस् | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| अन्य शिक्षार्थीहरूलाई भेट्नुहोस् | [हाम्रो Discord मा सामेल हुनुहोस्](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## समस्या समाधान


| लक्षण                                   | समाधान                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| कन्टेनर बनाउने प्रक्रिया अड्कियो > १० मिनेट            | **Codespaces ➜ “कन्टेनर पुनः बनाउनुहोस्””**                            |
| `python: command not found`               | टर्मिनल जडान भएन; क्लिक गर्नुहोस् **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI बाट            | गलत / म्याद सकिएको `OPENAI_API_KEY`                                |
| VS Code मा “Dev container जडान हुँदैछ…” देखिन्छ   | ब्राउजर ट्याब रिफ्रेस गर्नुहोस्—कहिलेकाहीँ Codespaces को जडान हराउँछ   |
| Notebook kernel छैन                   | Notebook मेनु ➜ **Kernel ▸ Kernel छान्नुहोस् ▸ Python 3**           |

   Unix-आधारित प्रणालीहरू:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **सम्पादन गर्नुहोस् `.env` फाइल**: खोल्नुहोस् `.env` फाइललाई पाठ सम्पादकमा (जस्तै, VS Code, Notepad++ वा अन्य कुनै सम्पादक)खोल्नुहोस्। फाइलमा निम्न पङ्क्तिहरू थप्नुहोस् र placeholder का ठाउँमा आफ्नो वास्तविक Microsoft Foundry Models endpoint र key राख्नुहोस् (हेर्नुहोस् [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) यी कसरी प्राप्त गर्ने भन्ने जानकारीका लागि):

   > **ध्यान दिनुहोस्:** प्रयोग गर्नुहोस् [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) होस्ट गरिएका मोडेलहरूका लागि। [पाठ १७](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ले मोडेलका API key को सट्टा Microsoft Entra ID प्रयोग गर्छ; त्यस पाठमा दिइएका सेटअप निर्देशनहरू पालना गर्नुहोस्।

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फाइल सेभ गर्नुहोस्**: परिवर्तनहरू सेभ गरेर पाठ सम्पादक बन्द गर्नुहोस्।

5. **इन्स्टल गर्नुहोस् `python-dotenv`**: यदि तपाईंले अहिलेसम्म इन्स्टल गर्नुभएको छैन भने, Python अनुप्रयोगमा वातावरणीय चरहरू लोड गर्न `python-dotenv` प्याकेज `.env` फाइलबाट इन्स्टल गर्नुपर्नेछ। यसलाई निम्न आदेश प्रयोग गरेर इन्स्टल गर्न सक्नुहुन्छ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **आफ्नो Python स्क्रिप्टमा वातावरणीय चरहरू लोड गर्नुहोस्**: आफ्नो Python स्क्रिप्टमा `python-dotenv` प्याकेज प्रयोग गरेर वातावरणीय चरहरू `.env` फाइलबाट लोड गर्नुहोस्:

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

यति गरेपछि भयो! तपाईंले सफलतापूर्वक `.env` फाइल बनाउनुभयो, Microsoft Foundry Models का प्रमाणपत्रहरू थप्नुभयो र तिनलाई आफ्नो Python अनुप्रयोगमा लोड गर्नुभयो।

## आफ्नो कम्प्युटरमा स्थानीय रूपमा कसरी चलाउने

Python उदाहरणहरू स्थानीय रूपमा चलाउन, [Python इन्स्टल गर्नुहोस्](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) र आफ्नो पाठका आवश्यकताहरू जाँच्नुहोस्। पाठ १७ का लागि Python 3.11+ र यसका आफ्नै निर्भरताहरू आवश्यक छन्; यसको .NET विकल्पका लागि .NET 8 SDK वा पछिल्लो संस्करण चाहिन्छ।

त्यसपछि रिपो प्रयोग गर्न, तपाईंले यसलाई clone गर्नुपर्नेछ:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

सबै कुरा checkout गरिसकेपछि, तपाईं सुरु गर्न सक्नुहुन्छ!

## वैकल्पिक चरणहरू

### Miniconda इन्स्टल गर्ने

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) इन्स्टलर एउटा हलुका [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)इन्स्टल गर्नका साथै Python र केही प्याकेजहरू पनि इन्स्टल गर्छ।
Conda आफैँ एउटा प्याकेज व्यवस्थापक हो, जसले विभिन्न Python का बीच सेटअप गर्न र स्विच गर्न सजिलो बनाउँछ [**भर्चुअल वातावरणहरू**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) र प्याकेजहरू। यसले मार्फत उपलब्ध नभएका प्याकेजहरू इन्स्टल गर्न पनि मद्दत गर्छ `pip`.

तपाईं [MiniConda इन्स्टलेसन गाइड](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) पालना गरेर सेटअप गर्न सक्नुहुन्छ।

Miniconda इन्स्टल भएपछि, तपाईंले [रिपो](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (यदि अहिलेसम्म गर्नुभएको छैन भने, clone गर्नुपर्नेछ)

त्यसपछि भर्चुअल वातावरण बनाउनुपर्छ। Conda प्रयोग गरेर यसो गर्न नयाँ वातावरण फाइल बनाउनुहोस् (_environment.yml_)। यदि तपाईं Codespaces प्रयोग गरेर यो प्रक्रिया गरिरहनुभएको छ भने, यसलाई `.devcontainer` डाइरेक्टरीभित्र बनाउनुहोस्; त्यसैले `.devcontainer/environment.yml`.

तलको अंश प्रयोग गरेर आफ्नो वातावरण फाइल भर्नुहोस्:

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

conda प्रयोग गर्दा त्रुटि आएमा, टर्मिनलमा निम्न आदेश चलाएर Microsoft AI Libraries आफैँ इन्स्टल गर्न सक्नुहुन्छ।

```
conda install -c microsoft azure-ai-ml
```

वातावरण फाइलले हामीलाई चाहिने निर्भरताहरू निर्दिष्ट गर्छ। `<environment-name>` तपाईंले आफ्नो Conda वातावरणलाई दिन चाहेको नाम हो, र `<python-version>` तपाईंले प्रयोग गर्न चाहेको Python को संस्करण हो। पाठ १७ का लागि छान्नुहोस् `3.11` वा पछिल्लो संस्करण, र यो सामान्य वातावरणमा मात्र निर्भर नभई त्यस पाठका आफ्नै आवश्यकताहरू इन्स्टल गर्नुहोस्।

अब तलका आदेशहरू आफ्नो कमान्ड लाइन/टर्मिनल

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

मा चलाएर Conda वातावरण बनाउन सक्नुहुन्छ। कुनै समस्या आएमा [Conda वातावरणसम्बन्धी गाइड](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) हेर्नुहोस्।

### Python support extension सहित Visual Studio Code प्रयोग गर्ने

हामी [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) सम्पादक र [Python support extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) इन्स्टल गरेर यो पाठ्यक्रममा प्रयोग गर्न सिफारिस गर्छौँ। तर यो केवल सुझाव हो, अनिवार्य आवश्यकता होइन।

> **ध्यान दिनुहोस्**: पाठ्यक्रमको रिपो VS Code मा खोल्दा, कन्टेनरभित्र प्रोजेक्ट सेटअप गर्ने विकल्प देखिन्छ। यसको कारण पाठ्यक्रमको रिपोमा रहेको [विशेष `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) डाइरेक्टरी हो। यसबारे थप जानकारी पछि दिइएको छ।

> **ध्यान दिनुहोस्**: रिपो clone गरेर VS Code मा खोल्दा, यसले Python support extension इन्स्टल गर्न स्वतः सुझाव दिनेछ।

> **ध्यान दिनुहोस्**: VS Code ले रिपोलाई कन्टेनरमा पुनः खोल्न सुझाव दिएमा, स्थानीय रूपमा इन्स्टल गरिएको Python प्रयोग गर्न त्यो अनुरोध अस्वीकार गर्नुहोस्।

### ब्राउजरमा Jupyter प्रयोग गर्ने

तपाईं [Jupyter वातावरण](https://jupyter.org?WT.mc_id=academic-105485-koreyst) आफ्नै ब्राउजरमा प्रयोग गरेर पनि प्रोजेक्टमा काम गर्न सक्नुहुन्छ। क्लासिक Jupyter र [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) दुवैले स्वतः पूर्णता, कोड हाइलाइट गर्ने सुविधाजस्ता विशेषतासहित निकै सहज विकास वातावरण उपलब्ध गराउँछन्।

स्थानीय रूपमा Jupyter सुरु गर्न टर्मिनल/कमान्ड लाइनमा जानुहोस्, पाठ्यक्रमको डाइरेक्टरीमा पुग्नुहोस् र यो आदेश चलाउनुहोस्:

```bash
jupyter notebook
```

वा

```bash
jupyterhub
```

यसले Jupyter सुरु गर्नेछ र त्यसमा पहुँच गर्ने URL कमान्ड लाइन विन्डोमा देखिनेछ।

URL मा गएपछि, तपाईंले पाठ्यक्रमको रूपरेखा देख्नुहुनेछ र कुनै पनि `*.ipynb` फाइलमा जान सक्नुहुनेछ। उदाहरणका लागि, `08-building-search-applications/python/oai-solution.ipynb`.

### कन्टेनरमा चलाउने

आफ्नो कम्प्युटर वा Codespace मा सबै कुरा सेटअप गर्नुको विकल्पका रूपमा, तपाईं [कन्टेनर](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)प्रयोग गर्न सक्नुहुन्छ। विशेष `.devcontainer` फोल्डरले VS Code लाई कन्टेनरभित्र प्रोजेक्ट सेटअप गर्न सम्भव बनाउँछ। Codespaces बाहिर यसको लागि Docker इन्स्टल गर्नुपर्छ, र साँच्चै भन्नुपर्दा यसमा केही मेहनत लाग्छ। त्यसैले कन्टेनरमा काम गर्ने अनुभव भएकाहरूलाई मात्र हामी यसको सिफारिस गर्छौँ।

GitHub Codespaces प्रयोग गर्दा आफ्नो API key सुरक्षित राख्ने उत्तम उपायमध्ये एक Codespace Secrets प्रयोग गर्नु हो। थप जानकारीका लागि कृपया [Codespaces secrets व्यवस्थापनसम्बन्धी](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) गाइड पालना गर्नुहोस्।


## पाठहरू र प्राविधिक आवश्यकताहरू

यस पाठ्यक्रममा जेनेरेटिभ AI का अवधारणाहरू बुझाउने “Learn” पाठहरू र दुवैमा हातैले कोड गर्ने उदाहरणसहितका “Build” पाठहरू छन् **Python** र **TypeScript** जहाँ सम्भव छ।

कोडिङसम्बन्धी पाठहरूमा हामी Microsoft Foundry मा Azure OpenAI प्रयोग गर्छौँ। तपाईंलाई Azure सदस्यता र API key चाहिन्छ। पहुँच सबैका लागि खुला छ—आवेदन दिनु पर्दैन—त्यसैले तपाईं [Microsoft Foundry स्रोत सिर्जना गरेर मोडेल डिप्लोय](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) गरी आफ्नो endpoint र key प्राप्त गर्न सक्नुहुन्छ।

प्रत्येक कोडिङ पाठमा एउटा `README.md` फाइल पनि हुन्छ, जहाँ केही पनि नचलाइकन कोड र नतिजाहरू हेर्न सक्नुहुन्छ।

## पहिलोपटक Azure OpenAI Service प्रयोग गर्दै

यदि तपाईंले पहिलोपटक Azure OpenAI service प्रयोग गर्दै हुनुहुन्छ भने, कृपया यो गाइड पालना गरेर [Azure OpenAI Service स्रोत सिर्जना र डिप्लोय गर्नुहोस्।](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## पहिलोपटक OpenAI API प्रयोग गर्दै

यदि तपाईंले पहिलोपटक OpenAI API प्रयोग गर्दै हुनुहुन्छ भने, कृपया यसलाई कसरी [सिर्जना र प्रयोग गर्ने भन्ने गाइड पालना गर्नुहोस्।](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## अन्य शिक्षार्थीहरूलाई भेट्नुहोस्

हामीले हाम्रो आधिकारिक [AI Community Discord सर्भरमा](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) अन्य शिक्षार्थीहरूलाई भेट्नका लागि च्यानलहरू बनाएका छौँ। अन्य समान रुचि भएका उद्यमी, निर्माणकर्ता, विद्यार्थी र जेनेरेटिभ AI मा आफ्नो सीप बढाउन चाहने जो कोहीसँग सम्पर्क जोड्ने यो उत्कृष्ट माध्यम हो।

[![Discord च्यानलमा सामेल हुनुहोस्](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

कुनै पनि शिक्षार्थीलाई सहयोग गर्न परियोजना टोली पनि यो Discord सर्भरमा उपलब्ध हुनेछ।

## योगदान गर्नुहोस्

यो पाठ्यक्रम खुला स्रोतको पहल हो। सुधार गर्नुपर्ने ठाउँ वा समस्या देख्नुभयो भने, कृपया [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) बनाउनुहोस् वा [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

दर्ता गर्नुहोस्। परियोजना टोलीले सबै योगदानको अनुगमन गर्नेछ। खुला स्रोतमा योगदान गर्नु जेनेरेटिभ AI मा आफ्नो करियर निर्माण गर्ने उत्कृष्ट तरिका हो।

धेरैजसो योगदानका लागि तपाईंले Contributor License Agreement (CLA) मा सहमति जनाउनुपर्छ। यसले तपाईंलाई आफ्नो योगदान प्रयोग गर्ने अधिकार हामीलाई प्रदान गर्ने अधिकार रहेको र तपाईंले वास्तवमै त्यो अधिकार दिएको कुरा घोषणा गर्छ। थप जानकारीका लागि यहाँ जानुहोस् [CLA, Contributor License Agreement वेबसाइट](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

महत्त्वपूर्ण: यो रिपोमा पाठ अनुवाद गर्दा कृपया मेसिन अनुवाद प्रयोग नगर्नुहोस्। हामी समुदायमार्फत अनुवादको प्रमाणीकरण गर्नेछौँ, त्यसैले कृपया तपाईं पोख्त भएका भाषाहरूमा मात्र अनुवाद गर्न स्वयंसेवा गर्नुहोस्।

तपाईंले pull request पेस गर्दा, CLA-bot ले तपाईंले CLA दिनुपर्ने हो कि होइन भनेर स्वतः निर्धारण गर्नेछ र PR मा आवश्यक सूचना थप्नेछ (उदाहरणका लागि, label वा comment)। बटले दिएको निर्देशन मात्र पालना गर्नुहोस्। हाम्रो CLA प्रयोग गर्ने सबै रिपोमा तपाईंले यो प्रक्रिया एकपटक मात्र पूरा गर्नुपर्नेछ।

यस परियोजनाले [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)अपनाएको छ। थप जानकारीका लागि Code of Conduct FAQ पढ्नुहोस् वा [opencode मा इमेल गर्नुहोस्](mailto:opencode@microsoft.com) थप प्रश्न वा टिप्पणी भएमा।

## सुरु गरौँ

यो पाठ्यक्रम पूरा गर्न आवश्यक चरणहरू पूरा गरिसक्नुभएको छ। अब [जेनेरेटिभ AI र LLM हरूको परिचय](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->