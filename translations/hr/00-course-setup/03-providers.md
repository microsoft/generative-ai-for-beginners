# Odabir i konfiguracija pružatelja LLM usluge 🔑

Zadaci se također **mogu** postaviti za rad s jednom ili više implementacija velikih jezičnih modela (LLM) putem podržanog pružatelja usluga kao što su OpenAI, Azure ili Hugging Face. Oni pružaju _hostiranu krajnju točku_ (API) kojoj možemo programski pristupiti s odgovarajućim vjerodajnicama (API ključem ili tokenom). U ovom tečaju razmatramo sljedeće pružatelje:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) s raznolikim modelima, uključujući osnovnu seriju GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) za modele OpenAI s naglaskom na spremnost za poslovnu upotrebu
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) za modele pružatelja OpenAI, Meta, Mistral, Cohere, Microsoft i drugih, uz autentifikaciju putem Microsoft Entra ID-a ili API ključa resursa, ovisno o podršci krajnje točke
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) za modele otvorenog koda i poslužitelj za inferenciju
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ili [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ako modele radije želite pokretati potpuno izvan mreže na vlastitom uređaju, bez potrebe za pretplatom na oblak

**Za ove ćete vježbe morati koristiti vlastite račune**. Zadaci su neobavezni pa možete postaviti jednog, sve ili nijednog pružatelja, ovisno o svojim interesima. Nekoliko smjernica za registraciju:

| Registracija | Cijena | API ključ | Interaktivno okruženje | Napomene |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Cijene](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Na temelju projekta](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Bez koda, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Dostupno više modela |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Cijene](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Brzi početak za SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Brzi početak za Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Za pristup se potrebno unaprijed prijaviti](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Cijene](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Postavljanje projekta](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Interaktivno okruženje Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Potrebna je pretplata na Azure; provjerite troškove modela i alata, pravo na probno razdoblje i kvote |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Cijene](https://huggingface.co/pricing) | [Pristupni tokeni](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ima ograničen izbor modela](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Besplatno (pokreće se na vašem uređaju) | Nije potreban | [Lokalni CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Potpuno izvan mreže, krajnja točka kompatibilna s OpenAI-jem |
| | | | | |

Slijedite upute u nastavku kako biste _konfigurirali_ ovaj repozitorij za upotrebu s različitim pružateljima. Zadaci koji zahtijevaju određenog pružatelja sadržavat će jednu od ovih oznaka u nazivu datoteke:

- `aoai` - zahtijeva krajnju točku i ključ za Azure OpenAI
- `oai` - zahtijeva krajnju točku i ključ za OpenAI
- `hf` - zahtijeva token za Hugging Face
- `githubmodels` - zastarjeli prefiks naziva datoteke; ovi migrirani primjeri zahtijevaju krajnju točku i ključ za Microsoft Foundry Models

Možete konfigurirati jednog, nijednog ili sve pružatelje. Povezani zadaci jednostavno će prijaviti pogrešku ako nedostaju vjerodajnice.

## Stvaranje datoteke `.env`

Pretpostavljamo da ste već pročitali prethodne smjernice, registrirali se kod odgovarajućeg pružatelja i pribavili potrebne vjerodajnice za autentifikaciju (API_KEY ili token). U slučaju usluge Azure OpenAI pretpostavljamo da imate i valjanu implementaciju usluge Azure OpenAI Service (krajnju točku) s barem jednim GPT modelom implementiranim za generiranje odgovora u razgovoru.

Sljedeći je korak konfigurirati **lokalne varijable okruženja** na sljedeći način:

1. U korijenskoj mapi potražite datoteku `.env.copy` koja bi trebala imati sadržaj poput ovoga:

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

2. Kopirajte tu datoteku u `.env` pomoću naredbe u nastavku. Ta je datoteka _isključena iz Gita_, čime se tajni podaci čuvaju.

   ```bash
   cp .env.copy .env
   ```

3. Unesite vrijednosti (zamijenite rezervirana mjesta s desne strane `=`) kako je opisano u sljedećem odjeljku.

4. (Neobavezno) Ako koristite GitHub Codespaces, varijable okruženja možete spremiti kao _tajne Codespacesa_ povezane s ovim repozitorijem. U tom slučaju nećete morati postaviti lokalnu datoteku .env. **Međutim, imajte na umu da ova mogućnost radi samo ako koristite GitHub Codespaces.** Ako umjesto toga koristite Docker Desktop, i dalje ćete morati postaviti datoteku .env.

## Popunjavanje datoteke `.env`

Pogledajmo ukratko nazive varijabli kako bismo razumjeli što predstavljaju:

| Varijabla  | Opis  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Ovo je korisnički pristupni token koji ste postavili u svojem profilu |
| OPENAI_API_KEY | Ovo je autorizacijski ključ za upotrebu usluge za krajnje točke OpenAI koje nisu na Azureu |
| AZURE_OPENAI_API_KEY | Ovo je autorizacijski ključ za upotrebu te usluge |
| AZURE_OPENAI_ENDPOINT | Ovo je krajnja točka implementiranog resursa Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Ovo je krajnja točka implementacije modela za _generiranje teksta_ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Ovo je krajnja točka implementacije modela za _tekstualne ugradnje_ |
| AZURE_INFERENCE_ENDPOINT | Ovo je osnovna krajnja točka vašeg resursa Microsoft Foundry (npr. `https://<resource-name>.services.ai.azure.com`), koja se koristi za Microsoft Foundry Models. Primjeri joj dodaju `/openai/v1/` |
| AZURE_INFERENCE_CREDENTIAL | Ovo je API ključ za vaš projekt Microsoft Foundry |
| | |

Napomena: Posljednje dvije varijable za Azure OpenAI odnose se na zadani model za generiranje odgovora u razgovoru (generiranje teksta) i vektorsko pretraživanje (ugradnje). Upute za njihovo postavljanje bit će navedene u odgovarajućim zadacima.

## Konfiguracija Azure OpenAI-ja: s portala

> **Napomena:** Azure OpenAI Service sada je dio usluge [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resursi i implementacije i dalje se prikazuju na portalu Azure, ali svakodnevno upravljanje modelima (implementacije, interaktivno okruženje, nadzor) sada se odvija na portalu Foundry umjesto u starom samostalnom okruženju "Azure OpenAI Studio".

Vrijednosti krajnje točke i ključa za Azure OpenAI nalaze se na [portalu Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), pa krenimo ondje.

1. Idite na [portal Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Kliknite opciju **Ključevi i krajnja točka** na bočnoj traci (izbornik s lijeve strane).
1. Kliknite **Prikaži ključeve** - trebali biste vidjeti sljedeće: KEY 1, KEY 2 i Endpoint.
1. Upotrijebite vrijednost KEY 1 za AZURE_OPENAI_API_KEY
1. Upotrijebite vrijednost Endpoint za AZURE_OPENAI_ENDPOINT

Zatim su nam potrebne krajnje točke za određene modele koje smo implementirali.

1. Kliknite opciju **Implementacije modela** na bočnoj traci (lijevi izbornik) resursa Azure OpenAI.
1. Na odredišnoj stranici kliknite **Idi na portal Microsoft Foundry** (ili **Upravljanje implementacijama**, ovisno o vrsti resursa)

To će vas odvesti na portal Microsoft Foundry, gdje ćemo pronaći ostale vrijednosti kako je opisano u nastavku.

## Konfiguracija Azure OpenAI-ja: s portala Microsoft Foundry

1. Idite na [portal Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **iz svojeg resursa** kako je prethodno opisano.
1. Kliknite karticu **Implementacije** (bočna traka, lijevo) za prikaz trenutačno implementiranih modela.
1. Ako željeni model nije implementiran, upotrijebite **Implementiraj model** da biste ga implementirali iz [kataloga modela](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Trebat će vam model za _generiranje teksta_ - preporučujemo: **gpt-5-mini**
1. Trebat će vam model za _tekstualne ugradnje_ - preporučujemo **text-embedding-3-small**

Sada ažurirajte varijable okruženja tako da odgovaraju upotrijebljenom _nazivu implementacije_. On će obično biti jednak nazivu modela, osim ako ga niste izričito promijenili. Tako biste, na primjer, mogli imati:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Ne zaboravite spremiti datoteku .env kada završite**. Sada možete zatvoriti datoteku i vratiti se uputama za pokretanje bilježnice.

## Konfiguracija OpenAI-ja: iz profila

Svoj API ključ za OpenAI možete pronaći na svojem [OpenAI računu](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Ako ga nemate, možete registrirati račun i stvoriti API ključ. Nakon što dobijete ključ, možete ga upotrijebiti za popunjavanje varijable `OPENAI_API_KEY` u datoteci `.env`.

## Konfiguracija Hugging Facea: iz profila

Svoj token za Hugging Face možete pronaći u svojem profilu pod [Pristupni tokeni](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Nemojte ih javno objavljivati ni dijeliti. Umjesto toga stvorite novi token za upotrebu u ovom projektu i kopirajte ga u datoteku `.env` pod varijablu `HUGGING_FACE_API_KEY`. _Napomena:_ Ovo tehnički nije API ključ, ali se koristi za autentifikaciju pa zadržavamo tu konvenciju imenovanja radi dosljednosti.

## Konfiguracija Microsoft Foundry Modelsa: s portala

> **Napomena:** Microsoft Foundry Models nudi katalog modela više pružatelja. Upotreba nije nužno besplatna: provjerite naplatu pretplate, cijene modela i kvote. Postojeći primjeri u tečaju koriste standardni OpenAI SDK putem krajnje točke `/openai/v1/` resursa.

1. Idite na [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) i stvorite (ili otvorite) projekt Foundry.
1. Pregledajte [katalog modela](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) i implementirajte model, na primjer `gpt-5-mini`.
1. Na stranici **Pregled** projekta kopirajte **krajnju točku** i **API ključ**.
1. Upotrijebite vrijednost ključa za `AZURE_INFERENCE_CREDENTIAL` i osnovni URL resursa za `AZURE_INFERENCE_ENDPOINT` u svojoj datoteci `.env` - samo `https://<resource-name>.services.ai.azure.com`, bez sufiksa `/models` ili `/api/projects/...`. Primjeri mu dodaju `/openai/v1/` i koriste SDK `openai`, pa ista krajnja točka radi za modele OpenAI (npr. `gpt-5-mini`) i druge modele iz kataloga (npr. `Llama-3.3-70B-Instruct`).

### Lekcija 17: postavljanje agenta bez ključa

[Lekcija 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) koristi **krajnju točku
projekta**, a ne prethodno navedeni osnovni URL resursa. Zahtijeva Python 3.11+ (ili .NET 8
SDK), implementaciju modela i identitet Entra s ulogom **Foundry User**
(prethodno **Azure AI User**) na
odgovarajućoj razini opsega. Za stvaranje resursa i implementacije potrebne su dodatne dozvole.
Slijedite [kratki vodič za resurs Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Pokrenite `az login`, odaberite svoju pretplatu, a zatim kopirajte datoteku
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) iz lekcije 17 u `.env` u direktoriju te lekcije:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Instalirajte ovisnosti lekcije s fiksiranim verzijama umjesto da dodajete Agent Framework u
okruženje cijelog tečaja. Primjeri koriste `AzureCliCredential` u Pythonu i
`DefaultAzureCredential` u .NET-u. Za implementirane aplikacije izričito konfigurirajte upravljani
identitet. Nisu potrebni API ključ modela ni vjerodajnice za GitHub.

## Izvanmrežni / lokalni pružatelji

Ako uopće ne želite koristiti pretplatu na oblak, kompatibilne otvorene modele možete pokretati izravno na vlastitom uređaju:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoftovo izvršno okruženje na uređaju. Automatski odabire najboljeg pružatelja izvršavanja (NPU, GPU ili CPU) i pruža krajnju točku kompatibilnu s OpenAI-jem, pa možete ponovno upotrijebiti većinu primjera koda iz ovog tečaja uz minimalne izmjene. Za početak pogledajte [dokumentaciju za Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) ili ga instalirajte pomoću `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - popularna alternativa za lokalno pokretanje otvorenih modela kao što su Llama, Phi, Mistral i Gemma.

Pogledajte [Lekciju 19: Izgradnja pomoću SLM-ova](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) za praktične primjere koji koriste obje mogućnosti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->