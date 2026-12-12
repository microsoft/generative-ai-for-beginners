# LLM வழங்குநரைத் தேர்ந்தெடுத்து உள்ளமைத்தல் 🔑

ஒதுக்கீடுகள் **இருக்கலாம்; அவை** ஒன்று அல்லது அதற்கு மேற்பட்ட பெரிய மொழி மாதிரி (LLM) நிறுவல்களுடன் OpenAI, Azure அல்லது Hugging Face போன்ற ஆதரிக்கப்படும் சேவை வழங்குநர் மூலம் செயல்படுமாறும் அமைக்கப்படலாம். இவை _ஹோஸ்ட் செய்யப்பட்ட முனைப்புள்ளியை_ (API) சரியான சான்றுகளுடன் நிரல்முறையாக அணுக எங்களுக்கு உதவுகின்றன (API விசை அல்லது டோக்கன்)ஐப் பயன்படுத்தி. இந்தப் பாடத்திட்டத்தில், பின்வரும் வழங்குநர்களைப் பார்ப்போம்:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) முக்கிய GPT வரிசை உள்ளிட்ட பல்வேறு மாதிரிகளுடன்.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) நிறுவனத் தேவைகளுக்கு ஏற்ற OpenAI மாதிரிகளுக்காக
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft மற்றும் பிற நிறுவனங்களின் மாதிரிகளுக்காக; முனைப்புள்ளி ஆதரிப்பதற்கேற்ப Microsoft Entra ID அல்லது வள API விசை அங்கீகாரத்துடன்
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) திறந்த மூல மாதிரிகள் மற்றும் ஊகச் சேவையகத்திற்காக
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) அல்லது [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) மேகச் சந்தா தேவையின்றி, மாதிரிகளை உங்கள் சொந்தச் சாதனத்தில் முழுமையாக ஆஃப்லைனில் இயக்க விரும்பினால்

**இந்தப் பயிற்சிகளுக்கு உங்கள் சொந்தக் கணக்குகளைப் பயன்படுத்த வேண்டும்**. ஒதுக்கீடுகள் விருப்பத்திற்குரியவை; எனவே உங்கள் ஆர்வத்தின் அடிப்படையில் ஒன்று, அனைத்தும் அல்லது எந்த வழங்குநரையும் அமைக்காமல் இருக்கலாம். பதிவுசெய்வதற்கான சில வழிகாட்டுதல்கள்:

| பதிவுசெய்தல் | செலவு | API விசை | விளையாட்டு மைதானம் | குறிப்புகள் |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [விலை நிர்ணயம்](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [திட்ட அடிப்படையிலானது](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [குறியீடில்லா இணையப் பயன்பாடு](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | பல மாதிரிகள் உள்ளன |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [விலை நிர்ணயம்](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK விரைவு தொடக்கம்](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio விரைவு தொடக்கம்](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [அணுகலுக்கு முன்கூட்டியே விண்ணப்பிக்க வேண்டும்](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [விலை நிர்ணயம்](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [திட்ட அமைப்பு](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry விளையாட்டு மைதானம்](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure சந்தா தேவை; மாதிரிக்கான/கருவிக் கட்டணங்கள், சோதனைத் தகுதி மற்றும் ஒதுக்கீடுகளைச் சரிபார்க்கவும் |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [விலை நிர்ணயம்](https://huggingface.co/pricing) | [அணுகல் டோக்கன்கள்](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat-இல் குறைந்த அளவு மாதிரிகளே உள்ளன](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | இலவசம் (உங்கள் சாதனத்தில் இயங்கும்) | தேவையில்லை | [உள்ளக CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | முழுமையாக ஆஃப்லைன்; OpenAI-உடன் இணக்கமான முனைப்புள்ளி |
| | | | | |

வெவ்வேறு வழங்குநர்களைப் பயன்படுத்துவதற்கு இந்தக் களஞ்சியத்தை _உள்ளமைக்க_ கீழே உள்ள வழிமுறைகளைப் பின்பற்றவும். குறிப்பிட்ட வழங்குநர் தேவைப்படும் ஒதுக்கீடுகளின் கோப்புப்பெயரில் பின்வரும் குறிச்சொற்களில் ஒன்று இருக்கும்:

- `aoai` - Azure OpenAI முனைப்புள்ளி, விசை தேவை
- `oai` - OpenAI முனைப்புள்ளி, விசை தேவை
- `hf` - Hugging Face டோக்கன் தேவை
- `githubmodels` - பழைய கோப்புப்பெயர் முன்னொட்டு; இடம்பெயர்க்கப்பட்ட இந்த மாதிரிகளுக்கு Microsoft Foundry Models முனைப்புள்ளியும் விசையும் தேவை

நீங்கள் ஒன்று, எதுவுமில்லை அல்லது அனைத்து வழங்குநர்களையும் உள்ளமைக்கலாம். தொடர்புடைய ஒதுக்கீடுகள், சான்றுகள் இல்லாதபோது பிழையை மட்டும் காட்டும்.

## உருவாக்கவும் `.env` கோப்பு

மேலே உள்ள வழிகாட்டுதலை ஏற்கெனவே படித்து, தொடர்புடைய வழங்குநரிடம் பதிவுசெய்து, தேவையான அங்கீகாரச் சான்றுகளைப் பெற்றுவிட்டீர்கள் என்று கருதுகிறோம் (API_KEY அல்லது டோக்கனை). Azure OpenAI-ஐப் பொறுத்தவரை, உரையாடல் நிறைவுக்காகக் குறைந்தது ஒரு GPT மாதிரியாவது நிறுவப்பட்ட சரியான Azure OpenAI Service (முனைப்புள்ளி) உங்களிடம் இருப்பதாகவும் கருதுகிறோம்.

அடுத்ததாக, உங்கள் **உள்ளகச் சூழல் மாறிகளை** பின்வருமாறு உள்ளமைக்க வேண்டும்:

1. மூலக் கோப்புறையில் ஒரு `.env.copy` கோப்பைக் கண்டறியவும்; அதில் இதுபோன்ற உள்ளடக்கம் இருக்க வேண்டும்:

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

2. அந்தக் கோப்பை `.env` என நகலெடுக்க, கீழே உள்ள கட்டளையைப் பயன்படுத்தவும். இந்தக் கோப்பு _gitignore-இல் சேர்க்கப்பட்டுள்ளது;_, இதனால் ரகசியங்கள் பாதுகாப்பாக இருக்கும்.

   ```bash
   cp .env.copy .env
   ```

3. மதிப்புகளை நிரப்பவும் (வலப்பக்கத்தில் உள்ள ஒதுக்கிடங்களை மாற்றி `=`) அடுத்த பகுதியில் விளக்கப்பட்டுள்ளபடி செய்யவும்.

4. (விருப்பம்) நீங்கள் GitHub Codespaces-ஐப் பயன்படுத்தினால், சூழல் மாறிகளை _இந்தக் களஞ்சியத்துடன் இணைக்கப்பட்ட Codespaces ரகசியங்களாக_ சேமிக்கலாம். அப்படியானால், உள்ளக .env கோப்பை அமைக்கத் தேவையில்லை. **ஆனால், இந்த விருப்பம் GitHub Codespaces-ஐப் பயன்படுத்தும்போது மட்டுமே செயல்படும் என்பதை நினைவில் கொள்ளவும்.** அதற்குப் பதிலாக Docker Desktop-ஐப் பயன்படுத்தினால், .env கோப்பை அமைக்க வேண்டியிருக்கும்.

## நிரப்பவும் `.env` கோப்பு

அவற்றின் பொருளைப் புரிந்துகொள்ள, மாறிப் பெயர்களைச் சுருக்கமாகப் பார்ப்போம்:

| மாறி  | விளக்கம்  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | இது உங்கள் சுயவிவரத்தில் அமைத்துள்ள பயனர் அணுகல் டோக்கன் |
| OPENAI_API_KEY | Azure அல்லாத OpenAI முனைப்புள்ளிகளுக்கான சேவையைப் பயன்படுத்துவதற்கான அங்கீகார விசை இது |
| AZURE_OPENAI_API_KEY | அந்தச் சேவையைப் பயன்படுத்துவதற்கான அங்கீகார விசை இது |
| AZURE_OPENAI_ENDPOINT | Azure OpenAI வளத்திற்காக நிறுவப்பட்ட முனைப்புள்ளி இது |
| AZURE_OPENAI_DEPLOYMENT | இது _உரை உருவாக்க_ மாதிரியின் நிறுவல் முனைப்புள்ளி |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | இது _உரை உட்பொதிப்புகளுக்கான_ மாதிரியின் நிறுவல் முனைப்புள்ளி |
| AZURE_INFERENCE_ENDPOINT | உங்கள் Microsoft Foundry வளத்தின் அடிப்படை முனைப்புள்ளி இது (எ.கா. `https://<resource-name>.services.ai.azure.com`), Microsoft Foundry Models-க்குப் பயன்படுத்தப்படும். மாதிரிகள் இதை `/openai/v1/` இதனுடன் இணைக்கின்றன |
| AZURE_INFERENCE_CREDENTIAL | உங்கள் Microsoft Foundry திட்டத்திற்கான API விசை இது |
| | |

குறிப்பு: கடைசி இரண்டு Azure OpenAI மாறிகள், உரையாடல் நிறைவுக்கான இயல்புநிலை மாதிரியைப் பிரதிபலிக்கின்றன (உரை உருவாக்கத்திற்கும்) வெக்டர் தேடலுக்கான (உட்பொதிப்புகளுக்கும்) முறையே. அவற்றை அமைப்பதற்கான வழிமுறைகள் தொடர்புடைய ஒதுக்கீடுகளில் வழங்கப்படும்.

## Azure OpenAI-ஐ உள்ளமைத்தல்: போர்டல் வழியாக

> **குறிப்பு:** Azure OpenAI Service இப்போது [Microsoft Foundry-இன்](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)ஒரு பகுதியாகும். வளங்களும் நிறுவல்களும் இன்னும் Azure Portal-இல் காட்டப்படும்; ஆனால் அன்றாட மாதிரி மேலாண்மை (நிறுவல்கள், விளையாட்டு மைதானம், கண்காணிப்பு) ஆகியவை பழைய தனித்த “Azure OpenAI Studio”-வுக்குப் பதிலாக இப்போது Foundry போர்டலில் நடைபெறுகின்றன.

Azure OpenAI முனைப்புள்ளி மற்றும் விசை மதிப்புகள் [Azure Portal-இல்](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) கிடைக்கும்; ஆகவே அங்கிருந்து தொடங்குவோம்.

1. செல்லவும் [Azure Portal-க்குச்](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. சொடுக்கவும் **Keys and Endpoint** விருப்பத்தைப் பக்கப்பட்டியில் (இடதுபுறம் உள்ள).
1. சொடுக்கவும் **Show Keys** — பின்வருவனவற்றைக் காண வேண்டும்: KEY 1, KEY 2 மற்றும் Endpoint.
1. இதற்காக KEY 1 மதிப்பைப் பயன்படுத்தவும் AZURE_OPENAI_API_KEY
1. இதற்காக Endpoint மதிப்பைப் பயன்படுத்தவும் AZURE_OPENAI_ENDPOINT

அடுத்து, நாம் நிறுவியுள்ள குறிப்பிட்ட மாதிரிகளுக்கான முனைப்புள்ளிகள் தேவை.

1. சொடுக்கவும் **Model deployments** விருப்பத்தைப் பக்கப்பட்டியில் உள்ள (இடது மெனுவில்) Azure OpenAI வளத்திற்குச் செல்லவும்.
1. இலக்கு பக்கத்தில், சொடுக்கவும் **Go to Microsoft Foundry portal** (அல்லது **Manage Deployments**, உங்கள் வளத்தின் வகையைப் பொறுத்து)

இது உங்களை Microsoft Foundry போர்டலுக்குக் கொண்டு செல்லும்; கீழே விவரிக்கப்பட்டுள்ள மற்ற மதிப்புகளை அங்கே காணலாம்.

## Azure OpenAI-ஐ உள்ளமைத்தல்: Microsoft Foundry போர்டல் வழியாக

1. செல்லவும் [Microsoft Foundry போர்டலுக்குச்](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **உங்கள் வளத்திலிருந்து** மேலே விவரிக்கப்பட்டுள்ளபடி.
1. சொடுக்கவும் **Deployments** தாவலை (பக்கப்பட்டியின் இடது பகுதியில்) தற்போது நிறுவப்பட்டுள்ள மாதிரிகளைக் காண.
1. நீங்கள் விரும்பும் மாதிரி நிறுவப்படவில்லை என்றால், பயன்படுத்தவும் **Deploy model** அதை [மாதிரிப் பட்டியலிலிருந்து நிறுவ.](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. உங்களுக்கு ஒரு _உரை உருவாக்க_ மாதிரி தேவை; நாங்கள் பரிந்துரைப்பது: **gpt-5-mini**
1. உங்களுக்கு ஒரு _உரை உட்பொதிப்பு_ மாதிரி தேவை; நாங்கள் பரிந்துரைப்பது **text-embedding-3-small**

இப்போது, சூழல் மாறிகளைப் பயன்படுத்திய _நிறுவல் பெயருக்கு_ ஏற்பப் புதுப்பிக்கவும். பெயரை வெளிப்படையாக மாற்றாதவரை, அது பொதுவாக மாதிரிப் பெயருடன் ஒன்றாக இருக்கும். எடுத்துக்காட்டாக, உங்களிடம் இவ்வாறு இருக்கலாம்:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**முடித்ததும் .env கோப்பைச் சேமிக்க மறக்காதீர்கள்**. இப்போது கோப்பிலிருந்து வெளியேறி, நோட்புக்கை இயக்குவதற்கான வழிமுறைகளுக்குத் திரும்பலாம்.

## OpenAI-ஐ உள்ளமைத்தல்: சுயவிவரம் வழியாக

உங்கள் OpenAI API விசையை உங்கள் [OpenAI கணக்கில்](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)காணலாம். கணக்கு இல்லையெனில், ஒன்றைப் பதிவுசெய்து API விசையை உருவாக்கலாம். விசையைப் பெற்றதும், அதை `OPENAI_API_KEY` மாறியை நிரப்பப் பயன்படுத்தலாம் `.env` கோப்பில்.

## Hugging Face-ஐ உள்ளமைத்தல்: சுயவிவரம் வழியாக

உங்கள் Hugging Face டோக்கனை உங்கள் சுயவிவரத்தில் உள்ள [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)பகுதியில் காணலாம். இவற்றை பொதுவில் இடவோ பகிரவோ வேண்டாம். அதற்குப் பதிலாக, இந்தத் திட்டப் பயன்பாட்டிற்காகப் புதிய டோக்கனை உருவாக்கி, அதை `.env` மாறியின் கீழ் உள்ள `HUGGING_FACE_API_KEY` கோப்பில் நகலெடுக்கவும். _குறிப்பு:_ தொழில்நுட்ப ரீதியாக இது API விசை அல்ல; ஆனால் அங்கீகாரத்திற்குப் பயன்படுத்தப்படுவதால், ஒரேமாதிரியான பெயரிடும் மரபைப் பின்பற்றுகிறோம்.

## Microsoft Foundry Models-ஐ உள்ளமைத்தல்: போர்டல் வழியாக

> **குறிப்பு:** Microsoft Foundry Models பல வழங்குநர்களின் மாதிரிப் பட்டியலை வழங்குகிறது. பயன்பாடு கட்டாயம் இலவசமாக இருக்காது: சந்தாக் கட்டணம், மாதிரி விலை மற்றும் ஒதுக்கீடுகளைச் சரிபார்க்கவும். இந்தப் பாடத்திட்டத்தின் தற்போதைய மாதிரிகள், வளத்தின் `/openai/v1/` முனைப்புள்ளி வழியாக நிலையான OpenAI SDK-ஐப் பயன்படுத்துகின்றன.

1. சென்று [Microsoft Foundry-இல்](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) உருவாக்கவும் (அல்லது திறக்கவும்) ஒரு Foundry திட்டத்தை.
1. உலாவி [மாதிரிப் பட்டியலை](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) மாதிரியை நிறுவவும்; எடுத்துக்காட்டாக, `gpt-5-mini`.
1. திட்டத்தின் **Overview** பக்கத்தில், நகலெடுக்கவும் **முனைப்புள்ளியையும்** மற்றும் **API விசையையும்**.
1. விசை மதிப்பை இதற்குப் பயன்படுத்தவும் `AZURE_INFERENCE_CREDENTIAL` மேலும் வளத்தின் அடிப்படை URL-ஐ இதற்குப் பயன்படுத்தவும் `AZURE_INFERENCE_ENDPOINT` உங்கள் `.env` கோப்பில் — `https://<resource-name>.services.ai.azure.com`மட்டும்; எந்த `/models` அல்லது `/api/projects/...` பின்னொட்டும் இன்றி. மாதிரிகள் இதை `/openai/v1/` இதனுடன் இணைத்து, `openai` SDK-ஐப் பயன்படுத்துகின்றன; எனவே OpenAI மாதிரிகளுக்கு இதே முனைப்புள்ளி செயல்படும் (எ.கா. `gpt-5-mini`) மற்றும் பட்டியலில் உள்ள பிற மாதிரிகளுக்கும் (எ.கா. `Llama-3.3-70B-Instruct`).

### பாடம் 17: விசையற்ற முகவர் அமைப்பு

[பாடம் 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) பயன்படுத்துவது **திட்டத்தின்
முனைப்புள்ளி; மேலே உள்ள வளத்தின் அடிப்படை URL அல்ல. இதற்கு Python 3.12+**, அல்லது .NET 8 (இன்
SDK)மாதிரி நிறுவலும், பின்வரும் பங்கைக் கொண்ட Entra அடையாளமும் தேவை: **Foundry User** பங்கு
(முன்பு **Azure AI User**) என அழைக்கப்பட்டது; உரிய
வரம்பில். வளம் அல்லது/நிறுவலை உருவாக்கக் கூடுதல் அனுமதிகள் தேவை.
பின்பற்றவும் [Foundry வள விரைவு தொடக்க வழிகாட்டியை.](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

இயக்கவும் `az login`, உங்கள் சந்தாவைத் தேர்ந்தெடுத்து, பாடம் 17-இன்
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) மதிப்பை நகலெடுத்து `.env` அந்தப் பாடத்தின் கோப்பகத்தில் வைக்கவும்:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

பாடத்திற்காகக் குறிக்கப்பட்டுள்ள தேவைகளை நிறுவவும்; பாடத்திட்டம் முழுவதற்குமான சூழலில் Agent Framework-ஐச் சேர்க்க வேண்டாம். எடுத்துக்காட்டுகள்
Python-இல் உள்ளதையும் `AzureCliCredential` மற்றும்
`DefaultAzureCredential` .NET-இல் உள்ளதையும் பயன்படுத்துகின்றன. நிறுவப்பட்ட பயன்பாடுகளுக்கு, நிர்வகிக்கப்பட்ட
அடையாளத்தைத் தனியாக உள்ளமைக்கவும். மாதிரி API விசையோ GitHub சான்றுகளோ தேவையில்லை.

## ஆஃப்லைன் / உள்ளக வழங்குநர்கள்

மேகச் சந்தாவைப் பயன்படுத்தவே விரும்பவில்லை என்றால், உங்கள் சொந்தச் சாதனத்தில் இணக்கமான திறந்த மாதிரிகளை நேரடியாக இயக்கலாம்:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft-இன் சாதனத்திலேயே இயங்கும் சூழல். இது சிறந்த செயலாக்க வழங்குநரைத் தானாகத் தேர்ந்தெடுத்து (NPU, GPU அல்லது CPU-ஐப் பயன்படுத்தும்) மேலும் OpenAI-உடன் இணக்கமான முனைப்புள்ளியை வழங்கும். எனவே, இந்தப் பாடத்திட்டத்தின் பெரும்பாலான மாதிரிக் குறியீட்டை மிகக் குறைந்த மாற்றங்களுடன் மீண்டும் பயன்படுத்தலாம். தொடங்குவதற்கு [Foundry Local ஆவணங்களைப்](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) பார்க்கவும் அல்லது நிறுவவும்: `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral, Gemma போன்ற திறந்த மாதிரிகளை உள்ளகமாக இயக்குவதற்கான பிரபலமான மாற்று.

பார்க்கவும் [பாடம் 19: SLMகளைக் கொண்டு உருவாக்குதல்](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) இரண்டு விருப்பங்களையும் பயன்படுத்தும் நடைமுறை எடுத்துக்காட்டுகளுக்கு.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->