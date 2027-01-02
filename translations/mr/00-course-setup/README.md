# या कोर्सची सुरुवात करा

तुम्ही हा कोर्स सुरू करावा आणि जनरेटिव्ह AI वापरून काय तयार करण्याची प्रेरणा मिळते ते पाहावे, यासाठी आम्ही खूप उत्सुक आहोत!

तुमचे यश सुनिश्चित करण्यासाठी, या पृष्ठावर सेटअपची पावले, तांत्रिक आवश्यकता आणि गरज पडल्यास मदत कुठे मिळेल याची माहिती दिली आहे.

## सेटअपची पावले

हा कोर्स सुरू करण्यासाठी, तुम्हाला पुढील पायऱ्या पूर्ण कराव्या लागतील.

सर्वप्रथम तुमचे **मॉडेल** कुठे चालवायचे ते निवडा. तुमच्या लॅपटॉपवर Python चालवल्याने
धडा आपोआप ऑफलाइन होत नाही: क्लाउडमधील नमुने तरीही विनंत्या पाठवतात
कॉन्फिगर केलेल्या प्रदात्याकडे. मॉडेल निवडण्यापूर्वी किंवा डिप्लॉयमेंटसाठी पैसे देण्यापूर्वी [प्रदाता आणि जीवनचक्र मार्गदर्शक](./03-providers.md?WT.mc_id=academic-105485-koreyst)
पाहा.

| तुमचे उद्दिष्ट | सुरुवातीचा पर्याय |
| --- | --- |
| Microsoft Foundry क्लाउड मॉडेल्स वापरा | अनुसरण करा: [क्लाउड प्रदाता सेटअप](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). प्रत्येक मॉडेलसाठी डिप्लॉयमेंट, अनुमत प्रमाणीकरण पद्धत आणि जीवनचक्र तपासणी आवश्यक आहे. |
| API की अक्षम असलेले Foundry संसाधन वापरा | वापरा [कीविरहित Lesson 06 Python नमुना](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) किंवा Lesson 17 चा स्वतःचा सेटअप. की-आधारित इतर नमुन्यांमध्ये बदल करावे लागतील; केवळ CLI मध्ये साइन इन केल्याने त्यांचे प्रमाणीकरण बदलत नाही. |
| डाउनलोड केलेले मॉडेल तुमच्या स्वतःच्या डिव्हाइसवर तपासा | अनुसरण करा: [Foundry Local मजकूर निदान](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). ही ऐच्छिक पूर्वावलोकन तपासणी आहे; सहा महिन्यांसाठी मंजूर असलेला क्लाउड लॅब्सचा पर्याय नाही. Codespaces च्या बाहेर, डिव्हाइसवरच चालवा. |

### १. या रेपोची फोर्क प्रत तयार करा

[या संपूर्ण रेपोची फोर्क प्रत तयार करा](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) तुमच्या स्वतःच्या GitHub खात्यात, म्हणजे तुम्ही कोणताही कोड बदलू शकता आणि आव्हाने पूर्ण करू शकता. तुम्ही [स्टार (🌟) या रेपोला](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) देखील करू शकता, जेणेकरून तो आणि त्याच्याशी संबंधित रेपो सहज शोधता येतील.

### २. कोडस्पेस तयार करा

कोड चालवताना अवलंबित्वाशी संबंधित समस्या टाळण्यासाठी, आम्ही हा कोर्स येथे चालवण्याची शिफारस करतो: [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

तुमच्या फोर्कमध्ये: **कोड -> कोडस्पेसेस -> मुख्य शाखेवर नवीन**

![कोडस्पेस तयार करण्यासाठी बटणे दाखवणारा संवाद](../../../translated_images/mr/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### २.१ OpenAI उदाहरणांसाठी सिक्रेट जोडा

1. ⚙️ गिअर चिन्ह -> कमांड पॅलेट-> कोडस्पेसेस: वापरकर्ता सिक्रेट व्यवस्थापित करा -> नवीन सिक्रेट जोडा.
2. नाव OPENAI_API_KEY, तुमची की पेस्ट करा आणि Save निवडा.

साठी [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ही API-कीची पायरी वगळा. त्यातील Python आणि .NET नमुन्यांमध्ये Foundry प्रोजेक्टसह Microsoft Entra ID साइन-इन वापरले आहे. Python 3.12+ सह, धड्यातील स्वतःच्या अवलंबित्व आणि वातावरण सेटअपचे अनुसरण करा (3.14.11 ची शिफारस) किंवा .NET 8 SDK अथवा त्यानंतरची आवृत्ती.

### ३. पुढे काय?

| मला हवे आहे…          | येथे जा…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| धडा 1 सुरू करा      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ऑफलाइन काम करा        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM प्रदाता सेटअप करा | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| इतर शिकणाऱ्यांना भेटा | [आमच्या Discord मध्ये सामील व्हा](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## समस्या निवारण


| लक्षण                                   | उपाय                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| कंटेनरची बिल्ड अडकली > १० मिनिटे            | **Codespaces ➜ “कंटेनर पुन्हा बिल्ड करा”**                            |
| `python: command not found`               | टर्मिनल जोडले गेले नाही; क्लिक करा **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI कडून            | चुकीचे / कालबाह्य `OPENAI_API_KEY`                                |
| VS Code मध्ये “Dev container mounting…” दिसते   | ब्राउझर टॅब रिफ्रेश करा—कधी कधी Codespaces चे कनेक्शन तुटते   |
| नोटबुक कर्नल उपलब्ध नाही                   | नोटबुक मेनू ➜ **कर्नल ▸ कर्नल निवडा ▸ Python 3**           |

   Unix-आधारित प्रणाली:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **संपादित करा `.env` फाइल**: उघडा `.env` मजकूर संपादकात फाइल (उदा., VS Code, Notepad++ किंवा इतर कोणताही संपादक). प्लेसहोल्डरच्या जागी तुमचा Microsoft Foundry Models एंडपॉइंट आणि की टाकून पुढील ओळी फाइलमध्ये जोडा (पाहा [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) हे कसे मिळवायचे यासाठी):

   > **टीप:** वापरा [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) होस्ट केलेल्या मॉडेल्ससाठी. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) मध्ये मॉडेल API कीऐवजी Microsoft Entra ID वापरले जाते; त्या धड्यातील स्थानिक सेटअपचे अनुसरण करा.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फाइल जतन करा**: बदल जतन करा आणि मजकूर संपादक बंद करा.

5. **इंस्टॉल करा `python-dotenv`**: तुम्ही हे आधीच केले नसेल, तर तुम्हाला इंस्टॉल करावे लागेल `python-dotenv` पर्यावरणीय चल लोड करण्यासाठीचे पॅकेज `.env` फाइलमधून तुमच्या Python अॅप्लिकेशनमध्ये. तुम्ही ते याप्रमाणे इंस्टॉल करू शकता `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **तुमच्या Python स्क्रिप्टमध्ये पर्यावरणीय चल लोड करा**: तुमच्या Python स्क्रिप्टमध्ये, वापरा `python-dotenv` पर्यावरणीय चल लोड करण्यासाठीचे पॅकेज `.env` फाइलमधून:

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

इतकेच! तुम्ही यशस्वीरित्या तयार केली आहे `.env` फाइल, त्यात Microsoft Foundry Models ची क्रेडेन्शियल्स जोडली आहेत आणि ती तुमच्या Python अॅप्लिकेशनमध्ये लोड केली आहेत.

## तुमच्या संगणकावर स्थानिकरित्या कसे चालवायचे

Python उदाहरणे स्थानिकरित्या चालवण्यासाठी, [Python 3.14.11 इंस्टॉल करा](https://www.python.org/downloads/release/python-31411/) आणि अनुसरण करा [स्थानिक सेटअप मार्गदर्शक](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 ही कोर्सची किमान आवृत्ती आहे. Lesson 17 साठी स्वतंत्र अवलंबित्वे आहेत; त्याच्या .NET पर्यायासाठी .NET 8 SDK किंवा त्यानंतरची आवृत्ती आवश्यक आहे.

त्यानंतर रेपो वापरण्यासाठी, त्याची क्लोन प्रत तयार करणे आवश्यक आहे:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

सर्व आवश्यक गोष्टी डाउनलोड झाल्यावर, तुम्ही सुरुवात करू शकता!

## ऐच्छिक पायऱ्या

### Miniconda इंस्टॉल करणे

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) इंस्टॉल करण्यासाठीचा हलका इंस्टॉलर आहे [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, तसेच काही पॅकेजेस.
Conda हे स्वतः एक पॅकेज व्यवस्थापक आहे; त्यामुळे विविध Python [**आभासी वातावरणे**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) आणि पॅकेजेस सेटअप करणे व त्यांच्यात बदल करणे सोपे होते. याद्वारे उपलब्ध नसलेली पॅकेजेस इंस्टॉल करण्यासाठीही ते उपयुक्त आहे `pip`.

तुम्ही अनुसरण करू शकता [MiniConda इंस्टॉलेशन मार्गदर्शकाचे](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ते सेटअप करण्यासाठी.

Miniconda इंस्टॉल केल्यानंतर, तुम्हाला क्लोन करावे लागेल [रेपो](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (आधीच केले नसेल तर)

दिलेली `.devcontainer/environment.yml` फाइल वापरा. ती Conda च्या
चॅनेलमध्ये उपलब्ध असलेली सर्वात नवीन Python `defaults` 3.14 पॅच आवृत्ती निवडते:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda मधील नवीन आवृत्त्या Python.org पेक्षा उशिरा उपलब्ध होऊ शकतात. Python 3.14.11 ची नेमकी आवृत्ती वापरण्यासाठी,
मूळ Python पर्यायाचे अनुसरण करा [स्थानिक सेटअप मार्गदर्शकात](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
स्वतंत्र आवश्यकता फाइल असलेल्या धड्यासाठी, वेगळे वातावरण तयार करा आणि
SDK स्टॅक एकत्र न मिसळता त्या आवश्यकता इंस्टॉल करा.

हे झाल्यावर, खालील आदेश कमांड-लाइनमध्ये चालवून तुम्ही Conda वातावरण तयार करू शकता/टर्मिनलमध्ये

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

संदर्भ घ्या [Conda वातावरण मार्गदर्शकाचा](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) काही समस्या आल्यास.

### Python सपोर्ट एक्स्टेंशनसह Visual Studio Code वापरणे

आम्ही वापरण्याची शिफारस करतो [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) एडिटर आणि [Python सपोर्ट एक्स्टेंशन](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) हा कोर्स करताना इंस्टॉल केलेले असावे. मात्र, ही केवळ शिफारस आहे; ही सक्तीची आवश्यकता नाही

> **टीप**: VS Code मध्ये कोर्स रेपो उघडल्यास, तुम्हाला प्रोजेक्ट कंटेनरमध्ये सेटअप करण्याचा पर्याय मिळतो. याचे कारण म्हणजे [विशेष `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) डिरेक्टरी कोर्स रेपोमध्ये आहे. याबद्दल पुढे अधिक माहिती दिली आहे.

> **टीप**: तुम्ही VS Code मध्ये डिरेक्टरी क्लोन करून उघडल्यावर, ते Python सपोर्ट एक्स्टेंशन इंस्टॉल करण्याची सूचना आपोआप देईल.

> **टीप**: VS Code ने रेपो कंटेनरमध्ये पुन्हा उघडण्याची सूचना दिल्यास, स्थानिकरित्या इंस्टॉल केलेली Python आवृत्ती वापरण्यासाठी ही विनंती नाकारा.

### ब्राउझरमध्ये Jupyter वापरणे

तुम्ही प्रोजेक्टवर काम करू शकता [Jupyter वातावरणाचा वापर करून](https://jupyter.org?WT.mc_id=academic-105485-koreyst) थेट ब्राउझरमध्ये. क्लासिक Jupyter आणि [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) स्वयंपूर्णता, कोड हायलाइटिंग इत्यादी वैशिष्ट्यांसह विकासासाठी उत्तम वातावरण देतात.

Jupyter स्थानिकरित्या सुरू करण्यासाठी, टर्मिनलमध्ये जा/कमांड लाइन उघडा, कोर्सच्या डिरेक्टरीत जा आणि हा आदेश चालवा:

```bash
jupyter notebook
```

किंवा

```bash
jupyterhub
```

यामुळे Jupyter सुरू होईल आणि त्यात प्रवेश करण्यासाठीचा URL कमांड-लाइन विंडोमध्ये दिसेल.

URL उघडल्यानंतर, तुम्हाला कोर्सची रूपरेषा दिसेल आणि कोणत्याही `*.ipynb` फाइलवर जाता येईल. उदाहरणार्थ, `08-building-search-applications/python/oai-solution.ipynb`.

### कंटेनरमध्ये चालवणे

तुमच्या संगणकावर किंवा Codespace मध्ये सर्वकाही सेटअप करण्याचा पर्याय म्हणजे [कंटेनर](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). कोर्स रेपोमधील विशेष `.devcontainer` फोल्डरमुळे VS Code ला प्रोजेक्ट कंटेनरमध्ये सेटअप करता येतो. Codespaces च्या बाहेर हे करण्यासाठी Docker इंस्टॉल करावे लागेल आणि खरे सांगायचे तर, यासाठी थोडे काम करावे लागते. त्यामुळे कंटेनर वापरण्याचा अनुभव असलेल्यांनाच आम्ही याची शिफारस करतो.

GitHub Codespaces वापरताना तुमच्या API की सुरक्षित ठेवण्याचा एक उत्तम मार्ग म्हणजे Codespace Secrets वापरणे. कृपया अनुसरण करा [Codespaces सिक्रेट्स व्यवस्थापन](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) याबद्दल अधिक जाणून घेण्यासाठीचे मार्गदर्शक.


## धडे आणि तांत्रिक आवश्यकता

या कोर्समध्ये जनरेटिव्ह AI संकल्पना समजावणारे “Learn” धडे आणि प्रत्यक्ष कोड उदाहरणांसह “Build” धडे आहेत; शक्य असेल तेथे दोन्ही **Python** आणि **TypeScript** मध्ये आहेत.

अनेक कोडिंग धड्यांमध्ये Microsoft Foundry मधील Azure OpenAI वापरले आहे. तुम्हाला Azure
सबस्क्रिप्शन, पात्र मॉडेल डिप्लॉयमेंट आणि नमुन्याने समर्थित प्रमाणीकरण पद्धत आवश्यक आहे
. मॉडेलचा प्रवेश, प्रदेश, कोटा आणि जीवनचक्र वेगवेगळे असतात. अनुसरण करा
[प्रदाता सेटअप मार्गदर्शकाचे](./03-providers.md?WT.mc_id=academic-105485-koreyst) असे गृहीत धरण्याऐवजी की
प्रत्येक संसाधन API की वापरण्याची परवानगी देते किंवा कॅटलॉगमधील प्रत्येक मॉडेल डिप्लॉय करता येते.

प्रत्येक कोडिंग धड्यात एक `README.md` फाइलदेखील असते; ती चालवण्याची गरज न पडता तुम्ही त्यातील कोड आणि आउटपुट पाहू शकता.

## Azure OpenAI Service पहिल्यांदा वापरताना

तुम्ही Azure OpenAI Service पहिल्यांदाच वापरत असाल, तर कसे करायचे हे जाणून घेण्यासाठी या मार्गदर्शकाचे अनुसरण करा [Azure OpenAI Service संसाधन तयार करणे आणि डिप्लॉय करणे.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API पहिल्यांदा वापरताना

तुम्ही OpenAI API पहिल्यांदाच वापरत असाल, तर कसे करायचे हे जाणून घेण्यासाठी या मार्गदर्शकाचे अनुसरण करा [इंटरफेस तयार करणे आणि वापरणे.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## इतर शिकणाऱ्यांना भेटा

आम्ही आमच्या अधिकृत [AI Community Discord सर्व्हरवर](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) इतर शिकणाऱ्यांना भेटण्यासाठी चॅनेल तयार केले आहेत. समविचारी उद्योजक, निर्माते, विद्यार्थी आणि जनरेटिव्ह AI मध्ये आपली कौशल्ये वाढवू इच्छिणाऱ्या कोणाशीही संपर्क साधण्याचा हा एक उत्तम मार्ग आहे.

[![Discord चॅनेलमध्ये सामील व्हा](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

शिकणाऱ्यांना मदत करण्यासाठी प्रोजेक्ट टीमदेखील या Discord सर्व्हरवर असेल.

## योगदान द्या

हा कोर्स मुक्त-स्रोत उपक्रम आहे. सुधारणा करण्यासारख्या गोष्टी किंवा समस्या दिसल्यास, कृपया तयार करा [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) किंवा नोंदवा [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

प्रोजेक्ट टीम सर्व योगदानांचा मागोवा घेईल. मुक्त-स्रोत प्रकल्पात योगदान देणे हा जनरेटिव्ह AI मधील तुमची कारकीर्द घडवण्याचा एक उत्तम मार्ग आहे.

बहुतेक योगदानांसाठी तुम्हाला Contributor License Agreement शी सहमती द्यावी लागते (CLA) याद्वारे तुम्ही तुमचे योगदान वापरण्याचे अधिकार आम्हाला देण्याचा हक्क तुमच्याकडे आहे आणि तुम्ही प्रत्यक्षात ते अधिकार आम्हाला देता, असे घोषित केले जाते. तपशीलांसाठी येथे भेट द्या [CLA, Contributor License Agreement वेबसाइट](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

महत्त्वाचे: या रेपोमधील मजकूर भाषांतरित करताना, कृपया मशीन भाषांतर वापरू नका. आम्ही समुदायाच्या मदतीने भाषांतरांची पडताळणी करू; त्यामुळे ज्या भाषांमध्ये तुम्ही प्रवीण आहात त्याच भाषांसाठी कृपया स्वयंसेवा करा.

तुम्ही pull request सबमिट केल्यावर, तुम्हाला CLA द्यावा लागतो का हे CLA-bot आपोआप ठरवेल आणि PR ला योग्य माहिती जोडेल (उदा., लेबल, टिप्पणी). बॉटने दिलेल्या सूचनांचे पालन करा. आमचा CLA वापरणाऱ्या सर्व रेपोमध्ये हे तुम्हाला फक्त एकदाच करावे लागेल.

या प्रकल्पाने स्वीकारली आहे [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). अधिक माहितीसाठी Code of Conduct FAQ वाचा किंवा संपर्क साधा [Email opencode](mailto:opencode@microsoft.com) अधिक प्रश्न किंवा टिप्पण्यांसाठी.

## चला, सुरुवात करूया

आता हा अभ्यासक्रम पूर्ण करण्यासाठी आवश्यक पायऱ्या पूर्ण केल्या आहेत, चला सुरुवात करूया [जनरेटिव्ह AI आणि LLMs च्या परिचयाने](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->