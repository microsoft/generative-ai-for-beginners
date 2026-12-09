# LLM प्रदाता निवडणे आणि कॉन्फिगर करणे 🔑

असाइनमेंट्स **कदाचित** एक किंवा अधिक मोठ्या भाषा मॉडेलच्या (LLM) डिप्लॉयमेंट्ससोबत काम करण्यासाठी OpenAI, Azure किंवा Hugging Face सारख्या समर्थित सेवा प्रदात्यामार्फत सेट करता येतील. हे प्रदाते _होस्ट केलेला एंडपॉइंट_ (API) देतात, ज्याला योग्य क्रेडेन्शियल्स वापरून प्रोग्रामद्वारे अॅक्सेस करता येते (API की किंवा टोकन). या अभ्यासक्रमात आपण या प्रदात्यांची चर्चा करतो:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) प्रमुख GPT मालिकेसह विविध मॉडेल्ससाठी.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) एंटरप्राइझ सज्जतेवर भर देणाऱ्या OpenAI मॉडेल्ससाठी
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft आणि इतरांच्या मॉडेल्ससाठी; एंडपॉइंटच्या समर्थनानुसार Microsoft Entra ID किंवा रिसोर्स API की प्रमाणीकरणासह
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) मुक्त-स्रोत मॉडेल्स आणि इनफरन्स सर्व्हरसाठी
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) किंवा [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) क्लाउड सदस्यत्वाशिवाय मॉडेल्स पूर्णपणे ऑफलाइन आपल्या स्वतःच्या डिव्हाइसवर चालवायची असल्यास

**या सरावांसाठी तुम्हाला स्वतःची खाती वापरावी लागतील**. असाइनमेंट्स ऐच्छिक आहेत, त्यामुळे तुमच्या आवडीनुसार तुम्ही एक, सर्व किंवा एकही प्रदाता सेट न करण्याचा पर्याय निवडू शकता. साइनअपसाठी काही मार्गदर्शन:

| साइनअप | खर्च | API की | प्लेग्राउंड | टिप्पण्या |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [किंमत](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [प्रकल्प-आधारित](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [नो-कोड, वेब](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | अनेक मॉडेल्स उपलब्ध |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [किंमत](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK क्विकस्टार्ट](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio क्विकस्टार्ट](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [अॅक्सेससाठी आधी अर्ज करणे आवश्यक](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [किंमत](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [प्रकल्प सेटअप](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry प्लेग्राउंड](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure सदस्यत्व आवश्यक; मॉडेल/टूल शुल्क, चाचणी पात्रता आणि कोटा तपासा |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [किंमत](https://huggingface.co/pricing) | [अॅक्सेस टोकन्स](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat मध्ये मर्यादित मॉडेल्स आहेत](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | मोफत (तुमच्या डिव्हाइसवर चालते) | आवश्यक नाही | [लोकल CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | पूर्णपणे ऑफलाइन, OpenAI-सुसंगत एंडपॉइंट |
| | | | | |

ही रिपॉझिटरी वेगवेगळ्या प्रदात्यांसोबत वापरण्यासाठी _कॉन्फिगर_ करण्याकरिता खालील सूचना पाळा. विशिष्ट प्रदाता आवश्यक असलेल्या असाइनमेंट्सच्या फाइल नावात यापैकी एक टॅग असेल:

- `aoai` - Azure OpenAI एंडपॉइंट आणि की आवश्यक
- `oai` - OpenAI एंडपॉइंट आणि की आवश्यक
- `hf` - Hugging Face टोकन आवश्यक
- `githubmodels` - जुना फाइलनाव उपसर्ग; या स्थलांतरित नमुन्यांना Microsoft Foundry Models एंडपॉइंट आणि की आवश्यक आहे

तुम्ही एक, एकही नाही किंवा सर्व प्रदाते कॉन्फिगर करू शकता. क्रेडेन्शियल्स नसल्यास संबंधित असाइनमेंट्समध्ये फक्त त्रुटी येतील.

## तयार करा: `.env` फाइल

तुम्ही वरील मार्गदर्शन आधीच वाचले आहे, संबंधित प्रदात्याकडे साइनअप केले आहे आणि आवश्यक प्रमाणीकरण क्रेडेन्शियल्स मिळवली आहेत असे आम्ही गृहीत धरतो (API_KEY किंवा टोकन). Azure OpenAI च्या बाबतीत, तुमच्याकडे Azure OpenAI Service ची वैध डिप्लॉयमेंटही आहे असे आम्ही गृहीत धरतो (एंडपॉइंट) ज्यावर चॅट कम्प्लीशनसाठी किमान एक GPT मॉडेल डिप्लॉय केलेले आहे.

पुढील पायरी म्हणजे तुमचे **लोकल एन्व्हायर्नमेंट व्हेरिएबल्स** खालीलप्रमाणे कॉन्फिगर करणे:

1. रूट फोल्डरमध्ये अशी `.env.copy` फाइल शोधा जिच्यात खालीलप्रमाणे मजकूर असावा:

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

2. खालील कमांड वापरून ती फाइल येथे कॉपी करा: `.env` . ही फाइल _gitignore मध्ये समाविष्ट आहे_, त्यामुळे गोपनीय माहिती सुरक्षित राहते.

   ```bash
   cp .env.copy .env
   ```

3. व्हॅल्यूज भरा (याच्या उजव्या बाजूचे प्लेसहोल्डर्स बदला: `=`) पुढील विभागात वर्णन केल्याप्रमाणे.

4. (पर्याय) तुम्ही GitHub Codespaces वापरत असल्यास, या रिपॉझिटरीशी संबंधित एन्व्हायर्नमेंट व्हेरिएबल्स _Codespaces secrets_ म्हणून सेव्ह करण्याचा पर्याय आहे. अशा वेळी तुम्हाला लोकल .env फाइल सेट करावी लागणार नाही. **मात्र, हा पर्याय फक्त GitHub Codespaces वापरल्यास कार्य करतो हे लक्षात घ्या.** त्याऐवजी Docker Desktop वापरत असल्यास तुम्हाला .env फाइल सेट करावीच लागेल.

## भरा: `.env` फाइल

व्हेरिएबल्सची नावे काय दर्शवतात हे समजून घेण्यासाठी त्यांच्यावर एक नजर टाकूया:

| व्हेरिएबल  | वर्णन  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | हे तुम्ही तुमच्या प्रोफाइलमध्ये सेट केलेले वापरकर्ता अॅक्सेस टोकन आहे |
| OPENAI_API_KEY | ही Azure व्यतिरिक्त OpenAI एंडपॉइंट्ससाठी सेवा वापरण्याची अधिकृतता की आहे |
| AZURE_OPENAI_API_KEY | ही ती सेवा वापरण्याची अधिकृतता की आहे |
| AZURE_OPENAI_ENDPOINT | हा Azure OpenAI रिसोर्सचा डिप्लॉय केलेला एंडपॉइंट आहे |
| AZURE_OPENAI_DEPLOYMENT | हा _टेक्स्ट जनरेशन_ मॉडेल डिप्लॉयमेंट एंडपॉइंट आहे |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | हा _टेक्स्ट एम्बेडिंग्ज_ मॉडेल डिप्लॉयमेंट एंडपॉइंट आहे |
| AZURE_INFERENCE_ENDPOINT | हा तुमच्या Microsoft Foundry रिसोर्सचा बेस एंडपॉइंट आहे (उदा. `https://<resource-name>.services.ai.azure.com`), जो Microsoft Foundry Models साठी वापरला जातो. नमुने त्याला `/openai/v1/` जोडतात |
| AZURE_INFERENCE_CREDENTIAL | ही तुमच्या Microsoft Foundry प्रकल्पाची API की आहे |
| | |

टीप: शेवटची दोन Azure OpenAI व्हेरिएबल्स अनुक्रमे चॅट कम्प्लीशनसाठीचे (टेक्स्ट जनरेशन) आणि व्हेक्टर सर्चसाठीचे (एम्बेडिंग्ज) डीफॉल्ट मॉडेल दर्शवतात. ती सेट करण्याच्या सूचना संबंधित असाइनमेंट्समध्ये दिल्या जातील.

## Azure OpenAI कॉन्फिगर करा: पोर्टलवरून

> **टीप:** Azure OpenAI Service आता [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)चा भाग आहे. रिसोर्सेस आणि डिप्लॉयमेंट्स अजूनही Azure Portal मध्ये दिसतात, पण दैनंदिन मॉडेल व्यवस्थापन (डिप्लॉयमेंट्स, प्लेग्राउंड, मॉनिटरिंग) आता जुन्या स्वतंत्र "Azure OpenAI Studio" ऐवजी Foundry पोर्टलमध्ये होते.

Azure OpenAI एंडपॉइंट आणि की व्हॅल्यूज [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) मध्ये सापडतील, त्यामुळे तिथून सुरुवात करूया.

1. येथे जा: [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. साइडबारमधील **Keys and Endpoint** पर्यायावर क्लिक करा (डावीकडील मेनू).
1. क्लिक करा: **Show Keys** - तुम्हाला पुढील गोष्टी दिसल्या पाहिजेत: KEY 1, KEY 2 आणि Endpoint.
1. यासाठी KEY 1 ची व्हॅल्यू वापरा: AZURE_OPENAI_API_KEY
1. यासाठी Endpoint ची व्हॅल्यू वापरा: AZURE_OPENAI_ENDPOINT

पुढे, आपण डिप्लॉय केलेल्या विशिष्ट मॉडेल्सचे एंडपॉइंट्स आवश्यक आहेत.

1. Azure OpenAI रिसोर्सच्या साइडबारमधील **Model deployments** पर्यायावर क्लिक करा (डावीकडील मेनू) .
1. उघडलेल्या पृष्ठावर क्लिक करा: **Go to Microsoft Foundry portal** (किंवा **Manage Deployments**, तुमच्या रिसोर्सच्या प्रकारानुसार)

यामुळे तुम्ही Microsoft Foundry पोर्टलवर जाल, जिथे खाली वर्णन केल्याप्रमाणे इतर व्हॅल्यूज मिळतील.

## Azure OpenAI कॉन्फिगर करा: Microsoft Foundry पोर्टलवरून

1. येथे जा: [Microsoft Foundry पोर्टल](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **तुमच्या रिसोर्समधून** वर वर्णन केल्याप्रमाणे.
1. सध्या डिप्लॉय केलेली मॉडेल्स पाहण्यासाठी **Deployments** टॅबवर क्लिक करा (साइडबार, डावीकडे) .
1. तुमचे इच्छित मॉडेल डिप्लॉय केलेले नसल्यास, **Deploy model** वापरून ते येथून डिप्लॉय करा: [मॉडेल कॅटलॉग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. तुम्हाला _टेक्स्ट-जनरेशन_ मॉडेल आवश्यक असेल - आम्ही हे सुचवतो: **gpt-5-mini**
1. तुम्हाला _टेक्स्ट-एम्बेडिंग_ मॉडेल आवश्यक असेल - आम्ही हे सुचवतो: **text-embedding-3-small**

आता वापरलेले _Deployment name_ दर्शवण्यासाठी एन्व्हायर्नमेंट व्हेरिएबल्स अपडेट करा. तुम्ही ते स्पष्टपणे बदलले नसल्यास ते साधारणपणे मॉडेलच्या नावासारखेच असेल. उदाहरणार्थ, तुमच्याकडे असे असू शकते:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**पूर्ण झाल्यावर .env फाइल सेव्ह करायला विसरू नका**. आता तुम्ही फाइलमधून बाहेर पडून नोटबुक चालवण्याच्या सूचनांकडे परत जाऊ शकता.

## OpenAI कॉन्फिगर करा: प्रोफाइलमधून

तुमची OpenAI API की तुमच्या [OpenAI खात्यात](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)सापडेल. खाते नसल्यास तुम्ही साइनअप करून API की तयार करू शकता. की मिळाल्यावर तुम्ही ती `OPENAI_API_KEY` व्हेरिएबल भरण्यासाठी वापरू शकता, जे या फाइलमध्ये आहे: `.env` .

## Hugging Face कॉन्फिगर करा: प्रोफाइलमधून

तुमचे Hugging Face टोकन तुमच्या प्रोफाइलमध्ये येथे सापडेल: [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). ते सार्वजनिकपणे पोस्ट किंवा शेअर करू नका. त्याऐवजी या प्रकल्पासाठी नवीन टोकन तयार करा आणि ते `.env` फाइलमधील `HUGGING_FACE_API_KEY` व्हेरिएबलमध्ये कॉपी करा. _टीप:_ तांत्रिकदृष्ट्या ही API की नाही, पण प्रमाणीकरणासाठी वापरली जाते, म्हणून सुसंगततेसाठी आपण तीच नामकरण पद्धत ठेवत आहोत.

## Microsoft Foundry Models कॉन्फिगर करा: पोर्टलवरून

> **टीप:** Microsoft Foundry Models अनेक प्रदात्यांचा मॉडेल कॅटलॉग देते. त्याचा वापर मोफत असेलच असे नाही: सदस्यत्वाचे बिलिंग, मॉडेलची किंमत आणि कोटा तपासा. सध्याचे अभ्यासक्रम नमुने रिसोर्सच्या या एंडपॉइंटद्वारे मानक OpenAI SDK वापरतात: `/openai/v1/` .

1. येथे जा: [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) आणि तयार करा (किंवा उघडा) एक Foundry प्रकल्प.
1. हा कॅटलॉग पाहा: [मॉडेल कॅटलॉग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) आणि एखादे मॉडेल डिप्लॉय करा, उदाहरणार्थ `gpt-5-mini`.
1. प्रकल्पाच्या **Overview** पृष्ठावर **एंडपॉइंट** आणि **API की कॉपी करा**.
1. कीची व्हॅल्यू यासाठी वापरा: `AZURE_INFERENCE_CREDENTIAL` आणि रिसोर्सचा बेस URL यासाठी वापरा: `AZURE_INFERENCE_ENDPOINT` तुमच्या `.env` फाइलमध्ये - फक्त `https://<resource-name>.services.ai.azure.com`, कोणताही `/models` किंवा `/api/projects/...` प्रत्यय न लावता. नमुने त्याला `/openai/v1/` जोडतात आणि `openai` SDK वापरतात, त्यामुळे हाच एंडपॉइंट OpenAI मॉडेल्ससाठी (उदा. `gpt-5-mini`) आणि इतर कॅटलॉग मॉडेल्ससाठी कार्य करतो (उदा. `Llama-3.3-70B-Instruct`).

### धडा 17: कीविरहित एजंट सेटअप

[धडा 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) मध्ये **प्रकल्प
एंडपॉइंट वापरला जातो**, वरील रिसोर्स बेस URL नाही. यासाठी Python 3.11+ (किंवा .NET 8
SDK), एक मॉडेल डिप्लॉयमेंट आणि योग्य व्याप्तीवर **Foundry User** भूमिका असलेली Entra ओळख आवश्यक आहे
(पूर्वी **Azure AI User**) .
रिसोर्स/डिप्लॉयमेंट तयार करण्यासाठी अतिरिक्त परवानग्या आवश्यक आहेत.
या मार्गदर्शकाचे अनुसरण करा: [Foundry रिसोर्स क्विकस्टार्ट](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

चालवा: `az login`, तुमचे सदस्यत्व निवडा, नंतर धडा 17 मधील
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) कॉपी करा येथे: `.env` त्या धड्याच्या डिरेक्टरीमध्ये:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Agent Framework संपूर्ण अभ्यासक्रमाच्या एन्व्हायर्नमेंटमध्ये जोडण्याऐवजी धड्याच्या निश्चित आवृत्तीच्या आवश्यकता इन्स्टॉल करा.
उदाहरणांमध्ये Python साठी `AzureCliCredential` आणि .NET साठी
`DefaultAzureCredential` वापरले आहे. डिप्लॉय केलेल्या अॅप्लिकेशन्ससाठी व्यवस्थापित
ओळख स्पष्टपणे कॉन्फिगर करा. मॉडेल API की किंवा GitHub क्रेडेन्शियल आवश्यक नाही.

## ऑफलाइन / लोकल प्रदाते

तुम्हाला क्लाउड सदस्यत्व अजिबात वापरायचे नसल्यास, तुम्ही सुसंगत खुली मॉडेल्स थेट तुमच्या स्वतःच्या डिव्हाइसवर चालवू शकता:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft चे ऑन-डिव्हाइस रनटाइम. ते आपोआप सर्वोत्तम एक्झिक्यूशन प्रदाता निवडते (NPU, GPU किंवा CPU) आणि OpenAI-सुसंगत एंडपॉइंट उपलब्ध करून देते, त्यामुळे या अभ्यासक्रमातील बहुतांश नमुना कोड तुम्ही कमीत कमी बदलांसह पुन्हा वापरू शकता. सुरुवात करण्यासाठी हे पाहा: [Foundry Local दस्तऐवजीकरण](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) किंवा याने इन्स्टॉल करा: `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral आणि Gemma सारखी खुली मॉडेल्स लोकली चालवण्यासाठी लोकप्रिय पर्याय.

पाहा: [धडा 19: SLM वापरून निर्मिती](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) दोन्ही पर्याय वापरणारी प्रत्यक्ष उदाहरणे पाहण्यासाठी.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->