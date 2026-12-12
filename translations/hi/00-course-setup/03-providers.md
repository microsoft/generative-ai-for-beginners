# LLM प्रदाता चुनना और कॉन्फ़िगर करना 🔑

असाइनमेंट **भी** एक या अधिक बड़े भाषा मॉडल के साथ काम करने के लिए सेटअप किए जा सकते हैं (LLM) OpenAI, Azure या Hugging Face जैसे समर्थित सेवा प्रदाता के ज़रिए। ये एक _होस्ट किए गए एंडपॉइंट_ (API) मुहैया कराते हैं, जिसे हम सही क्रेडेंशियल के साथ प्रोग्राम के ज़रिए एक्सेस कर सकते हैं (API key या टोकन)। इस पाठ्यक्रम में, हम इन प्रदाताओं पर चर्चा करते हैं:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) जिसमें मुख्य GPT सीरीज़ समेत विविध मॉडल शामिल हैं।
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) एंटरप्राइज़ उपयोग की तैयारी पर केंद्रित OpenAI मॉडल के लिए
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft और अन्य के मॉडल के लिए; एंडपॉइंट के अनुसार Microsoft Entra ID या संसाधन API key प्रमाणीकरण के साथ
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) ओपन-सोर्स मॉडल और इन्फ़रेंस सर्वर के लिए
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) या [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) अगर आप क्लाउड सब्सक्रिप्शन के बिना, मॉडल को पूरी तरह ऑफ़लाइन अपने डिवाइस पर चलाना पसंद करते हैं

**इन अभ्यासों के लिए आपको अपने खातों का उपयोग करना होगा**. असाइनमेंट वैकल्पिक हैं, इसलिए अपनी रुचि के अनुसार आप इनमें से एक, सभी या किसी भी प्रदाता को सेटअप कर सकते हैं। साइन अप करने के लिए कुछ मार्गदर्शन:

| साइन अप | लागत | API key | प्लेग्राउंड | टिप्पणियाँ |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [मूल्य निर्धारण](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [प्रोजेक्ट-आधारित](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [बिना कोड, वेब](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | कई मॉडल उपलब्ध |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [मूल्य निर्धारण](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK क्विकस्टार्ट](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio क्विकस्टार्ट](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [पहले से एक्सेस के लिए आवेदन करना होगा](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [मूल्य निर्धारण](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [प्रोजेक्ट सेटअप](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry प्लेग्राउंड](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure सब्सक्रिप्शन ज़रूरी; मॉडल की जाँच करें/टूल शुल्क, परीक्षण पात्रता और कोटा |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [मूल्य निर्धारण](https://huggingface.co/pricing) | [एक्सेस टोकन](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat में सीमित मॉडल उपलब्ध हैं](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | मुफ़्त (आपके डिवाइस पर चलता है) | आवश्यक नहीं | [स्थानीय CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | पूरी तरह ऑफ़लाइन, OpenAI-संगत एंडपॉइंट |
| | | | | |

अलग-अलग प्रदाताओं के साथ उपयोग के लिए इस रिपॉज़िटरी को _कॉन्फ़िगर_ करने के लिए नीचे दिए गए निर्देशों का पालन करें। जिन असाइनमेंट के लिए किसी विशिष्ट प्रदाता की आवश्यकता होगी, उनके फ़ाइलनाम में इनमें से एक टैग होगा:

- `aoai` - Azure OpenAI एंडपॉइंट और key आवश्यक
- `oai` - OpenAI एंडपॉइंट और key आवश्यक
- `hf` - Hugging Face टोकन आवश्यक
- `githubmodels` - पुराना फ़ाइलनाम प्रीफ़िक्स; इन माइग्रेट किए गए नमूनों के लिए Microsoft Foundry Models एंडपॉइंट और key आवश्यक हैं

आप एक, कोई भी नहीं, या सभी प्रदाताओं को कॉन्फ़िगर कर सकते हैं। संबंधित असाइनमेंट में आवश्यक क्रेडेंशियल न होने पर त्रुटि आएगी।

## फ़ाइल बनाएँ `.env` फ़ाइल

हम मानते हैं कि आपने ऊपर दिया गया मार्गदर्शन पढ़ लिया है, संबंधित प्रदाता के साथ साइन अप कर लिया है और आवश्यक प्रमाणीकरण क्रेडेंशियल प्राप्त कर लिए हैं (API_KEY या टोकन)। Azure OpenAI के मामले में, हम मानते हैं कि आपके पास Azure OpenAI Service का एक मान्य डिप्लॉयमेंट भी है (एंडपॉइंट) जिसमें चैट पूरा करने के लिए कम-से-कम एक GPT मॉडल डिप्लॉय किया गया है।

अगला चरण आपके **स्थानीय एनवायरनमेंट वेरिएबल** को इस तरह कॉन्फ़िगर करना है:

1. रूट फ़ोल्डर में `.env.copy` नाम की फ़ाइल देखें, जिसकी सामग्री कुछ इस तरह होनी चाहिए:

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

2. उस फ़ाइल को `.env` में कॉपी करने के लिए नीचे दिया गया कमांड इस्तेमाल करें। यह फ़ाइल _gitignore में शामिल है_, जिससे सीक्रेट सुरक्षित रहते हैं।

   ```bash
   cp .env.copy .env
   ```

3. मान भरें (दाईं ओर के प्लेसहोल्डर बदलकर `=`) जैसा कि अगले सेक्शन में बताया गया है।

4. (विकल्प) अगर आप GitHub Codespaces का उपयोग करते हैं, तो आपके पास एनवायरनमेंट वेरिएबल को _Codespaces secrets_ के रूप में इस रिपॉज़िटरी से जोड़कर सहेजने का विकल्प है। ऐसी स्थिति में, आपको स्थानीय .env फ़ाइल सेटअप करने की आवश्यकता नहीं होगी। **हालाँकि, ध्यान दें कि यह विकल्प केवल GitHub Codespaces का उपयोग करने पर ही काम करता है.** अगर आप इसके बजाय Docker Desktop का उपयोग करते हैं, तो आपको .env फ़ाइल फिर भी सेटअप करनी होगी।

## भरें `.env` फ़ाइल

आइए, वेरिएबल के नामों पर एक नज़र डालें ताकि समझ सकें कि वे किसका प्रतिनिधित्व करते हैं:

| वेरिएबल  | विवरण  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | यह वह उपयोगकर्ता एक्सेस टोकन है जिसे आपने अपनी प्रोफ़ाइल में सेटअप किया है |
| OPENAI_API_KEY | यह गैर-Azure OpenAI एंडपॉइंट के लिए सेवा का उपयोग करने वाली प्रमाणीकरण key है |
| AZURE_OPENAI_API_KEY | यह उस सेवा का उपयोग करने वाली प्रमाणीकरण key है |
| AZURE_OPENAI_ENDPOINT | यह Azure OpenAI संसाधन का डिप्लॉय किया गया एंडपॉइंट है |
| AZURE_OPENAI_DEPLOYMENT | यह _टेक्स्ट जनरेशन_ मॉडल डिप्लॉयमेंट एंडपॉइंट है |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | यह _टेक्स्ट एम्बेडिंग_ मॉडल डिप्लॉयमेंट एंडपॉइंट है |
| AZURE_INFERENCE_ENDPOINT | यह आपके Microsoft Foundry संसाधन का बेस एंडपॉइंट है (उदाहरण के लिए `https://<resource-name>.services.ai.azure.com`), Microsoft Foundry Models के लिए उपयोग किया जाता है। नमूनों में इसके अंत में `/openai/v1/` जोड़ा जाता है |
| AZURE_INFERENCE_CREDENTIAL | यह आपके Microsoft Foundry प्रोजेक्ट की API key है |
| | |

ध्यान दें: Azure OpenAI के अंतिम दो वेरिएबल चैट पूरा करने के लिए डिफ़ॉल्ट मॉडल को दर्शाते हैं (टेक्स्ट जनरेशन) और वेक्टर खोज (एम्बेडिंग) क्रमशः। इन्हें सेट करने के निर्देश संबंधित असाइनमेंट में दिए जाएँगे।

## Azure OpenAI कॉन्फ़िगर करें: पोर्टल से

> **ध्यान दें:** Azure OpenAI Service अब इसका हिस्सा है [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)। संसाधन और डिप्लॉयमेंट अब भी Azure Portal में दिखाई देते हैं, लेकिन रोज़मर्रा का मॉडल प्रबंधन (डिप्लॉयमेंट, प्लेग्राउंड, मॉनिटरिंग) अब पुराने स्वतंत्र "Azure OpenAI Studio" के बजाय Foundry पोर्टल में होता है।

Azure OpenAI एंडपॉइंट और key के मान [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) में मिलेंगे, तो चलिए वहीं से शुरू करते हैं।

1. यहाँ जाएँ [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. क्लिक करें **Keys and Endpoint** साइडबार में मौजूद विकल्प पर (बाईं ओर के मेनू में).
1. क्लिक करें **Show Keys** — आपको ये दिखाई देने चाहिए: KEY 1, KEY 2 और Endpoint।
1. KEY 1 का मान यहाँ इस्तेमाल करें AZURE_OPENAI_API_KEY
1. Endpoint का मान यहाँ इस्तेमाल करें AZURE_OPENAI_ENDPOINT

अब, हमें डिप्लॉय किए गए विशिष्ट मॉडल के एंडपॉइंट चाहिए।

1. क्लिक करें **Model deployments** साइडबार में मौजूद विकल्प पर (बाईं ओर के मेनू में) Azure OpenAI संसाधन के लिए।
1. खुलने वाले पेज पर, क्लिक करें **Go to Microsoft Foundry portal** (या **Manage Deployments**, आपके संसाधन के प्रकार के अनुसार)

इससे आप Microsoft Foundry पोर्टल पर पहुँचेंगे, जहाँ नीचे बताए गए अन्य मान मिलेंगे।

## Azure OpenAI कॉन्फ़िगर करें: Microsoft Foundry पोर्टल से

1. यहाँ जाएँ [Microsoft Foundry पोर्टल](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **अपने संसाधन से** जैसा कि ऊपर बताया गया है।
1. क्लिक करें **Deployments** टैब पर (बाईं ओर के साइडबार में) मौजूदा डिप्लॉय किए गए मॉडल देखने के लिए।
1. अगर आपका मनचाहा मॉडल डिप्लॉय नहीं है, तो इस्तेमाल करें **Deploy model** इसे डिप्लॉय करने के लिए [मॉडल कैटलॉग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. आपको एक _टेक्स्ट जनरेशन_ मॉडल की आवश्यकता होगी — हम इसकी सलाह देते हैं: **gpt-5-mini**
1. आपको एक _टेक्स्ट एम्बेडिंग_ मॉडल की आवश्यकता होगी — हम इसकी सलाह देते हैं **text-embedding-3-small**

अब एनवायरनमेंट वेरिएबल को इस्तेमाल किए गए _डिप्लॉयमेंट नाम_ के अनुसार अपडेट करें। आमतौर पर यह मॉडल के नाम जैसा ही होगा, जब तक कि आपने इसे स्पष्ट रूप से न बदला हो। उदाहरण के लिए, आपके पास यह हो सकता है:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env फ़ाइल पूरी होने पर उसे सहेजना न भूलें**. अब आप फ़ाइल बंद करके नोटबुक चलाने के निर्देशों पर वापस जा सकते हैं।

## OpenAI कॉन्फ़िगर करें: प्रोफ़ाइल से

आपकी OpenAI API key यहाँ मिलेगी [OpenAI खाते](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)में। अगर आपके पास खाता नहीं है, तो साइन अप करके API key बना सकते हैं। key मिलने के बाद, आप इसे भरने के लिए इस्तेमाल कर सकते हैं `OPENAI_API_KEY` वेरिएबल में `.env` फ़ाइल।

## Hugging Face कॉन्फ़िगर करें: प्रोफ़ाइल से

आपका Hugging Face टोकन आपकी प्रोफ़ाइल में यहाँ मिलेगा [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)। इसे सार्वजनिक रूप से पोस्ट या साझा न करें। इसके बजाय, इस प्रोजेक्ट के उपयोग के लिए एक नया टोकन बनाएँ और उसे कॉपी करके यहाँ डालें `.env` फ़ाइल में `HUGGING_FACE_API_KEY` वेरिएबल के अंतर्गत। _ध्यान दें:_ तकनीकी रूप से यह API key नहीं है, लेकिन प्रमाणीकरण के लिए उपयोग किया जाता है; इसलिए एकरूपता के लिए हम वही नामकरण परंपरा बनाए रख रहे हैं।

## Microsoft Foundry Models कॉन्फ़िगर करें: पोर्टल से

> **ध्यान दें:** Microsoft Foundry Models में कई प्रदाताओं के मॉडल का कैटलॉग उपलब्ध है। इसका उपयोग ज़रूरी नहीं कि मुफ़्त हो: सब्सक्रिप्शन बिलिंग, मॉडल मूल्य और कोटा जाँचें। पाठ्यक्रम के मौजूदा नमूने संसाधन के `/openai/v1/` एंडपॉइंट के ज़रिए मानक OpenAI SDK का उपयोग करते हैं।

1. यहाँ जाएँ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) और बनाएँ (या खोलें) Foundry प्रोजेक्ट।
1. ब्राउज़ करें [मॉडल कैटलॉग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) और कोई मॉडल डिप्लॉय करें, उदाहरण के लिए `gpt-5-mini`.
1. प्रोजेक्ट के **Overview** पेज पर, कॉपी करें **एंडपॉइंट** और **API key**.
1. key का मान यहाँ इस्तेमाल करें `AZURE_INFERENCE_CREDENTIAL` और संसाधन का बेस URL यहाँ इस्तेमाल करें `AZURE_INFERENCE_ENDPOINT` अपनी `.env` फ़ाइल में — बस `https://<resource-name>.services.ai.azure.com`को शामिल न करें `/models` या `/api/projects/...` प्रत्यय। नमूने इसके अंत में `/openai/v1/` जोड़ते हैं और `openai` SDK का उपयोग करते हैं, इसलिए यही एंडपॉइंट OpenAI मॉडल के लिए काम करता है (उदाहरण के लिए `gpt-5-mini`) और कैटलॉग के अन्य मॉडल के लिए भी (उदाहरण के लिए `Llama-3.3-70B-Instruct`).

### पाठ 17: बिना key वाला एजेंट सेटअप

[पाठ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) इसका उपयोग करता है **प्रोजेक्ट
एंडपॉइंट**, ऊपर दिए गए संसाधन बेस URL के बजाय। इसके लिए Python 3.12+ (या .NET 8
SDK)मॉडल डिप्लॉयमेंट और ऐसी Entra पहचान आवश्यक है, जिसके पास **Foundry User** भूमिका हो
(जिसे पहले **Azure AI User**) कहा जाता था, और उचित
स्कोप पर। संसाधन/डिप्लॉयमेंट बनाने के लिए अतिरिक्त अनुमतियाँ आवश्यक हैं।
यहाँ दिए निर्देशों का पालन करें [Foundry संसाधन क्विकस्टार्ट](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

चलाएँ `az login`, अपना सब्सक्रिप्शन चुनें, फिर पाठ 17 की यह चीज़ कॉपी करें
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) यहाँ `.env` उस पाठ की डायरेक्टरी में:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

पाठ्यक्रम के पूरे एनवायरनमेंट में Agent Framework जोड़ने के बजाय, पाठ के लिए पिन की गई आवश्यकताएँ इंस्टॉल करें। उदाहरण
Python में `AzureCliCredential` और .NET में
`DefaultAzureCredential` का उपयोग करते हैं। डिप्लॉय किए गए एप्लिकेशन के लिए, managed
identity को स्पष्ट रूप से कॉन्फ़िगर करें। मॉडल API key या GitHub क्रेडेंशियल की आवश्यकता नहीं है।

## ऑफ़लाइन / स्थानीय प्रदाता

अगर आप क्लाउड सब्सक्रिप्शन का बिल्कुल भी उपयोग नहीं करना चाहते, तो आप अपने डिवाइस पर सीधे संगत ओपन मॉडल चला सकते हैं:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft का ऑन-डिवाइस रनटाइम। यह अपने आप सबसे उपयुक्त एक्ज़ीक्यूशन प्रदाता चुनता है (NPU, GPU या CPU) और OpenAI-संगत एंडपॉइंट उपलब्ध कराता है, इसलिए आप इस पाठ्यक्रम के अधिकांश नमूना कोड को मामूली बदलावों के साथ दोबारा इस्तेमाल कर सकते हैं। शुरू करने के लिए देखें [Foundry Local दस्तावेज़](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) या इसे इंस्टॉल करें `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral और Gemma जैसे ओपन मॉडल स्थानीय रूप से चलाने का एक लोकप्रिय विकल्प।

देखें [पाठ 19: SLM के साथ निर्माण](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) दोनों विकल्पों के व्यावहारिक उदाहरणों के लिए।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->