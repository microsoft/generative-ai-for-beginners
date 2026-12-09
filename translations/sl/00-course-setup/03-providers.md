# Izbira in konfiguracija ponudnika LLM 🔑

Naloge **je mogoče** nastaviti tudi za delo z eno ali več uvedbami velikih jezikovnih modelov (LLM) prek podprtega ponudnika storitev, kot so OpenAI, Azure ali Hugging Face. Ti zagotavljajo _gostovano končno točko_ (API) do katere lahko programsko dostopamo z ustreznimi poverilnicami (ključem API ali žetonom). V tem tečaju obravnavamo naslednje ponudnike:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) z različnimi modeli, vključno z osnovno serijo GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) za modele OpenAI s poudarkom na pripravljenosti za uporabo v podjetjih
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) za modele ponudnikov OpenAI, Meta, Mistral, Cohere, Microsoft in drugih, z avtentikacijo prek Microsoft Entra ID ali ključa API vira, kot jo podpira končna točka
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) za odprtokodne modele in strežnik za sklepanje
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ali [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) če želite modele izvajati povsem brez povezave na svoji napravi, brez naročnine na storitev v oblaku

**Za te vaje boste morali uporabiti svoje račune**. Naloge so izbirne, zato lahko glede na svoje interese nastavite enega, vse ali nobenega ponudnika. Nekaj napotkov za registracijo:

| Registracija | Cena | Ključ API | Preizkusno okolje | Opombe |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Cene](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Na podlagi projektov](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Brez kode, splet](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Na voljo je več modelov |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Cene](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Hitri začetek za SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Hitri začetek za Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Za dostop se je treba prijaviti vnaprej](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Cene](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Nastavitev projekta](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Preizkusno okolje Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Potrebna je naročnina na Azure; preverite stroške/modelov in orodij, upravičenost do preizkusa ter kvote |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Cene](https://huggingface.co/pricing) | [Žetoni za dostop](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ima omejen nabor modelov](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Brezplačno (deluje na vaši napravi) | Ni potreben | [Lokalni CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Povsem brez povezave, končna točka, združljiva z OpenAI |
| | | | | |

Sledite spodnjim navodilom, da _konfigurirate_ ta repozitorij za uporabo z različnimi ponudniki. Naloge, ki zahtevajo določenega ponudnika, bodo v imenu datoteke vsebovale eno od teh oznak:

- `aoai` - zahteva končno točko in ključ Azure OpenAI
- `oai` - zahteva končno točko in ključ OpenAI
- `hf` - zahteva žeton Hugging Face
- `githubmodels` - stara predpona imena datoteke; ti preneseni primeri zahtevajo končno točko in ključ Microsoft Foundry Models

Konfigurirate lahko enega, nobenega ali vse ponudnike. Pri povezanih nalogah bo ob manjkajočih poverilnicah prišlo do napake.

## Ustvarite datoteko `.env` za konfiguracijo

Predpostavljamo, da ste že prebrali zgornje napotke, se registrirali pri ustreznem ponudniku in pridobili potrebne poverilnice za avtentikacijo (API_KEY ali žeton). Za Azure OpenAI predpostavljamo, da imate tudi veljavno uvedbo storitve Azure OpenAI Service (končno točko) z vsaj enim uvedenim modelom GPT za generiranje odgovorov v klepetu.

Naslednji korak je konfiguracija vaših **lokalnih okoljskih spremenljivk** na naslednji način:

1. V korenski mapi poiščite datoteko `.env.copy` ki bi morala imeti takšno vsebino:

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

2. Kopirajte to datoteko v `.env` s spodnjim ukazom. Ta datoteka je _izključena iz Gita z gitignore_, kar varuje skrivnosti.

   ```bash
   cp .env.copy .env
   ```

3. Izpolnite vrednosti (zamenjajte nadomestne oznake na desni strani `=`) kot je opisano v naslednjem razdelku.

4. (Možnost) Če uporabljate GitHub Codespaces, lahko okoljske spremenljivke shranite kot _skrivnosti Codespaces_ povezane s tem repozitorijem. V tem primeru vam ni treba nastaviti lokalne datoteke .env. **Vendar upoštevajte, da ta možnost deluje samo, če uporabljate GitHub Codespaces.** Če namesto tega uporabljate Docker Desktop, boste morali nastaviti datoteko .env.

## Izpolnite datoteko `.env` z vrednostmi

Na hitro si oglejmo imena spremenljivk, da bomo razumeli, kaj predstavljajo:

| Spremenljivka  | Opis  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | To je uporabniški žeton za dostop, ki ga nastavite v svojem profilu |
| OPENAI_API_KEY | To je avtorizacijski ključ za uporabo storitve s končnimi točkami OpenAI zunaj Azure |
| AZURE_OPENAI_API_KEY | To je avtorizacijski ključ za uporabo te storitve |
| AZURE_OPENAI_ENDPOINT | To je končna točka uvedenega vira Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | To je končna točka uvedbe modela za _generiranje besedila_ v storitvi |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | To je končna točka uvedbe modela za _vektorske predstavitve besedila_ v storitvi |
| AZURE_INFERENCE_ENDPOINT | To je osnovna končna točka vašega vira Microsoft Foundry (npr. `https://<resource-name>.services.ai.azure.com`), ki se uporablja za Microsoft Foundry Models. Primeri ji dodajo `/openai/v1/` na konec |
| AZURE_INFERENCE_CREDENTIAL | To je ključ API za vaš projekt Microsoft Foundry |
| | |

Opomba: Zadnji dve spremenljivki Azure OpenAI se nanašata na privzeta modela za generiranje odgovorov v klepetu (generiranje besedila) oziroma vektorsko iskanje (vektorske predstavitve) . Navodila za njuno nastavitev bodo navedena v ustreznih nalogah.

## Konfiguracija Azure OpenAI: v portalu

> **Opomba:** Azure OpenAI Service je zdaj del storitve [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Viri in uvedbe so še vedno prikazani v portalu Azure Portal, vendar vsakodnevno upravljanje modelov (uvedbe, preizkusno okolje, spremljanje) zdaj poteka v portalu Foundry namesto v starem samostojnem okolju »Azure OpenAI Studio«.

Vrednosti končne točke in ključa Azure OpenAI najdete v portalu [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) zato začnimo tam.

1. Pojdite v [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. V stranski vrstici kliknite možnost **Keys and Endpoint** za ključe in končno točko (meni na levi).
1. Kliknite **Show Keys** - prikazati bi se morali KEY 1, KEY 2 in Endpoint.
1. Uporabite vrednost KEY 1 za AZURE_OPENAI_API_KEY
1. Uporabite vrednost Endpoint za AZURE_OPENAI_ENDPOINT

Nato potrebujemo končne točke za posamezne modele, ki smo jih uvedli.

1. Kliknite možnost **Model deployments** v stranski vrstici (meni na levi) za vir Azure OpenAI.
1. Na ciljni strani kliknite **Go to Microsoft Foundry portal** (ali **Manage Deployments**, odvisno od vrste vašega vira)

S tem boste odprli portal Microsoft Foundry, kjer bomo po spodnjih navodilih poiskali druge vrednosti.

## Konfiguracija Azure OpenAI: v portalu Microsoft Foundry

1. Pomaknite se v [portal Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **iz svojega vira** kot je opisano zgoraj.
1. Kliknite zavihek **Deployments** za uvedbe (stranska vrstica na levi) da si ogledate trenutno uvedene modele.
1. Če želeni model ni uveden, uporabite **Deploy model** da ga uvedete iz [kataloga modelov](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Potrebovali boste model za _generiranje besedila_ priporočamo: **gpt-5-mini**
1. Potrebovali boste model za _vektorske predstavitve besedila_ priporočamo **text-embedding-3-small**

Zdaj posodobite okoljske spremenljivke tako, da odražajo uporabljeno _ime uvedbe_ . To je običajno enako imenu modela, razen če ste ga izrecno spremenili. Na primer, lahko imate:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Ko končate, ne pozabite shraniti datoteke .env**. Zdaj lahko zaprete datoteko in se vrnete k navodilom za zagon zvezka.

## Konfiguracija OpenAI: v profilu

Ključ OpenAI API najdete v svojem [računu OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Če ga še nimate, se lahko registrirate in ustvarite ključ API. Ko imate ključ, ga lahko uporabite za izpolnitev spremenljivke `OPENAI_API_KEY` v datoteki `.env` za konfiguracijo.

## Konfiguracija Hugging Face: v profilu

Žeton Hugging Face najdete v svojem profilu pod [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Ne objavljajte in ne delite ga javno. Namesto tega ustvarite nov žeton za uporabo v tem projektu in ga kopirajte v datoteko `.env` pod spremenljivko `HUGGING_FACE_API_KEY` za žeton. _Opomba:_ Tehnično to ni ključ API, vendar se uporablja za avtentikacijo, zato zaradi doslednosti ohranjamo enako poimenovanje.

## Konfiguracija Microsoft Foundry Models: v portalu

> **Opomba:** Microsoft Foundry Models ponuja katalog modelov različnih ponudnikov. Uporaba ni nujno brezplačna: preverite obračunavanje naročnine, cene modelov in kvote. Obstoječi primeri v tečaju uporabljajo standardni OpenAI SDK prek končne točke `/openai/v1/` vira.

1. Pojdite v [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) in ustvarite (ali odprite) projekt Foundry.
1. Prebrskajte [katalog modelov](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) in uvedite model, na primer `gpt-5-mini`.
1. Na strani projekta **Overview** kopirajte **končno točko** in **ključ API**.
1. Uporabite vrednost ključa za `AZURE_INFERENCE_CREDENTIAL` in osnovni URL vira za `AZURE_INFERENCE_ENDPOINT` v datoteki `.env` - samo `https://<resource-name>.services.ai.azure.com`, brez pripone `/models` ali `/api/projects/...` . Primeri ji dodajo `/openai/v1/` in uporabljajo `openai` SDK, zato ista končna točka deluje za modele OpenAI (npr. `gpt-5-mini`) in druge modele iz kataloga (npr. `Llama-3.3-70B-Instruct`).

### Lekcija 17: nastavitev agenta brez ključa

[Lekcija 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) uporablja **končno
točko projekta**, ne zgornjega osnovnega URL-ja vira. Zahteva Python 3.11+ (ali .NET 8
SDK), uvedbo modela in identiteto Entra z vlogo **Foundry User** na
(prej **Azure AI User**) ustrezni ravni.
Za ustvarjanje vira/uvedbe so potrebna dodatna dovoljenja.
Sledite navodilom v [hitrem začetku za vire Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Zaženite `az login`, izberite svojo naročnino, nato pa kopirajte datoteko lekcije 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) v `.env` v imeniku te lekcije:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Namestite točno določene odvisnosti lekcije, namesto da dodate Agent Framework v
okolje celotnega tečaja. Primeri uporabljajo `AzureCliCredential` v Pythonu in
`DefaultAzureCredential` v .NET. Za uvedene aplikacije izrecno konfigurirajte upravljano
identiteto. Ključ API za model ali poverilnica GitHub nista potrebna.

## Brez povezave / lokalni ponudniki

Če sploh ne želite uporabljati naročnine na storitev v oblaku, lahko združljive odprte modele izvajate neposredno na svoji napravi:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoftovo izvajalno okolje v napravi. Samodejno izbere najboljšega ponudnika izvajanja (NPU, GPU ali CPU) in zagotavlja končno točko, združljivo z OpenAI, zato lahko večino vzorčne kode v tem tečaju ponovno uporabite z minimalnimi spremembami. Za začetek glejte [dokumentacijo Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) ali namestite z ukazom `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - priljubljena alternativa za lokalno izvajanje odprtih modelov, kot so Llama, Phi, Mistral in Gemma.

Za praktične primere uporabe obeh možnosti glejte [Lekcijo 19: Gradnja z modeli SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) v tem tečaju.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->