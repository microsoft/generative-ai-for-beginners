# या अभ्यासक्रमाची सुरुवात

तुम्ही हा अभ्यासक्रम सुरू करणार आहात आणि जनरेटिव्ह AI वापरून काय तयार करण्याची प्रेरणा मिळते ते पाहणार आहात, याचा आम्हाला खूप आनंद आहे!

तुमचे यश सुनिश्चित करण्यासाठी, या पृष्ठावर सेटअपच्या पायऱ्या, तांत्रिक आवश्यकता आणि गरज पडल्यास मदत कुठे मिळेल याची माहिती दिली आहे.

## सेटअपच्या पायऱ्या

हा अभ्यासक्रम सुरू करण्यासाठी, तुम्हाला पुढील पायऱ्या पूर्ण कराव्या लागतील.

### 1. या रेपोची फोर्क प्रत तयार करा

[हा संपूर्ण रेपो फोर्क करा](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) तुमच्या GitHub खात्यात, जेणेकरून तुम्ही कोडमध्ये बदल करू शकाल आणि आव्हाने पूर्ण करू शकाल. तुम्ही [स्टार (🌟) हा रेपो](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) त्यामुळे तो आणि संबंधित रेपो सहज शोधता येतील.

### 2. Codespace तयार करा

कोड चालवताना अवलंबित्वाशी संबंधित समस्या टाळण्यासाठी, हा अभ्यासक्रम [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

तुमच्या फोर्कमध्ये: **Code -> Codespaces -> main वर नवीन**

![Codespace तयार करण्यासाठीची बटणे दाखवणारा संवाद](../../../translated_images/mr/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI उदाहरणांसाठी सिक्रेट जोडा

1. ⚙️ गिअर चिन्ह -> कमांड पॅलेट-> Codespaces : वापरकर्ता सिक्रेट व्यवस्थापित करा -> नवीन सिक्रेट जोडा.
2. नाव OPENAI_API_KEY, तुमची की पेस्ट करा, Save करा.

साठी [धडा 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ही API कीची पायरी वगळा. त्यातील Python आणि .NET नमुन्यांमध्ये Foundry प्रोजेक्टसह Microsoft Entra ID साइन-इन वापरले आहे. Python 3.12+ सह, धड्यात दिलेल्या अवलंबित्व आणि पर्यावरण सेटअपचे अनुसरण करा (3.14.11 ची शिफारस आहे) किंवा .NET 8 SDK अथवा त्यानंतरची आवृत्ती.

### 3. पुढे काय?

| मला हवे आहे…          | येथे जा…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| धडा 1 सुरू करा      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ऑफलाइन काम करा        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM प्रदाता सेट करा | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| इतर शिकणाऱ्यांना भेटा | [आमच्या Discord मध्ये सामील व्हा](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## समस्यानिवारण


| लक्षण                                   | उपाय                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| कंटेनर बिल्ड अडकले आहे > 10 मिनिटे            | **Codespaces ➜ “कंटेनर पुन्हा बिल्ड करा”**                            |
| `python: command not found`               | टर्मिनल जोडले गेले नाही; क्लिक करा **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI कडून            | चुकीची / कालबाह्य `OPENAI_API_KEY`                                |
| VS Code मध्ये “Dev container mounting…” दिसते   | ब्राउझर टॅब रिफ्रेश करा—Codespaces चे कनेक्शन कधीकधी तुटते   |
| Notebook कर्नल उपलब्ध नाही                   | Notebook मेनू ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-आधारित प्रणाली:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **संपादित करा `.env` फाइल**: उघडा `.env` फाइल मजकूर संपादकामध्ये (उदा., VS Code, Notepad++ किंवा कोणतेही अन्य संपादक). फाइलमध्ये पुढील ओळी जोडा आणि जागा-धारकांच्या ऐवजी तुमचा Microsoft Foundry Models एंडपॉइंट आणि की भरा (हे पाहा [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) हे कसे मिळवायचे यासाठी):

   > **टीप:** वापरा [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) होस्ट केलेल्या मॉडेल्ससाठी. [धडा 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) मॉडेल API कीऐवजी Microsoft Entra ID वापरतो; त्या धड्यातील स्थानिक सेटअपचे अनुसरण करा.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फाइल जतन करा**: बदल जतन करा आणि मजकूर संपादक बंद करा.

5. **इंस्टॉल करा `python-dotenv`**: तुम्ही आधीच इंस्टॉल केले नसेल, तर तुम्हाला हे इंस्टॉल करावे लागेल `python-dotenv` पर्यावरणीय चल लोड करण्यासाठीचे पॅकेज `.env` फाइलमधून तुमच्या Python अॅप्लिकेशनमध्ये. तुम्ही ते याप्रमाणे इंस्टॉल करू शकता `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **तुमच्या Python स्क्रिप्टमध्ये पर्यावरणीय चल लोड करा**: तुमच्या Python स्क्रिप्टमध्ये, वापरा `python-dotenv` फाइलमधून पर्यावरणीय चल लोड करण्यासाठीचे पॅकेज `.env` फाइल:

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

एवढेच! तुम्ही यशस्वीरित्या तयार केली आहे `.env` फाइल, त्यात तुमची Microsoft Foundry Models क्रेडेन्शियल्स जोडली आहेत आणि ती तुमच्या Python अॅप्लिकेशनमध्ये लोड केली आहेत.

## तुमच्या संगणकावर स्थानिक पातळीवर कसे चालवावे

Python उदाहरणे स्थानिक पातळीवर चालवण्यासाठी, [Python 3.14.11 इंस्टॉल करा](https://www.python.org/downloads/release/python-31411/) आणि [स्थानिक सेटअप मार्गदर्शकाचे](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)अनुसरण करा. Python 3.12 ही अभ्यासक्रमासाठीची किमान आवृत्ती आहे. धडा 17 ची अवलंबित्वे वेगळी आहेत; त्याच्या .NET पर्यायासाठी .NET 8 SDK किंवा त्यानंतरची आवृत्ती आवश्यक आहे.

यानंतर रेपो वापरण्यासाठी, तुम्हाला त्याची क्लोन प्रत तयार करावी लागेल:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

सर्व गोष्टी चेकआउट झाल्यावर, तुम्ही सुरुवात करू शकता!

## पर्यायी पायऱ्या

### Miniconda इंस्टॉल करणे

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) हे इंस्टॉल करण्यासाठीचे हलके इंस्टॉलर आहे [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, तसेच काही पॅकेजेस.
Conda हे स्वतः एक पॅकेज व्यवस्थापक आहे, ज्यामुळे वेगवेगळ्या Python मध्ये सेटअप करणे आणि बदल करणे सोपे होते [**आभासी वातावरणे**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) आणि पॅकेजेस. द्वारे उपलब्ध नसलेली पॅकेजेस इंस्टॉल करण्यासाठीही ते उपयोगी ठरते `pip`.

तुम्ही अनुसरण करू शकता [MiniConda इंस्टॉलेशन मार्गदर्शकाचे](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ते सेट करण्यासाठी.

Miniconda इंस्टॉल केल्यानंतर, तुम्हाला क्लोन करावे लागेल [रेपो](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (जर तुम्ही आधीच ते केले नसेल)

दिलेली `.devcontainer/environment.yml` फाइल वापरा. ती Conda च्या
चॅनेलमधील नवीनतम Python 3.14 पॅच आवृत्ती निवडते: `defaults` चॅनेल:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda च्या रिलीझेस Python.org पेक्षा मागे असू शकतात. अचूक Python 3.14.11 रिलीझ वापरण्यासाठी,
मधील मूळ Python पर्यायाचे अनुसरण करा [स्थानिक सेटअप मार्गदर्शक](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
स्वतंत्र requirements फाइल असलेल्या धड्यासाठी, वेगळे पर्यावरण तयार करा आणि
SDK स्टॅक एकत्र न मिसळता त्या आवश्यकता इंस्टॉल करा.

हे झाल्यावर, खालील आदेश कमांड लाइनमध्ये चालवून तुम्ही तुमचे Conda पर्यावरण तयार करू शकता/टर्मिनल

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

पाहा [Conda पर्यावरण मार्गदर्शक](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) तुम्हाला काही समस्या आल्यास.

### Python सपोर्ट एक्स्टेंशनसह Visual Studio Code वापरणे

आम्ही वापरण्याची शिफारस करतो [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) संपादक, ज्यामध्ये [Python सपोर्ट एक्स्टेंशन](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) या अभ्यासक्रमासाठी इंस्टॉल केलेले असेल. मात्र, ही केवळ शिफारस आहे, अनिवार्य आवश्यकता नाही

> **टीप**: VS Code मध्ये अभ्यासक्रमाचा रेपो उघडल्यावर, तुम्हाला प्रोजेक्ट कंटेनरमध्ये सेट करण्याचा पर्याय मिळतो. याचे कारण म्हणजे [विशेष `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) अभ्यासक्रमाच्या रेपोमध्ये असलेली डिरेक्टरी. याबद्दल पुढे अधिक माहिती दिली आहे.

> **टीप**: तुम्ही VS Code मध्ये डिरेक्टरी क्लोन करून उघडल्यानंतर, ते आपोआप Python सपोर्ट एक्स्टेंशन इंस्टॉल करण्याची सूचना देईल.

> **टीप**: VS Code ने रेपो कंटेनरमध्ये पुन्हा उघडण्याची सूचना दिल्यास, स्थानिक पातळीवर इंस्टॉल केलेली Python आवृत्ती वापरण्यासाठी ही विनंती नाकारा.

### ब्राउझरमध्ये Jupyter वापरणे

तुम्ही प्रोजेक्टवर काम करण्यासाठी [Jupyter पर्यावरण](https://jupyter.org?WT.mc_id=academic-105485-koreyst) थेट तुमच्या ब्राउझरमध्येही वापरू शकता. क्लासिक Jupyter आणि [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) दोन्हीमध्ये ऑटो-कम्प्लीशन, कोड हायलाइटिंग इत्यादी वैशिष्ट्यांसह काम करण्यासाठी अतिशय सोयीचे पर्यावरण उपलब्ध आहे.

स्थानिक पातळीवर Jupyter सुरू करण्यासाठी, टर्मिनल उघडा/कमांड लाइनमध्ये, अभ्यासक्रमाच्या डिरेक्टरीमध्ये जा आणि हा आदेश चालवा:

```bash
jupyter notebook
```

किंवा

```bash
jupyterhub
```

यामुळे Jupyter सुरू होईल आणि त्यात प्रवेश करण्यासाठीची URL कमांड लाइन विंडोमध्ये दिसेल.

URL उघडल्यानंतर, तुम्हाला अभ्यासक्रमाची रूपरेषा दिसेल आणि कोणत्याही `*.ipynb` फाइलवर जाता येईल. उदाहरणार्थ, `08-building-search-applications/python/oai-solution.ipynb`.

### कंटेनरमध्ये चालवणे

तुमच्या संगणकावर किंवा Codespace मध्ये सर्वकाही सेट करण्याऐवजी, दुसरा पर्याय म्हणजे [कंटेनर](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)वापरणे. विशेष `.devcontainer` अभ्यासक्रमाच्या रेपोमधील फोल्डरमुळे VS Code ला प्रोजेक्ट कंटेनरमध्ये सेट करणे शक्य होते. Codespaces च्या बाहेर हे करण्यासाठी Docker इंस्टॉल करावे लागेल आणि खरे सांगायचे तर, यात थोडे काम आहे; म्हणून कंटेनर वापरण्याचा अनुभव असलेल्यांनाच आम्ही याची शिफारस करतो.

GitHub Codespaces वापरताना तुमच्या API की सुरक्षित ठेवण्याचा एक उत्तम मार्ग म्हणजे Codespace Secrets वापरणे. अधिक जाणून घेण्यासाठी कृपया [Codespaces सिक्रेट व्यवस्थापन](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) मार्गदर्शकाचे अनुसरण करा.


## धडे आणि तांत्रिक आवश्यकता

या अभ्यासक्रमात जनरेटिव्ह AI संकल्पना समजावणारे “Learn” धडे आणि प्रत्यक्ष कोड उदाहरणांसह “Build” धडे आहेत; शक्य असेल तिथे हे दोन्ही **Python** आणि **TypeScript** मध्ये आहेत.

कोडिंगच्या धड्यांसाठी, आम्ही Microsoft Foundry मधील Azure OpenAI वापरतो. तुम्हाला Azure सदस्यता आणि API की लागेल. प्रवेश खुला आहे—अर्ज करण्याची आवश्यकता नाही—म्हणून तुम्ही [Microsoft Foundry संसाधन तयार करून मॉडेल तैनात करू शकता](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) आणि तुमचा एंडपॉइंट व की मिळवू शकता.

प्रत्येक कोडिंग धड्यात `README.md` फाइलचाही समावेश आहे, ज्यामध्ये काहीही न चालवता तुम्ही कोड आणि आउटपुट पाहू शकता.

## Azure OpenAI सेवा पहिल्यांदा वापरताना

तुम्ही Azure OpenAI सेवेसह पहिल्यांदाच काम करत असाल, तर कसे करावे यासाठी कृपया या मार्गदर्शकाचे अनुसरण करा [Azure OpenAI सेवा संसाधन तयार करणे आणि तैनात करणे.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API पहिल्यांदा वापरताना

तुम्ही OpenAI API पहिल्यांदाच वापरत असाल, तर कसे करावे यासाठी कृपया मार्गदर्शकाचे अनुसरण करा [इंटरफेस तयार करणे आणि वापरणे.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## इतर शिकणाऱ्यांना भेटा

आम्ही आमच्या अधिकृत [AI Community Discord सर्व्हरवर](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) इतर शिकणाऱ्यांना भेटण्यासाठी चॅनेल तयार केले आहेत. जनरेटिव्ह AI मध्ये अधिक प्रगती करू इच्छिणाऱ्या समविचारी उद्योजक, बिल्डर्स, विद्यार्थी आणि इतरांशी संपर्क साधण्याचा हा उत्तम मार्ग आहे.

[![Discord चॅनेलमध्ये सामील व्हा](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

शिकणाऱ्यांना मदत करण्यासाठी प्रोजेक्ट टीमही या Discord सर्व्हरवर असेल.

## योगदान द्या

हा अभ्यासक्रम मुक्त-स्रोत उपक्रम आहे. तुम्हाला सुधारणा करण्यासारख्या बाबी किंवा समस्या दिसल्यास, कृपया तयार करा [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) किंवा नोंदवा [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

प्रोजेक्ट टीम सर्व योगदानांचा मागोवा घेईल. मुक्त-स्रोत प्रकल्पात योगदान देणे हा जनरेटिव्ह AI क्षेत्रातील तुमची कारकीर्द घडवण्याचा एक उत्तम मार्ग आहे.

बहुतेक योगदानांसाठी तुम्हाला Contributor License Agreement शी सहमत व्हावे लागते (CLA) ज्यात तुम्ही तुमच्या योगदानाचा वापर करण्याचे अधिकार आम्हाला देण्याचा अधिकार तुमच्याकडे आहे आणि तुम्ही ते अधिकार प्रत्यक्षात आम्हाला देता, असे घोषित केले जाते. तपशीलांसाठी, येथे भेट द्या [CLA, Contributor License Agreement वेबसाइट](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

महत्त्वाचे: या रेपोमधील मजकूर अनुवादित करताना, कृपया मशीन अनुवाद वापरू नका. आम्ही समुदायामार्फत अनुवादांची पडताळणी करू, म्हणून कृपया ज्या भाषांमध्ये तुम्ही प्रवीण आहात त्यांच्यासाठीच अनुवाद करण्यास स्वयंसेवक व्हा.

तुम्ही पुल रिक्वेस्ट सबमिट केल्यावर, CLA-bot ला तुम्हाला CLA देण्याची आवश्यकता आहे का हे आपोआप कळेल आणि PR ला योग्य लेबल लावेल (उदा., लेबल, टिप्पणी). बॉटने दिलेल्या सूचनांचे फक्त अनुसरण करा. आमचा CLA वापरणाऱ्या सर्व रेपोमध्ये तुम्हाला हे एकदाच करावे लागेल.

या प्रकल्पाने स्वीकारले आहे [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). अधिक माहितीसाठी Code of Conduct FAQ वाचा किंवा संपर्क साधा [opencode ला ईमेल करा](mailto:opencode@microsoft.com) अतिरिक्त प्रश्न किंवा टिप्पण्या असल्यास.

## चला, सुरुवात करूया

हा अभ्यासक्रम पूर्ण करण्यासाठी आवश्यक पायऱ्या तुम्ही पूर्ण केल्या आहेत; आता चला, [जनरेटिव्ह AI आणि LLMs ची ओळख](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->