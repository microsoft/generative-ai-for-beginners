# Odabir i konfiguriranje pružatelja LLM usluge 🔑

Zadaci **se mogu** postaviti i za rad s jednim ili više velikih jezičnih modela (LLM) putem podržanog pružatelja usluge kao što su OpenAI, Azure ili Hugging Face. Oni pružaju _hostiranu krajnju točku_ (API-ja) kojoj možemo programski pristupiti uz odgovarajuće vjerodajnice (API ključ ili token). U ovom tečaju obrađujemo sljedeće pružatelje usluga:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) s raznim modelima, uključujući temeljnu seriju GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) za modele OpenAI-ja, s naglaskom na spremnost za poduzeća
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) za modele OpenAI-ja, Mete, Mistrala, Coherea, Microsofta i drugih, uz provjeru autentičnosti putem Microsoft Entra ID-a ili API ključa resursa, ovisno o tome što krajnja točka podržava
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) za modele otvorenog koda i poslužitelj za izvođenje zaključivanja
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ili [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ako biste radije modele pokretali potpuno izvan mreže na vlastitom uređaju, bez potrebe za pretplatom na uslugu u oblaku

**Za ove vježbe morat ćete upotrijebiti vlastite račune**. Zadaci nisu obavezni, pa možete odabrati želite li konfigurirati jednog, sve ili nijednog pružatelja usluge, ovisno o svojim interesima. Nekoliko savjeta za registraciju:

| Registracija | Cijena | API ključ | Igralište | Napomene |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Cijene](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Na temelju projekta](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Bez koda, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Dostupno više modela |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Cijene](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Brzi početak za SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Brzi početak za Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Za pristup se potrebno unaprijed prijaviti](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Cijene](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Postavljanje projekta](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Potrebna je pretplata na Azure; provjerite naknade za korištenje modela/te ispunjavanje uvjeta za probno razdoblje i kvote |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Cijene](https://huggingface.co/pricing) | [Tokeni za pristup](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ima ograničen izbor modela](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Besplatno (radi na vašem uređaju) | Nije potrebno | [Lokalni CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Potpuno izvan mreže, krajnja točka kompatibilna s OpenAI-jem |
| | | | | |

Slijedite upute u nastavku kako biste _konfigurirali_ ovo spremište za upotrebu s različitim pružateljima usluga. Nazivi datoteka zadataka za koje je potreban određeni pružatelj sadržavat će jednu od sljedećih oznaka:

- `aoai` - potreban je Azure OpenAI krajnja točka i ključ
- `oai` - potreban je OpenAI krajnja točka i ključ
- `hf` - potreban je token za Hugging Face
- `githubmodels` - zastarjeli prefiks naziva datoteke; za ove migrirane primjere potrebna je krajnja točka i ključ za Microsoft Foundry Models

Možete konfigurirati jednog, nijednog ili sve pružatelje usluga. Povezani zadaci jednostavno će prijaviti pogrešku ako nedostaju vjerodajnice.

## Stvaranje `.env` datoteke

Pretpostavljamo da ste već pročitali gornje upute, registrirali se kod odgovarajućeg pružatelja usluge i pribavili potrebne vjerodajnice za provjeru autentičnosti (API_KEY ili token). U slučaju Azure OpenAI-ja pretpostavljamo i da imate valjanu implementaciju usluge Azure OpenAI (krajnju točku) s implementiranim barem jednim GPT modelom za dovršavanje razgovora.

Sljedeći je korak konfigurirati **lokalne varijable okruženja** na sljedeći način:

1. U korijenskoj mapi potražite `.env.copy` datoteku koja bi trebala sadržavati nešto poput ovoga:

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

2. Kopirajte tu datoteku u `.env` pomoću naredbe u nastavku. Ova je datoteka _isključena iz praćenja u Gitu_, kako bi tajne ostale zaštićene.

   ```bash
   cp .env.copy .env
   ```

3. Unesite vrijednosti (zamijenite rezervirana mjesta s desne strane u `=`) kako je opisano u sljedećem odjeljku.

4. (Mogućnost) Ako upotrebljavate GitHub Codespaces, možete spremiti varijable okruženja kao _tajne u Codespacesu_ povezane s ovim spremištem. U tom slučaju nećete morati postaviti lokalnu datoteku .env. **No imajte na umu da ova mogućnost funkcionira samo ako upotrebljavate GitHub Codespaces.** Ako umjesto toga upotrebljavate Docker Desktop, i dalje ćete morati postaviti datoteku .env.

## Popunjavanje `.env` datoteke

Pogledajmo nakratko nazive varijabli da bismo razumjeli što predstavljaju:

| Varijabla  | Opis  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Ovo je korisnički token za pristup koji ste postavili u svom profilu |
| OPENAI_API_KEY | Ovo je autorizacijski ključ za upotrebu usluge s krajnjim točkama koje nisu Azure OpenAI |
| AZURE_OPENAI_API_KEY | Ovo je autorizacijski ključ za upotrebu te usluge |
| AZURE_OPENAI_ENDPOINT | Ovo je implementirana krajnja točka za resurs Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Ovo je krajnja točka implementacije modela za _generiranje teksta_ Ovo je krajnja točka implementacije modela za |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | ugradnje teksta _Ovo je krajnja točka implementacije modela za_ ugradnje teksta |
| AZURE_INFERENCE_ENDPOINT | Ovo je osnovna krajnja točka vašeg resursa Microsoft Foundry (npr. `https://<resource-name>.services.ai.azure.com`), upotrebljava se za Microsoft Foundry Models. Primjeri joj dodaju `/openai/v1/` na kraj |
| AZURE_INFERENCE_CREDENTIAL | Ovo je API ključ za vaš projekt Microsoft Foundry |
| | |

Napomena: posljednje dvije varijable za Azure OpenAI odnose se na zadani model za dovršavanje razgovora (generiranje teksta) i vektorsko pretraživanje (ugradnji) tim redoslijedom. Upute za njihovo postavljanje bit će navedene u odgovarajućim zadacima.

## Konfiguriranje Azure OpenAI-ja: putem portala

> **Napomena:** Azure OpenAI Service sada je dio platforme [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resursi i implementacije i dalje su dostupni na portalu Azure, no svakodnevno upravljanje modelima (implementacijama, igralištem i nadzorom) sada se odvija na portalu Foundry, a ne u starom samostalnom okruženju „Azure OpenAI Studio”.

Vrijednosti krajnje točke i ključa za Azure OpenAI pronaći ćete na [portalu Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) pa krenimo odande.

1. Idite na [portal Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Kliknite mogućnost **Ključevi i krajnja točka** na bočnoj traci (izbornika s lijeve strane).
1. Kliknite **Prikaži ključeve** – trebali biste vidjeti sljedeće: KEY 1, KEY 2 i Endpoint.
1. Vrijednost KEY 1 upotrijebite za AZURE_OPENAI_API_KEY
1. Vrijednost Endpoint upotrijebite za AZURE_OPENAI_ENDPOINT

Zatim su nam potrebne krajnje točke za određene modele koje smo implementirali.

1. Kliknite mogućnost **Implementacije modela** na bočnoj traci (izbornika s lijeve strane) za resurs Azure OpenAI.
1. Na odredišnoj stranici kliknite **Idi na portal Microsoft Foundry** (ili **Upravljaj implementacijama**, ovisno o vrsti resursa)

Time ćete prijeći na portal Microsoft Foundry, gdje ćemo pronaći ostale vrijednosti opisane u nastavku.

## Konfiguriranje Azure OpenAI-ja: putem portala Microsoft Foundry

1. Otvorite [portal Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **iz svog resursa** kako je gore opisano.
1. Kliknite karticu **Implementacije** na (bočnoj traci slijeva) kako biste vidjeli trenutačno implementirane modele.
1. Ako željeni model nije implementiran, upotrijebite mogućnost **Implementiraj model** kako biste ga implementirali iz [kataloga modela](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Trebat će vam model za _generiranje teksta_ – preporučujemo: **gpt-5-mini**
1. Trebat će vam model za _ugradnju teksta_ – preporučujemo **text-embedding-3-small**

Sada ažurirajte varijable okruženja tako da odgovaraju upotrijebljenom _nazivu implementacije_ . To je obično isti naziv kao naziv modela, osim ako ga niste izričito promijenili. Primjerice, možda imate:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Ne zaboravite spremiti datoteku .env kad završite**. Sada možete zatvoriti datoteku i vratiti se na upute za pokretanje bilježnice.

## Konfiguriranje OpenAI-ja: putem profila

Svoj API ključ za OpenAI možete pronaći na svojem [računu OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Ako ga nemate, možete se registrirati za račun i stvoriti API ključ. Nakon što ga pribavite, možete ga upotrijebiti za popunjavanje varijable `OPENAI_API_KEY` u datoteci `.env` .

## Konfiguriranje Hugging Facea: putem profila

Svoj token za Hugging Face možete pronaći u profilu, u odjeljku [Tokeni za pristup](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Nemojte ih javno objavljivati ni dijeliti. Umjesto toga stvorite novi token za ovaj projekt i kopirajte ga u datoteku `.env` pod varijablu `HUGGING_FACE_API_KEY` . _Napomena:_ Tehnički gledano, ovo nije API ključ, nego se upotrebljava za provjeru autentičnosti; zadržali smo taj naziv radi dosljednosti.

## Konfiguriranje Microsoft Foundry Modelsa: putem portala

> **Napomena:** Microsoft Foundry Models nudi katalog modela s više pružatelja. Korištenje nije nužno besplatno: provjerite naplatu pretplate, cijene modela i kvote. Postojeći primjeri u tečaju upotrebljavaju standardni OpenAI SDK putem krajnje točke resursa `/openai/v1/` .

1. Idite na [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) i stvorite (ili otvorite) projekt Foundry.
1. Pregledajte [katalog modela](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) i implementirajte model, primjerice `gpt-5-mini`.
1. Na stranici **Pregled** projekta kopirajte **krajnju točku** i **API ključ**.
1. Vrijednost ključa upotrijebite za `AZURE_INFERENCE_CREDENTIAL` a osnovni URL resursa za `AZURE_INFERENCE_ENDPOINT` u svojoj `.env` datoteci – samo `https://<resource-name>.services.ai.azure.com`, bez ikakvog nastavka `/models` ili `/api/projects/...` . Primjeri mu dodaju `/openai/v1/` i upotrebljavaju SDK `openai` , pa ista krajnja točka funkcionira za modele OpenAI-ja (npr. `gpt-5-mini`) i druge modele iz kataloga (npr. `Llama-3.3-70B-Instruct`).

### Lekcija 17: postavljanje agenta bez ključa

[Lekcija 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) upotrebljava krajnju točku **projekta
, a ne gornji osnovni URL resursa. Potreban je Python 3.12+**, ili .NET 8 (SDK
, implementacija modela i identitet Entra s ulogom)Korisnik Foundryja **u sustavu** . Prethodno se zvala
(Korisnik Azure AI-ja **u**) odgovarajućem opsegu. Za stvaranje resursa i implementacije
potrebne su dodatne dozvole./Slijedite
brzi početak za resurse Foundry [.](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Pokrenite `az login`, odaberite svoju pretplatu, a zatim kopirajte krajnju točku za Lekciju 17 u varijablu
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) u `.env` direktoriju te lekcije:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Instalirajte fiksirane ovisnosti lekcije umjesto dodavanja Agent Frameworka u okruženje za cijeli tečaj. Primjeri upotrebljavaju
u Pythonu i `AzureCliCredential` u .NET-u. Za implementirane aplikacije izričito konfigurirajte
`DefaultAzureCredential` identitet kojim se upravlja. Nije potreban API ključ za model ni vjerodajnica za GitHub.
Izvanmrežni

## lokalni pružatelji / Ako radije uopće ne biste upotrebljavali pretplatu na uslugu u oblaku, kompatibilne otvorene modele možete pokretati izravno na vlastitom uređaju:

Foundry Local

- **[– Microsoftovo okruženje za izvođenje na uređaju. Automatski odabire najbolji procesor za izvođenje](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** NPU, GPU ili CPU (i izlaže krajnju točku kompatibilnu s OpenAI-jem, pa većinu primjera koda u ovom tečaju možete ponovno upotrijebiti uz minimalne izmjene. Pogledajte) dokumentaciju za Foundry Local [da biste započeli ili ga instalirajte pomoću](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) Windowsa `winget install Microsoft.FoundryLocal` (macOS-a) / `brew install microsoft/foundrylocal/foundrylocal` (Ollama).
- **[– popularna alternativa za lokalno pokretanje otvorenih modela kao što su Llama, Phi, Mistral i Gemma.](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** Pogledajte

Lekciju 19: Izrada s pomoću SLM-ova [za praktične primjere koji upotrebljavaju obje mogućnosti.](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->