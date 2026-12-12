# LLM teikėjo pasirinkimas ir konfigūravimas 🔑

Užduotis **galima** taip pat sukonfigūruoti naudoti vieną ar kelis didžiųjų kalbos modelių (LLM) dieginius per palaikomą paslaugų teikėją, pvz., OpenAI, Azure ar Hugging Face. Jie suteikia _prieglobos galinį punktą_ (API) kurį galime pasiekti programiškai, naudodami reikiamus prisijungimo duomenis (API raktą arba prieigos žetoną). Šiame kurse aptariame šiuos teikėjus:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) su įvairiais modeliais, įskaitant pagrindinę GPT seriją.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) skirta OpenAI modeliams, daugiausia dėmesio skiriant tinkamumui įmonėms
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) skirta OpenAI, Meta, Mistral, Cohere, Microsoft ir kitų modeliams; autentifikavimui naudojamas Microsoft Entra ID arba išteklių API raktas, jei tai palaiko galinis punktas
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) skirta atvirojo kodo modeliams ir išvadų serveriui
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) arba [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) jei norėtumėte modelius paleisti visiškai neprisijungę prie interneto, savo įrenginyje ir be debesijos prenumeratos

**Šioms užduotims atlikti turėsite naudoti savo paskyras**. Užduotys neprivalomos, todėl pagal savo interesus galite pasirinkti vieną, visus arba nė vieno teikėjo. Štai keletas registracijos gairių:

| Registracija | Kaina | API raktas | Žaidimų aikštelė | Pastabos |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Kainodara](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Pagal projektą](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Be kodo, žiniatinklyje](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Galimi keli modeliai |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Kainodara](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK greitoji pradžia](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio greitoji pradžia](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Dėl prieigos reikia kreiptis iš anksto](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Kainodara](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projekto sąranka](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry žaidimų aikštelė](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Reikalinga Azure prenumerata; patikrinkite modelio/įrankių mokesčius, bandomosios versijos tinkamumą ir kvotas |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Kainodara](https://huggingface.co/pricing) | [Prieigos žetonai](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat siūlomas ribotas modelių pasirinkimas](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Nemokama (veikia jūsų įrenginyje) | Nereikalinga | [Vietinė CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Visiškai neprisijungęs, su OpenAI suderinamu galiniu punktu |
| | | | | |

Vadovaukitės toliau pateiktomis instrukcijomis, kad _sukonfigūruotumėte_ šią saugyklą naudoti su skirtingais teikėjais. Užduočių, kurioms reikia konkretaus teikėjo, failų pavadinimuose bus viena iš šių žymų:

- `aoai` - reikalingas Azure OpenAI galinis punktas ir raktas
- `oai` - reikalingas OpenAI galinis punktas ir raktas
- `hf` - reikalingas Hugging Face prieigos žetonas
- `githubmodels` - pasenęs failo pavadinimo prefiksas; šiems perkeltiems pavyzdžiams reikia Microsoft Foundry Models galinio punkto ir rakto

Galite sukonfigūruoti vieną, nė vieno arba visus teikėjus. Susijusios užduotys tiesiog pateiks klaidą, jei trūks prisijungimo duomenų.

## Sukurti `.env` failą

Darome prielaidą, kad jau perskaitėte anksčiau pateiktas gaires, užsiregistravote pas atitinkamą teikėją ir gavote reikalingus autentifikavimo prisijungimo duomenis (API_KEY arba prieigos žetoną). Jei naudojate Azure OpenAI, darome prielaidą, kad turite galiojantį Azure OpenAI Service dieginį (galinį punktą) su bent vienu GPT modeliu, įdiegtu pokalbio užbaigimui.

Kitas žingsnis – sukonfigūruoti **vietos aplinkos kintamuosius** taip:

1. Šakniniame aplanke raskite `.env.copy` failą, kurio turinys turėtų atrodyti maždaug taip:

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

2. Nukopijuokite šį failą į `.env` naudodami toliau pateiktą komandą. Šis failas yra _įtrauktas į gitignore_, kad slapti duomenys būtų saugūs.

   ```bash
   cp .env.copy .env
   ```

3. Užpildykite reikšmes (dešinėje pakeisdami vietaženklius faile `=`) kaip aprašyta kitame skyriuje.

4. (Pasirinktinai) Jei naudojate GitHub Codespaces, galite išsaugoti aplinkos kintamuosius kaip _Codespaces paslaptis_ susietas su šia saugykla. Tokiu atveju nereikės sukurti vietinio .env failo. **Tačiau atminkite, kad ši parinktis veikia tik naudojant GitHub Codespaces.** Jei vietoj to naudojate Docker Desktop, .env failą vis tiek reikės sukurti.

## Užpildyti `.env` failą

Trumpai peržvelkime kintamųjų pavadinimus, kad suprastume, ką jie reiškia:

| Kintamasis  | Aprašas  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Tai naudotojo prieigos žetonas, kurį susikūrėte savo profilyje |
| OPENAI_API_KEY | Tai autorizavimo raktas, skirtas naudoti paslaugą su ne Azure OpenAI galiniais punktais |
| AZURE_OPENAI_API_KEY | Tai autorizavimo raktas, skirtas naudoti šią paslaugą |
| AZURE_OPENAI_ENDPOINT | Tai įdiegtas Azure OpenAI ištekliaus galinis punktas |
| AZURE_OPENAI_DEPLOYMENT | Tai _teksto generavimo_ modelio dieginio galinis punktas |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Tai _teksto įterpinių_ modelio dieginio galinis punktas |
| AZURE_INFERENCE_ENDPOINT | Tai jūsų Microsoft Foundry ištekliaus bazinis galinis punktas (pvz. `https://<resource-name>.services.ai.azure.com`), naudojamas su Microsoft Foundry Models. Pavyzdžiuose prie jo pridedama `/openai/v1/` reikšmė |
| AZURE_INFERENCE_CREDENTIAL | Tai jūsų Microsoft Foundry projekto API raktas |
| | |

Pastaba. Du paskutiniai Azure OpenAI kintamieji nurodo numatytąjį pokalbio užbaigimo modelį (teksto generavimo) ir vektorinės paieškos (įterpiniams) atitinkamai. Jų nustatymo instrukcijos bus pateiktos atitinkamose užduotyse.

## Azure OpenAI konfigūravimas: portale

> **Pastaba:** Azure OpenAI Service dabar yra dalis [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ištekliai ir dieginiai vis dar rodomi Azure portale, tačiau kasdienis modelių valdymas (dieginių, žaidimų aikštelės ir stebėjimo) dabar vyksta Foundry portale, o ne senajame atskirame „Azure OpenAI Studio“.

Azure OpenAI galinio punkto ir rakto reikšmes rasite [Azure portale](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) tad pradėkime nuo jo.

1. Eikite į [Azure portalą](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Spustelėkite **Keys and Endpoint** parinktį šoninėje juostoje (kairėje esančiame meniu).
1. Spustelėkite **Show Keys** – turėtumėte matyti šias reikšmes: KEY 1, KEY 2 ir Endpoint.
1. Naudokite KEY 1 reikšmę AZURE_OPENAI_API_KEY
1. Naudokite Endpoint reikšmę AZURE_OPENAI_ENDPOINT

Toliau reikia konkrečių įdiegtų modelių galinių punktų.

1. Spustelėkite **Model deployments** parinktį šoninėje juostoje (kairėje esančiame meniu) Azure OpenAI ištekliui.
1. Paskirties puslapyje spustelėkite **Go to Microsoft Foundry portal** (arba **Manage Deployments**, atsižvelgdami į ištekliaus tipą)

Taip pateksite į Microsoft Foundry portalą, kuriame rasime kitas toliau aprašytas reikšmes.

## Azure OpenAI konfigūravimas: Microsoft Foundry portale

1. Eikite į [Microsoft Foundry portalą](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **iš savo ištekliaus** kaip aprašyta pirmiau.
1. Spustelėkite **Deployments** skirtuką (šoninėje juostoje kairėje) kad peržiūrėtumėte šiuo metu įdiegtus modelius.
1. Jei norimas modelis dar neįdiegtas, naudokite **Deploy model** kad įdiegtumėte jį iš [modelių katalogo](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Jums reikės _teksto generavimo_ modelio – rekomenduojame: **gpt-5-mini**
1. Jums reikės _teksto įterpinių_ modelio – rekomenduojame **text-embedding-3-small**

Dabar atnaujinkite aplinkos kintamuosius, nurodydami naudojamą _diegimo pavadinimą_ . Paprastai jis sutampa su modelio pavadinimu, nebent jį aiškiai pakeitėte. Pavyzdžiui, galite turėti:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Baigę nepamirškite išsaugoti .env failo**. Dabar galite užverti failą ir grįžti prie bloknoto paleidimo instrukcijų.

## OpenAI konfigūravimas: profilyje

OpenAI API raktą rasite savo [OpenAI paskyroje](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Jei paskyros neturite, galite ją susikurti ir gauti API raktą. Gavę raktą, galite jį įrašyti į `OPENAI_API_KEY` kintamąjį `.env` faile.

## Hugging Face konfigūravimas: profilyje

Hugging Face prieigos žetoną rasite savo profilio skiltyje [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Neskelbkite ir nesidalykite juo viešai. Vietoj to šiam projektui sukurkite naują prieigos žetoną ir nukopijuokite jį į `.env` failą, į `HUGGING_FACE_API_KEY` kintamąjį. _Pastaba:_ Techniškai tai nėra API raktas, tačiau jis naudojamas autentifikavimui, todėl nuoseklumo dėlei paliekame šį pavadinimą.

## Microsoft Foundry Models konfigūravimas: portale

> **Pastaba:** Microsoft Foundry Models siūlo kelių teikėjų modelių katalogą. Naudojimas nebūtinai nemokamas: patikrinkite prenumeratos sąskaitas, modelių kainas ir kvotas. Esamuose kurso pavyzdžiuose naudojamas standartinis OpenAI SDK per ištekliaus `/openai/v1/` galinį punktą.

1. Eikite į [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ir sukurkite (arba atidarykite) Foundry projektą.
1. Peržiūrėkite [modelių katalogą](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ir įdiekite modelį, pavyzdžiui, `gpt-5-mini`.
1. Projekto puslapyje **Overview** nukopijuokite **galinį punktą** ir **API raktą**.
1. Rakto reikšmę naudokite `AZURE_INFERENCE_CREDENTIAL` o ištekliaus bazinį URL – `AZURE_INFERENCE_ENDPOINT` savo `.env` faile; tiesiog `https://<resource-name>.services.ai.azure.com`, be jokio `/models` arba `/api/projects/...` priesagos. Pavyzdžiuose prie jo pridedama `/openai/v1/` ir naudojamas `openai` SDK, todėl tas pats galinis punktas tinka OpenAI modeliams (pvz. `gpt-5-mini`) ir kitiems katalogo modeliams (pvz. `Llama-3.3-70B-Instruct`).

### 17 pamoka: agento sąranka be rakto

[17 pamoka](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) naudoja **projekto
galinį punktą**, o ne pirmiau nurodytą ištekliaus bazinį URL. Reikalinga Python 3.12+ (arba .NET 8
SDK), modelio dieginys ir Entra tapatybė su **Foundry User** vaidmeniu
(anksčiau vadintu **Azure AI User**) atitinkamoje
aprėptyje. Ištekliaus/dieginiui sukurti reikia papildomų teisių.
Vadovaukitės [Foundry ištekliaus greitosios pradžios vadovu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Paleiskite `az login`, pasirinkite prenumeratą, tada nukopijuokite 17 pamokos
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) į `.env` tos pamokos katalogą:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Įdiekite pamokai skirtas prisegtas priklausomybes, o ne pridėkite Agent Framework prie
visam kursui skirtos aplinkos. Pavyzdžiuose naudojamas `AzureCliCredential` Python ir
`DefaultAzureCredential` .NET. Diegiamose programose aiškiai sukonfigūruokite valdomą
tapatybę. Modelio API rakto ar GitHub prisijungimo duomenų nereikia.

## Neprisijungus / veikiantys vietiniai teikėjai

Jei visai nenorėtumėte naudoti debesijos prenumeratos, suderinamus atvirus modelius galite paleisti tiesiog savo įrenginyje:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** – Microsoft įrenginyje veikianti vykdymo aplinka. Ji automatiškai parenka tinkamiausią vykdymo įrenginį (NPU, GPU arba CPU) ir pateikia su OpenAI suderinamą galinį punktą, todėl daugumą šio kurso pavyzdinio kodo galite pakartotinai naudoti atlikę minimalius pakeitimus. Pradėkite nuo [Foundry Local dokumentacijos](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) arba įdiekite naudodami `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** – populiari alternatyva atviriems modeliams, pvz., Llama, Phi, Mistral ir Gemma, paleisti vietoje.

Žr. [19 pamoką „Kūrimas naudojant SLM“](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) kur pateikiami praktiniai abiejų parinkčių pavyzdžiai.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->