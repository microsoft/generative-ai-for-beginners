# LLM प्रदाता चुनना और कॉन्फ़िगर करना 🔑

असाइनमेंट **को** एक या अधिक लार्ज लैंग्वेज मॉडल (LLM) परिनियोजनों के साथ काम करने के लिए भी सेट किया जा सकता है, जो OpenAI, Azure या Hugging Face जैसे समर्थित सेवा प्रदाता के माध्यम से उपलब्ध हों। ये एक _होस्टेड एंडपॉइंट_ (API) प्रदान करते हैं, जिसे हम सही क्रेडेंशियल के साथ प्रोग्राम से एक्सेस कर सकते हैं (API कुंजी या टोकन)। इस पाठ्यक्रम में हम इन प्रदाताओं पर चर्चा करते हैं:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) जिसमें मुख्य GPT शृंखला सहित विविध मॉडल हैं।
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) एंटरप्राइज़ उपयोग की तैयारी पर केंद्रित OpenAI मॉडल के लिए
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft और अन्य के मॉडल के लिए, एंडपॉइंट द्वारा समर्थित Microsoft Entra ID या संसाधन API कुंजी प्रमाणीकरण के साथ
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) ओपन-सोर्स मॉडल और इन्फ़रेंस सर्वर के लिए
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) या [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) यदि आप मॉडल को अपने डिवाइस पर पूरी तरह ऑफ़लाइन चलाना चाहते हैं, बिना किसी क्लाउड सब्सक्रिप्शन के

**इन अभ्यासों के लिए आपको अपने खातों का उपयोग करना होगा**। असाइनमेंट वैकल्पिक हैं, इसलिए आप अपनी रुचि के अनुसार एक, सभी या किसी भी प्रदाता को सेट न करने का विकल्प चुन सकते हैं। साइन अप करने के लिए कुछ मार्गदर्शन:

| साइन अप | लागत | API कुंजी | प्लेस्टेशन | टिप्पणियाँ |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [मूल्य निर्धारण](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [प्रोजेक्ट-आधारित](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [नो-कोड, वेब](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | कई मॉडल उपलब्ध हैं |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [मूल्य निर्धारण](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK क्विकस्टार्ट](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio क्विकस्टार्ट](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [एक्सेस के लिए पहले आवेदन करना होगा](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [मूल्य निर्धारण](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [प्रोजेक्ट सेटअप](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure सब्सक्रिप्शन आवश्यक है; मॉडल/टूल शुल्क, ट्रायल पात्रता और कोटा जाँचें |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [मूल्य निर्धारण](https://huggingface.co/pricing) | [एक्सेस टोकन](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat में सीमित मॉडल हैं](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | निःशुल्क (आपके डिवाइस पर चलता है) | आवश्यक नहीं | [लोकल CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | पूरी तरह ऑफ़लाइन, OpenAI-संगत एंडपॉइंट |
| | | | | |

इस रिपॉजिटरी को अलग-अलग प्रदाताओं के साथ उपयोग के लिए _कॉन्फ़िगर_ करने हेतु नीचे दिए निर्देशों का पालन करें। जिन असाइनमेंट के लिए किसी खास प्रदाता की आवश्यकता होती है, उनके फ़ाइल नाम में इनमें से एक टैग होगा:

- `aoai` - Azure OpenAI एंडपॉइंट और कुंजी आवश्यक है
- `oai` - OpenAI एंडपॉइंट और कुंजी आवश्यक है
- `hf` - Hugging Face टोकन आवश्यक है
- `githubmodels` - पुराना फ़ाइल नाम प्रीफ़िक्स; इन माइग्रेट किए गए नमूनों के लिए Microsoft Foundry Models एंडपॉइंट और कुंजी आवश्यक है

आप एक, सभी या किसी भी प्रदाता को कॉन्फ़िगर न करने का विकल्प चुन सकते हैं। क्रेडेंशियल न मिलने पर संबंधित असाइनमेंट बस त्रुटि देंगे।

## एक `.env` फ़ाइल बनाएँ

हम मानते हैं कि आपने ऊपर दिया मार्गदर्शन पढ़ लिया है, संबंधित प्रदाता के साथ साइन अप कर लिया है और आवश्यक प्रमाणीकरण क्रेडेंशियल प्राप्त कर लिए हैं (API_KEY या टोकन)। Azure OpenAI के मामले में, हम यह भी मानते हैं कि आपके पास Azure OpenAI Service का एक वैध परिनियोजन है (एंडपॉइंट) जिसमें चैट कंप्लीशन के लिए कम से कम एक GPT मॉडल परिनियोजित है।

अगला कदम अपने **स्थानीय एनवायरनमेंट वेरिएबल** को इस प्रकार कॉन्फ़िगर करना है:

1. रूट फ़ोल्डर में एक `.env.copy` फ़ाइल खोजें, जिसकी सामग्री इस तरह होनी चाहिए:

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

2. नीचे दिए गए कमांड का उपयोग करके उस फ़ाइल को `.env` में कॉपी करें। यह फ़ाइल _gitignore में शामिल है_, जिससे गुप्त जानकारी सुरक्षित रहती है।

   ```bash
   cp .env.copy .env
   ```

3. मान भरें (इसके दाईं ओर के प्लेसहोल्डर बदलें: `=`) जैसा कि अगले अनुभाग में बताया गया है।

4. (विकल्प) यदि आप GitHub Codespaces का उपयोग करते हैं, तो आपके पास इस रिपॉजिटरी से जुड़े एनवायरनमेंट वेरिएबल को _Codespaces सीक्रेट_ के रूप में सहेजने का विकल्प है। उस स्थिति में आपको स्थानीय .env फ़ाइल सेट करने की आवश्यकता नहीं होगी। **हालाँकि, ध्यान दें कि यह विकल्प केवल GitHub Codespaces का उपयोग करने पर ही काम करता है।** यदि आप इसके बजाय Docker Desktop का उपयोग करते हैं, तो आपको फिर भी .env फ़ाइल सेट करनी होगी।

## इसमें मान भरें: `.env` फ़ाइल

आइए वेरिएबल के नामों पर एक नज़र डालें, ताकि समझ सकें कि वे क्या दर्शाते हैं:

| वेरिएबल  | विवरण  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | यह वह उपयोगकर्ता एक्सेस टोकन है जिसे आपने अपनी प्रोफ़ाइल में सेट किया है |
| OPENAI_API_KEY | यह गैर-Azure OpenAI एंडपॉइंट के लिए सेवा का उपयोग करने की प्राधिकरण कुंजी है |
| AZURE_OPENAI_API_KEY | यह उस सेवा का उपयोग करने की प्राधिकरण कुंजी है |
| AZURE_OPENAI_ENDPOINT | यह Azure OpenAI संसाधन के लिए परिनियोजित एंडपॉइंट है |
| AZURE_OPENAI_DEPLOYMENT | यह _टेक्स्ट जनरेशन_ मॉडल का परिनियोजन एंडपॉइंट है |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | यह _टेक्स्ट एम्बेडिंग_ मॉडल का परिनियोजन एंडपॉइंट है |
| AZURE_INFERENCE_ENDPOINT | यह आपके Microsoft Foundry संसाधन का बेस एंडपॉइंट है (उदाहरण के लिए `https://<resource-name>.services.ai.azure.com`), जिसका उपयोग Microsoft Foundry Models के लिए होता है। नमूने इसके अंत में `/openai/v1/` जोड़ते हैं |
| AZURE_INFERENCE_CREDENTIAL | यह आपके Microsoft Foundry प्रोजेक्ट की API कुंजी है |
| | |

नोट: अंतिम दो Azure OpenAI वेरिएबल क्रमशः चैट कंप्लीशन (टेक्स्ट जनरेशन) और वेक्टर सर्च (एम्बेडिंग) के लिए डिफ़ॉल्ट मॉडल दर्शाते हैं। इन्हें सेट करने के निर्देश संबंधित असाइनमेंट में दिए जाएँगे।

## Azure OpenAI कॉन्फ़िगर करें: पोर्टल से

> **नोट:** Azure OpenAI Service अब इसका हिस्सा है: [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)। संसाधन और परिनियोजन अब भी Azure Portal में दिखाई देते हैं, लेकिन रोज़मर्रा का मॉडल प्रबंधन (परिनियोजन, प्लेग्राउंड, मॉनिटरिंग) अब पुराने स्वतंत्र "Azure OpenAI Studio" के बजाय Foundry पोर्टल में होता है।

Azure OpenAI एंडपॉइंट और कुंजी के मान आपको यहाँ मिलेंगे: [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) इसलिए वहीं से शुरू करते हैं।

1. यहाँ जाएँ: [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. इस पर क्लिक करें: **Keys and Endpoint** साइडबार में विकल्प (बाईं ओर का मेनू).
1. क्लिक करें: **Show Keys** - आपको ये दिखाई देने चाहिए: KEY 1, KEY 2 और Endpoint।
1. AZURE के लिए KEY 1 का मान उपयोग करें_OPENAI_API_KEY
1. AZURE के लिए Endpoint का मान उपयोग करें_OPENAI_ENDPOINT

इसके बाद, हमें परिनियोजित किए गए विशिष्ट मॉडल के एंडपॉइंट चाहिए।

1. इस पर क्लिक करें: **Model deployments** साइडबार में विकल्प (बायाँ मेनू) Azure OpenAI संसाधन के लिए।
1. खुलने वाले पेज पर क्लिक करें: **Go to Microsoft Foundry portal** (या **Manage Deployments**, आपके संसाधन के प्रकार के आधार पर)

इससे आप Microsoft Foundry पोर्टल पर पहुँचेंगे, जहाँ नीचे बताए अनुसार बाकी मान मिलेंगे।

## Azure OpenAI कॉन्फ़िगर करें: Microsoft Foundry पोर्टल से

1. यहाँ जाएँ: [Microsoft Foundry पोर्टल](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **अपने संसाधन से** जैसा ऊपर बताया गया है।
1. इस पर क्लिक करें: **Deployments** टैब (साइडबार, बाईं ओर) ताकि अभी परिनियोजित मॉडल देख सकें।
1. यदि आपका वांछित मॉडल परिनियोजित नहीं है, तो इसका उपयोग करें: **Deploy model** इसे यहाँ से परिनियोजित करने के लिए: [मॉडल कैटलॉग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. आपको एक _टेक्स्ट-जनरेशन_ मॉडल चाहिए - हम इसकी सलाह देते हैं: **gpt-5-mini**
1. आपको एक _टेक्स्ट-एम्बेडिंग_ मॉडल चाहिए - हम इसकी सलाह देते हैं: **text-embedding-3-small**

अब एनवायरनमेंट वेरिएबल अपडेट करें ताकि वे उपयोग किया गया _परिनियोजन नाम_ दर्शाएँ। यह आम तौर पर मॉडल के नाम के समान होगा, जब तक आपने इसे स्पष्ट रूप से बदला न हो। उदाहरण के लिए, यह ऐसा हो सकता है:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**काम पूरा होने पर .env फ़ाइल सहेजना न भूलें**। अब आप फ़ाइल बंद करके नोटबुक चलाने के निर्देशों पर लौट सकते हैं।

## OpenAI कॉन्फ़िगर करें: प्रोफ़ाइल से

आपकी OpenAI API कुंजी आपके [OpenAI खाते](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)में मिल सकती है। यदि आपका खाता नहीं है, तो आप साइन अप करके API कुंजी बना सकते हैं। कुंजी मिलने पर आप इसका उपयोग `OPENAI_API_KEY` वेरिएबल का मान भरने के लिए कर सकते हैं, जो `.env` फ़ाइल में है।

## Hugging Face कॉन्फ़िगर करें: प्रोफ़ाइल से

आपका Hugging Face टोकन आपकी प्रोफ़ाइल में यहाँ मिल सकता है: [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)। इन्हें सार्वजनिक रूप से पोस्ट या साझा न करें। इसके बजाय, इस प्रोजेक्ट में उपयोग के लिए नया टोकन बनाएँ और उसे `.env` फ़ाइल में `HUGGING_FACE_API_KEY` वेरिएबल के अंतर्गत कॉपी करें। _नोट:_ तकनीकी रूप से यह API कुंजी नहीं है, लेकिन प्रमाणीकरण के लिए इसका उपयोग होता है, इसलिए निरंतरता के लिए हम यही नामकरण रख रहे हैं।

## Microsoft Foundry Models कॉन्फ़िगर करें: पोर्टल से

> **नोट:** Microsoft Foundry Models कई प्रदाताओं का मॉडल कैटलॉग प्रदान करता है। इसका उपयोग आवश्यक नहीं कि निःशुल्क हो: सब्सक्रिप्शन बिलिंग, मॉडल मूल्य और कोटा जाँचें। मौजूदा पाठ्यक्रम नमूने किसी संसाधन के `/openai/v1/` एंडपॉइंट के माध्यम से मानक OpenAI SDK का उपयोग करते हैं।

1. यहाँ जाएँ: [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) और एक Foundry प्रोजेक्ट बनाएँ (या खोलें) ।
1. यह ब्राउज़ करें: [मॉडल कैटलॉग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) और एक मॉडल परिनियोजित करें, उदाहरण के लिए `gpt-5-mini`.
1. प्रोजेक्ट के **Overview** पेज पर **एंडपॉइंट** और **API कुंजी कॉपी करें**.
1. कुंजी का मान इसके लिए उपयोग करें: `AZURE_INFERENCE_CREDENTIAL` और संसाधन का बेस URL इसके लिए: `AZURE_INFERENCE_ENDPOINT` अपनी `.env` फ़ाइल में - केवल `https://<resource-name>.services.ai.azure.com`, बिना किसी `/models` या `/api/projects/...` प्रत्यय के। नमूने इसके अंत में `/openai/v1/` जोड़ते हैं और `openai` SDK का उपयोग करते हैं, इसलिए वही एंडपॉइंट OpenAI मॉडल (उदाहरण के लिए `gpt-5-mini`) और अन्य कैटलॉग मॉडल के लिए काम करता है (उदाहरण के लिए `Llama-3.3-70B-Instruct`).

### पाठ 17: बिना कुंजी वाला एजेंट सेटअप

[पाठ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) में **प्रोजेक्ट
एंडपॉइंट**का उपयोग होता है, ऊपर दिए संसाधन बेस URL का नहीं। इसके लिए Python 3.11+ (या .NET 8
SDK), एक मॉडल परिनियोजन और ऐसी Entra पहचान आवश्यक है जिसे **Foundry User** भूमिका मिली हो
(पहले **Azure AI User**) कहा जाता था
उपयुक्त स्कोप पर। संसाधन/परिनियोजन बनाने के लिए अतिरिक्त अनुमतियाँ आवश्यक हैं।
इसका पालन करें: [Foundry संसाधन क्विकस्टार्ट](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

चलाएँ `az login`, अपना सब्सक्रिप्शन चुनें, फिर पाठ 17 की
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) को `.env` में उस पाठ की डायरेक्टरी में कॉपी करें:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

पाठ्यक्रम-व्यापी एनवायरनमेंट में Agent Framework जोड़ने के बजाय पाठ की पिन की गई निर्भरताएँ इंस्टॉल करें।
उदाहरण Python में `AzureCliCredential` और .NET में
`DefaultAzureCredential` का उपयोग करते हैं। परिनियोजित अनुप्रयोगों के लिए एक प्रबंधित
पहचान स्पष्ट रूप से कॉन्फ़िगर करें। किसी मॉडल API कुंजी या GitHub क्रेडेंशियल की आवश्यकता नहीं है।

## ऑफ़लाइन / स्थानीय प्रदाता

यदि आप क्लाउड सब्सक्रिप्शन बिल्कुल भी उपयोग नहीं करना चाहते, तो आप संगत ओपन मॉडल सीधे अपने डिवाइस पर चला सकते हैं:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft का ऑन-डिवाइस रनटाइम। यह अपने आप सर्वश्रेष्ठ निष्पादन प्रदाता चुनता है (NPU, GPU या CPU) और एक OpenAI-संगत एंडपॉइंट उपलब्ध कराता है, जिससे आप इस पाठ्यक्रम के अधिकांश नमूना कोड का न्यूनतम बदलावों के साथ पुनः उपयोग कर सकते हैं। शुरुआत के लिए देखें: [Foundry Local दस्तावेज़](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) या इससे इंस्टॉल करें: `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral और Gemma जैसे ओपन मॉडल स्थानीय रूप से चलाने का एक लोकप्रिय विकल्प।

देखें: [पाठ 19: SLM के साथ निर्माण](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) दोनों विकल्पों का उपयोग करने वाले व्यावहारिक उदाहरणों के लिए।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->