# Izbira in konfiguracija ponudnika LLM 🔑

Naloge **lahko** nastavite tudi za delovanje z eno ali več velikimi jezikovnimi modeli (LLM) prek podprtega ponudnika storitev, kot so OpenAI, Azure ali Hugging Face. Ti zagotavljajo _gostovano končno točko_ (API) do katere lahko programsko dostopamo z ustreznimi poverilnicami (ključem API ali žetonom). V tem tečaju obravnavamo te ponudnike:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) z različnimi modeli, vključno z osnovno serijo GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) za modele OpenAI, pri katerih je poudarek na primernosti za podjetja
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) za modele OpenAI, Meta, Mistral, Cohere, Microsoft in drugih, z avtentikacijo Microsoft Entra ID ali s ključem API za vir, če jo končna točka podpira
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) za odprtokodne modele in strežnike za sklepanje
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ali [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) če bi modele raje izvajali povsem brez povezave v svoji napravi, brez naročnine na oblak

**Za te vaje boste morali uporabiti svoje račune**. Naloge so izbirne, zato lahko glede na svoje interese nastavite enega, vse ali nobenega od ponudnikov. Nekaj napotkov za registracijo:

| Registracija | Stroški | Ključ API | Igrišče | Opombe |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Cenik](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Na podlagi projekta](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Brez kode, splet](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Na voljo je več modelov |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Cenik](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Hiter začetek z SDK-jem](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Hiter začetek v Studiu](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Za dostop je treba zaprositi vnaprej](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Cenik](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Nastavitev projekta](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Igrišče Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Potrebna je naročnina Azure; preverite stroške uporabe modela/orodij, upravičenost do preizkusne različice in kvote |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Cenik](https://huggingface.co/pricing) | [Žetoni za dostop](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ponuja omejeno število modelov](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Brezplačno (deluje v vaši napravi) | Ni zahtevano | [Lokalni CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Povsem brez povezave, končna točka, združljiva z OpenAI |
| | | | | |

Upoštevajte spodnja navodila za _konfiguracijo_ tega repozitorija za uporabo z različnimi ponudniki. Naloge, za katere je potreben določen ponudnik, bodo v imenu datoteke vsebovale eno od teh oznak:

- `aoai` - zahteva končno točko in ključ Azure OpenAI
- `oai` - zahteva končno točko in ključ OpenAI
- `hf` - zahteva žeton Hugging Face
- `githubmodels` - zastarela predpona imena datoteke; ti preneseni primeri zahtevajo končno točko in ključ Microsoft Foundry Models

Konfigurirate lahko enega, nobenega ali vse ponudnike. Povezane naloge bodo ob manjkajočih poverilnicah preprosto javile napako.

## Ustvarjanje `.env` datoteke

Predpostavljamo, da ste že prebrali zgornje napotke, se registrirali pri ustreznem ponudniku in pridobili zahtevane poverilnice za avtentikacijo (API_KEY ali žeton). Pri Azure OpenAI predpostavljamo tudi, da imate veljavno uvedbo storitve Azure OpenAI (končne točke) z uvedenim vsaj enim modelom GPT za dokončanje klepeta.

Naslednji korak je konfiguracija vaših **lokalnih spremenljivk okolja** na naslednji način:

1. V korenski mapi poiščite `.env.copy` datoteko, katere vsebina bi morala biti podobna tej:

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

2. Kopirajte to datoteko v `.env` z uporabo spodnjega ukaza. Ta datoteka je _izključena z gitignore_, za zaščito skrivnosti.

   ```bash
   cp .env.copy .env
   ```

3. Vnesite vrednosti (zamenjajte nadomestna mesta na desni strani datoteke `=`) kot je opisano v naslednjem razdelku.

4. (Možnost) Če uporabljate GitHub Codespaces, lahko spremenljivke okolja shranite kot _skrivnosti Codespaces_ povezane s tem repozitorijem. V tem primeru vam ne bo treba nastaviti lokalne datoteke .env. **Vendar upoštevajte, da ta možnost deluje samo, če uporabljate GitHub Codespaces.** Če namesto tega uporabljate Docker Desktop, boste morali datoteko .env vseeno nastaviti.

## Izpolnjevanje `.env` datoteke

Na hitro si oglejmo imena spremenljivk, da bomo razumeli, kaj predstavljajo:

| Spremenljivka  | Opis  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | To je žeton za dostop uporabnika, ki ste ga nastavili v svojem profilu |
| OPENAI_API_KEY | To je avtorizacijski ključ za uporabo storitve za končne točke OpenAI, ki niso Azure |
| AZURE_OPENAI_API_KEY | To je avtorizacijski ključ za uporabo te storitve |
| AZURE_OPENAI_ENDPOINT | To je uvedena končna točka vira Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | To je _generativni besedilni_ model za uvedbo |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | To je _model za vdelave besedila_ za uvedbo |
| AZURE_INFERENCE_ENDPOINT | To je osnovna končna točka vašega vira Microsoft Foundry (npr. `https://<resource-name>.services.ai.azure.com`), ki se uporablja za Microsoft Foundry Models. Primeri ji dodajo `/openai/v1/` na koncu |
| AZURE_INFERENCE_CREDENTIAL | To je ključ API za vaš projekt Microsoft Foundry |
| | |

Opomba: Zadnji dve spremenljivki Azure OpenAI določata privzeti model za dokončanje klepeta (generiranje besedila) in vektorsko iskanje (vdelav) oziroma. Navodila za njihovo nastavitev bodo navedena v ustreznih nalogah.

## Konfiguracija Azure OpenAI: prek portala

> **Opomba:** Azure OpenAI Service je zdaj del storitve [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Viri in uvedbe so še vedno prikazani na portalu Azure, vsakodnevno upravljanje modelov (uvedbe, igrišče, spremljanje) pa zdaj poteka na portalu Foundry namesto v starem samostojnem okolju »Azure OpenAI Studio«.

Vrednosti končne točke in ključa Azure OpenAI najdete na portalu [Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) zato začnimo tam.

1. Pojdite na [portal Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Kliknite možnost **Keys and Endpoint** v stranski vrstici (menija na levi).
1. Kliknite **Show Keys** – prikazati bi se morale naslednje vrednosti: KEY 1, KEY 2 in Endpoint.
1. Za AZURE_OPENAI_API_KEY
1. uporabite vrednost Endpoint AZURE_OPENAI_ENDPOINT

Nato potrebujemo končne točke za določene modele, ki smo jih uvedli.

1. Kliknite možnost **Model deployments** v stranski vrstici (levega menija) za vir Azure OpenAI.
1. Na ciljni strani kliknite **Go to Microsoft Foundry portal** (ali **Manage Deployments**, odvisno od vrste vašega vira)

To vas bo preusmerilo na portal Microsoft Foundry, kjer bomo našli še druge vrednosti, kot je opisano spodaj.

## Konfiguracija Azure OpenAI: prek portala Microsoft Foundry

1. Odprite [portal Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **iz svojega vira** kot je opisano zgoraj.
1. Kliknite zavihek **Deployments** na (stranski vrstici na levi) za prikaz trenutno uvedenih modelov.
1. Če želeni model še ni uveden, ga uvedite z možnostjo **Deploy model** iz [kataloga modelov](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Potrebovali boste model za _generiranje besedila_ – priporočamo: **gpt-5-mini**
1. Potrebovali boste model za _vdelave besedila_ – priporočamo **text-embedding-3-small**

Zdaj posodobite spremenljivke okolja, da bodo odražale uporabljeno _ime uvedbe_ . Običajno je enako imenu modela, razen če ste ga izrecno spremenili. Na primer, morda imate:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Ko končate, ne pozabite shraniti datoteke .env**. Zdaj lahko zaprete datoteko in se vrnete na navodila za zagon beležnice.

## Konfiguracija OpenAI: prek profila

Ključ API OpenAI najdete v svojem računu [OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Če računa še nimate, se lahko registrirate in ustvarite ključ API. Ko imate ključ, ga lahko uporabite za izpolnitev spremenljivke `OPENAI_API_KEY` v datoteki `.env` .

## Konfiguracija Hugging Face: prek profila

Žeton Hugging Face najdete v svojem profilu pod možnostjo [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Ne objavljajte ga javno in ga ne delite z drugimi. Namesto tega ustvarite nov žeton za ta projekt in ga kopirajte v `.env` datoteko v spremenljivko `HUGGING_FACE_API_KEY` . _Opomba:_ Tehnično gledano to ni ključ API, vendar se uporablja za avtentikacijo, zato zaradi doslednosti ohranjamo to poimenovanje.

## Konfiguracija Microsoft Foundry Models: prek portala

> **Opomba:** Microsoft Foundry Models ponuja katalog modelov več ponudnikov. Uporaba ni nujno brezplačna: preverite zaračunavanje naročnine, cene modelov in kvote. Obstoječi primeri v tečaju uporabljajo standardni SDK OpenAI prek končne točke vira `/openai/v1/` .

1. Pojdite na [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) in ustvarite (ali odprite) projekt Foundry.
1. Prebrskajte [katalog modelov](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) in uvedite model, na primer `gpt-5-mini`.
1. Na strani **Overview** projekta kopirajte **končno točko** in **ključ API**.
1. Vrednost ključa uporabite za `AZURE_INFERENCE_CREDENTIAL` osnovni URL vira pa za `AZURE_INFERENCE_ENDPOINT` v svoji `.env` datoteki – samo `https://<resource-name>.services.ai.azure.com`, brez pripone `/models` ali `/api/projects/...` . Primeri ji dodajo `/openai/v1/` na koncu in uporabljajo `openai` SDK, zato ista končna točka deluje za modele OpenAI (npr. `gpt-5-mini`) in druge modele v katalogu (npr. `Llama-3.3-70B-Instruct`).

### Lekcija 17: nastavitev agenta brez ključa

[Lekcija 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) uporablja **končno točko projekta
in ne zgoraj navedene osnovne končne točke vira. Zahteva Python 3.12+**, ali .NET 8 (SDK
, uvedeni model in identiteto Entra z vlogo)Foundry User **(** vloga)
(prej **Azure AI User**) z ustreznim
obsegom. Za ustvarjanje uvedbe vira so potrebna dodatna dovoljenja./Sledite
vodniku za hiter začetek z virom Foundry [.](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Zaženite `az login`, izberite svojo naročnino in kopirajte vrednost za lekcijo 17 v
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) v tem imeniku lekcije: `.env` Namestite zaklenjene odvisnosti lekcije, namesto da bi Agent Framework dodali v

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

okolje za celoten tečaj. Primeri uporabljajo
v Pythonu in `AzureCliCredential` v .NET. Za uvedene aplikacije izrecno konfigurirajte upravljano
`DefaultAzureCredential` identiteto. Ključ API modela ali poverilnice GitHub niso potrebni.
Brez povezave

## Lokalni ponudniki / Če ne želite uporabljati naročnine na oblak, lahko združljive odprte modele zaženete neposredno v svoji napravi:

Foundry Local

- **[– Microsoftovo izvajalno okolje v napravi. Samodejno izbere najboljši izvajalnik](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** NPU, GPU ali CPU (in zagotavlja končno točko, združljivo z OpenAI, zato lahko večino vzorčne kode v tem tečaju znova uporabite z minimalnimi spremembami. Za začetek si oglejte) dokumentacijo Foundry Local [ali ga namestite z ukazom](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) Windows `winget install Microsoft.FoundryLocal` (macOS) / `brew install microsoft/foundrylocal/foundrylocal` (Ollama).
- **[– priljubljena alternativa za lokalno izvajanje odprtih modelov, kot so Llama, Phi, Mistral in Gemma.](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** Glejte

Lekcijo 19: Gradnja z majhnimi jezikovnimi modeli [za praktične primere uporabe obeh možnosti.](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->