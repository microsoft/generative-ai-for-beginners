# स्थानिक सेटअप 🖥️

**तुम्हाला सर्व काही तुमच्या स्वतःच्या लॅपटॉपवर चालवायचे असल्यास हे मार्गदर्शक वापरा.**   
तुमच्याकडे दोन पर्याय आहेत: **(A) मूळ Python + virtual-env** किंवा **(B) Docker सह VS Code Dev Container**.  
तुम्हाला जो सोपा वाटेल तो पर्याय निवडा—दोन्हींचा शेवट समान धड्यांमध्ये होतो.

## 1. पूर्वतयारी

| साधन               | आवृत्ती / नोंदी                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) शिफारस केलेली; किमान Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) धडे 6–9 आणि 11 मधील TypeScript नमुन्यांसाठी |
| **Git**            | नवीनतम (Xcode सोबत येते / Windows साठी Git / Linux पॅकेज मॅनेजर)                   |
| **VS Code**        | पर्यायी, पण शिफारस केलेले <https://code.visualstudio.com>                             |
| **Docker Desktop** | *फक्त* पर्याय B साठी. मोफत इन्स्टॉलेशन: <https://docs.docker.com/desktop/>                |

> 💡 **सूचना** – टर्मिनलमध्ये साधने तपासा:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript नमुन्यांसाठी, तपासा `node --version` अवलंबित्वे इन्स्टॉल करण्यापूर्वी. प्रत्येक नमुना निर्देशिकेत, चालवा `npm ci`, `npm run build`, आणि `npm start`. समाविष्ट TypeScript 5 कंपाइलर तसाच ठेवा: नमुन्यांमध्ये `ts-node`वापरले आहे, ज्यासाठी TypeScript 7 मध्ये उपलब्ध नसलेला कंपाइलर API आवश्यक आहे.

Python 3.14 साठी Python प्रकल्पाकडून दोष-दुरुस्त्या आणि सुरक्षा-दुरुस्त्या दिल्या जातात. Python
3.12 आणि 3.13 साठी सुरक्षा-दुरुस्त्या उपलब्ध राहतील, परंतु नवीन वातावरणासाठी त्या
शिफारस केलेल्या सुरुवातीच्या आवृत्त्या नाहीत. निवडताना [Python आवृत्तीची स्थिती](https://devguide.python.org/versions/)
पहा.

नवीन Python आवृत्तीत प्रत्येक धड्यासाठी पॅकेजेस असतील असे गृहीत धरण्याऐवजी शिफारस केलेल्या आवृत्तीपासून सुरुवात करा.
विशेषतः, धडा 20 मध्ये वापरल्या जाणाऱ्या FAISS लायब्ररीसाठी तुमच्या Python आवृत्ती आणि ऑपरेटिंग सिस्टमसाठीची बिल्ड
आवश्यक आहे.

## 2. पर्याय A – मूळ Python (सर्वात जलद)

### पायरी 1 हा रेपो क्लोन करा

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### पायरी 2 व्हर्च्युअल एन्व्हायर्नमेंट तयार करा आणि सक्रिय करा

सुरुवातीला, चालवा `python --version` तुमचे टर्मिनल कोणता इंटरप्रिटर वापरते ते तपासण्यासाठी.
अस्तित्वात असलेले वातावरण अपग्रेड करत असल्यास, जुन्या वातावरणाची प्रत बनवण्याऐवजी
नवीन Python इन्स्टॉलेशनसह नवीन वातावरण तयार करा. व्हर्च्युअल एन्व्हायर्नमेंटमुळे
या अभ्यासक्रमातील पॅकेजेस इतर प्रकल्पांपासून वेगळी राहतात.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ प्रॉम्प्टची सुरुवात आता अशी असावी (.venv)—म्हणजे तुम्ही वातावरणात आहात.

### पायरी 3 अवलंबित्वे इन्स्टॉल करा

```bash
python -m pip install -r requirements.txt
python -m pip check
```

एखाद्या धड्याची स्वतःची `requirements.txt`असल्यास, त्या धड्यासाठी स्वतंत्र व्हर्च्युअल एन्व्हायर्नमेंट तयार करा
आणि त्याऐवजी ती फाइल इन्स्टॉल करा. त्यामुळे त्याच्या SDK आवृत्त्या एकत्र राहतात;
उदाहरणार्थ, धडा 17 मध्ये स्वतंत्रपणे निश्चित केलेला Agent Framework स्टॅक वापरला आहे.

विभाग 3 मधील [API की](#3-add-your-api-keys)

## 2. पर्याय B – VS Code Dev Container (Docker)

आम्ही हा रेपो आणि अभ्यासक्रम [डेव्हलपमेंट कंटेनरसह](https://containers.dev?WT.mc_id=academic-105485-koreyst) सेटअप केला आहे. यामुळे Universal इमेजमधील .NET, Node.js आणि Java साधने उपलब्ध राहतात आणि Python 3.14.11 निवडले जाते. कॉन्फिगरेशन येथे आहे `.devcontainer/devcontainer.json`. नोटबुक उघडताना, निवडा **Python (GenAI course)** कर्नल.

>**हा पर्याय का निवडावा?**
>Codespaces सारखेच वातावरण; अवलंबित्वांमध्ये विसंगती नाही.

### पायरी 0 अतिरिक्त गोष्टी इन्स्टॉल करा

Docker Desktop – खात्री करा की ```docker --version``` कार्यरत आहे.
VS Code Remote – Containers विस्तार (ID: ms-vscode-remote.remote-containers).

### पायरी 1 VS Code मध्ये रेपो उघडा

File ▸ Open Folder… → generative-ai-for-beginners

VS Code ला .devcontainer आढळते/ आणि एक सूचना दिसते.

### पायरी 2 कंटेनरमध्ये पुन्हा उघडा

“Reopen in Container” वर क्लिक करा. Python आणि अभ्यासक्रमातील पॅकेजेस इन्स्टॉल होत असताना पहिली बिल्ड पूर्ण होण्यासाठी काही मिनिटे लागू शकतात.
टर्मिनल प्रॉम्प्ट दिसल्यावर, तुम्ही कंटेनरमध्ये असता.

## 2. पर्याय C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) इन्स्टॉल करण्यासाठीचे हलके इन्स्टॉलर आहे [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python आणि काही पॅकेजेस.
Conda हे स्वतः एक पॅकेज मॅनेजर आहे; यामुळे वेगवेगळी Python [**व्हर्च्युअल एन्व्हायर्नमेंट्स**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) आणि पॅकेजेस सेटअप करणे व त्यांमध्ये स्विच करणे सोपे होते. याचा उपयोग द्वारे उपलब्ध नसलेली पॅकेजेस इन्स्टॉल करण्यासाठीही होतो `pip`.

### पायरी 0 Miniconda इन्स्टॉल करा

खालील [MiniConda इन्स्टॉलेशन मार्गदर्शक](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) अनुसरून ते सेटअप करा.

```bash
conda --version
```

### पायरी 1 व्हर्च्युअल एन्व्हायर्नमेंट तयार करा

रेपोच्या मूळ निर्देशिकेतून दिलेली `.devcontainer/environment.yml` फाइल वापरा.

### पायरी 2 तुमची एन्व्हायर्नमेंट फाइल तयार करा

ही फाइल Conda च्या `defaults`
चॅनेलमध्ये उपलब्ध असलेली नवीनतम Python 3.14 पॅच आवृत्ती निवडते. Conda पॅकेजेस Python.org वरील रिलीजनंतर उपलब्ध होऊ शकतात;
तुम्हाला लगेच अचूक Python 3.14.11 इंटरप्रिटर हवा असल्यास पर्याय A वापरा.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### पायरी 3 तुमचे Conda वातावरण तयार करा

खालील कमांड्स तुमच्या कमांड लाइन/टर्मिनलमध्ये

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

काही अडचणी आल्यास [Conda एन्व्हायर्नमेंट्स मार्गदर्शक](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) पहा.

## 2. पर्याय D – क्लासिक Jupyter / Jupyter Lab (तुमच्या ब्राउझरमध्ये)

> **हा पर्याय कोणासाठी आहे?**  
> क्लासिक Jupyter इंटरफेस आवडणाऱ्या किंवा VS Code शिवाय नोटबुक चालवू इच्छिणाऱ्या कोणासाठीही.  

### पायरी 1 Jupyter इन्स्टॉल असल्याची खात्री करा

Jupyter स्थानिक पातळीवर सुरू करण्यासाठी, टर्मिनल/कमांड लाइन उघडा, अभ्यासक्रमाच्या निर्देशिकेत जा आणि ही कमांड चालवा:

```bash
jupyter notebook
```

किंवा

```bash
jupyterhub
```

यामुळे Jupyter इंस्टन्स सुरू होईल आणि त्यात प्रवेश करण्यासाठीचा URL कमांड लाइन विंडोमध्ये दिसेल.

URL उघडल्यानंतर, तुम्हाला अभ्यासक्रमाची रूपरेषा दिसेल आणि कोणत्याही `*.ipynb` फाइलवर जाता येईल. उदाहरणार्थ, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. तुमच्या API की जोडा

कोणत्याही प्रकारचे ॲप्लिकेशन तयार करताना तुमच्या API की सुरक्षित ठेवणे महत्त्वाचे आहे. कोणत्याही API की थेट कोडमध्ये साठवू नयेत, अशी आमची शिफारस आहे. ही माहिती सार्वजनिक रेपॉझिटरीमध्ये कमिट केल्यास सुरक्षा समस्या उद्भवू शकतात आणि एखाद्या दुर्भावनापूर्ण व्यक्तीने वापरल्यास अनपेक्षित खर्चही होऊ शकतो.
Python साठी `.env` फाइल तयार करून त्यात तुमची Microsoft Foundry Models क्रेडेन्शियल्स जोडण्याची चरण-दर-चरण मार्गदर्शिका येथे आहे:

> **टीप:** या मार्गदर्शिकेत वापरले आहे [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [धडा 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) यात Python ची तीच किमान आवृत्ती आणि मॉडेल API कीऐवजी Microsoft Entra ID प्रमाणीकरण वापरले आहे; त्या धड्याच्या स्थानिक सेटअप सूचनांचे पालन करा. पूर्णपणे ऑफलाइन काम करायचे आहे? पहा [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **तुमच्या प्रकल्पाच्या निर्देशिकेत जा**: टर्मिनल किंवा कमांड प्रॉम्प्ट उघडा आणि जिथे `.env` फाइल तयार करायची आहे त्या तुमच्या प्रकल्पाच्या मूळ निर्देशिकेत जा.

   ```bash
   cd path/to/your/project
   ```

2. **तयार करा `.env` फाइल**: नवीन फाइल तयार करण्यासाठी तुमच्या आवडीचा टेक्स्ट एडिटर वापरा. फाइलचे नाव ठेवा `.env`. कमांड लाइन वापरत असल्यास, तुम्ही वापरू शकता `touch` (Unix-आधारित प्रणालींवर) किंवा `echo` (Windows वर):

   Unix-आधारित प्रणाली:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **संपादित करा `.env` फाइल**: उघडा `.env` फाइल टेक्स्ट एडिटरमध्ये (उदा., VS Code, Notepad++ किंवा इतर कोणताही एडिटर). फाइलमध्ये खालील ओळी जोडा आणि प्लेसहोल्डरच्या जागी तुमचा Microsoft Foundry प्रकल्पाचा एंडपॉइंट आणि API की भरा:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फाइल जतन करा**: बदल जतन करा आणि टेक्स्ट एडिटर बंद करा.

5. **इन्स्टॉल करा `python-dotenv`**: तुम्ही अद्याप इन्स्टॉल केले नसेल, तर `python-dotenv` फाइलमधील पर्यावरण चल तुमच्या Python ॲप्लिकेशनमध्ये लोड करण्यासाठी तुम्हाला पॅकेज इन्स्टॉल करावे लागेल. तुम्ही ते वापरून इन्स्टॉल करू शकता `.env` फाइलमधून तुमच्या Python ॲप्लिकेशनमध्ये पर्यावरण चल लोड करण्यासाठी `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **तुमच्या Python स्क्रिप्टमध्ये पर्यावरण चल लोड करा**: तुमच्या Python स्क्रिप्टमध्ये, वापरा `python-dotenv` फाइलमधील पर्यावरण चल लोड करण्यासाठी पॅकेज `.env` :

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

एवढेच! तुम्ही यशस्वीपणे तयार केली आहे `.env` फाइल; त्यात तुमची Microsoft Foundry Models क्रेडेन्शियल्स जोडली आहेत आणि ती तुमच्या Python ॲप्लिकेशनमध्ये लोड केली आहेत.

🔐 .env कधीही कमिट करू नका—ती आधीपासून .gitignore मध्ये आहे.
प्रोव्हायडरसाठीच्या संपूर्ण सूचना येथे आहेत [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. पुढे काय?

| मला…          | येथे जा…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| धडा 1 सुरू करा      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM प्रोव्हायडर सेटअप करा | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| इतर शिकणाऱ्यांना भेटा | [आमच्या Discord मध्ये सामील व्हा](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. समस्यानिवारण

| लक्षण                                   | उपाय                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python ला PATH मध्ये जोडा किंवा इन्स्टॉलेशननंतर टर्मिनल पुन्हा उघडा            |
| `pip` wheels बिल्ड करता येत नाहीत (Windows)       | `pip install --upgrade pip setuptools wheel` त्यानंतर पुन्हा प्रयत्न करा.        |
| `ModuleNotFoundError: dotenv`             | चालवा `pip install -r requirements.txt` (env इन्स्टॉल झाले नाही).   |
| Docker बिल्ड अयशस्वी होते *डिस्कमध्ये जागा शिल्लक नाही*        | Docker Desktop ▸ *सेटिंग्ज* ▸ *संसाधने* → डिस्कचा आकार वाढवा. |
| VS Code वारंवार पुन्हा उघडण्याची सूचना देते         | तुम्ही दोन्ही पर्याय सक्रिय केलेले असू शकतात; एक निवडा (venv **किंवा** कंटेनर)|
| OpenAI 401 / 429 त्रुटी                   | तपासा `OPENAI_API_KEY` मूल्य / विनंती दर मर्यादा.             |
| Conda ला विनंती केलेली Python आवृत्ती सापडत नाही    | निवडलेल्या चॅनेलमध्ये उपलब्ध असलेल्या आवृत्त्या तपासा किंवा Python.org वरील रिलीझसाठी पर्याय A वापरा. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->