# Kuchagua na Kusanidi Mtoa Huduma wa LLM 🔑

Kazi **inaweza** pia kusanidiwa ili itumike na uwekaji mmoja au zaidi wa Modeli Kubwa za Lugha (LLM) kupitia mtoa huduma anayetumika kama OpenAI, Azure au Hugging Face. Hawa hutoa _mwisho uliopangishwa_ (API) ambao tunaweza kuufikia kupitia programu kwa kutumia vitambulisho sahihi (ufunguo au tokeni ya API). Katika kozi hii, tunajadili watoa huduma hawa:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) yenye modeli mbalimbali, zikiwemo mfululizo mkuu wa GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) kwa modeli za OpenAI zinazozingatia mahitaji ya makampuni
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) kwa modeli kutoka OpenAI, Meta, Mistral, Cohere, Microsoft na wengine, zenye uthibitishaji wa Microsoft Entra ID au ufunguo wa API wa rasilimali, kulingana na kile kinachoungwa mkono na sehemu ya mwisho
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) kwa modeli huria na seva ya uhitimishaji
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) au [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ikiwa ungependa kuendesha modeli nje ya mtandao kabisa kwenye kifaa chako, bila kuhitaji usajili wa huduma ya wingu

**Utahitaji kutumia akaunti zako mwenyewe kwa mazoezi haya**. Kazi ni za hiari, kwa hivyo unaweza kuchagua kusanidi mtoa huduma mmoja, wote au hakuna, kulingana na mambo yanayokuvutia. Hapa kuna mwongozo wa kujisajili:

| Usajili | Gharama | Ufunguo wa API | Eneo la majaribio | Maoni |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Bei](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Kulingana na mradi](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Bila msimbo, wavuti](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Modeli mbalimbali zinapatikana |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Bei](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Mwongozo wa haraka wa SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Mwongozo wa haraka wa Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Lazima utume ombi mapema ili upate ufikiaji](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Bei](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Usanidi wa mradi](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Eneo la majaribio la Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Usajili wa Azure unahitajika; angalia gharama za/zana za modeli, ustahiki wa majaribio na viwango vya matumizi |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Bei](https://huggingface.co/pricing) | [Tokeni za ufikiaji](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ina modeli chache](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Bila malipo (huendeshwa kwenye kifaa chako) | Haihitajiki | [CLI ya ndani/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Sehemu ya mwisho inayooana na OpenAI na inayofanya kazi nje ya mtandao kabisa |
| | | | | |

Fuata maagizo hapa chini ili _usanidi_ hifadhi hii itumike na watoa huduma tofauti. Kazi zinazohitaji mtoa huduma mahususi zitakuwa na mojawapo ya lebo hizi kwenye jina la faili:

- `aoai` - inahitaji sehemu ya mwisho na ufunguo wa Azure OpenAI
- `oai` - inahitaji sehemu ya mwisho na ufunguo wa OpenAI
- `hf` - inahitaji tokeni ya Hugging Face
- `githubmodels` - kiambishi awali cha jina la faili kilichopitwa na wakati; sampuli hizi zilizohamishwa zinahitaji sehemu ya mwisho na ufunguo wa Microsoft Foundry Models

Unaweza kusanidi mtoa huduma mmoja, hakuna au wote. Kazi zinazohusiana zitaonyesha tu hitilafu ikiwa vitambulisho vinakosekana.

## Unda `.env` faili

Tunadhania kwamba tayari umesoma mwongozo hapo juu, umejisajili kwa mtoa huduma husika na kupata vitambulisho vinavyohitajika vya uthibitishaji (API_KEY au tokeni). Kwa Azure OpenAI, tunadhania pia una uwekaji halali wa Azure OpenAI Service (sehemu ya mwisho) yenye angalau modeli moja ya GPT iliyowekwa kwa ajili ya kukamilisha mazungumzo.

Hatua inayofuata ni kusanidi **vigeu vya mazingira vya ndani** kama ifuatavyo:

1. Tafuta katika folda ya msingi `.env.copy` faili ambayo inapaswa kuwa na maudhui kama haya:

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

2. Nakili faili hiyo hadi `.env` kwa kutumia amri iliyo hapa chini. Faili hii _imejumuishwa kwenye gitignore_, ili kulinda siri.

   ```bash
   cp .env.copy .env
   ```

3. Jaza thamani (badilisha vishikilia nafasi vilivyo upande wa kulia wa `=`) kama ilivyoelezwa katika sehemu inayofuata.

4. (Chaguo) Ukitumia GitHub Codespaces, unaweza kuhifadhi vigeu vya mazingira kama _siri za Codespaces_ zinazohusishwa na hifadhi hii. Katika hali hiyo, hutahitaji kusanidi faili ya .env ya ndani. **Hata hivyo, kumbuka kwamba chaguo hili hufanya kazi tu ukitumia GitHub Codespaces.** Bado utahitaji kusanidi faili ya .env ukitumia Docker Desktop badala yake.

## Jaza `.env` faili

Hebu tuangalie kwa haraka majina ya vigeu ili kuelewa vinawakilisha nini:

| Kigeu  | Maelezo  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Hii ndiyo tokeni ya ufikiaji wa mtumiaji uliyosanidi kwenye wasifu wako |
| OPENAI_API_KEY | Huu ndio ufunguo wa idhini ya kutumia huduma kwenye sehemu za mwisho za OpenAI zisizo za Azure |
| AZURE_OPENAI_API_KEY | Huu ndio ufunguo wa idhini ya kutumia huduma hiyo |
| AZURE_OPENAI_ENDPOINT | Hii ndiyo sehemu ya mwisho iliyowekwa kwa rasilimali ya Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Hii ndiyo _utengenezaji wa maandishi_ sehemu ya mwisho ya uwekaji wa modeli |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Hii ndiyo _vipachiko vya maandishi_ sehemu ya mwisho ya uwekaji wa modeli |
| AZURE_INFERENCE_ENDPOINT | Hii ndiyo sehemu ya msingi ya mwisho ya rasilimali yako ya Microsoft Foundry (kwa mfano, `https://<resource-name>.services.ai.azure.com`), inayotumika kwa Microsoft Foundry Models. Sampuli huongeza `/openai/v1/` kwake |
| AZURE_INFERENCE_CREDENTIAL | Huu ndio ufunguo wa API wa mradi wako wa Microsoft Foundry |
| | |

Dokezo: Vigeu viwili vya mwisho vya Azure OpenAI huonyesha modeli chaguomsingi ya kukamilisha mazungumzo (utengenezaji wa maandishi) na utafutaji wa vekta (vipachiko) mtawalia. Maagizo ya kuviweka yatatolewa katika kazi husika.

## Sanidi Azure OpenAI: Kutoka kwenye Tovuti

> **Dokezo:** Azure OpenAI Service sasa ni sehemu ya [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Rasilimali na uwekaji bado huonekana katika Azure Portal, lakini usimamizi wa modeli wa kila siku (uwekaji, maeneo ya majaribio na ufuatiliaji) sasa hufanyika kwenye tovuti ya Foundry badala ya "Azure OpenAI Studio" ya zamani iliyokuwa pekee.

Thamani za sehemu ya mwisho na ufunguo wa Azure OpenAI zinapatikana kwenye [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) kwa hiyo tuanze hapo.

1. Nenda kwenye [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Bofya **Keys and Endpoint** kwenye chaguo lililo kwenye upau wa pembeni (menyu iliyo upande wa kushoto).
1. Bofya **Show Keys** - unapaswa kuona yafuatayo: KEY 1, KEY 2 na Endpoint.
1. Tumia thamani ya KEY 1 kwa AZURE_OPENAI_API_KEY
1. Tumia thamani ya Endpoint kwa AZURE_OPENAI_ENDPOINT

Kisha, tunahitaji sehemu za mwisho za modeli mahususi tulizoweka.

1. Bofya **Model deployments** kwenye chaguo lililo kwenye upau wa pembeni (menyu iliyo kushoto) ya rasilimali ya Azure OpenAI.
1. Katika ukurasa unaofunguka, bofya **Go to Microsoft Foundry portal** (au **Manage Deployments**, kutegemea aina ya rasilimali yako)

Hii itakupeleka kwenye tovuti ya Microsoft Foundry, ambako tutapata thamani nyingine kama ilivyoelezwa hapa chini.

## Sanidi Azure OpenAI: Kutoka kwenye tovuti ya Microsoft Foundry

1. Nenda kwenye [tovuti ya Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **kupitia rasilimali yako** kama ilivyoelezwa hapo juu.
1. Bofya kichupo cha **Deployments** kwenye (upau wa pembeni, kushoto) ili kuona modeli zilizowekwa kwa sasa.
1. Ikiwa modeli unayotaka haijawekwa, tumia **Deploy model** ili kuiweka kutoka kwenye [katalogi ya modeli](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Utahitaji modeli ya _utengenezaji wa maandishi_ - tunapendekeza: **gpt-5-mini**
1. Utahitaji modeli ya _upachikaji wa maandishi_ - tunapendekeza **text-embedding-3-small**

Sasa sasisha vigeu vya mazingira vionyeshe _Jina la uwekaji_ lililotumika. Kwa kawaida hili litakuwa sawa na jina la modeli, isipokuwa kama ulilibadilisha mwenyewe. Kwa mfano, unaweza kuwa na:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Usisahau kuhifadhi faili ya .env ukimaliza**. Sasa unaweza kutoka kwenye faili na kurudi kwenye maagizo ya kuendesha daftari.

## Sanidi OpenAI: Kutoka kwenye Wasifu

Ufunguo wako wa OpenAI API unapatikana kwenye akaunti yako ya [OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Ikiwa huna akaunti, unaweza kujisajili na kuunda ufunguo wa API. Ukishapata ufunguo, unaweza kuutumia kujaza kigeu cha `OPENAI_API_KEY` kwenye faili ya `.env` .

## Sanidi Hugging Face: Kutoka kwenye Wasifu

Tokeni yako ya Hugging Face inapatikana kwenye wasifu wako chini ya [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Usichapishe wala kushiriki tokeni hizi hadharani. Badala yake, unda tokeni mpya kwa ajili ya mradi huu na unakili kwenye `.env` faili, chini ya kigeu cha `HUGGING_FACE_API_KEY` . _Dokezo:_ Kitaalamu, huu si ufunguo wa API, bali hutumika kwa uthibitishaji; kwa hiyo tunahifadhi utaratibu huo wa kutaja majina kwa ajili ya uthabiti.

## Sanidi Microsoft Foundry Models: Kutoka kwenye Tovuti

> **Dokezo:** Microsoft Foundry Models hutoa katalogi ya modeli kutoka kwa watoa huduma wengi. Matumizi si lazima yawe bila malipo: angalia malipo ya usajili, bei za modeli na viwango vya matumizi. Sampuli zilizopo za kozi hutumia OpenAI SDK ya kawaida kupitia `/openai/v1/` sehemu ya mwisho ya rasilimali.

1. Nenda kwenye [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) na uunde (au ufungue) mradi wa Foundry.
1. Vinjari [katalogi ya modeli](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) na uweke modeli, kwa mfano `gpt-5-mini`.
1. Kwenye ukurasa wa **Overview** wa mradi, nakili **sehemu ya mwisho** na **ufunguo wa API**.
1. Tumia thamani ya ufunguo kwa `AZURE_INFERENCE_CREDENTIAL` na URL ya msingi ya rasilimali kwa `AZURE_INFERENCE_ENDPOINT` kwenye `.env` faili yako - `https://<resource-name>.services.ai.azure.com`tu, bila kiambishi chochote cha `/models` au `/api/projects/...` . Sampuli huongeza `/openai/v1/` kwake na kutumia `openai` SDK, kwa hiyo sehemu hiyo hiyo ya mwisho hutumika kwa modeli za OpenAI (kwa mfano, `gpt-5-mini`) na modeli nyingine za katalogi (kwa mfano, `Llama-3.3-70B-Instruct`).

### Somo la 17: usanidi wa wakala bila ufunguo

[Somo la 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) hutumia **mradi
sehemu ya mwisho**, badala ya URL ya msingi ya rasilimali iliyo hapo juu. Inahitaji Python 3.12+ (au
SDK ya .NET 8), uwekaji wa modeli na utambulisho wa Entra wenye jukumu la **Foundry User** role
(hapo awali liliitwa **Azure AI User**) katika
wigo unaofaa. Kuunda rasilimali na/uwekaji kunahitaji ruhusa za ziada.
Fuata [mwongozo wa haraka wa rasilimali ya Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Endesha `az login`, chagua usajili wako, kisha nakili
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ya Somo la 17 hadi `.env` kwenye saraka ya somo hilo:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Sakinisha mahitaji yaliyobainishwa ya somo hilo badala ya kuongeza Agent Framework kwenye
mazingira ya kozi nzima. Mifano hutumia `AzureCliCredential` katika Python na
`DefaultAzureCredential` katika .NET. Kwa programu zilizowekwa, sanidi utambulisho unaosimamiwa
waziwazi. Hakuna ufunguo wa API wa modeli wala kitambulisho cha GitHub kinachohitajika.

## Nje ya mtandao / Watoa Huduma wa Ndani

Ikiwa ungependa kuepuka kabisa kutumia usajili wa huduma ya wingu, unaweza kuendesha modeli huria zinazooana moja kwa moja kwenye kifaa chako:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - mazingira ya Microsoft ya uendeshaji kwenye kifaa. Huchagua kiotomatiki mtoa huduma bora zaidi wa utekelezaji (NPU, GPU au CPU) na hutoa sehemu ya mwisho inayooana na OpenAI, kwa hiyo unaweza kutumia tena sehemu kubwa ya msimbo wa sampuli katika kozi hii bila mabadiliko mengi. Tazama [nyaraka za Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) ili kuanza, au isakinishe kwa kutumia `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - mbadala maarufu ya kuendesha modeli huria kama Llama, Phi, Mistral na Gemma ndani ya kifaa.

Tazama [Somo la 19: Kujenga kwa kutumia SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) kwa mifano ya vitendo inayotumia chaguo zote mbili.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->