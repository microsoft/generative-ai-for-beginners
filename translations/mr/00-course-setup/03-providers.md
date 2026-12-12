# LLM प्रदाता निवडणे आणि कॉन्फिगर करणे 🔑

असाइनमेंट्स **देखील** एक किंवा अधिक मोठ्या भाषा मॉडेल्ससह काम करण्यासाठी सेटअप करता येतात (LLM) OpenAI, Azure किंवा Hugging Face सारख्या समर्थित सेवा प्रदात्यामार्फत. हे प्रदाते _होस्ट केलेला एंडपॉइंट_ (API) योग्य क्रेडेन्शियल्ससह प्रोग्रामद्वारे वापरता येतो (API की किंवा टोकन)या कोर्समध्ये आपण या प्रदात्यांविषयी चर्चा करतो:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) मुख्य GPT मालिकेसह विविध मॉडेल्ससह.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) एंटरप्राइझसाठी सज्ज OpenAI मॉडेल्ससाठी
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft आणि इतरांचे मॉडेल्स; एंडपॉइंटने समर्थन केल्यास Microsoft Entra ID किंवा संसाधन API की प्रमाणीकरणासह
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) ओपन-सोर्स मॉडेल्स आणि इन्फरन्स सर्व्हरसाठी
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) किंवा [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) तुम्हाला क्लाउड सदस्यतेची गरज न ठेवता स्वतःच्या डिव्हाइसवर मॉडेल्स पूर्णपणे ऑफलाइन चालवायचे असल्यास

**या सरावांसाठी तुम्हाला स्वतःची खाती वापरावी लागतील**. असाइनमेंट्स ऐच्छिक आहेत, त्यामुळे तुमच्या आवडीनुसार तुम्ही यांपैकी एक, सर्व किंवा एकही प्रदाता सेटअप न करण्याचा पर्याय निवडू शकता. साइन अप करण्यासाठी काही मार्गदर्शन:

| साइन अप | किंमत | API की | प्लेग्राउंड | टिप्पण्या |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [किंमत](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [प्रोजेक्ट-आधारित](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [नो-कोड, वेब](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | अनेक मॉडेल्स उपलब्ध |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [किंमत](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK क्विकस्टार्ट](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [स्टुडिओ क्विकस्टार्ट](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [प्रवेशासाठी आधी अर्ज करणे आवश्यक](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [किंमत](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [प्रोजेक्ट सेटअप](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry प्लेग्राउंड](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure सदस्यता आवश्यक; मॉडेल/टूल शुल्क, चाचणीसाठी पात्रता आणि कोटा तपासा |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [किंमत](https://huggingface.co/pricing) | [प्रवेश टोकन्स](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat मध्ये मर्यादित मॉडेल्स आहेत](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | विनामूल्य (तुमच्या डिव्हाइसवर चालते) | आवश्यक नाही | [स्थानिक CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | पूर्णपणे ऑफलाइन, OpenAI-सुसंगत एंडपॉइंट |
| | | | | |

वेगवेगळ्या प्रदात्यांसह वापरण्यासाठी या रिपॉझिटरीचे _कॉन्फिगरेशन_ करण्यासाठी खालील सूचनांचे पालन करा. विशिष्ट प्रदात्याची आवश्यकता असलेल्या असाइनमेंट्सच्या फाइलनावात यांपैकी एक टॅग असेल:

- `aoai` - Azure OpenAI एंडपॉइंट आणि की आवश्यक
- `oai` - OpenAI एंडपॉइंट आणि की आवश्यक
- `hf` - Hugging Face टोकन आवश्यक
- `githubmodels` - जुन्या फाइलनावातील उपसर्ग; स्थलांतरित केलेल्या या नमुन्यांसाठी Microsoft Foundry Models एंडपॉइंट आणि की आवश्यक आहे

तुम्ही एक, कोणताही नाही किंवा सर्व प्रदाते कॉन्फिगर करू शकता. संबंधित असाइनमेंट्समध्ये क्रेडेन्शियल्स नसल्यास त्रुटी येईल.

## तयार करा `.env` फाइल

आम्ही असे गृहीत धरतो की तुम्ही वरील मार्गदर्शन आधीच वाचले आहे, संबंधित प्रदात्याकडे साइन अप केले आहे आणि आवश्यक प्रमाणीकरण क्रेडेन्शियल्स मिळवले आहेत (API_KEY किंवा टोकन)Azure OpenAI च्या बाबतीत, तुमच्याकडे Azure OpenAI Service ची वैध डिप्लॉयमेंटही आहे असे आम्ही गृहीत धरतो (एंडपॉइंट) ज्यावर चॅट पूर्णतेसाठी किमान एक GPT मॉडेल डिप्लॉय केलेले आहे.

पुढील टप्पा म्हणजे तुमचे **स्थानिक पर्यावरण व्हेरिएबल्स** पुढीलप्रमाणे कॉन्फिगर करणे:

1. रूट फोल्डरमध्ये `.env.copy` अशी सामग्री असलेली फाइल शोधा:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. ती फाइल `.env` येथे कॉपी करण्यासाठी खालील कमांड वापरा. ही फाइल _gitignore मध्ये समाविष्ट केलेली आहे_, जेणेकरून गुपिते सुरक्षित राहतील.

   ```bash
   cp .env.copy .env
   ```

3. मूल्ये भरा (उजव्या बाजूचे प्लेसहोल्डर्स बदलून `=`) पुढील विभागात वर्णन केल्याप्रमाणे भरा.

4. (पर्याय) तुम्ही GitHub Codespaces वापरत असल्यास, पर्यावरण व्हेरिएबल्स _Codespaces secrets_ म्हणून या रिपॉझिटरीशी जोडून सेव्ह करू शकता. असे केल्यास, तुम्हाला स्थानिक .env फाइल सेटअप करण्याची गरज नाही. **तथापि, लक्षात ठेवा की हा पर्याय फक्त GitHub Codespaces वापरत असल्यासच कार्य करतो.** त्याऐवजी Docker Desktop वापरत असल्यास .env फाइल सेटअप करावी लागेल.

## भरा `.env` फाइल

व्हेरिएबलची नावे काय दर्शवतात हे समजून घेण्यासाठी त्यांकडे पटकन पाहूया:

| व्हेरिएबल  | वर्णन  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | हा तुम्ही तुमच्या प्रोफाइलमध्ये सेटअप केलेला वापरकर्ता प्रवेश टोकन आहे |
| OPENAI_API_KEY | Azure नसलेल्या OpenAI एंडपॉइंट्ससाठी सेवा वापरण्याची ही अधिकृतता की आहे |
| AZURE_OPENAI_API_KEY | ही त्या सेवेच्या वापरासाठीची अधिकृतता की आहे |
| AZURE_OPENAI_ENDPOINT | हा Azure OpenAI संसाधनाचा डिप्लॉय केलेला एंडपॉइंट आहे |
| AZURE_OPENAI_DEPLOYMENT | हा _मजकूर निर्मिती_ मॉडेल डिप्लॉयमेंट एंडपॉइंट आहे |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | हा _मजकूर एम्बेडिंग्ज_ मॉडेल डिप्लॉयमेंट एंडपॉइंट आहे |
| AZURE_INFERENCE_ENDPOINT | हा तुमच्या Microsoft Foundry संसाधनाचा बेस एंडपॉइंट आहे (उदा. `https://<resource-name>.services.ai.azure.com`)Microsoft Foundry Models साठी वापरला जातो. नमुने त्यात `/openai/v1/` जोडतात |
| AZURE_INFERENCE_CREDENTIAL | ही तुमच्या Microsoft Foundry प्रोजेक्टची API की आहे |
| | |

टीप: शेवटची दोन Azure OpenAI व्हेरिएबल्स चॅट पूर्णतेसाठी डीफॉल्ट मॉडेल दर्शवतात (मजकूर निर्मिती) आणि वेक्टर शोध (एम्बेडिंग्ज) अनुक्रमे. ती सेट करण्याच्या सूचना संबंधित असाइनमेंट्समध्ये दिल्या जातील.

## Azure OpenAI कॉन्फिगर करा: पोर्टलमधून

> **टीप:** Azure OpenAI Service आता याचा भाग आहे [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). संसाधने आणि डिप्लॉयमेंट्स अजूनही Azure Portal मध्ये दिसतात, पण दैनंदिन मॉडेल व्यवस्थापन (डिप्लॉयमेंट्स, प्लेग्राउंड, मॉनिटरिंग) आता जुन्या स्वतंत्र "Azure OpenAI Studio" ऐवजी Foundry पोर्टलमध्ये केले जाते.

Azure OpenAI एंडपॉइंट आणि कीची मूल्ये [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) मध्ये मिळतील, त्यामुळे तिथून सुरुवात करूया.

1. जा [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. क्लिक करा **Keys and Endpoint** साइडबारमधील पर्यायावर (डावीकडील मेनूमधील).
1. क्लिक करा **Show Keys** - तुम्हाला पुढील गोष्टी दिसल्या पाहिजेत: KEY 1, KEY 2 आणि Endpoint.
1. यासाठी KEY 1 चे मूल्य वापरा AZURE_OPENAI_API_KEY
1. यासाठी Endpoint चे मूल्य वापरा AZURE_OPENAI_ENDPOINT

पुढे, डिप्लॉय केलेल्या विशिष्ट मॉडेल्सचे एंडपॉइंट्स मिळवायचे आहेत.

1. क्लिक करा **Model deployments** साइडबारमधील पर्यायावर (डाव्या मेनूमधील) Azure OpenAI संसाधनासाठी.
1. गंतव्य पृष्ठावर, क्लिक करा **Go to Microsoft Foundry portal** (किंवा **Manage Deployments**, तुमच्या संसाधनाच्या प्रकारानुसार)

यामुळे तुम्ही Microsoft Foundry पोर्टलवर जाल, जिथे खाली वर्णन केलेली इतर मूल्ये मिळतील.

## Azure OpenAI कॉन्फिगर करा: Microsoft Foundry पोर्टलमधून

1. येथे जा [Microsoft Foundry पोर्टल](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **तुमच्या संसाधनातून** वर वर्णन केल्याप्रमाणे.
1. क्लिक करा **Deployments** टॅबवर (डाव्या साइडबारमध्ये) सध्या डिप्लॉय केलेली मॉडेल्स पाहण्यासाठी.
1. तुमचे इच्छित मॉडेल डिप्लॉय केलेले नसल्यास, वापरा **Deploy model** ते येथून डिप्लॉय करण्यासाठी [मॉडेल कॅटलॉग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. तुम्हाला एक _मजकूर-निर्मिती_ मॉडेल लागेल - आम्ही याची शिफारस करतो: **gpt-5-mini**
1. तुम्हाला एक _मजकूर-एम्बेडिंग_ मॉडेल लागेल - आम्ही याची शिफारस करतो **text-embedding-3-small**

आता पर्यावरण व्हेरिएबल्समध्ये वापरलेले _डिप्लॉयमेंटचे नाव_ दर्शवण्यासाठी अद्ययावत करा. तुम्ही ते स्पष्टपणे बदलले नसल्यास, हे नाव सहसा मॉडेलच्या नावासारखेच असेल. उदाहरणार्थ, तुमच्याकडे असे असू शकते:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env फाइलचे काम झाल्यावर सेव्ह करायला विसरू नका**. आता तुम्ही फाइल बंद करून नोटबुक चालवण्याच्या सूचनांकडे परत जाऊ शकता.

## OpenAI कॉन्फिगर करा: प्रोफाइलमधून

तुमची OpenAI API की येथे मिळेल [OpenAI खाते](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). खाते नसल्यास, तुम्ही खाते तयार करून API की बनवू शकता. की मिळाल्यावर, तिचा वापर करून `OPENAI_API_KEY` व्हेरिएबल भरा `.env` फाइलमध्ये.

## Hugging Face कॉन्फिगर करा: प्रोफाइलमधून

तुमचे Hugging Face टोकन तुमच्या प्रोफाइलमधील [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)खाली मिळेल. हे सार्वजनिकरित्या पोस्ट किंवा शेअर करू नका. त्याऐवजी, या प्रोजेक्टच्या वापरासाठी नवीन टोकन तयार करा आणि ते कॉपी करून `.env` फाइलमधील `HUGGING_FACE_API_KEY` व्हेरिएबलमध्ये ठेवा. _टीप:_ तांत्रिकदृष्ट्या ही API की नाही, परंतु प्रमाणीकरणासाठी वापरली जाते; म्हणून एकरूपतेसाठी आम्ही तेच नामकरण ठेवले आहे.

## Microsoft Foundry Models कॉन्फिगर करा: पोर्टलमधून

> **टीप:** Microsoft Foundry Models अनेक प्रदात्यांच्या मॉडेल्सचा कॅटलॉग उपलब्ध करून देते. वापर विनामूल्य असेलच असे नाही: सदस्यता बिलिंग, मॉडेलची किंमत आणि कोटा तपासा. कोर्समधील विद्यमान नमुने संसाधनाच्या `/openai/v1/` एंडपॉइंटद्वारे मानक OpenAI SDK वापरतात.

1. जा [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) आणि तयार करा (किंवा उघडा) Foundry प्रोजेक्ट.
1. पहा [मॉडेल कॅटलॉग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) आणि एखादे मॉडेल डिप्लॉय करा, उदाहरणार्थ `gpt-5-mini`.
1. प्रोजेक्टच्या **Overview** पृष्ठावर, कॉपी करा **एंडपॉइंट** आणि **API की**.
1. कीचे मूल्य यासाठी वापरा `AZURE_INFERENCE_CREDENTIAL` आणि संसाधनाची बेस URL यासाठी वापरा `AZURE_INFERENCE_ENDPOINT` तुमच्या `.env` फाइलमध्ये - फक्त `https://<resource-name>.services.ai.azure.com`; कोणताही `/models` किंवा `/api/projects/...` प्रत्यय न जोडता. नमुने त्यात `/openai/v1/` जोडतात आणि `openai` SDK वापरतात, त्यामुळे तोच एंडपॉइंट OpenAI मॉडेल्ससाठी कार्य करतो (उदा. `gpt-5-mini`) आणि कॅटलॉगमधील इतर मॉडेल्ससाठीही (उदा. `Llama-3.3-70B-Instruct`).

### धडा 17: कीशिवाय एजंट सेटअप

[धडा 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) वापरतो **प्रोजेक्टचा
एंडपॉइंट**, वरील संसाधनाच्या बेस URL ऐवजी. यासाठी Python 3.12+ (किंवा .NET 8
SDK)मॉडेल डिप्लॉयमेंट आणि **Foundry User** भूमिकेसह Entra ओळख आवश्यक आहे
(पूर्वीचे नाव **Azure AI User**) येथे
योग्य स्कोप. संसाधन/डिप्लॉयमेंट तयार करण्यासाठी अतिरिक्त परवानग्या आवश्यक आहेत.
अनुसरण करा [Foundry संसाधन क्विकस्टार्ट](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

चालवा `az login`आणि सदस्यता निवडून धडा 17 ची
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) यामध्ये कॉपी करा `.env` त्या धड्याच्या डिरेक्टरीमध्ये:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

कोर्स-व्यापी पर्यावरणात Agent Framework जोडण्याऐवजी धड्यासाठी निश्चित केलेल्या आवश्यकतांची स्थापना करा.
उदाहरणे Python मध्ये `AzureCliCredential` आणि
`DefaultAzureCredential` चा वापर करतात. डिप्लॉय केलेल्या अॅप्लिकेशन्ससाठी, व्यवस्थापित
ओळख स्पष्टपणे कॉन्फिगर करा. मॉडेल API की किंवा GitHub क्रेडेन्शियलची आवश्यकता नाही.

## ऑफलाइन / स्थानिक प्रदाते

तुम्हाला क्लाउड सदस्यता अजिबात वापरायची नसेल, तर सुसंगत ओपन मॉडेल्स थेट स्वतःच्या डिव्हाइसवर चालवू शकता:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft चे डिव्हाइसवरील रनटाइम. हे सर्वोत्तम एक्झिक्युशन प्रदाता आपोआप निवडते (NPU, GPU किंवा CPU) आणि OpenAI-सुसंगत एंडपॉइंट उपलब्ध करते; त्यामुळे या कोर्समधील बहुतांश नमुना कोडमध्ये कमीत कमी बदल करून पुन्हा वापरता येतो. सुरुवात करण्यासाठी पहा [Foundry Local दस्तऐवजीकरण](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) किंवा याने इन्स्टॉल करा `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral आणि Gemma यांसारखी ओपन मॉडेल्स स्थानिकरित्या चालवण्यासाठीचा एक लोकप्रिय पर्याय.

पहा [धडा 19: SLMs वापरून बिल्ड करणे](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) दोन्ही पर्याय वापरण्याची प्रत्यक्ष उदाहरणे पाहण्यासाठी.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->