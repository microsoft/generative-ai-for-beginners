# Pasirinkimas ir LLM tiekėjo konfigūravimas 🔑

Užduotys **gali** būti sukonfigūruotos veikti su viena ar daugiau didelio kalbos modelio (LLM) diegimų per palaikomą paslaugų tiekėją, pvz., OpenAI, Azure ar Hugging Face. Jie suteikia _talpinamą galinį tašką_ (API), prie kurio galime programiškai prisijungti turėdami tinkamus kredencialus (API raktą arba tokeną). Šiame kurse aptariame šiuos tiekėjus:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) su įvairiais modeliais, įskaitant pagrindinę GPT seriją.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst), skirtą OpenAI modeliams, orientuotis į įmonių parengtį
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) modeliams iš OpenAI, Meta, Mistral, Cohere, Microsoft ir kt., su Microsoft Entra ID arba resurso API rakto autentifikacija pagal galinį tašką
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) atvirojo kodo modeliams ir analizės serveriui
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) arba [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst), jei norėtumėte paleisti modelius visiškai neprisijungę savo įrenginyje, nereikalaujant debesijos prenumeratos

**Šioms užduotims atlikti reikės naudoti savo paskyras**. Užduotys yra neprivalomos, tad galite pasirinkti sukonfigūruoti vieną, visus arba nė vieno tiekėjo paslaugas pagal savo pomėgius. Štai keletas registracijos patarimų:

| Registracija | Kaina | API raktas | Žaidimų aikštelė | Pastabos |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Kainos](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projektui pagrįstas](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Be kodo, internete](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Galimi keli modeliai |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Kainos](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK greitas startas](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studijos greitas startas](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Reikia išankstinio prašymo prieigai](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Kainos](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projekto nustatymas](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry žaidimų aikštelė](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Reikalinga Azure prenumerata; tikrinkite modelio/įrankio mokesčius, bandomojo laikotarpio galimybes ir kvotas |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Kainos](https://huggingface.co/pricing) | [Prieigos tokenai](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat turi ribotus modelius](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Nemokama (veikia jūsų įrenginyje) | Nereikalinga | [Vietinis CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Visiškai neprisijungęs, suderinamas su OpenAI galiniu tašku |
| | | | | |

Vadovaukitės toliau pateiktomis instrukcijomis, kaip _konfigūruoti_ šį saugyklą su skirtingais tiekėjais. Užduotys, kurioms reikalingas konkretus tiekėjas, turės vieną iš šių žymų faile:

- `aoai` - reikalauja Azure OpenAI galinio taško, rakto
- `oai` - reikalauja OpenAI galinio taško, rakto
- `hf` - reikalauja Hugging Face tokeno
- `githubmodels` - senasis failo pavadinimo prefiksas; šie migravę pavyzdžiai reikalauja Microsoft Foundry Models galinio taško ir rakto

Galite sukonfigūruoti vieną, nė vieno arba visus tiekėjus. Susijusios užduotys tiesiog nepavyks, jei trūks kredencialų.

## Sukurkite `.env` failą

Tarkime, kad jau perskaitėte aukščiau pateiktas instrukcijas, užsiregistravote pas atitinkamą tiekėją ir gavote reikiamus autentifikacijos kredencialus (API_RAKTĄ arba tokeną). Kalbant apie Azure OpenAI, taip pat laikome, kad turite galiojantį Azure OpenAI paslaugos diegimą (galinį tašką) su bent vienu GPT modeliu pokalbių užbaigimui.

Toliau reikia sukonfigūruoti savo **vietinius aplinkos kintamuosius** taip:

1. Šakninėje aplanko paieškoje raskite `.env.copy` failą, kuris turėtų atrodyti maždaug taip:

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

2. Nukopijuokite šį failą į `.env` naudodami žemiau pateiktą komandą. Šis failas yra _gitignore_-intas, todėl paslaptys saugomos.

   ```bash
   cp .env.copy .env
   ```

3. Užpildykite reikšmes (pakeiskite vietos žymes dešinėje pusėje po `=`), kaip aprašyta kitoje skiltyje.

4. (Pasirinktinai) Jei naudojate GitHub Codespaces, galite išsaugoti aplinkos kintamuosius kaip _Codespaces slaptus duomenis_, susietus su šia saugykla. Tokiu atveju nereikės kurti vietinio .env failo. **Tačiau atkreipkite dėmesį, kad ši parinktis veikia tik su GitHub Codespaces.** Jei naudojate Docker Desktop, vis tiek reikės sukonfigūruoti .env failą.

## Užpildykite `.env` failą

Trumpai pažiūrėkime į kintamųjų pavadinimus, kad suprastume, ką jie reiškia:

| Kintamasis  | Aprašymas  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Tai vartotojo prieigos tokenas, kurį nustatėte savo profilyje |
| OPENAI_API_KEY | Tai autorizacijos raktas naudojantis paslaugą nepriklausomai nuo Azure OpenAI galinių taškų |
| AZURE_OPENAI_API_KEY | Tai autorizacijos raktas naudojant tą paslaugą |
| AZURE_OPENAI_ENDPOINT | Tai diegtas galinis taškas Azure OpenAI ištekliui |
| AZURE_OPENAI_DEPLOYMENT | Tai _teksto generavimo_ modelio diegimo galinis taškas |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Tai _teksto įterpimų_ (embeddings) modelio diegimo galinis taškas |
| AZURE_INFERENCE_ENDPOINT | Tai pagrindinis jūsų Microsoft Foundry ištekliaus galinis taškas (pvz. `https://<resource-name>.services.ai.azure.com`), naudojamas Microsoft Foundry Models. Pavyzdžiuose pridedama `/openai/v1/` |
| AZURE_INFERENCE_CREDENTIAL | Tai API raktas jūsų Microsoft Foundry projektui |
| | |

Pastaba: paskutiniai du Azure OpenAI kintamieji atspindi numatytą modelį pokalbių užbaigimui (teksto generavimui) ir vektorių paieškai (embeddings) atitinkamai. Instrukcijos, kaip juos nustatyti, bus pateiktos susijusiose užduotyse.

## Azure OpenAI konfigūravimas: iš portalo

> **Pastaba:** Azure OpenAI paslauga dabar yra [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) dalis. Ištekliai ir diegimai vis dar matomi Azure portale, tačiau kasdienė modelių priežiūra (diegimai, žaidimų aikštelė, stebėjimas) dabar vyksta Foundry portale, o ne senajame atskirame „Azure OpenAI Studio“.

Azure OpenAI galinio taško ir rakto reikšmes rasite [Azure portale](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), tai pradėkime nuo ten.

1. Eikite į [Azure portalą](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Šoninėje juostoje (kairėje meniu dalyje) spustelėkite parinktį **Keys and Endpoint**.
1. Spustelėkite **Show Keys** – turėtumėte matyti šiuos laukus: KEY 1, KEY 2 ir Endpoint.
1. Naudokite KEY 1 reikšmę AZURE_OPENAI_API_KEY
1. Naudokite Endpoint reikšmę AZURE_OPENAI_ENDPOINT

Toliau mums reikės galinių taškų konkretiems įdiegtų modelių tikslams.

1. Šoninėje juostoje pasirinkite parinktį **Model deployments** Azure OpenAI ištekliui.
1. Tiksliniame puslapyje spustelėkite **Go to Microsoft Foundry portal** (arba **Manage Deployments**, priklausomai nuo jūsų išteklių tipo)

Tai nukreips jus į Microsoft Foundry portalą, kuriame rasime kitas reikšmes, aprašytas žemiau.

## Azure OpenAI konfigūravimas: iš Microsoft Foundry portalo

1. Eikite į [Microsoft Foundry portalą](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **iš savo ištekliaus**, kaip aprašyta aukščiau.
1. Spustelėkite skirtuką **Deployments** (šoninėje juostoje, kairėje), kad pamatytumėte dabartinius įdiegtus modelius.
1. Jei norimas modelis nėra įdiegtas, naudokite **Deploy model**, kad jį įdiegtumėte iš [modelių katalogo](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Reikės _teksto generavimo_ modelio - rekomenduojame: **gpt-5-mini**
1. Reikės _teksto įterpimų_ modelio - rekomenduojame **text-embedding-3-small**

Dabar atnaujinkite aplinkos kintamuosius, kad atspindėtų naudotą _Diegimo pavadinimą_. Tai paprastai bus toks pats kaip modelio pavadinimas, jei nenurodėte kitaip. Pavyzdžiui, galite turėti:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Neužmirškite išsaugoti .env failo pabaigus**. Dabar galite uždaryti failą ir grįžti prie užduoties vykdymo instrukcijų.

## OpenAI konfigūravimas: iš profilio

Jūsų OpenAI API raktą rasite savo [OpenAI paskyroje](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Jei jo neturite, galite užsiregistruoti ir sukurti API raktą. Kai turėsite raktą, galite jį įrašyti į `OPENAI_API_KEY` kintamąjį faile `.env`.

## Hugging Face konfigūravimas: iš profilio

Jūsų Hugging Face tokeną rasite savo profilyje skyriuje [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Neskelbkite ir nesidalinkite juo viešai. Vietoje to sukurkite naują tokeną šio projekto naudojimui ir nukopijuokite jį į failą `.env` po kintamuoju `HUGGING_FACE_API_KEY`. _Pastaba:_ techniškai tai nėra API raktas, bet naudojamas autentifikacijai, todėl laikomės tokio pavadinimo nuoseklumo.

## Microsoft Foundry Models konfigūravimas: iš portalo

> **Pastaba:** Microsoft Foundry Models siūlo modelių katalogą iš kelių tiekėjų. Naudojimas nebūtinai yra nemokamas: tikrinkite prenumeratos sąskaitas, modelių kainas ir kvotas. Esami kurso pavyzdžiai naudoja standartinį OpenAI SDK per ištekliaus `/openai/v1/` galinį tašką.

1. Eikite į [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ir sukurkite (arba atidarykite) Foundry projektą.
1. Naršykite [modelių katalogą](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ir įdiekite modelį, pavyzdžiui `gpt-5-mini`.
1. Projekto puslapyje **Apžvalga** nukopijuokite **galinį tašką** ir **API raktą**.
1. Naudokite rakto reikšmę `AZURE_INFERENCE_CREDENTIAL` ir ištekliaus pagrindinį URL kaip `AZURE_INFERENCE_ENDPOINT` savo faile `.env` - tik `https://<resource-name>.services.ai.azure.com`, be jokio `/models` ar `/api/projects/...` priesagos. Pavyzdžiai prideda `/openai/v1/` prie jo ir naudoja `openai` SDK, taigi tas pats galinis taškas veikia tiek OpenAI modeliams (pvz., `gpt-5-mini`), tiek kitiems katalogo modeliams (pvz., `Llama-3.3-70B-Instruct`).

### 17 pamoka: agento nustatymas be rakto

[Pamoka 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) naudoja **projekto
galutinį tašką**, o ne aukščiau nurodytą išteklių pagrindinį URL. Tam reikalingas Python 3.11+ (arba .NET 8
SDK), modelio diegimas ir Entra tapatybė su **Foundry User** vaidmeniu
(anksčiau **Azure AI User**) šiame
tinkamas aprėptis. Ištekliaus/įdiegimo kūrimui reikalingos papildomos leidimai.
Sekite [Foundry išteklių greitą pradžią](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Vykdykite `az login`, pasirinkite savo prenumeratą, tada nukopijuokite 17 pamokos
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) į `.env` toje pamokos direktorijoje:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Įdiekite pamokos užfiksuotas priklausomybes vietoj to, kad pridėtumėte Agent Framework prie
viso kurso aplinkos. Pavyzdžiuose naudojama `AzureCliCredential` Python ir
`DefaultAzureCredential` .NET kalbomis. Diegiant programas, aiškiai sukonfigūruokite valdomą
tapatybę. Modelio API raktas ar GitHub kredencialai nereikalingi.

## Vietiniai / Offline tiekėjai

Jei visiškai nenorite naudoti debesies prenumeratos, galite tiesiogiai paleisti suderinamus atvirus modelius savo įrenginyje:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - „Microsoft“ įrenginyje veikianti vykdymo aplinka. Ji automatiškai pasirenka geriausią vykdymo tiekėją (NPU, GPU ar CPU) ir suteikia OpenAI suderinamą galinį tašką, todėl galite daugumą šio kurso pavyzdinio kodo pakartotinai naudoti beveik nekeisdami. Žr. [Foundry Local dokumentaciją](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) pradžiai arba įdiekite su `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - populiarus atvirų modelių, tokių kaip Llama, Phi, Mistral ir Gemma, vietiniam paleidimui.

Žr. [19 pamoka: Kūrimas naudojant SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) praktiniams pavyzdžiams naudojant abi galimybes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->