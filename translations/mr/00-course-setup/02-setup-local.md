# स्थानिक सेटअप 🖥️

**तुम्हाला सर्व काही तुमच्या स्वतःच्या लॅपटॉपवर चालवायचे असल्यास हे मार्गदर्शक वापरा.**   
तुमच्याकडे दोन पर्याय आहेत: **(अ) नेटिव्ह Python + व्हर्च्युअल एन्व्हायर्नमेंट** किंवा **(ब) Docker सह VS Code Dev Container**.  
तुम्हाला जो सोपा वाटेल तो निवडा—दोन्ही पर्यायांतून तेच धडे शिकता येतात.

**स्थानिक कोड आणि स्थानिक इन्फरन्स वेगवेगळे आहेत.** खालील पर्यायांमुळे कोर्सची
साधने तुमच्या मशीनवर इन्स्टॉल होतील; क्लाउड उदाहरणांसाठी संबंधित सेवा-पुरवठादार आवश्यक असेल. डिव्हाइसवरच
इन्फरन्ससाठी नेटिव्ह एन्व्हायर्नमेंट वापरा आणि [Foundry Local निदान](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces ला तुमच्या लॅपटॉपच्या loopback पत्त्यापर्यंत पोहोचता येत नाही, आणि कंटेनरमधील
`localhost` हा पत्ता होस्ट मशीनऐवजी त्या कंटेनरकडे निर्देश करतो.

## १. पूर्वतयारी

| साधन               | आवृत्ती / टिपा                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) शिफारस केलेली; किमान Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) धडे ६–९ आणि ११ मधील TypeScript नमुन्यांसाठी |
| **Git**            | नवीनतम (Xcode सोबत येते / Windows साठी Git / Linux पॅकेज मॅनेजर)                   |
| **VS Code**        | पर्यायी, पण शिफारस केलेले <https://code.visualstudio.com>                             |
| **Docker Desktop** | *फक्त* पर्याय ब साठी. मोफत इन्स्टॉल: <https://docs.docker.com/desktop/>                |

> 💡 **टीप** – टर्मिनलमध्ये साधनांची पडताळणी करा:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript नमुन्यांसाठी, अवलंबित्वे इन्स्टॉल करण्यापूर्वी `node --version` तपासा. प्रत्येक नमुना डिरेक्टरीमध्ये ही कमांड चालवा `npm ci`, `npm run build`, आणि `npm start`. समाविष्ट केलेला TypeScript 5 कंपायलर वापरा: नमुन्यांमध्ये `ts-node`वापरले आहे, ज्यासाठी अशा कंपायलर API ची गरज आहे जी TypeScript 7 मध्ये उपलब्ध नाही.

Python 3.14 ला Python प्रकल्पाकडून दोष-दुरुस्त्या आणि सुरक्षा-दुरुस्त्या मिळतात. Python
3.12 आणि 3.13 साठी सुरक्षा-दुरुस्त्या सुरू राहतील, पण नवीन एन्व्हायर्नमेंट सुरू करण्यासाठी त्या शिफारस केलेल्या
निवडी नाहीत. इंटरप्रिटर निवडताना [Python आवृत्तीची स्थिती](https://devguide.python.org/versions/)
तपासा.

नवीन Python आवृत्तीमध्ये प्रत्येक धड्यासाठी पॅकेजेस उपलब्ध असतील असे गृहीत न धरता, शिफारस केलेल्या आवृत्तीपासून सुरुवात करा
विशेषतः, धडा २० मध्ये वापरल्या जाणाऱ्या FAISS लायब्ररीसाठी तुमच्या Python आवृत्ती आणि ऑपरेटिंग सिस्टमनुसार बिल्ड
आवश्यक आहे.

## २. पर्याय अ – नेटिव्ह Python (सर्वात जलद)

### पायरी १: हा रेपो क्लोन करा

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### पायरी २: व्हर्च्युअल एन्व्हायर्नमेंट तयार करून सक्रिय करा

सर्वप्रथम, चालवा `python --version` तुमचे टर्मिनल कोणता इंटरप्रिटर वापरते हे तपासण्यासाठी.
तुम्ही आधीचे एन्व्हायर्नमेंट अपग्रेड करत असल्यास, जुने एन्व्हायर्नमेंट कॉपी करण्याऐवजी नवीन
Python इन्स्टॉलेशन वापरून नवे एन्व्हायर्नमेंट तयार करा. व्हर्च्युअल एन्व्हायर्नमेंट
या कोर्सची पॅकेजेस इतर प्रकल्पांपासून वेगळी ठेवते.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ प्रॉम्प्ट आता याने सुरू झाला पाहिजे (.venv)—याचा अर्थ तुम्ही एन्व्हायर्नमेंटमध्ये आहात.

### पायरी ३: अवलंबित्वे इन्स्टॉल करा

```bash
python -m pip install -r requirements.txt
python -m pip check
```

एखाद्या धड्यासाठी स्वतंत्र `requirements.txt`असल्यास, त्या धड्यासाठी वेगळे व्हर्च्युअल एन्व्हायर्नमेंट तयार करा
आणि त्याऐवजी ती फाइल इन्स्टॉल करा. त्यामुळे त्या धड्याच्या SDK आवृत्त्या एकत्र राहतात;
उदाहरणार्थ, धडा १७ मध्ये स्वतंत्रपणे निश्चित केलेला Agent Framework स्टॅक वापरला आहे.

API कीज [यावरील विभाग ३ वर जा](#3-add-your-api-keys)

## २. पर्याय ब – VS Code Dev Container (Docker)

आम्ही हा रेपो आणि कोर्स [डेव्हलपमेंट कंटेनर](https://containers.dev?WT.mc_id=academic-105485-koreyst) वापरून सेट केला आहे. यामध्ये Universal इमेजची .NET, Node.js आणि Java साधने असतात आणि Python 3.14.11 निवडले जाते. कॉन्फिगरेशन येथे आहे `.devcontainer/devcontainer.json`. नोटबुक उघडताना, निवडा **Python (GenAI कोर्स)** कर्नल.

>**हा पर्याय का निवडावा?**
>Codespaces प्रमाणेच एन्व्हायर्नमेंट; अवलंबित्वांमध्ये बदल होत नाहीत.

### पायरी ०: अतिरिक्त गोष्टी इन्स्टॉल करा

Docker Desktop – याची खात्री करा की ```docker --version``` कार्यरत आहे.
VS Code Remote – Containers एक्स्टेंशन (ID: ms-vscode-remote.remote-containers).

### पायरी १: VS Code मध्ये रेपो उघडा

File ▸ Open Folder… → generative-ai-for-beginners

VS Code ला .devcontainer आढळते/ आणि एक सूचना दिसते.

### पायरी २: कंटेनरमध्ये पुन्हा उघडा

“Reopen in Container” वर क्लिक करा. पहिल्या बिल्डला Python आणि कोर्सची पॅकेजेस इन्स्टॉल होताना काही मिनिटे लागू शकतात.
टर्मिनल प्रॉम्प्ट दिसल्यावर, तुम्ही कंटेनरमध्ये असता.

## २. पर्याय क – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) इन्स्टॉल करण्यासाठी हलके इन्स्टॉलर आहे [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python आणि काही पॅकेजेस.
Conda स्वतः एक पॅकेज मॅनेजर आहे. यामुळे वेगवेगळी Python [**व्हर्च्युअल एन्व्हायर्नमेंट्स**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) आणि पॅकेजेस सेट अप करणे व त्यांमध्ये स्विच करणे सोपे होते. याद्वारे उपलब्ध नसलेली पॅकेजेस इन्स्टॉल करण्यासाठीही ते उपयुक्त आहे `pip`.

### पायरी ०: Miniconda इन्स्टॉल करा

सूचनांचे अनुसरण करा [MiniConda इन्स्टॉलेशन मार्गदर्शक](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) आणि सेटअप पूर्ण करा.

```bash
conda --version
```

### पायरी १: व्हर्च्युअल एन्व्हायर्नमेंट तयार करा

दिलेली `.devcontainer/environment.yml` फाइल रेपोच्या रूटमधून वापरा.

### पायरी २: तुमची एन्व्हायर्नमेंट फाइल भरा

ही फाइल Conda च्या `defaults`
चॅनेलमध्ये उपलब्ध असलेला नवीनतम Python 3.14 पॅच निवडते. Conda पॅकेजेस Python.org वरील रिलीजनंतर उपलब्ध होऊ शकतात; तुम्हाला लगेच अचूक Python 3.14.11 इंटरप्रिटर हवा असल्यास पर्याय अ
वापरा.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### पायरी ३: तुमचे Conda एन्व्हायर्नमेंट तयार करा

खालील कमांड तुमच्या/टर्मिनलमध्ये चालवा

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

काही समस्या आल्यास, [Conda एन्व्हायर्नमेंट मार्गदर्शक](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) पहा.

## २. पर्याय ड – पारंपरिक Jupyter / Jupyter Lab (तुमच्या ब्राउझरमध्ये)

> **हा पर्याय कोणासाठी आहे?**  
> पारंपरिक Jupyter इंटरफेस आवडणारे किंवा VS Code शिवाय नोटबुक चालवू इच्छिणारे कोणीही.  

### पायरी १: Jupyter इन्स्टॉल असल्याची खात्री करा

Jupyter स्थानिकपणे सुरू करण्यासाठी, टर्मिनल/कमांड लाइनवर जा, कोर्सच्या डिरेक्टरीमध्ये जा आणि ही कमांड चालवा:

```bash
jupyter notebook
```

किंवा

```bash
jupyterhub
```

यामुळे Jupyter सुरू होईल आणि त्यात प्रवेश करण्यासाठीचा URL कमांड लाइन विंडोमध्ये दिसेल.

URL उघडल्यानंतर, तुम्हाला कोर्सची रूपरेषा दिसेल आणि कोणत्याही `*.ipynb` फाइलवर जाता येईल. उदाहरणार्थ, `08-building-search-applications/python/oai-solution.ipynb`.

## ३. तुमच्या API कीज जोडा

कोणत्याही प्रकारचे अॅप्लिकेशन तयार करताना तुमच्या API कीज सुरक्षित ठेवणे महत्त्वाचे आहे. कोणत्याही API कीज थेट कोडमध्ये साठवू नका, अशी आमची शिफारस आहे. ही माहिती सार्वजनिक रेपोमध्ये कमिट केल्यास सुरक्षा समस्या उद्भवू शकतात; तसेच एखाद्या गैरवापरकर्त्याने ती वापरल्यास अनपेक्षित खर्चही होऊ शकतो.
Python साठी `.env` फाइल तयार करून Microsoft Foundry Models क्रेडेन्शियल्स जोडण्याची टप्प्याटप्प्याने मार्गदर्शिका येथे आहे:

> **टीप:** या विभागात की-आधारित [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) उदाहरणे कॉन्फिगर केली आहेत. तुमच्या रिसोर्समध्ये API कीज बंद असतील, तर केवळ कोर्ससाठी त्या सुरू करू नका: त्याऐवजी [की नसलेला धडा ०६ सेटअप](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) किंवा [धडा १७](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)वापरा. Foundry Local साठी क्लाउड की आवश्यक नाही, मात्र सुरुवातीला मॉडेल/रनटाइम डाउनलोड करण्यासाठी नेटवर्क कनेक्शन आवश्यक आहे आणि त्याच्या प्रिव्ह्यू समर्थनाची कालमर्यादा अजून निश्चित झालेली नाही.

1. **तुमच्या प्रकल्पाच्या डिरेक्टरीमध्ये जा**: टर्मिनल किंवा कमांड प्रॉम्प्ट उघडा आणि `.env` फाइल तयार करायची आहे त्या प्रकल्पाच्या रूट डिरेक्टरीमध्ये जा.

   ```bash
   cd path/to/your/project
   ```

2. **फाइल `.env` तयार करा**: तुमच्या पसंतीचा टेक्स्ट एडिटर वापरून नावाची नवीन फाइल तयार करा `.env`. कमांड लाइन वापरत असल्यास, तुम्ही `touch` (Unix-आधारित सिस्टिमवर) किंवा `echo` (Windows वर):

   Unix-आधारित सिस्टिम:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **फाइल `.env` संपादित करा**: फाइल `.env` टेक्स्ट एडिटरमध्ये उघडा (उदा., VS Code, Notepad++ किंवा इतर कोणताही एडिटर). फाइलमध्ये खालील ओळी जोडा आणि जागी तुमच्या Microsoft Foundry प्रकल्पाचा एंडपॉइंट आणि API की भरा:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फाइल सेव्ह करा**: बदल सेव्ह करा आणि टेक्स्ट एडिटर बंद करा.

5. **इन्स्टॉल करा `python-dotenv`**: तुम्ही आधीच इन्स्टॉल केले नसेल, तर `python-dotenv` पॅकेज इन्स्टॉल करावे लागेल. हे पॅकेज पर्यावरणातील व्हेरिएबल्स `.env` फाइलमधून तुमच्या Python अॅप्लिकेशनमध्ये लोड करते. हे पॅकेज तुम्ही याचा वापर करून इन्स्टॉल करू शकता `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **तुमच्या Python स्क्रिप्टमध्ये पर्यावरणातील व्हेरिएबल्स लोड करा**: तुमच्या Python स्क्रिप्टमध्ये, `python-dotenv` फाइलमधून पर्यावरणातील व्हेरिएबल्स लोड करण्यासाठी पॅकेज वापरा `.env` :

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

एवढेच! तुम्ही यशस्वीपणे `.env` फाइल तयार केली, Microsoft Foundry Models क्रेडेन्शियल्स जोडली आणि ती तुमच्या Python अॅप्लिकेशनमध्ये लोड केली.

🔐 .env कधीही कमिट करू नका—ती आधीपासूनच .gitignore मध्ये आहे.
सर्व सेवा-पुरवठादारांसाठीच्या संपूर्ण सूचना येथे आहेत [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## ४. पुढे काय?

| मला…          | येथे जा…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| धडा १ सुरू करा      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM सेवा-पुरवठादार सेट अप करा | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| इतर विद्यार्थ्यांना भेटा | [आमच्या Discord मध्ये सामील व्हा](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ५. समस्या निवारण

| लक्षण                                   | उपाय                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python ला PATH मध्ये जोडा किंवा इन्स्टॉलेशननंतर टर्मिनल पुन्हा उघडा            |
| `pip` wheels बिल्ड करता येत नाहीत (Windows)       | `pip install --upgrade pip setuptools wheel` आणि पुन्हा प्रयत्न करा.        |
| `ModuleNotFoundError: dotenv`             | चालवा `pip install -r requirements.txt` (env इन्स्टॉल झाले नव्हते).   |
| Docker बिल्ड अयशस्वी होते *डिस्कमध्ये जागा शिल्लक नाही*        | Docker Desktop ▸ *सेटिंग्ज* ▸ *संसाधने* → डिस्कचा आकार वाढवा. |
| VS Code पुन्हा उघडण्यास सांगत राहते         | तुम्ही दोन्ही पर्याय सक्रिय केलेले असू शकतात; एक निवडा (venv **किंवा** कंटेनर)|
| OpenAI 401 / 429 त्रुटी                   | तपासा `OPENAI_API_KEY` मूल्य / विनंतीच्या दरावरील मर्यादा.             |
| Conda ला विनंती केलेली Python आवृत्ती सापडत नाही    | निवडलेल्या चॅनेलमध्ये उपलब्ध असलेल्या आवृत्त्या तपासा किंवा Python.org वरील रिलीजसाठी पर्याय अ वापरा. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->