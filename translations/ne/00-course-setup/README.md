# यो पाठ्यक्रम सुरु गर्दै

तपाईंले यो पाठ्यक्रम सुरु गर्न र जेनेरेटिभ AI बाट प्रेरित भएर के निर्माण गर्नुहुन्छ भनेर हेर्न हामी निकै उत्साहित छौँ!

तपाईंको सफलता सुनिश्चित गर्न, यस पृष्ठमा सेटअपका चरणहरू, प्राविधिक आवश्यकताहरू र आवश्यक परेमा सहायता कहाँ पाउने भन्ने जानकारी दिइएको छ।

## सेटअपका चरणहरू

यो पाठ्यक्रम सुरु गर्न, तपाईंले निम्न चरणहरू पूरा गर्नुपर्नेछ।

### १. यो रिपो फोर्क गर्नुहोस्

[यो पूरै रिपो फोर्क गर्नुहोस्](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) आफ्नो GitHub खातामा, ताकि तपाईं कुनै पनि कोड परिवर्तन गर्न र चुनौतीहरू पूरा गर्न सक्नुहोस्। तपाईं यस रिपोलाई [स्टार (🌟) पनि गर्न सक्नुहुन्छ](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) यसलाई र सम्बन्धित रिपोहरू सजिलै भेट्टाउन।

### २. Codespace सिर्जना गर्नुहोस्

कोड चलाउँदा निर्भरतासम्बन्धी समस्याबाट बच्न, हामी यो पाठ्यक्रम [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

मा चलाउन सिफारिस गर्छौँ। तपाईंको फोर्कमा: **Code -> Codespaces -> मुख्य शाखामा नयाँ**

![Codespace सिर्जना गर्ने बटनहरू देखाइएको संवाद](../../../translated_images/ne/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### २.१ OpenAI का उदाहरणहरूका लागि गोप्य कुञ्जी थप्नुहोस्

1. ⚙️ गियर आइकन -> Command Pallete-> Codespaces : Manage user secret -> नयाँ गोप्य कुञ्जी थप्नुहोस्।
2. नाम OPENAI_API_KEY, आफ्नो कुञ्जी टाँस्नुहोस् र Save थिच्नुहोस्।

का लागि [पाठ १७](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), यो API कुञ्जी चरण छोड्नुहोस्। यसका Python र .NET नमुनाहरूले Foundry project मार्फत Microsoft Entra ID साइन-इन प्रयोग गर्छन्। Python 3.12+ सहित, पाठमा दिइएका निर्भरता र वातावरण सेटअपका चरणहरू पालना गर्नुहोस् (३.१४.११ सिफारिस गरिन्छ) वा .NET 8 SDK अथवा सोभन्दा पछिल्लो संस्करण।

### ३. अब के गर्ने?

| म चाहन्छु…          | यहाँ जानुहोस्…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| पाठ १ सुरु गर्नुहोस्      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| अफलाइन काम गर्नुहोस्        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM प्रदायक सेटअप गर्नुहोस् | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| अन्य शिक्षार्थीहरूसँग भेट्नुहोस् | [हाम्रो Discord मा सामेल हुनुहोस्](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## समस्या निवारण


| लक्षण                                   | समाधान                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| कन्टेनर निर्माण अड्कियो > १० मिनेट            | **Codespaces ➜ “कन्टेनर पुनः निर्माण गर्नुहोस्”**                            |
| `python: command not found`               | टर्मिनल जडान भएन; क्लिक गर्नुहोस् **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI बाट            | गलत / म्याद सकिएको `OPENAI_API_KEY`                                |
| VS Code मा “Dev container mounting…” देखिन्छ   | ब्राउजर ट्याब रिफ्रेस गर्नुहोस्—कहिलेकाहीँ Codespaces ले जडान गुमाउँछ   |
| Notebook kernel हराइरहेको                   | Notebook मेनु ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-आधारित प्रणालीहरू:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **सम्पादन गर्नुहोस् `.env` फाइल**: खोल्नुहोस् `.env` फाइललाई पाठ सम्पादकमा (जस्तै, VS Code, Notepad++ वा अन्य कुनै सम्पादक)खोल्नुहोस्। वास्तविक Microsoft Foundry Models endpoint र key राखेर प्लेसहोल्डरहरू प्रतिस्थापन गर्दै निम्न पङ्क्तिहरू फाइलमा थप्नुहोस् (यी कसरी प्राप्त गर्ने भनेर [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) हेर्नुहोस्):

   > **ध्यान दिनुहोस्:** होस्ट गरिएका मोडेलहरूका लागि [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) प्रयोग गर्नुहोस्। [पाठ १७](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ले मोडेल API कुञ्जीको सट्टा Microsoft Entra ID प्रयोग गर्छ; त्यसका पाठभित्रकै सेटअप चरणहरू पालना गर्नुहोस्।

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फाइल सुरक्षित गर्नुहोस्**: परिवर्तनहरू सुरक्षित गरी पाठ सम्पादक बन्द गर्नुहोस्।

5. **स्थापना गर्नुहोस् `python-dotenv`**: यदि तपाईंले अहिलेसम्म स्थापना गर्नुभएको छैन भने, वातावरणीय चरहरू `python-dotenv` फाइलबाट तपाईंको Python अनुप्रयोगमा लोड गर्न यो `.env` प्याकेज स्थापना गर्नुपर्नेछ। तपाईं यसलाई निम्न तरिकाले स्थापना गर्न सक्नुहुन्छ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **तपाईंको Python स्क्रिप्टमा वातावरणीय चरहरू लोड गर्नुहोस्**: आफ्नो Python स्क्रिप्टमा, `python-dotenv` फाइलबाट वातावरणीय चरहरू लोड गर्न `.env` प्याकेज प्रयोग गर्नुहोस्:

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

यति नै हो! तपाईंले सफलतापूर्वक `.env` फाइल सिर्जना गर्नुभयो, आफ्नो Microsoft Foundry Models का प्रमाणहरू थप्नुभयो र तिनलाई आफ्नो Python अनुप्रयोगमा लोड गर्नुभयो।

## आफ्नो कम्प्युटरमा स्थानीय रूपमा कसरी चलाउने

Python का उदाहरणहरू स्थानीय रूपमा चलाउन, [Python 3.14.11 स्थापना गर्नुहोस्](https://www.python.org/downloads/release/python-31411/) र [स्थानीय सेटअप निर्देशिका](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)पालना गर्नुहोस्। Python 3.12 यो पाठ्यक्रमको न्यूनतम संस्करण हो। पाठ १७ का निर्भरताहरू आफ्नै छन्; यसको .NET विकल्पका लागि .NET 8 SDK वा पछिल्लो संस्करण आवश्यक छ।

त्यसपछि रिपो प्रयोग गर्न, तपाईंले यसलाई क्लोन गर्नुपर्छ:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

सबै कुरा चेकआउट गरिसकेपछि, तपाईं सुरु गर्न सक्नुहुन्छ!

## वैकल्पिक चरणहरू

### Miniconda स्थापना गर्ने

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) स्थापना गर्नका लागि हल्का इन्स्टलर हो [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)साथै Python र केही प्याकेजहरू।
Conda आफैँ एउटा प्याकेज प्रबन्धक हो, जसले विभिन्न Python [**भर्चुअल वातावरणहरू**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) र प्याकेजहरू सेटअप गर्न र तिनका बीचमा स्विच गर्न सजिलो बनाउँछ। यो मार्फत उपलब्ध नभएका प्याकेजहरू स्थापना गर्न पनि उपयोगी हुन्छ `pip`.

तपाईं [MiniConda स्थापना निर्देशिका](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) पालना गरेर यसलाई सेटअप गर्न सक्नुहुन्छ।

Miniconda स्थापना भएपछि, तपाईंले [रिपोजिटरी](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (पहिले नै क्लोन गर्नुभएको छैन भने)

प्रदान गरिएको `.devcontainer/environment.yml` फाइल प्रयोग गर्नुहोस्। यसले Conda को
च्यानलमा उपलब्ध सबैभन्दा नयाँ Python `defaults` 3.14 प्याच संस्करण चयन गर्छ:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda का रिलिजहरू Python.org भन्दा पछि उपलब्ध हुन सक्छन्। ठ्याक्कै Python 3.14.11 रिलिज प्रयोग गर्न,
स्थानीय सेटअप निर्देशिकामा रहेको नेटिभ Python विकल्प [पालना गर्नुहोस्।](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
आफ्नै requirements फाइल भएको पाठका लागि, छुट्टै वातावरण सिर्जना गर्नुहोस् र
SDK हरू मिसाउनुको सट्टा ती आवश्यकताहरू स्थापना गर्नुहोस्।

अब, तलका आदेशहरू कमान्ड लाइन/टर्मिनल

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

मा चलाएर आफ्नो Conda वातावरण सिर्जना गर्न सक्नुहुन्छ [Conda वातावरण निर्देशिका](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) मा समस्या आइपरेमा हेर्नुहोस्।

### Python समर्थन एक्सटेन्सनसँग Visual Studio Code प्रयोग गर्ने

हामी यो पाठ्यक्रमका लागि [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) सम्पादकमा [Python समर्थन एक्सटेन्सन](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) स्थापना गरेर प्रयोग गर्न सिफारिस गर्छौँ। यद्यपि, यो केवल सिफारिस हो, अनिवार्य आवश्यकता होइन

> **ध्यान दिनुहोस्**: VS Code मा पाठ्यक्रमको रिपोजिटरी खोलेर, तपाईंले परियोजना कन्टेनरभित्र सेटअप गर्ने विकल्प पाउनुहुन्छ। यसको कारण पाठ्यक्रमको रिपोजिटरीभित्र रहेको [विशेष `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) डाइरेक्टरी हो। यसबारे पछि थप जानकारी दिइनेछ।

> **ध्यान दिनुहोस्**: तपाईंले डाइरेक्टरी क्लोन गरेर VS Code मा खोल्नुभएपछि, यसले Python समर्थन एक्सटेन्सन स्थापना गर्न स्वचालित रूपमा सुझाव दिनेछ।

> **ध्यान दिनुहोस्**: यदि VS Code ले रिपोजिटरीलाई कन्टेनरमा पुनः खोल्न सुझाव दिन्छ भने, स्थानीय रूपमा स्थापित Python संस्करण प्रयोग गर्न यो अनुरोध अस्वीकार गर्नुहोस्।

### ब्राउजरमा Jupyter प्रयोग गर्ने

तपाईं परियोजनामा [Jupyter वातावरण](https://jupyter.org?WT.mc_id=academic-105485-koreyst) आफ्नै ब्राउजरमा काम गर्न पनि सक्नुहुन्छ। क्लासिक Jupyter र [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) दुवैले स्वतः पूर्णता, कोड हाइलाइटिङ आदि सुविधासहित निकै सहज विकास वातावरण प्रदान गर्छन्।

स्थानीय रूपमा Jupyter सुरु गर्न, टर्मिनल/कमान्ड लाइनमा जानुहोस्, पाठ्यक्रमको डाइरेक्टरीमा पुग्नुहोस् र यो चलाउनुहोस्:

```bash
jupyter notebook
```

वा

```bash
jupyterhub
```

यसले Jupyter को एउटा उदाहरण सुरु गर्नेछ र त्यसमा पहुँच गर्ने URL कमान्ड लाइन विन्डोमा देखाइनेछ।

URL खोलेपछि, तपाईंले पाठ्यक्रमको रूपरेखा देख्नुहुनेछ र जुनसुकै `*.ipynb` फाइलमा जान सक्नुहुनेछ। उदाहरणका लागि, `08-building-search-applications/python/oai-solution.ipynb`.

### कन्टेनरमा चलाउने

आफ्नो कम्प्युटर वा Codespace मा सबै कुरा सेटअप गर्नुको अर्को विकल्प भनेको [कन्टेनर](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)प्रयोग गर्नु हो। पाठ्यक्रमको रिपोजिटरीभित्रको विशेष `.devcontainer` फोल्डरले VS Code लाई परियोजना कन्टेनरभित्र सेटअप गर्न सम्भव बनाउँछ। Codespaces बाहिर यसका लागि Docker स्थापना गर्नुपर्छ र स्पष्ट भन्नुपर्दा, यसमा केही मेहनत लाग्छ। त्यसैले कन्टेनरसँग काम गर्ने अनुभव भएकाहरूलाई मात्र हामी यो विकल्प सिफारिस गर्छौँ।

GitHub Codespaces प्रयोग गर्दा API कुञ्जीहरू सुरक्षित राख्ने उत्तम तरिकामध्ये एक Codespace Secrets प्रयोग गर्नु हो। थप जान्नका लागि [Codespaces गोप्य कुञ्जी व्यवस्थापन](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) निर्देशिका पालना गर्नुहोस्।


## पाठहरू र प्राविधिक आवश्यकताहरू

यो पाठ्यक्रममा जेनेरेटिभ AI का अवधारणाहरू व्याख्या गर्ने “सिक्नुहोस्” पाठहरू र हातैले कोड गर्ने उदाहरणसहितका “निर्माण गर्नुहोस्” पाठहरू छन्, जहाँ सम्भव भएसम्म **Python** र **TypeScript** दुवै प्रयोग गरिन्छ।

कोडिङ पाठहरूमा, हामी Microsoft Foundry मा Azure OpenAI प्रयोग गर्छौँ। तपाईंलाई Azure सदस्यता र API कुञ्जी चाहिन्छ। पहुँच खुला छ—आवेदन दिनु पर्दैन—त्यसैले तपाईं [Microsoft Foundry स्रोत सिर्जना गरी मोडेल डिप्लोय गर्न](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) आफ्नो endpoint र key प्राप्त गर्न सक्नुहुन्छ।

प्रत्येक कोडिङ पाठमा `README.md` फाइल पनि समावेश छ, जसमा कुनै कुरा चलाउनै नपरी कोड र आउटपुट हेर्न सक्नुहुन्छ।

## पहिलो पटक Azure OpenAI सेवा प्रयोग गर्दै

यदि तपाईंले Azure OpenAI सेवा पहिलो पटक प्रयोग गर्दै हुनुहुन्छ भने, Azure OpenAI Service स्रोत कसरी [सिर्जना र डिप्लोय गर्ने भन्ने यस निर्देशिकालाई पालना गर्नुहोस्।](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## पहिलो पटक OpenAI API प्रयोग गर्दै

यदि तपाईंले OpenAI API पहिलो पटक प्रयोग गर्दै हुनुहुन्छ भने, [इन्टरफेस कसरी सिर्जना र प्रयोग गर्ने भन्ने निर्देशिका पालना गर्नुहोस्।](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## अन्य शिक्षार्थीहरूलाई भेट्नुहोस्

हामीले हाम्रो आधिकारिक [AI Community Discord सर्भरमा](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) अन्य शिक्षार्थीहरूलाई भेट्नका लागि च्यानलहरू सिर्जना गरेका छौँ। समान सोच भएका उद्यमीहरू, निर्माणकर्ताहरू, विद्यार्थीहरू र जेनेरेटिभ AI मा आफ्नो सीप बढाउन चाहने जोकोहीसँग सम्पर्क विस्तार गर्ने यो उत्कृष्ट माध्यम हो।

[![Discord च्यानलमा सामेल हुनुहोस्](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

परियोजना टोली पनि यस Discord सर्भरमा शिक्षार्थीहरूलाई सहयोग गर्न उपलब्ध हुनेछ।

## योगदान गर्नुहोस्

यो पाठ्यक्रम खुला स्रोतको पहल हो। सुधार गर्नुपर्ने ठाउँ वा समस्या देख्नुभयो भने, कृपया [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) सिर्जना गर्नुहोस् वा [GitHub समस्या](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

दर्ता गर्नुहोस्। परियोजना टोलीले सबै योगदानको अनुगमन गर्नेछ। खुला स्रोतमा योगदान गर्नु जेनेरेटिभ AI क्षेत्रमा आफ्नो करियर निर्माण गर्ने उत्कृष्ट तरिका हो।

धेरैजसो योगदानका लागि तपाईंले योगदानकर्ता लाइसेन्स सम्झौता (CLA) मा सहमति जनाउनुपर्ने हुन्छ। यसमा तपाईंले आफ्नो योगदान प्रयोग गर्ने अधिकार हामीलाई दिन सक्नुहुन्छ र वास्तवमै दिनुहुन्छ भन्ने घोषणा गरिन्छ। विवरणका लागि, यहाँ जानुहोस् [CLA, Contributor License Agreement वेबसाइट](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

महत्त्वपूर्ण: यस रिपोमा पाठ अनुवाद गर्दा कृपया मेसिन अनुवाद प्रयोग नगर्नुहोस्। हामी समुदायमार्फत अनुवादको प्रमाणीकरण गर्नेछौँ, त्यसैले आफू दक्ष भएका भाषामा मात्र अनुवाद गर्न स्वयंसेवा गर्नुहोस्।

तपाईंले pull request पेस गर्दा, CLA आवश्यक छ कि छैन भनेर CLA-bot ले स्वतः निर्धारण गर्नेछ र PR लाई उपयुक्त रूपमा चिन्हित गर्नेछ (जस्तै, लेबल, टिप्पणी)। बटले दिएका निर्देशनहरू पालना गर्नुहोस्। हाम्रो CLA प्रयोग गर्ने सबै रिपोजिटरीहरूमा तपाईंले यो प्रक्रिया एकपटक मात्र पूरा गर्नुपर्नेछ।

यस परियोजनाले [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)अपनाएको छ। थप जानकारीका लागि Code of Conduct FAQ पढ्नुहोस् वा सम्पर्क गर्नुहोस् [Email opencode](mailto:opencode@microsoft.com) थप प्रश्न वा टिप्पणी भएमा।

## सुरु गरौँ

यो पाठ्यक्रम पूरा गर्न आवश्यक चरणहरू पूरा गरिसक्नुभएकोले, अब [जेनेरेटिभ AI र LLMs को परिचय](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->