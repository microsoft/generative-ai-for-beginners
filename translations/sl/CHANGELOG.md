# Dnevnik sprememb

Vse pomembne spremembe učnega gradiva Generative AI for Beginners so dokumentirane v tej datoteki.

Oblika temelji na [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Ker gre za
učno gradivo in ne za programski paket z različicami, so vnosi razvrščeni po datumih.

## [2026-12-04] — Posodobitev razvoja agentov v lekciji 17

### Spremenjeno

- Microsoft Agent Framework je postal glavno ogrodje v lekciji 17 in nadomešča stare
  vadnice o izvajalnikih in raziskovalnih projektih z modeli Foundry, upravljanimi
  življenjskimi cikli agentov, dovoljenji za orodja, opazovanjem delovanja in potekom dela za izobraževalno zagonsko podjetje.
- Dodani so primeri za Python 3.11+ s pripetimi različicami odvisnosti in ustrezen primer za .NET, ki uporabljajo Entra ID, tipizirana orodja
  in trajno shranjene seje; posodobljena so skupna navodila za nastavitev in nadomestno besedilo slik.
- Ustvarjeni prevodi in metapodatki slik so označeni za ponovno ustvarjanje v poteku dela;
  prevedene datoteke ostajajo nespremenjene.

## [2026-11-03] — Opustitev ukinjenega Azure AI Inference SDK

### Spremenjeno

- Različica beta SDK `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) je bila
  [ukinjena 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Primeri Microsoft Foundry Models v lekcijah 04, 06, 07, 08, 11 in 21 (`githubmodels-*` in
  `js-githubmodels`) zdaj uporabljajo stabilni SDK `openai` s končno točko Foundry `/openai/v1/` :
  `client.responses.create()` za `gpt-5-mini`, in `client.chat.completions.create()` za
  predstavitve modela Llama `temperature` in modele Llama v lekciji 21. Primer klicanja orodij v JS v lekciji 11 zdaj uporablja
  elemente Responses API `function_call` / `function_call_output` .
- `AZURE_INFERENCE_ENDPOINT` je zdaj osnovni URL vira Foundry
  (`https://<resource-name>.services.ai.azure.com`, brez pripone `/models` .); primeri dodajo `/openai/v1/`.
- Odstranjen je bil `azure-ai-inference` iz `requirements.txt`, `pyproject.toml`, in okolja razvojnega vsebnika
  ter `@azure-rest/ai-inference` / `@azure/core-auth` iz korenske datoteke in datotek
  `js-githubmodels` `package.json` . Najnižja zahtevana različica Python `openai` je zvišana na `>=1.66.0` (Responses API).

## [2026-07-16] — Preverjanje vsebine in slikovna sredstva lekcije 09

### Spremenjeno

- **Lekcija 10 (aplikacije UI z malo kode):** posodobljeni sta bili dve povezavi do ukinjenih virov `docs.microsoft.com/powerapps/...` Dataverse
  na trenutni različici `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (preverjeno delujeta).
- **Lekcija 17 (agenti UI):** posodobljen je bil zastarel primer modela (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) in nadomestno ime uvedbe v primeru Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Korenska datoteka `README.md`:** dodan je bil manjkajoči ID `?WT.mc_id=academic-105485-koreyst` za sledenje v povezavo
  *Microsoft for Startups* .
- **Slikovna sredstva lekcije 09** ponovno ustvarjena z modelom `gpt-image` : `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, in
  `images/startup.png` (par slik pred urejanjem/po njem v primeru urejanja je bil ustvarjen z dejanskim klicem
  `client.images.edit` z ustvarjeno masko).

### Preverjeno

- Pregledane so bile datoteke README za lekcije 01, 03, 05, 12, 14 in 16 — vse so aktualne (pravilna poimenovanja
  Microsoft Foundry in povezave); spremembe niso potrebne.
- Izvedeno je bilo celovito preverjanje vseh 41 datotek markdown v repozitoriju (brez prevodov) glede
  zastarelih poti dokumentacije, `/en-us/` območnih nastavitev Microsoft, zastarelih imen izdelkov/modelov, manjkajočih
  ID-jev za sledenje in nedelujočih relativnih povezav/slik. Edina težava, ki jo je bilo treba odpraviti, je bil manjkajoči ID za sledenje *Microsoft for Startups* ; za vsa druga opozorila je bilo
  potrjeno, da so lažno pozitivna (samodejno ustvarjene povezave do prevodov,
  zakomentirana nadomestna mesta in strukturni URL-ji `/en/` tretjih oseb).

## [2026-07-15] — Lekcija 09 (Slikovne aplikacije) predelana za slikovne modele GPT

### Spremenjeno

- **Lekcija 09 "Izdelava aplikacij za ustvarjanje slik"** je bila predelana za trenutno **`gpt-image`**
  družino modelov (privzeto **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` tudi splošno dostopna), ki nadomešča zastarelo
  vsebino o DALL·E 2/3. Glavni popravki:
  - `gpt-image` modeli vrnejo sliko v obliki **base64 (`b64_json`)**, in ne kot URL. Vsi primeri so posodobljeni tako, da uporabljajo
    `base64.b64decode(...)` namesto prenosa `url` z `requests`.
  - Različica slikovnega API-ja je zvišana na `2025-04-01-preview`.
  - Izmišljeni razdelek o "temperature" (slikovni modeli ne sprejemajo `temperature`) in vsebina o
    slikovnih **različicah** samo za DALL·E 2 sta zamenjana z razdelkom o **urejanju slik** (maska/zapolnjevanje slike) .
  - Posodobljeni so `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, oba
    zvezka z nalogami (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)in zvezek .NET `.dib` .

### Odstranjeno

- Izbrisana sta zastarela primera `python/aoai-app-variation.py` in `python/oai-app-variation.py` ,
  (`images.create_variation` deluje samo z DALL·E 2 in ga ne podpira `gpt-image`).
- Izbrisana so bila 4 osirotela slikovna sredstva, povezana z odstranjenim razdelkom za primerjavo temperature
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Odstranjena je bila nepotrebna odvisnost `requests` iz primerov Python in zahtev lekcije.

### Preverjeno

- Izveden je bil `aoai-app.py` od začetka do konca z uvedenim modelom `gpt-image-1.5` in potrjeno je bilo, da postopek
  dekodiranja/shranjevanja base64 ustvari PNG. Potrjeno je, da so zvezki veljaven JSON.

## [2026-07-14] — Posodobitev privzetega modela in smernice za modele za sklepanje

### Spremenjeno

- **Privzeti model za klepet `gpt-4o-mini` → `gpt-5-mini`** v vseh izvedljivih primerih,
  dokumentaciji in konfiguraciji učnega gradiva. Razlog je stanje življenjskega cikla modelov: v Microsoft Foundry se
  `gpt-4o-mini` (ukine 2026-10-01) in celotna družina `gpt-4.1` modelov (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, se ukine 2026-10-14) sta **v postopku opuščanja**, medtem ko je **družina GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) splošno dostopna** (se ukine 2027-02-06). Posodobljeno:
  - `.env.copy`, `00-course-setup/03-providers.md` (priporočeni ukazi za uvedbo in `az cognitiveservices`
    .)ter datoteke README za lekcije 04, 06, 07 in 15.
  - Primeri Python v lekciji 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) in skripti v lekciji 08.
  - Primeri TypeScript / JavaScript v lekcijah 06, 07 in 11 ter `.dib` zvezki .NET za
    lekciji 06 in 07.
  - Zvezki z nalogami v lekcijah 04, 06, 07 in 11 (celice s kodo)ter `shared/python/api_utils.py`
    primeri v dokumentacijskih nizih.
- **Smernice za parametre modelov za sklepanje (novo).** `gpt-5-mini` je model za *sklepanje* in **ne**
  podpira `temperature`/`top_p`, namesto `max_completion_tokens` (dokončanja klepeta) /
  `max_output_tokens` (Responses API) pa uporablja `max_tokens`. Zato:
  - Odstranjeni so bili `temperature`/`top_p`/`max_tokens` iz primerov, ki zdaj privzeto uporabljajo `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, README za RAG v lekciji 15).
  - V lekcijo 06 je bilo dodano opozorilo **"Modeli za sklepanje ne uporabljajo `temperature`"** , ki pojasnjuje,
    da se modeli za sklepanje usmerjajo z **oblikovanjem pozivov in kontrolniki za sklepanje** namesto s
    parametri vzorčenja, medtem ko `temperature`/`top_p` ostajajo veljavni pri modelih, ki niso namenjeni sklepanju
    (GPT-4.x, Mistral, Llama, Phi, odprti modeli).
- **`gpt-5-mini` se ne uporablja v vadnici za fino prilagajanje (lekcija 18).** GPT-5 podpira samo
  fino prilagajanje z ojačitvenim učenjem (RFT); vodnik za nadzorovano fino prilagajanje v lekciji 18 (SFT) še naprej uporablja
  `gpt-4.1-mini`, ki podpira SFT/DPO.
- **Predstavitve temperature uporabljajo model Llama.** Da bi lahko še naprej poučevali `temperature` (ki ga modeli za sklepanje
  zavrnejo), se prek končne točke Foundry Models uporablja model `Llama-3.3-70B-Instruct` . Dodana je bila nova spremenljivka
  `AZURE_INFERENCE_CHAT_MODEL` v `.env.copy`; zvezki lekcije 04/06 `githubmodels` in
  primer `06` `js-githubmodels` jo preberejo (s povratno možnostjo `Llama-3.3-70B-Instruct`) in ohranijo svoje predstavitve
  `temperature`/`top_p`/`max_tokens` .
- **Primeri JS / in .NET so posodobljeni za GPT-5.** Iz primerov GPT-5 so bili odstranjeni `temperature`/`top_p`/`max_tokens` .
  Primeri (`06` `recipe-app` TypeScript, `06` `.dib` .NET - ki tudi zviša `MaxOutputTokenCount`
  , da izhod sklepanja ni odrezan). Primer `06` `js-githubmodels` zdaj uporablja Llama, da ohrani svojo
  predstavitev temperature. V `.dib` je navedeno, da sta `Azure.AI.Inference` in model Llama način za
  prikaz `Temperature` v .NET.
- Ohranjena sta bila `gpt-4o-mini` / `gpt-5-mini` kjer ostajata pravilna: `tiktoken` sklici na kodiranje žetonov v
  , seznami razpoložljivosti v katalogu modelov in govorni modeli lekcije 02 (`gpt-4o-transcribe`).
- Primeri v lekciji 20 (Mistral) in 21 (Meta) ohranjajo `temperature`/`max_tokens` , ker so namenjeni modelom
  Mistral/Llama, ki podpirajo te parametre.

## [2026-07-06] — Posodobitev vsebine

Obsežna posodobitev za točnost učnega gradiva v letu 2026: sodobni API-ji, aktualna imena izdelkov in
modelov, posodobljene smernice za ponudnike in nova orodja za razvijalsko izkušnjo.

### Dodano

- **Microsoft Agent Framework** razdelek v lekciji `17-ai-agents` ki obravnava posamezne agente za klepet,
  orodja/klicanje funkcij, konfiguracijo Azure OpenAI (Microsoft Foundry) in orkestracijo
  potekov dela z več agenti (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** dokumentiran kot ponudnik brez povezave / na napravi (poleg Ollama) v
  `00-course-setup/03-providers.md` in lekciji `19-slm`.
- **Poteki dela za neprekinjeno integracijo**:
  - `.github/workflows/code-quality.yml` — Ruff in Black (obvezna za vzdrževani modul `shared/`
    , svetovalna za preostanek učnega gradiva), svetovalno preverjanje ESLint in opravilo pytest.
  - `.github/workflows/security.yml` — analiza CodeQL (Python in JavaScript/TypeScript) ter
    pregled odvisnosti pri zahtevkih za združitev.
- **Zbirka testov** v `tests/` — 41 testov pytest, ki pokrivajo skupni pomožni modul.
- **Veščina za selitev Azure OpenAI → Responses API** v
  `.github/skills/azure-openai-to-responses/` uporabljena za usmerjanje selitve API-ja.

### Spremenjeno

- **Chat Completions API → Responses API** v vseh primerih klepeta v Python in TypeScript
  (`client.responses.create(...)` → `response.output_text`), vključno z lekcijami 04, 06, 07, 11,
  15 in 18 ter njihovimi datotekami README.
- **GitHub Models → Microsoft Foundry Models** skozi besedilo, povezave in primere. GitHub Models
  se ukine konec julija 2026; primeri zdaj kažejo na katalog modelov Microsoft Foundry in uporabljajo
  te `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` spremenljivke okolja.
- **`.env.copy`, `AGENTS.md`, dokumentacija ponudnikov** posodobljena, da odraža, da je Azure OpenAI zdaj del
  Microsoft Foundry, privzeta različica API-ja pa je bila zvišana na `2024-10-21`.
- **Primeri v TypeScriptu** (lekcije 06, 07, 08, 11) so prešli z opuščenega `@azure/openai`
  beta SDK-ja na `openai` paket (aplikacije za klepet uporabljajo API Responses; aplikacija za iskanje pa uporablja odjemalca za
  vdelave).
- **.NET zvezki** (`dotnet/*.dib`) uporabljajo enotno `Azure.AI.OpenAI` **2.1.0**: lekciji 06 in 07
  uporabljata `ChatClient` API `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), lekcija 08 pa
  lekcija 09 uporablja `ImageClient` (`GenerateImage`) z `gpt-image-1`, s čimer nadomešča zastareli
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` iz `1.0.0-beta.9`.
- **Posodobitev imen izdelkov**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lekcije 14, 16, 17) in »Bing« → **Microsoft Copilot** (lekcija 12), kjer so se ta imena nanašala na
  trenutne izdelke.
- **DevContainer** (`.devcontainer/`) zdaj vključuje Pylance, Black, Ruff, ESLint, Prettier in Copilot
  razširitve, omogoča oblikovanje ob shranjevanju in namešča `ruff`, `black`, `mypy`ter `pytest` preverjanja CI
  je mogoče ponoviti lokalno.
- **Ustvarjanje slik** (lekcija 09) priporoča `gpt-image-1` za Azure (je katalog Azure odstranil
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** posodobljeno, da odraža opravljeno delo (migracijo API-ja, CI,
  DevContainer, teste) in aktualna dejstva (prevode samodejno ustvarja
  Azure Co-op Translator; API Assistants je nadomestil API Responses).

### Popravljeno

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` zdaj vrne
  prazen niz za vhod, ki vsebuje samo presledke, namesto da bi sprožilo napako »prekratko« (skladno z
  `None` primerom). Odkrito in pokrito z novim naborom testov.
- **Vzorci slik v lekciji 09** — odpravljene so bile dejanske napake: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  in spremenljivka, ki je zakrivala `openai` modul.
- **Zvezek RAG za lekcijo 15** — popravljena nastavitev odjemalca, zamenjava odstranjenega `DataFrame.append`
  z `pd.concat`, posodobljena pa je bila tudi uporaba zastarelega SDK-ja.
- Zastarela / ukinjena imena modelov (`gpt-3.5-turbo`, `gpt-35-turbo`) so bila nadomeščena z `gpt-4o-mini`
  v aktivnih primerih; zgodovinski rezultati fine-tuninga v lekciji 18 so bili ohranjeni in označeni
  namesto da bi jih prepisali.

### Zastarele / Opombe

- **Vzorci Microsoft Foundry Models** ki uporabljajo `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — ti `githubmodels-*` ter `js-githubmodels` vzorci in lekcije 19, 20,
  ter 21 — še vedno uporabljajo Model Inference API, ki **ne** podpira API Responses. Ti so
  namenoma ostali pri tem SDK-ju.
- `AzureOpenAI()` je namenoma ohranjen tam, kjer je še vedno primeren (vdelave in ustvarjanje slik),
  saj ti postopki niso del selitve na API Responses.
- `text-embedding-ada-002` sklici se ohranijo, kadar je od njih odvisen vnaprej izračunan indeks vdelav.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->