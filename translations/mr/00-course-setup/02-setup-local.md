# स्थानिक सेटअप 🖥️

**सर्व काही स्वतःच्या लॅपटॉपवर चालवायचे असल्यास हे मार्गदर्शक वापरा.**   
तुमच्याकडे दोन पर्याय आहेत: **(A) नेटिव्ह Python + virtual-env** किंवा **(B) Docker सह VS Code Dev Container**.  
जो पर्याय सोपा वाटेल तो निवडा—दोन्हींतून तेच धडे शिकता येतील.

## 1. पूर्वतयारी

| साधन               | आवृत्ती / टीपा                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (येथून मिळवा: <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) धडे 6-9 आणि 11 मधील TypeScript नमुन्यांसाठी |
| **Git**            | नवीनतम (Xcode सोबत येते / Git for Windows / Linux पॅकेज मॅनेजर)                   |
| **VS Code**        | पर्यायी, पण शिफारस केलेले <https://code.visualstudio.com>                             |
| **Docker Desktop** | *फक्त* पर्याय B साठी. मोफत इन्स्टॉल करा: <https://docs.docker.com/desktop/>                |

> 💡 **टीप** – टर्मिनलमध्ये साधने तपासा:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript नमुन्यांसाठी, dependencies इन्स्टॉल करण्यापूर्वी `node --version` तपासा. प्रत्येक नमुना डिरेक्टरीमध्ये `npm ci`, `npm run build`, आणि `npm start`चालवा. समाविष्ट TypeScript 5 कंपाइलर ठेवा: नमुने `ts-node`वापरतात, ज्यासाठी TypeScript 7 मध्ये उपलब्ध नसलेला कंपाइलर API आवश्यक आहे.

## 2. पर्याय A – नेटिव्ह Python (सर्वात जलद)

### पायरी 1 हे repo क्लोन करा

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### पायरी 2 व्हर्च्युअल एन्व्हायर्नमेंट तयार करून सक्रिय करा

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ प्रॉम्प्टची सुरुवात आता (.venv)ने व्हायला हवी—याचा अर्थ तुम्ही एन्व्हायर्नमेंटमध्ये आहात.

### पायरी 3 Dependencies इन्स्टॉल करा

```bash
pip install -r requirements.txt
```

थेट विभाग 3 मधील या विषयाकडे जा: [API की](#3-add-your-api-keys)

## 2. पर्याय B – VS Code Dev Container (Docker)

आम्ही हे repository आणि कोर्स एका [डेव्हलपमेंट कंटेनरसह](https://containers.dev?WT.mc_id=academic-105485-koreyst) सेट केले आहेत. त्यात Python3, .NET, Node.js आणि Java डेव्हलपमेंटला सपोर्ट करणारा Universal runtime आहे. संबंधित कॉन्फिगरेशन `devcontainer.json` फाइलमध्ये दिले आहे. ती या repository च्या रूटमधील `.devcontainer/` फोल्डरमध्ये आहे.

>**हा पर्याय का निवडावा?**
>Codespaces सारखेच एन्व्हायर्नमेंट; dependencies च्या आवृत्त्यांमध्ये फरक नाही.

### पायरी 0 अतिरिक्त साधने इन्स्टॉल करा

Docker Desktop – ```docker --version``` कार्यरत असल्याची खात्री करा.
VS Code Remote – Containers एक्स्टेंशन (ID: ms-vscode-remote.remote-containers).

### पायरी 1 VS Code मध्ये repo उघडा

File ▸ Open Folder… → generative-ai-for-beginners

VS Code ला .devcontainer आढळते/ आणि प्रॉम्प्ट दाखवला जातो.

### पायरी 2 कंटेनरमध्ये पुन्हा उघडा

“Reopen in Container” वर क्लिक करा. Docker इमेज तयार करते (पहिल्यांदा अंदाजे 3 मिनिटे).
टर्मिनल प्रॉम्प्ट दिसल्यावर तुम्ही कंटेनरमध्ये असता.

## 2. पर्याय C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) हे [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python तसेच काही पॅकेजेस इन्स्टॉल करण्यासाठीचे हलके इंस्टॉलर आहे.
Conda हे स्वतः एक पॅकेज मॅनेजर आहे, जे वेगवेगळे Python [**व्हर्च्युअल एन्व्हायर्नमेंट्स**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) आणि पॅकेजेस सेट करणे व त्यांमध्ये बदल करणे सोपे करते. याचा वापर अशा पॅकेजेस इन्स्टॉल करण्यासाठीही होतो जी यामार्फत उपलब्ध नाहीत: `pip`.

### पायरी 0 Miniconda इन्स्टॉल करा

ते सेट करण्यासाठी [MiniConda इन्स्टॉलेशन मार्गदर्शकाचे](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) अनुसरण करा.

```bash
conda --version
```

### पायरी 1 व्हर्च्युअल एन्व्हायर्नमेंट तयार करा

नवीन एन्व्हायर्नमेंट फाइल तयार करा (*environment.yml*). तुम्ही Codespaces वापरून हे करत असल्यास, ती `.devcontainer` डिरेक्टरीमध्ये तयार करा, म्हणजे `.devcontainer/environment.yml`.

### पायरी 2 एन्व्हायर्नमेंट फाइलमध्ये मजकूर भरा

खालील स्निपेट तुमच्या या फाइलमध्ये जोडा:  `environment.yml`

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

### पायरी 3 तुमचे Conda एन्व्हायर्नमेंट तयार करा

खालील कमांड तुमच्या कमांड लाइन/टर्मिनलमध्ये चालवा

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

काही समस्या आल्यास [Conda एन्व्हायर्नमेंट्स मार्गदर्शक](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) पाहा.

## 2 पर्याय D – क्लासिक Jupyter / Jupyter Lab (तुमच्या ब्राउझरमध्ये)

> **हा कोणासाठी आहे?**  
> ज्यांना क्लासिक Jupyter इंटरफेस आवडतो किंवा VS Code शिवाय नोटबुक चालवायचे आहेत, अशा सर्वांसाठी.  

### पायरी 1 Jupyter इन्स्टॉल असल्याची खात्री करा

Jupyter स्थानिक पातळीवर सुरू करण्यासाठी टर्मिनल/कमांड लाइन उघडा, कोर्सच्या डिरेक्टरीमध्ये जा आणि हे चालवा:

```bash
jupyter notebook
```

किंवा

```bash
jupyterhub
```

यामुळे Jupyter इन्स्टन्स सुरू होईल आणि त्यात प्रवेश करण्यासाठीची URL कमांड लाइन विंडोमध्ये दिसेल.

URL उघडल्यानंतर तुम्हाला कोर्सची रूपरेषा दिसेल आणि कोणत्याही `*.ipynb` फाइलकडे जाता येईल. उदाहरणार्थ, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. तुमच्या API की जोडा

कोणत्याही प्रकारचे अॅप्लिकेशन तयार करताना API की सुरक्षित ठेवणे महत्त्वाचे आहे. कोणत्याही API की थेट कोडमध्ये साठवू नयेत, अशी आमची शिफारस आहे. त्या तपशीलांचे सार्वजनिक repository मध्ये कमिट केल्यास सुरक्षा समस्या उद्भवू शकतात आणि दुर्भावनापूर्ण व्यक्तीने त्यांचा वापर केल्यास अवांछित खर्चही होऊ शकतो.
Python साठी `.env` फाइल तयार करून त्यात तुमची Microsoft Foundry Models क्रेडेन्शियल्स जोडण्याचे चरणवार मार्गदर्शन येथे दिले आहे:

> **टीप:** हे मार्गदर्शक वापरते [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [धडा 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) साठी Python 3.11+ आवश्यक आहे आणि त्यात मॉडेल API की ऐवजी Microsoft Entra ID प्रमाणीकरण वापरले जाते; त्या धड्यातील सेटअप सूचनांचे अनुसरण करा. पूर्णपणे ऑफलाइन काम करायचे आहे? पाहा [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **तुमच्या प्रोजेक्ट डिरेक्टरीमध्ये जा**: तुमचे टर्मिनल किंवा कमांड प्रॉम्प्ट उघडा आणि जिथे तुम्हाला `.env` फाइल तयार करायची आहे त्या प्रोजेक्टच्या रूट डिरेक्टरीमध्ये जा.

   ```bash
   cd path/to/your/project
   ```

2. **तयार करा: `.env` फाइल**: तुमच्या पसंतीच्या टेक्स्ट एडिटरचा वापर करून या नावाची नवीन फाइल तयार करा: `.env`. तुम्ही कमांड लाइन वापरत असल्यास, `touch` (Unix-आधारित प्रणालींवर) किंवा `echo` (Windows वर):

   Unix-आधारित प्रणाली:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **संपादित करा: `.env` फाइल**: ही फाइल उघडा: `.env` टेक्स्ट एडिटरमध्ये (उदा., VS Code, Notepad++ किंवा इतर कोणताही एडिटर). खालील ओळी फाइलमध्ये जोडा आणि प्लेसहोल्डरच्या जागी तुमचा प्रत्यक्ष Microsoft Foundry प्रोजेक्ट एंडपॉइंट आणि API की घाला:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फाइल सेव्ह करा**: बदल सेव्ह करा आणि टेक्स्ट एडिटर बंद करा.

5. **इन्स्टॉल करा: `python-dotenv`**: अजून इन्स्टॉल केले नसल्यास, तुम्हाला `python-dotenv` पॅकेज इन्स्टॉल करावे लागेल, जेणेकरून `.env` फाइलमधील एन्व्हायर्नमेंट व्हेरिएबल्स तुमच्या Python अॅप्लिकेशनमध्ये लोड करता येतील. ते इन्स्टॉल करण्यासाठी हे वापरू शकता: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **तुमच्या Python स्क्रिप्टमध्ये एन्व्हायर्नमेंट व्हेरिएबल्स लोड करा**: तुमच्या Python स्क्रिप्टमध्ये `python-dotenv` पॅकेज वापरून `.env` फाइलमधील एन्व्हायर्नमेंट व्हेरिएबल्स लोड करा:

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

झाले! तुम्ही यशस्वीरीत्या `.env` फाइल तयार केली, त्यात तुमची Microsoft Foundry Models क्रेडेन्शियल्स जोडली आणि ती तुमच्या Python अॅप्लिकेशनमध्ये लोड केली.

🔐 .env कधीही कमिट करू नका—ती आधीच .gitignore मध्ये आहे.
प्रोव्हायडरसाठीच्या संपूर्ण सूचना येथे आहेत: [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. पुढे काय?

| मला हे करायचे आहे…          | येथे जा…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| धडा 1 सुरू करा      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM प्रोव्हायडर सेट करा | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| इतर शिकणाऱ्यांना भेटा | [आमच्या Discord मध्ये सामील व्हा](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. समस्यानिवारण

| लक्षण                                   | उपाय                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python ला PATH मध्ये जोडा किंवा इन्स्टॉलेशननंतर टर्मिनल पुन्हा उघडा            |
| `pip` wheels बिल्ड करता येत नाहीत (Windows)       | `pip install --upgrade pip setuptools wheel` नंतर पुन्हा प्रयत्न करा.        |
| `ModuleNotFoundError: dotenv`             | हे चालवा: `pip install -r requirements.txt` (एन्व्हायर्नमेंट इन्स्टॉल केलेले नव्हते).   |
| Docker बिल्ड अयशस्वी होते *जागा शिल्लक नाही*        | Docker Desktop ▸ *Settings* ▸ *Resources* → डिस्कचा आकार वाढवा. |
| VS Code वारंवार पुन्हा उघडण्याचा प्रॉम्प्ट दाखवतो         | दोन्ही पर्याय सक्रिय असू शकतात; एक निवडा (venv **किंवा** कंटेनर)|
| OpenAI 401 / 429 त्रुटी                   | तपासा: `OPENAI_API_KEY` मूल्य / रिक्वेस्ट दर मर्यादा.             |
| Conda वापरताना त्रुटी                        | Microsoft AI लायब्ररी इन्स्टॉल करण्यासाठी हे वापरा: `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->