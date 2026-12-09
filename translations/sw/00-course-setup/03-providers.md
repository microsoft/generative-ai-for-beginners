# Kuchagua na Kusanidi Mtoa Huduma wa LLM 🔑

Kazi **zinaweza** pia kusanidiwa ili zitumie usambazaji mmoja au zaidi wa Large Language Model (LLM) kupitia mtoa huduma anayetumika kama OpenAI, Azure au Hugging Face. Hawa hutoa _endpoint iliyopangishwa_ (API) ambayo tunaweza kufikia kupitia programu kwa kutumia vitambulisho sahihi (ufunguo wa API au tokeni). Katika kozi hii, tunajadili watoa huduma hawa:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) yenye miundo mbalimbali, ikiwemo mfululizo mkuu wa GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) kwa miundo ya OpenAI, ikilenga utayari kwa biashara
 - [Miundo ya Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) kwa miundo kutoka OpenAI, Meta, Mistral, Cohere, Microsoft na wengine, yenye uthibitishaji wa Microsoft Entra ID au ufunguo wa API wa rasilimali, kulingana na kile endpoint inachotumia
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) kwa miundo huria na seva ya uelekezaji
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) au [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ikiwa ungependa kuendesha miundo yote nje ya mtandao kwenye kifaa chako mwenyewe, bila kuhitaji usajili wa wingu

**Utahitaji kutumia akaunti zako mwenyewe kwa mazoezi haya**. Kazi ni za hiari, kwa hivyo unaweza kuchagua kusanidi mtoa huduma mmoja, wote - au usisanidi hata mmoja - kulingana na mambo yanayokuvutia. Mwongozo wa kujisajili:

| Kujisajili | Gharama | Ufunguo wa API | Mazingira ya majaribio | Maoni |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Bei](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Kwa msingi wa mradi](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Bila msimbo, Wavuti](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Miundo mingi inapatikana |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Bei](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Mwongozo wa haraka wa SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Mwongozo wa haraka wa Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Lazima utume ombi mapema ili kupata ufikiaji](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Bei](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Usanidi wa mradi](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Mazingira ya majaribio ya Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Usajili wa Azure unahitajika; angalia ada za miundo/zana, ustahiki wa kipindi cha majaribio na viwango vya matumizi |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Bei](https://huggingface.co/pricing) | [Tokeni za ufikiaji](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ina miundo michache](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Bila malipo (inaendeshwa kwenye kifaa chako) | Haihitajiki | [CLI/SDK ya ndani](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Hufanya kazi nje ya mtandao kabisa, endpoint inayoendana na OpenAI |
| | | | | |

Fuata maelekezo hapa chini ili _kuseti_ hifadhi hii itumike na watoa huduma mbalimbali. Kazi zinazohitaji mtoa huduma mahususi zitakuwa na mojawapo ya lebo hizi katika jina la faili:

- `aoai` - inahitaji endpoint na ufunguo wa Azure OpenAI
- `oai` - inahitaji endpoint na ufunguo wa OpenAI
- `hf` - inahitaji tokeni ya Hugging Face
- `githubmodels` - kiambishi awali cha jina la faili cha zamani; sampuli hizi zilizohamishwa zinahitaji endpoint na ufunguo wa Microsoft Foundry Models

Unaweza kusanidi mtoa huduma mmoja, hakuna, au wote. Kazi husika zitaonyesha tu hitilafu iwapo vitambulisho havipo.

## Unda faili ya `.env`

Tunachukulia kuwa tayari umesoma mwongozo hapo juu na kujisajili kwa mtoa huduma husika, na umepata vitambulisho vinavyohitajika vya uthibitishaji (API_KEY au tokeni). Kwa Azure OpenAI, tunachukulia pia kuwa una usambazaji halali wa Azure OpenAI Service (endpoint) wenye angalau muundo mmoja wa GPT uliosambazwa kwa ajili ya ukamilishaji wa mazungumzo.

Hatua inayofuata ni kusanidi **vigeu vya mazingira vya ndani** kama ifuatavyo:

1. Tafuta faili ya `.env.copy` katika folda ya mzizi, ambayo inapaswa kuwa na maudhui kama haya:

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

2. Nakili faili hiyo hadi `.env` kwa kutumia amri iliyo hapa chini. Faili hii imewekwa kwenye _gitignore_, hivyo kuweka siri salama.

   ```bash
   cp .env.copy .env
   ```

3. Jaza thamani (badilisha vishikilia nafasi vilivyo upande wa kulia wa `=`) kama ilivyoelezwa katika sehemu inayofuata.

4. (Hiari) Ikiwa unatumia GitHub Codespaces, unaweza kuhifadhi vigeu vya mazingira kama _siri za Codespaces_ zinazohusishwa na hifadhi hii. Katika hali hiyo, hutahitaji kusanidi faili ya ndani ya .env. **Hata hivyo, kumbuka kuwa chaguo hili hufanya kazi tu ukitumia GitHub Codespaces.** Bado utahitaji kusanidi faili ya .env iwapo unatumia Docker Desktop badala yake.

## Jaza faili ya `.env`

Hebu tuangalie kwa haraka majina ya vigeu ili kuelewa vinawakilisha nini:

| Kigeu  | Maelezo  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Hii ni tokeni ya ufikiaji wa mtumiaji uliyosanidi kwenye wasifu wako |
| OPENAI_API_KEY | Huu ni ufunguo wa idhini ya kutumia huduma kwa endpoint za OpenAI zisizo za Azure |
| AZURE_OPENAI_API_KEY | Huu ni ufunguo wa idhini ya kutumia huduma hiyo |
| AZURE_OPENAI_ENDPOINT | Hii ndiyo endpoint iliyosambazwa ya rasilimali ya Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Hii ndiyo endpoint ya usambazaji wa muundo wa _utengenezaji wa maandishi_ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Hii ndiyo endpoint ya usambazaji wa muundo wa _vipachiko vya maandishi_ |
| AZURE_INFERENCE_ENDPOINT | Hii ndiyo endpoint ya msingi ya rasilimali yako ya Microsoft Foundry (kwa mfano `https://<resource-name>.services.ai.azure.com`), inayotumika kwa Microsoft Foundry Models. Sampuli huambatisha `/openai/v1/` kwake |
| AZURE_INFERENCE_CREDENTIAL | Huu ndio ufunguo wa API wa mradi wako wa Microsoft Foundry |
| | |

Kumbuka: Vigeu viwili vya mwisho vya Azure OpenAI vinaonyesha muundo chaguomsingi wa ukamilishaji wa mazungumzo (utengenezaji wa maandishi) na utafutaji wa vekta (vipachiko) mtawalia. Maagizo ya kuvisanidi yatatolewa katika kazi husika.

## Sanidi Azure OpenAI: Kutoka kwenye Portal

> **Kumbuka:** Azure OpenAI Service sasa ni sehemu ya [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Rasilimali na usambazaji bado huonekana kwenye Azure Portal, lakini usimamizi wa kila siku wa miundo (usambazaji, mazingira ya majaribio, ufuatiliaji) sasa hufanyika kwenye portal ya Foundry badala ya "Azure OpenAI Studio" ya zamani iliyojitegemea.

Thamani za endpoint na ufunguo wa Azure OpenAI zinapatikana kwenye [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), kwa hivyo tuanze hapo.

1. Nenda kwenye [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Bofya chaguo la **Keys and Endpoint** kwenye upau wa pembeni (menyu iliyo kushoto).
1. Bofya **Show Keys** - unapaswa kuona yafuatayo: KEY 1, KEY 2 na Endpoint.
1. Tumia thamani ya KEY 1 kwa AZURE_OPENAI_API_KEY
1. Tumia thamani ya Endpoint kwa AZURE_OPENAI_ENDPOINT

Kisha, tunahitaji endpoint za miundo mahususi tuliyosambaza.

1. Bofya chaguo la **Model deployments** kwenye upau wa pembeni (menyu iliyo kushoto) kwa rasilimali ya Azure OpenAI.
1. Kwenye ukurasa unaofunguka, bofya **Go to Microsoft Foundry portal** (au **Manage Deployments**, kutegemea aina ya rasilimali yako)

Hii itakupeleka kwenye portal ya Microsoft Foundry, ambako tutapata thamani nyingine kama zilivyoelezwa hapa chini.

## Sanidi Azure OpenAI: Kutoka kwenye portal ya Microsoft Foundry

1. Nenda kwenye [portal ya Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **kutoka kwenye rasilimali yako** kama ilivyoelezwa hapo juu.
1. Bofya kichupo cha **Deployments** (upau wa pembeni, kushoto) ili kuona miundo iliyosambazwa kwa sasa.
1. Ikiwa muundo unaoutaka haujasambazwa, tumia **Deploy model** kuusambaza kutoka kwenye [orodha ya miundo](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Utahitaji muundo wa _utengenezaji wa maandishi_ - tunapendekeza: **gpt-5-mini**
1. Utahitaji muundo wa _upachikaji wa maandishi_ - tunapendekeza **text-embedding-3-small**

Sasa sasisha vigeu vya mazingira viakisi _jina la usambazaji_ lililotumika. Kwa kawaida hili litakuwa sawa na jina la muundo isipokuwa umelibadilisha wewe mwenyewe. Kwa hiyo, kwa mfano, unaweza kuwa na:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Usisahau kuhifadhi faili ya .env ukimaliza**. Sasa unaweza kufunga faili na kurudi kwenye maelekezo ya kuendesha daftari.

## Sanidi OpenAI: Kutoka kwenye Wasifu

Ufunguo wako wa API wa OpenAI unaweza kupatikana kwenye [akaunti yako ya OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Ikiwa huna, unaweza kufungua akaunti na kuunda ufunguo wa API. Ukishaupata ufunguo huo, unaweza kuutumia kujaza kigeu cha `OPENAI_API_KEY` katika faili ya `.env`.

## Sanidi Hugging Face: Kutoka kwenye Wasifu

Tokeni yako ya Hugging Face inaweza kupatikana kwenye wasifu wako chini ya [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Usiichapishe au kuishiriki hadharani. Badala yake, unda tokeni mpya kwa matumizi ya mradi huu na unakili kwenye faili ya `.env` chini ya kigeu cha `HUGGING_FACE_API_KEY`. _Kumbuka:_ Kitaalam huu si ufunguo wa API, lakini hutumika kwa uthibitishaji, kwa hivyo tunatumia jina hilo kwa ajili ya uthabiti.

## Sanidi Microsoft Foundry Models: Kutoka kwenye Portal

> **Kumbuka:** Microsoft Foundry Models hutoa orodha ya miundo kutoka kwa watoa huduma mbalimbali. Matumizi si lazima yawe bila malipo: angalia malipo ya usajili, bei za miundo na viwango vya matumizi. Sampuli za kozi zilizopo hutumia SDK sanifu ya OpenAI kupitia endpoint ya `/openai/v1/` ya rasilimali.

1. Nenda kwenye [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) na uunde (au ufungue) mradi wa Foundry.
1. Vinjari [orodha ya miundo](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) na usambaze muundo, kwa mfano `gpt-5-mini`.
1. Kwenye ukurasa wa **Overview** wa mradi, nakili **endpoint** na **API key**.
1. Tumia thamani ya ufunguo kwa `AZURE_INFERENCE_CREDENTIAL` na URL ya msingi ya rasilimali kwa `AZURE_INFERENCE_ENDPOINT` katika faili yako ya `.env` - yaani `https://<resource-name>.services.ai.azure.com` pekee, bila kiambishi tamati chochote cha `/models` au `/api/projects/...`. Sampuli huambatisha `/openai/v1/` kwake na hutumia SDK ya `openai`, kwa hivyo endpoint hiyo hiyo hufanya kazi kwa miundo ya OpenAI (kwa mfano `gpt-5-mini`) na miundo mingine kwenye orodha (kwa mfano `Llama-3.3-70B-Instruct`).

### Somo la 17: usanidi wa wakala usiohitaji ufunguo

[Somo la 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) hutumia **endpoint ya
mradi**, si URL ya msingi ya rasilimali iliyo hapo juu. Inahitaji Python 3.11+ (au .NET 8
SDK), usambazaji wa muundo na utambulisho wa Entra wenye jukumu la **Foundry User**
(lililokuwa **Azure AI User**) katika
wigo unaofaa. Uundaji wa rasilimali/usambazaji unahitaji ruhusa za ziada.
Fuata [mwongozo wa haraka wa rasilimali ya Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Endesha `az login`, chagua usajili wako, kisha nakili
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ya Somo la 17 hadi `.env` katika saraka ya somo hilo:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Sakinisha mahitaji maalum ya somo yaliyobainishwa badala ya kuongeza Agent Framework kwenye
mazingira ya kozi nzima. Mifano hutumia `AzureCliCredential` katika Python na
`DefaultAzureCredential` katika .NET. Kwa programu zilizosambazwa, sanidi utambulisho
unaodhibitiwa waziwazi. Hakuna ufunguo wa API wa muundo wala kitambulisho cha GitHub kinachohitajika.

## Watoa Huduma wa Nje ya Mtandao / wa Ndani

Ikiwa hungependa kutumia usajili wa wingu kabisa, unaweza kuendesha miundo huria inayoendana moja kwa moja kwenye kifaa chako:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - mazingira ya utekelezaji ya Microsoft kwenye kifaa. Huchagua kiotomatiki mtoa huduma bora zaidi wa utekelezaji (NPU, GPU, au CPU) na hutoa endpoint inayoendana na OpenAI, kwa hivyo unaweza kutumia tena sehemu kubwa ya msimbo wa sampuli katika kozi hii bila mabadiliko mengi. Tazama [nyaraka za Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) ili kuanza, au isakinishe kwa kutumia `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - mbadala maarufu wa kuendesha miundo huria kama Llama, Phi, Mistral, na Gemma ndani ya kifaa.

Tazama [Somo la 19: Kujenga kwa kutumia SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) kwa mifano ya vitendo inayotumia chaguo zote mbili.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->