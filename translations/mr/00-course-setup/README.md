# या अभ्यासक्रमाची सुरुवात करा

तुम्ही हा अभ्यासक्रम सुरू करणार आहात आणि जनरेटिव्ह AI वापरून काय तयार करण्याची प्रेरणा मिळते ते पाहणार आहात, याचा आम्हाला खूप आनंद आहे!

तुमचे यश सुनिश्चित करण्यासाठी, या पृष्ठावर सेटअपच्या पायऱ्या, तांत्रिक आवश्यकता आणि मदतीची गरज भासल्यास ती कुठे मिळेल याची माहिती दिली आहे.

## सेटअपच्या पायऱ्या

हा अभ्यासक्रम सुरू करण्यासाठी, तुम्हाला पुढील पायऱ्या पूर्ण कराव्या लागतील.

### १. या रेपोची फोर्क प्रत तयार करा

[या संपूर्ण रेपोची फोर्क प्रत तयार करा](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) कोडमध्ये बदल करता यावेत आणि आव्हाने पूर्ण करता यावीत यासाठी ती तुमच्या स्वतःच्या GitHub खात्यावर तयार करा. तुम्ही हा रेपो आणि त्याच्याशी संबंधित रेपो सहज शोधण्यासाठी त्याला [स्टार (🌟) देखील करू शकता](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) .

### २. कोडस्पेस तयार करा

कोड चालवताना अवलंबित्वाच्या समस्या टाळण्यासाठी, आम्ही हा अभ्यासक्रम [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

तुमच्या फोर्कमध्ये: **कोड -> कोडस्पेसेस -> मुख्य शाखेवर नवीन**

![कोडस्पेस तयार करण्यासाठीची बटणे दाखवणारा संवाद](../../../translated_images/mr/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### २.१ OpenAI उदाहरणांसाठी सिक्रेट जोडा

1. ⚙️ गिअर चिन्ह -> कमांड पॅलेट-> कोडस्पेसेस : वापरकर्ता सिक्रेट व्यवस्थापित करा -> नवीन सिक्रेट जोडा.
2. नाव OPENAI_API_KEY, तुमची की पेस्ट करा आणि सेव्ह करा.

साठी [धडा 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ही API कीची पायरी वगळा. त्यातील Python आणि .NET नमुन्यांमध्ये Foundry प्रोजेक्टसह Microsoft Entra ID साइन-इन वापरले जाते. Python 3.11+ किंवा .NET 8 SDK अथवा त्यानंतरच्या आवृत्तीसह, धड्यात दिलेल्या अवलंबित्व आणि पर्यावरण सेटअपच्या सूचनांचे पालन करा.

### ३. पुढे काय?

| मला हवे आहे…          | येथे जा…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| धडा १ सुरू करा      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ऑफलाइन काम करा        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM प्रदाता सेटअप करा | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| इतर शिकणाऱ्यांना भेटा | [आमच्या Discord मध्ये सामील व्हा](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## समस्यानिवारण


| लक्षण                                   | उपाय                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| कंटेनर बिल्ड अडकला > १० मिनिटे            | **Codespaces ➜ “कंटेनर पुन्हा बिल्ड करा”**                            |
| `python: command not found`               | टर्मिनल जोडले गेले नाही; क्लिक करा **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI मधून            | चुकीची / कालबाह्य `OPENAI_API_KEY`                                |
| VS Code मध्ये “Dev container mounting…” दिसते   | ब्राउझर टॅब रिफ्रेश करा—कधी कधी Codespaces चे कनेक्शन तुटते   |
| नोटबुक कर्नल दिसत नाही                   | नोटबुक मेनू ➜ **कर्नल ▸ कर्नल निवडा ▸ Python 3**           |

   Unix-आधारित प्रणाली:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **यामध्ये बदल करा `.env` फाइल**: उघडा `.env` फाइल मजकूर संपादकामध्ये (उदा., VS Code, Notepad++ किंवा इतर कोणतेही संपादक). या ओळी फाइलमध्ये जोडा आणि प्लेसहोल्डरच्या जागी तुमचा Microsoft Foundry Models एंडपॉइंट आणि की द्या (पहा [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) हे कसे मिळवायचे यासाठी):

   > **टीप:** वापरा [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) होस्ट केलेल्या मॉडेल्ससाठी. [धडा 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) मॉडेल API कीऐवजी Microsoft Entra ID वापरतो; त्या धड्यातील सेटअपच्या सूचनांचे पालन करा.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फाइल सेव्ह करा**: बदल सेव्ह करा आणि मजकूर संपादक बंद करा.

5. **इन्स्टॉल करा `python-dotenv`**: तुम्ही आधीच इन्स्टॉल केले नसेल, तर पर्यावरण चल लोड करण्यासाठी तुम्हाला हे इन्स्टॉल करावे लागेल `python-dotenv` पॅकेज `.env` फाइलमधून तुमच्या Python ॲप्लिकेशनमध्ये. तुम्ही हे वापरून इन्स्टॉल करू शकता `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **तुमच्या Python स्क्रिप्टमध्ये पर्यावरण चल लोड करा**: तुमच्या Python स्क्रिप्टमध्ये, हे वापरा `python-dotenv` पॅकेज वापरून पर्यावरण चल लोड करा `.env` फाइलमधून:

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

एवढेच! तुम्ही यशस्वीरित्या तयार केली आहे `.env` फाइल, तुमची Microsoft Foundry Models क्रेडेन्शियल्स जोडली आहेत आणि ती तुमच्या Python ॲप्लिकेशनमध्ये लोड केली आहेत.

## तुमच्या संगणकावर स्थानिक पातळीवर कसे चालवावे

Python उदाहरणे स्थानिक पातळीवर चालवण्यासाठी, [Python इन्स्टॉल करा](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) आणि तुमच्या धड्याच्या आवश्यकता तपासा. धडा 17 साठी Python 3.11+ आणि त्याची स्वतंत्र अवलंबित्वे आवश्यक आहेत; .NET पर्यायासाठी .NET 8 SDK किंवा त्यानंतरची आवृत्ती आवश्यक आहे.

त्यानंतर रेपो वापरण्यासाठी, तुम्हाला त्याची क्लोन प्रत तयार करावी लागेल:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

सर्व गोष्टी क्लोन करून तयार झाल्यावर, तुम्ही सुरुवात करू शकता!

## पर्यायी पायऱ्या

### Miniconda इन्स्टॉल करणे

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) इन्स्टॉल करण्यासाठीचा हलका इंस्टॉलर आहे [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python आणि काही पॅकेजेस.
Conda हे स्वतः एक पॅकेज व्यवस्थापक आहे, ज्यामुळे वेगवेगळे Python [**व्हर्च्युअल एन्व्हायर्नमेंट्स**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) आणि पॅकेजेस सेटअप करणे व त्यांमध्ये स्विच करणे सोपे होते. याचा उपयोग द्वारे उपलब्ध नसलेली पॅकेजेस इन्स्टॉल करण्यासाठीही होतो `pip`.

तुम्ही [MiniConda इन्स्टॉलेशन मार्गदर्शक](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) वापरून ते सेटअप करू शकता.

Miniconda इन्स्टॉल केल्यानंतर, तुम्हाला [रेपॉजिटरीची](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (आधी क्लोन प्रत तयार केली नसेल, तर ती तयार करावी लागेल)

यानंतर, तुम्हाला व्हर्च्युअल एन्व्हायर्नमेंट तयार करावे लागेल. Conda वापरून हे करण्यासाठी, नवीन एन्व्हायर्नमेंट फाइल तयार करा (_environment.yml_). तुम्ही Codespaces वापरत असल्यास, ही फाइल पुढील `.devcontainer` डिरेक्टरीमध्ये तयार करा `.devcontainer/environment.yml`.

खालील स्निपेट वापरून तुमची एन्व्हायर्नमेंट फाइल तयार करा:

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

Conda वापरताना त्रुटी येत असल्यास, टर्मिनलमध्ये पुढील कमांड वापरून तुम्ही Microsoft AI Libraries स्वतः इन्स्टॉल करू शकता.

```
conda install -c microsoft azure-ai-ml
```

एन्व्हायर्नमेंट फाइलमध्ये आपल्याला आवश्यक असलेली अवलंबित्वे नमूद केलेली असतात. `<environment-name>` हे तुमच्या Conda एन्व्हायर्नमेंटसाठी वापरू इच्छित असलेल्या नावाचा संदर्भ देते, आणि `<python-version>` तुम्हाला वापरायच्या Python आवृत्तीचा संदर्भ देते. धडा 17 साठी निवडा `3.11` किंवा त्यानंतरची आवृत्ती आणि फक्त या सर्वसाधारण एन्व्हायर्नमेंटवर अवलंबून न राहता, त्या धड्यातील स्वतंत्र आवश्यकता इन्स्टॉल करा.

हे झाल्यावर, कमांड लाइनमध्ये खालील कमांड चालवून तुम्ही तुमचे Conda एन्व्हायर्नमेंट तयार करू शकता/टर्मिनल

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

काही समस्या आल्यास [Conda एन्व्हायर्नमेंट्स मार्गदर्शक](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) पहा.

### Python सपोर्ट एक्स्टेंशनसह Visual Studio Code वापरणे

आम्ही [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) एडिटर वापरण्याची शिफारस करतो; या अभ्यासक्रमासाठी त्यामध्ये [Python सपोर्ट एक्स्टेंशन](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) इन्स्टॉल केलेले असावे. मात्र, ही केवळ शिफारस आहे; ती अनिवार्य आवश्यकता नाही

> **टीप**: अभ्यासक्रमाचे रेपॉजिटरी VS Code मध्ये उघडल्यास, तुम्हाला प्रोजेक्ट कंटेनरमध्ये सेटअप करण्याचा पर्याय मिळतो. याचे कारण अभ्यासक्रमाच्या रेपॉजिटरीमध्ये असलेली [विशेष `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) डिरेक्टरी आहे. याबद्दल पुढे अधिक माहिती दिली आहे.

> **टीप**: रेपॉजिटरीची क्लोन प्रत तयार करून ती VS Code मध्ये उघडल्यानंतर, Python सपोर्ट एक्स्टेंशन इन्स्टॉल करण्याची सूचना आपोआप दिसेल.

> **टीप**: VS Code ने रेपॉजिटरी कंटेनरमध्ये पुन्हा उघडण्याची सूचना दिल्यास, स्थानिकरीत्या इन्स्टॉल केलेली Python आवृत्ती वापरण्यासाठी ती नाकारा.

### ब्राउझरमध्ये Jupyter वापरणे

तुम्ही प्रोजेक्टवर काम करण्यासाठी [Jupyter एन्व्हायर्नमेंट](https://jupyter.org?WT.mc_id=academic-105485-koreyst) थेट तुमच्या ब्राउझरमध्येही वापरू शकता. क्लासिक Jupyter आणि [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) या दोन्हींचे ऑटोकंप्लीशन, कोड हायलाइटिंग इत्यादी वैशिष्ट्यांसह विकासाचे वातावरण छान आहे.

Jupyter स्थानिक पातळीवर सुरू करण्यासाठी, टर्मिनल उघडा/कमांड लाइनमध्ये अभ्यासक्रमाच्या डिरेक्टरीमध्ये जा आणि पुढील कमांड चालवा:

```bash
jupyter notebook
```

किंवा

```bash
jupyterhub
```

यामुळे Jupyter सुरू होईल आणि त्यात प्रवेश करण्यासाठीची URL कमांड लाइन विंडोमध्ये दिसेल.

URL वर गेल्यावर, तुम्हाला अभ्यासक्रमाची रूपरेषा दिसेल आणि कोणत्याही `*.ipynb` फाइलवर जाता येईल. उदाहरणार्थ, `08-building-search-applications/python/oai-solution.ipynb`.

### कंटेनरमध्ये चालवणे

तुमच्या संगणकावर किंवा Codespace मध्ये सर्व गोष्टी सेटअप करण्याऐवजी, दुसरा पर्याय म्हणजे [कंटेनर](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)वापरणे. अभ्यासक्रमाच्या रेपॉजिटरीमधील विशेष `.devcontainer` फोल्डरमुळे VS Code ला प्रोजेक्ट कंटेनरमध्ये सेटअप करता येतो. Codespaces च्या बाहेर हे करण्यासाठी Docker इन्स्टॉल करावे लागेल; आणि खरे सांगायचे तर, यात थोडे काम आहे. त्यामुळे कंटेनरचा अनुभव असलेल्यांनीच हा पर्याय वापरावा, अशी आमची शिफारस आहे.

GitHub Codespaces वापरताना तुमच्या API की सुरक्षित ठेवण्याचा एक उत्तम मार्ग म्हणजे Codespace Secrets वापरणे. याबद्दल अधिक जाणून घेण्यासाठी [Codespaces सिक्रेट्स व्यवस्थापन](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) मार्गदर्शकाचे पालन करा.


## धडे आणि तांत्रिक आवश्यकता

या अभ्यासक्रमात जनरेटिव्ह AI संकल्पना समजावणारे “Learn” धडे आणि प्रत्यक्ष कोड उदाहरणे असलेले “Build” धडे आहेत; शक्य असेल तिथे हे उदाहरणे **Python** आणि **TypeScript** या दोन्ही भाषांमध्ये दिली आहेत.

कोडिंगच्या धड्यांसाठी, आम्ही Microsoft Foundry मधील Azure OpenAI वापरतो. तुम्हाला Azure सबस्क्रिप्शन आणि API की लागेल. प्रवेश खुला आहे—अर्ज करण्याची गरज नाही—म्हणून तुम्ही [Microsoft Foundry संसाधन तयार करून मॉडेल डिप्लॉय करू शकता](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) आणि तुमचा एंडपॉइंट व की मिळवू शकता.

प्रत्येक कोडिंग धड्यात `README.md` फाइल देखील असते, ज्यामध्ये काहीही न चालवता तुम्ही कोड आणि आउटपुट पाहू शकता.

## पहिल्यांदा Azure OpenAI Service वापरणे

तुम्ही पहिल्यांदाच Azure OpenAI service वापरत असल्यास, कसे ते जाणून घेण्यासाठी कृपया या मार्गदर्शकाचे पालन करा [Azure OpenAI Service संसाधन तयार करून डिप्लॉय करा.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## पहिल्यांदा OpenAI API वापरणे

तुम्ही पहिल्यांदाच OpenAI API वापरत असल्यास, कसे करायचे यासाठी कृपया या मार्गदर्शकाचे पालन करा [इंटरफेस तयार करा आणि वापरा.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## इतर शिकणाऱ्यांना भेटा

आम्ही आमच्या अधिकृत [AI Community Discord सर्व्हरवर](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) इतर शिकणाऱ्यांना भेटण्यासाठी चॅनेल तयार केले आहेत. इतर समविचारी उद्योजक, निर्माते, विद्यार्थी आणि जनरेटिव्ह AI मधील कौशल्ये वाढवू इच्छिणाऱ्या कोणाशीही संपर्क साधण्याचा हा उत्तम मार्ग आहे.

[![Discord चॅनेलमध्ये सामील व्हा](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

शिकणाऱ्यांना मदत करण्यासाठी प्रोजेक्ट टीमही या Discord सर्व्हरवर असेल.

## योगदान द्या

हा अभ्यासक्रम मुक्त-स्रोत उपक्रम आहे. तुम्हाला सुधारण्यासारखे काही दिसल्यास किंवा समस्या आढळल्यास, कृपया [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) तयार करा किंवा [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

नोंदवा. प्रोजेक्ट टीम सर्व योगदानांचा मागोवा ठेवेल. मुक्त-स्रोत प्रकल्पांमध्ये योगदान देणे हा जनरेटिव्ह AI क्षेत्रात तुमचे करिअर घडवण्याचा एक उत्तम मार्ग आहे.

बहुतेक योगदानांसाठी तुम्हाला Contributor License Agreement शी सहमत व्हावे लागते (CLA) यामध्ये तुम्हाला तुमचे योगदान वापरण्याचे अधिकार आम्हाला देण्याचा अधिकार आहे आणि तुम्ही ते अधिकार आम्हाला देता, असे घोषित केले जाते. तपशीलांसाठी भेट द्या [CLA, Contributor License Agreement वेबसाइट](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

महत्त्वाचे: या रेपोमधील मजकूर अनुवादित करताना कृपया मशीन भाषांतर वापरू नका. आम्ही समुदायामार्फत अनुवादांची पडताळणी करू; म्हणून ज्या भाषांमध्ये तुम्ही प्रवीण आहात त्यांच्यासाठीच अनुवाद करण्यास स्वयंसेवक म्हणून पुढे या.

तुम्ही pull request सबमिट केल्यावर, तुम्हाला CLA द्यावा लागेल का हे CLA-bot आपोआप ठरवेल आणि PR वर योग्य माहिती दाखवेल (उदा., लेबल, टिप्पणी). बॉटने दिलेल्या सूचनांचे पालन करा. आमचा CLA वापरणाऱ्या सर्व रेपॉजिटरींसाठी तुम्हाला हे एकदाच करावे लागेल.

या प्रकल्पाने [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)स्वीकारले आहे. अधिक माहितीसाठी Code of Conduct FAQ वाचा किंवा [opencode ला ईमेल करा](mailto:opencode@microsoft.com) आणि तुमचे अतिरिक्त प्रश्न किंवा टिप्पण्या कळवा.

## चला, सुरुवात करूया

या अभ्यासक्रमासाठी आवश्यक पायऱ्या तुम्ही पूर्ण केल्या आहेत. आता सुरुवात करण्यासाठी, [जनरेटिव्ह AI आणि LLMs ची ओळख करून घेऊया.](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->