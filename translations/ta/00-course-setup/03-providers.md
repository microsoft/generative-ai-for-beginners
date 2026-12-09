# LLM வழங்குநரைத் தேர்ந்தெடுத்து அமைத்தல் 🔑

பணிகள் **இருக்கலாம்** ஒன்று அல்லது அதற்கு மேற்பட்ட பெரிய மொழி மாதிரி (LLM) பயன்படுத்த ஆதரிக்கப்படும் OpenAI, Azure அல்லது Hugging Face போன்ற சேவை வழங்குநர் மூலம் அமைக்கலாம். இவை _ஹோஸ்ட் செய்யப்பட்ட முனைப்புள்ளியை_ (API) சரியான நற்சான்றுகளுடன் நிரல்முறையாக அணுகலாம் (API விசை அல்லது டோக்கன்)இந்தப் பாடத்திட்டத்தில், பின்வரும் வழங்குநர்களைப் பற்றி விவாதிக்கிறோம்:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) முக்கிய GPT தொடர் உட்பட பல்வேறு மாதிரிகளுடன்.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) நிறுவனத் தேவைகளுக்கு ஏற்ற OpenAI மாதிரிகளுக்கு
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft மற்றும் பிறவற்றின் மாதிரிகளுக்கு; முனைப்புள்ளி ஆதரிப்பதைப் பொறுத்து Microsoft Entra ID அல்லது வள API விசை அங்கீகாரத்துடன்
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) திறந்த மூல மாதிரிகள் மற்றும் அனுமானச் சேவையகத்திற்கு
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) அல்லது [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) மேகச் சந்தா தேவையின்றி, மாதிரிகளை முழுமையாக இணையமில்லாமல் உங்கள் சொந்தச் சாதனத்தில் இயக்க விரும்பினால்

**இந்தப் பயிற்சிகளுக்கு உங்கள் சொந்தக் கணக்குகளைப் பயன்படுத்த வேண்டும்**. பணிகள் விருப்பத்தேர்வானவை. எனவே உங்கள் விருப்பத்திற்கேற்ப வழங்குநர்களில் ஒன்றை, அனைத்தையும் அல்லது எதையும் அமைக்காமல் தேர்வு செய்யலாம். பதிவுசெய்வதற்கான சில வழிகாட்டுதல்கள்:

| பதிவுசெய்தல் | செலவு | API விசை | விளையாட்டரங்கு | குறிப்புகள் |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [விலை நிர்ணயம்](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [திட்ட அடிப்படையிலானது](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [குறியீடு தேவையில்லை, இணையம்](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | பல மாதிரிகள் கிடைக்கின்றன |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [விலை நிர்ணயம்](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK விரைவு தொடக்கம்](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio விரைவு தொடக்கம்](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [அணுகலுக்கு முன்கூட்டியே விண்ணப்பிக்க வேண்டும்](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [விலை நிர்ணயம்](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [திட்ட அமைப்பு](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry விளையாட்டரங்கு](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure சந்தா தேவை; மாதிரிக் கருவிக்கான/கட்டணங்கள், சோதனைத் தகுதி மற்றும் ஒதுக்கீடுகளைச் சரிபார்க்கவும் |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [விலை நிர்ணயம்](https://huggingface.co/pricing) | [அணுகல் டோக்கன்கள்](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat-இல் குறைந்த எண்ணிக்கையிலான மாதிரிகளே உள்ளன](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | இலவசம் (உங்கள் சாதனத்தில் இயங்கும்) | தேவையில்லை | [உள்ளக CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | முழுமையாக இணையமில்லாத, OpenAI-உடன் இணக்கமான முனைப்புள்ளி |
| | | | | |

வெவ்வேறு வழங்குநர்களுடன் பயன்படுத்த இந்தக் களஞ்சியத்தை _அமைக்க_ கீழே உள்ள வழிமுறைகளைப் பின்பற்றவும். குறிப்பிட்ட வழங்குநர் தேவைப்படும் பணிகளின் கோப்புப் பெயரில் பின்வரும் குறிச்சொற்களில் ஒன்று இருக்கும்:

- `aoai` - Azure OpenAI முனைப்புள்ளி மற்றும் விசை தேவை
- `oai` - OpenAI முனைப்புள்ளி மற்றும் விசை தேவை
- `hf` - Hugging Face டோக்கன் தேவை
- `githubmodels` - மரபுவழிக் கோப்புப் பெயர் முன்னொட்டு; இடம்பெயர்க்கப்பட்ட இந்த மாதிரிகளுக்கு Microsoft Foundry Models முனைப்புள்ளி மற்றும் விசை தேவை

நீங்கள் ஒன்று, எதுவுமில்லை அல்லது எல்லா வழங்குநர்களையும் அமைக்கலாம். நற்சான்றுகள் இல்லாதபோது தொடர்புடைய பணிகள் பிழையை மட்டும் காட்டும்.

## உருவாக்கவும் `.env` கோப்பை

மேலே உள்ள வழிகாட்டுதல்களை ஏற்கெனவே படித்து, தொடர்புடைய வழங்குநரிடம் பதிவுசெய்து, தேவையான அங்கீகார நற்சான்றுகளைப் பெற்றுவிட்டீர்கள் என்று கருதுகிறோம் (API_KEY அல்லது டோக்கன்). Azure OpenAI-ஐப் பொறுத்தவரை, அரட்டை நிறைவுக்காக குறைந்தது ஒரு GPT மாதிரியாவது பயன்படுத்தப்பட்ட செல்லுபடியாகும் Azure OpenAI Service வரிசைப்படுத்தல் உங்களிடம் இருப்பதாகக் கருதுகிறோம் (முனைப்புள்ளியுடன்) .

அடுத்ததாக, உங்கள் **உள்ளகச் சூழல் மாறிகளை** பின்வருமாறு அமைக்க வேண்டும்:

1. மூலக் கோப்புறையில் `.env.copy` இதுபோன்ற உள்ளடக்கம் கொண்ட கோப்பைத் தேடுங்கள்:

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

2. அந்தக் கோப்பை `.env` கீழே உள்ள கட்டளையைப் பயன்படுத்தி நகலெடுக்கவும். இந்தக் கோப்பு _gitignore-இல் சேர்க்கப்பட்டுள்ளது_, இதனால் ரகசியங்கள் பாதுகாப்பாக இருக்கும்.

   ```bash
   cp .env.copy .env
   ```

3. மதிப்புகளை நிரப்பவும் (வலது பக்கத்தில் உள்ள இடம்காட்டிகளை மாற்றி `=`) அடுத்த பகுதியில் விவரித்துள்ளபடி அமைக்கவும்.

4. (விருப்பம்) GitHub Codespaces-ஐப் பயன்படுத்தினால், சூழல் மாறிகளை _Codespaces ரகசியங்களாக_ இந்தக் களஞ்சியத்துடன் இணைத்துச் சேமிக்கலாம். அப்படிச் செய்தால், உள்ளக .env கோப்பை அமைக்க வேண்டியதில்லை. **ஆனால், இந்த விருப்பம் GitHub Codespaces-ஐப் பயன்படுத்தினால் மட்டுமே செயல்படும் என்பதை நினைவில் கொள்ளவும்.** அதற்குப் பதிலாக Docker Desktop-ஐப் பயன்படுத்தினால், .env கோப்பை அமைக்க வேண்டியிருக்கும்.

## நிரப்பவும் `.env` கோப்பை

அவை எதைக் குறிக்கின்றன என்பதைப் புரிந்துகொள்ள, மாறிப் பெயர்களைச் சுருக்கமாகப் பார்ப்போம்:

| மாறி  | விளக்கம்  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | உங்கள் சுயவிவரத்தில் அமைத்த பயனர் அணுகல் டோக்கன் இது |
| OPENAI_API_KEY | Azure அல்லாத OpenAI முனைப்புள்ளிகளுக்கான சேவையைப் பயன்படுத்துவதற்கான அங்கீகார விசை இது |
| AZURE_OPENAI_API_KEY | அந்தச் சேவையைப் பயன்படுத்துவதற்கான அங்கீகார விசை இது |
| AZURE_OPENAI_ENDPOINT | Azure OpenAI வளத்திற்கான வரிசைப்படுத்தப்பட்ட முனைப்புள்ளி இது |
| AZURE_OPENAI_DEPLOYMENT | இது _உரை உருவாக்க_ மாதிரியின் வரிசைப்படுத்தல் முனைப்புள்ளி |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | இது _உரை உட்பொதிவுகளுக்கான_ மாதிரியின் வரிசைப்படுத்தல் முனைப்புள்ளி |
| AZURE_INFERENCE_ENDPOINT | உங்கள் Microsoft Foundry வளத்தின் அடிப்படை முனைப்புள்ளி இது (எடுத்துக்காட்டாக, `https://<resource-name>.services.ai.azure.com`), Microsoft Foundry Models-க்குப் பயன்படுத்தப்படுகிறது. மாதிரிகள் இதைச் சேர்க்கின்றன `/openai/v1/` இதனுடன் |
| AZURE_INFERENCE_CREDENTIAL | உங்கள் Microsoft Foundry திட்டத்திற்கான API விசை இது |
| | |

குறிப்பு: கடைசி இரண்டு Azure OpenAI மாறிகள், அரட்டை நிறைவுக்கான இயல்புநிலை மாதிரியைப் பிரதிபலிக்கின்றன (உரை உருவாக்கத்திற்கும்) திசையன் தேடலுக்குமான (உட்பொதிவுகளுக்கும்) முறையே. இவற்றை அமைப்பதற்கான வழிமுறைகள் தொடர்புடைய பணிகளில் வழங்கப்படும்.

## Azure OpenAI-ஐ அமைத்தல்: போர்ட்டல் வழியாக

> **குறிப்பு:** Azure OpenAI Service இப்போது இதன் ஒரு பகுதியாகும் [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). வளங்களும் வரிசைப்படுத்தல்களும் இன்னும் Azure Portal-இல் காணப்படும்; ஆனால் அன்றாட மாதிரி மேலாண்மை (வரிசைப்படுத்தல்கள், விளையாட்டரங்கு, கண்காணிப்பு) இப்போது பழைய தனித்த “Azure OpenAI Studio”-க்குப் பதிலாக Foundry போர்ட்டலில் நடைபெறுகிறது.

Azure OpenAI முனைப்புள்ளி மற்றும் விசை மதிப்புகள் [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) இல் கிடைக்கும்; எனவே அங்கிருந்து தொடங்குவோம்.

1. செல்லவும் [Azure Portal-க்கு](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. கிளிக் செய்யவும் **Keys and Endpoint** விருப்பத்தை பக்கவாட்டுப் பட்டியில் (இடதுபுற மெனுவில்).
1. கிளிக் செய்யவும் **Show Keys-ஐ** — பின்வருவனவற்றைக் காண வேண்டும்: KEY 1, KEY 2 மற்றும் Endpoint.
1. இதற்காக KEY 1 மதிப்பைப் பயன்படுத்தவும் AZURE_OPENAI_API_KEY
1. இதற்காக Endpoint மதிப்பைப் பயன்படுத்தவும் AZURE_OPENAI_ENDPOINT

அடுத்து, நாம் வரிசைப்படுத்திய குறிப்பிட்ட மாதிரிகளுக்கான முனைப்புள்ளிகள் தேவை.

1. கிளிக் செய்யவும் **Model deployments** விருப்பத்தை பக்கவாட்டுப் பட்டியில் உள்ள (இடது மெனுவில்) Azure OpenAI வளத்திற்காக.
1. திறக்கும் பக்கத்தில், கிளிக் செய்யவும் **Go to Microsoft Foundry portal-ஐ** (அல்லது **Manage Deployments-ஐ**, உங்கள் வள வகையைப் பொறுத்து)

இது Microsoft Foundry போர்ட்டலுக்கு அழைத்துச் செல்லும். கீழே விவரிக்கப்பட்டுள்ளபடி மற்ற மதிப்புகளை அங்கே காணலாம்.

## Azure OpenAI-ஐ அமைத்தல்: Microsoft Foundry போர்ட்டல் வழியாக

1. செல்லவும் [Microsoft Foundry போர்ட்டலுக்குச்](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **உங்கள் வளத்திலிருந்து** மேலே விவரித்தபடி.
1. கிளிக் செய்யவும் **Deployments** தாவலை (இடதுபுறப் பக்கவாட்டுப் பட்டியில்) தற்போது வரிசைப்படுத்தப்பட்டுள்ள மாதிரிகளைக் காண.
1. விரும்பிய மாதிரி வரிசைப்படுத்தப்படவில்லை என்றால், பயன்படுத்தவும் **Deploy model-ஐ** அதை வரிசைப்படுத்த [மாதிரிப் பட்டியலிலிருந்து.](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. உங்களுக்கு _உரை உருவாக்கும்_ மாதிரி தேவைப்படும் — இதைப் பரிந்துரைக்கிறோம்: **gpt-5-mini**
1. உங்களுக்கு _உரை உட்பொதிப்பு_ மாதிரி தேவைப்படும் — இதைப் பரிந்துரைக்கிறோம்: **text-embedding-3-small**

இப்போது சூழல் மாறிகளைப் புதுப்பித்து, பயன்படுத்தப்படும் _வரிசைப்படுத்தல் பெயரை_ குறிப்பிடவும். பெயரைத் தனியாக மாற்றாவிட்டால், இது பொதுவாக மாதிரியின் பெயரே இருக்கும். எடுத்துக்காட்டாக, இப்படி இருக்கலாம்:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env கோப்பை முடித்ததும் சேமிக்க மறக்காதீர்கள்**. இப்போது கோப்பிலிருந்து வெளியேறி, நோட்புக்கை இயக்குவதற்கான வழிமுறைகளுக்குத் திரும்பலாம்.

## OpenAI-ஐ அமைத்தல்: சுயவிவரத்திலிருந்து

உங்கள் OpenAI API விசையை இங்கே காணலாம்: [OpenAI கணக்கு](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). கணக்கு இல்லையெனில், கணக்கைப் பதிவுசெய்து API விசையை உருவாக்கலாம். விசையைப் பெற்றதும், அதை நிரப்பப் பயன்படுத்தலாம் `OPENAI_API_KEY` மாறியை `.env` கோப்பில்.

## Hugging Face-ஐ அமைத்தல்: சுயவிவரத்திலிருந்து

உங்கள் Hugging Face டோக்கனை உங்கள் சுயவிவரத்தில் உள்ள [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)பகுதியில் காணலாம். இவற்றைப் பொதுவில் வெளியிடவோ பகிரவோ வேண்டாம். அதற்குப் பதிலாக, இந்தத் திட்டப் பயன்பாட்டிற்காகப் புதிய டோக்கனை உருவாக்கி, அதை நகலெடுத்து `.env` கோப்பில் உள்ள `HUGGING_FACE_API_KEY` மாறியின் கீழ் இடவும். _குறிப்பு:_ தொழில்நுட்ப ரீதியாக இது API விசை அல்ல; ஆனால் அங்கீகாரத்திற்குப் பயன்படுத்தப்படுகிறது. பெயரிடும் ஒருமைப்பாட்டிற்காக அதே மரபைப் பின்பற்றுகிறோம்.

## Microsoft Foundry Models-ஐ அமைத்தல்: போர்ட்டல் வழியாக

> **குறிப்பு:** Microsoft Foundry Models பல வழங்குநர்களின் மாதிரிப் பட்டியலை வழங்குகிறது. இதைப் பயன்படுத்துவது எப்போதும் இலவசமாக இருக்காது: சந்தா கட்டணம், மாதிரி விலை மற்றும் ஒதுக்கீடுகளைச் சரிபார்க்கவும். இந்தப் பாடத்திட்டத்தின் தற்போதைய மாதிரிகள், ஒரு வளத்தின் `/openai/v1/` முனைப்புள்ளி வழியாக வழக்கமான OpenAI SDK-ஐப் பயன்படுத்துகின்றன.

1. சென்று [Microsoft Foundry-இல்](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) உருவாக்கவும் (அல்லது திறக்கவும்) ஒரு Foundry திட்டத்தை.
1. உலாவி [மாதிரிப் பட்டியலை](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) அங்கிருந்து ஒரு மாதிரியை வரிசைப்படுத்தவும்; எடுத்துக்காட்டாக `gpt-5-mini`.
1. திட்டத்தின் **Overview** பக்கத்தில், நகலெடுக்கவும் **முனைப்புள்ளியையும்** மற்றும் **API விசையையும்**.
1. விசை மதிப்பைப் பயன்படுத்தவும் `AZURE_INFERENCE_CREDENTIAL` மேலும் வளத்தின் அடிப்படை URL-ஐப் பயன்படுத்தவும் `AZURE_INFERENCE_ENDPOINT` உங்கள் `.env` கோப்பில் — `https://<resource-name>.services.ai.azure.com`மட்டும்; எந்த `/models` அல்லது `/api/projects/...` பின்னொட்டும் இல்லாமல். மாதிரிகள் இதைச் சேர்த்து `/openai/v1/` பயன்படுத்துகின்றன `openai` SDK-ஐ; எனவே அதே முனைப்புள்ளி OpenAI மாதிரிகளுக்கும் செயல்படும் (எடுத்துக்காட்டாக, `gpt-5-mini`) மற்ற பட்டியல் மாதிரிகளுக்கும் (எடுத்துக்காட்டாக, `Llama-3.3-70B-Instruct`).

### பாடம் 17: விசையற்ற முகவர் அமைப்பு

[பாடம் 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) பயன்படுத்துவது **திட்டத்தின்
முனைப்புள்ளியை**, மேலே குறிப்பிடப்பட்ட வளத்தின் அடிப்படை URL-ஐ அல்ல. இதற்கு Python 3.11+ (அல்லது .NET 8
SDK)ஒரு மாதிரி வரிசைப்படுத்தலும், பின்வரும் பங்கைக் கொண்ட Entra அடையாளமும் தேவை: **Foundry User** பங்கு
(முன்பு **Azure AI User**) பின்வரும்
பொருத்தமான வரம்பில். வளம்/வரிசைப்படுத்தலை உருவாக்க கூடுதல் அனுமதிகள் தேவை.
பின்பற்றவும் [Foundry வள விரைவு தொடக்கத்தை](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

இயக்கவும் `az login`, உங்கள் சந்தாவைத் தேர்ந்தெடுத்து, பாடம் 17-க்கானதை நகலெடுக்கவும்
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) இதற்கு `.env` அந்தப் பாடத்தின் கோப்பகத்தில்:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

பாடத்திற்காகக் குறிக்கப்பட்ட தேவைகளை நிறுவவும்; Agent Framework-ஐ
பாடத்திட்டம் முழுவதற்குமான சூழலில் சேர்க்க வேண்டாம். எடுத்துக்காட்டுகள் Python-இல் `AzureCliCredential` ஐயும்,
`DefaultAzureCredential` .NET-இல் இதையும் பயன்படுத்துகின்றன. வரிசைப்படுத்தப்பட்ட பயன்பாடுகளுக்கு, நிர்வகிக்கப்பட்ட
அடையாளத்தைத் தெளிவாக அமைக்கவும். மாதிரி API விசையோ GitHub நற்சான்றோ தேவையில்லை.

## இணையமில்லா / உள்ளக வழங்குநர்கள்

மேகச் சந்தாவைப் பயன்படுத்த விரும்பவில்லை என்றால், இணக்கமான திறந்த மாதிரிகளை உங்கள் சொந்தச் சாதனத்தில் நேரடியாக இயக்கலாம்:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — Microsoft-இன் சாதனத்திலேயே இயங்கும் சூழல். இது சிறந்த செயலாக்க வழங்குநரைத் தானாகத் தேர்ந்தெடுக்கிறது (NPU, GPU அல்லது CPU) மேலும் OpenAI-உடன் இணக்கமான முனைப்புள்ளியை வழங்குகிறது. எனவே, குறைந்த மாற்றங்களுடன் இந்தப் பாடத்திட்டத்தின் பெரும்பாலான மாதிரிக் குறியீடுகளை மீண்டும் பயன்படுத்தலாம். தொடங்குவதற்குப் பார்க்கவும் [Foundry Local ஆவணங்களை](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) அல்லது நிறுவவும்: `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — Llama, Phi, Mistral, Gemma போன்ற திறந்த மாதிரிகளை உள்ளகத்தில் இயக்குவதற்கான பிரபலமான மாற்று.

பார்க்கவும் [பாடம் 19: SLM-களைக் கொண்டு உருவாக்குதல்](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) இரண்டு விருப்பங்களையும் பயன்படுத்தும் நேரடி எடுத்துக்காட்டுகளுக்கு.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->