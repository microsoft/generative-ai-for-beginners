# Dnevnik sprememb

V tej datoteki so dokumentirane vse pomembne spremembe učnega načrta Generative AI for Beginners.

Oblika temelji na [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Ker gre za
učni načrt in ne za programski paket z različicami, so vnosi razvrščeni po datumu.

## [2026-12-04] — Osvežitev razvoja agentov v lekciji 17

### Spremenjeno

- Microsoft Agent Framework je postal primarni ogrodje v lekciji 17, ki nadomešča zastarele
  vadnice za executor in raziskovalne projekte z rešitvami Foundry Models, upravljanimi življenjskimi cikli agentov,
  dovoljenji za orodja, opazljivostjo in potekom dela za izobraževalno zagonsko podjetje.
- Dodani so vzorci za Python 3.11+ z zaklenjenimi različicami in ustrezna različica za .NET, ki uporablja Entra ID, tipizirana orodja
  in trajne seje; posodobljena so skupna navodila za nastavitev in nadomestno besedilo slik.
- Označeni so bili ustvarjeni prevodi in metapodatki slik za ponovno ustvarjanje v poteku dela;
  prevedene datoteke ostanejo nespremenjene.

## [2026-11-03] — Prehod z ukinjenega Azure AI Inference SDK

### Spremenjeno

- Beta različica `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK je bila
  [ukinjena 26. 8. 2026](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Vzorci Microsoft Foundry Models v lekcijah 04, 06, 07, 08, 11 in 21 (`githubmodels-*` ter
  `js-githubmodels`) zdaj uporabljajo stabilni `openai` SDK z uporabo končne točke Foundry `/openai/v1/` :
  `client.responses.create()` za `gpt-5-mini`, in `client.chat.completions.create()` za
  Llama `temperature` predstavitve in modele Llama v lekciji 21. Vzorec JS za klicanje orodij v lekciji 11 zdaj uporablja
  Responses API `function_call` / `function_call_output` elemente.
- `AZURE_INFERENCE_ENDPOINT` je zdaj osnovni URL vira Foundry
  (`https://<resource-name>.services.ai.azure.com`, brez `/models` pripone); vzorci dodajo `/openai/v1/`.
- Odstranjeno `azure-ai-inference` iz `requirements.txt`, `pyproject.toml`, vsebnika za razvoj
  okolja ter `@azure-rest/ai-inference` / `@azure/core-auth` iz korena in datotek
  `js-githubmodels` `package.json` . Najnižja različica Pythona je bila zvišana `openai` na `>=1.66.0` (Responses API).

## [2026-07-16] — Preverjanje vsebine + slikovna sredstva za lekcijo 09

### Spremenjeno

- **Lekcija 10 (aplikacije umetne inteligence z malo kode):** posodobljeni sta bili dve zastareli povezavi do `docs.microsoft.com/powerapps/...` Dataverse
  s trenutnimi `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (preverjenimi delujočimi).
- **Lekcija 17 (agentov umetne inteligence):** posodobljen je bil zastarel primer modela (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) in nadomestno ime uvedbe v vzorcu Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **V korenu `README.md`:** dodana je bila manjkajoča `?WT.mc_id=academic-105485-koreyst` ID za sledenje povezavi do
  *Microsoft for Startups* .
- **Slikovna sredstva za lekcijo 09** so bila znova ustvarjena z `gpt-image` modelom: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, in
  `images/startup.png` (par slik pred/po v primeru urejanja je bil ustvarjen z resničnim/klicem
  `client.images.edit` z ustvarjeno masko).

### Preverjeno

- Pregledani so bili README-ji za lekcije 01, 03, 05, 12, 14 in 16 — vsi so aktualni (z ustreznim poimenovanjem in povezavami za Microsoft Foundry
  in); spremembe niso bile potrebne.
- Izvedeno je bilo celovito preverjanje Markdowna v vseh 41 datotekah Markdown v repozitoriju (prevodi so izključeni) glede
  zastarelih poti do dokumentacije, `/en-us/` jezikovnih različic Microsoft, zastarelih imen/modelov izdelkov, manjkajočih ID-jev za sledenje
  in nedelujočih relativnih povezav/do slik. Odpravljiva je bila samo ena vrzel: manjkajoči ID za sledenje *Microsoft for Startups* ;
  vse druge oznake so se izkazale za lažno pozitivne (povezave do samodejno ustvarjenih prevodov,
  zakomentirana nadomestna besedila in strukturni URL-ji tretjih oseb `/en/` so bili lažno pozitivni).

## [2026-07-15] — Lekcija 09 (Uporabe slik) Prenova za GPT Image Models

### Spremenjeno

- **Prenovljena je bila lekcija 09 »Ustvarjanje aplikacij za generiranje slik"** z uporabo aktualne **`gpt-image`**
  družine modelov (privzeti **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` pa je tudi splošno dostopen), pri čemer je bila zamenjana
  vsebina o zastarelih modelih DALL·E 2/in 3. Ključni popravki:
  - `gpt-image` modeli vrnejo sliko kot **base64 (`b64_json`)**, in ne kot URL. Vsi vzorci so posodobljeni tako, da namesto prenosa
    `base64.b64decode(...)` uporabljajo `url` z `requests`.
  - Različica API-ja za slike je bila zvišana na `2025-04-01-preview`.
  - Odstranjen je bil izmišljeni razdelek o »temperaturi« (modeli za slike ne uporabljajo `temperature`) vsebina o različicah slik, ki so bile na voljo samo za
    DALL·E 2 **in** nadomeščena z razdelkom o **urejanju slik** (z masko/inpainting) .
  - Posodobljeni so bili `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, oba
    zvezka z nalogami (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)in zvezek za .NET `.dib` .

### Odstranjeno

- Izbrisani so bili zastareli `python/aoai-app-variation.py` in `python/oai-app-variation.py` vzorci
  (`images.create_variation` so na voljo samo za DALL·E 2 in niso podprti z `gpt-image`).
- Izbrisana so bila 4 osirotela slikovna sredstva, povezana z odstranjenim razdelkom za primerjavo temperature
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Odstranjena je bila nepotrebna `requests` odvisnost iz vzorcev in datotek requirements za lekcijo.

### Preverjeno

- Preizkušeno je bilo `aoai-app.py` od začetka do konca z uvedenim `gpt-image-1.5` modelom, potrjeno pa je bilo, da dekodiranje base64
  in shranjevanje/ustvari datoteko PNG. Potrjeno je bilo, da so zvezki veljaven JSON.

## [2026-07-14] — Posodobitev privzetega modela + navodila za modele za sklepanje

### Spremenjeno

- **Privzeti model za klepet `gpt-4o-mini` → `gpt-5-mini`** v izvajalnih vzorcih učnega načrta,
  dokumentaciji in konfiguraciji. Povod za to je bilo stanje življenjskega cikla modelov: v Microsoft Foundryju se
  `gpt-4o-mini` (preneha uporabljati 1. 10. 2026) in celotna družina `gpt-4.1` modelov (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`prenehata uporabljati 14. 10. 2026) v primerjavi z modelom, ki je **v postopku opuščanja**, medtem ko je **družina GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) splošno dostopna** (preneha uporabljati 6. 2. 2027). Posodobljeni so bili:
  - `.env.copy`, `00-course-setup/03-providers.md` (priporočena uvedba in `az cognitiveservices`
    ukazi za uvedbo), ter README-ji za lekcije 04, 06, 07 in 15.
  - Vzorci za Python v lekciji 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) in skripti za lekcijo 08.
  - TypeScript / Vzorci za JavaScript v lekcijah 06, 07 in 11 ter `.dib` zvezki za .NET v
    lekcijah 06 in 07.
  - Zvezki z nalogami v lekcijah 04, 06, 07 in 11 (celice s kodo), ter `shared/python/api_utils.py`
    primeri v docstringih.
- **Navodila za parametre modelov za sklepanje (novi).** `gpt-5-mini` je *model za sklepanje* : ne **podpira**
  in uporablja `temperature`/`top_p`namesto tega uporablja `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) namesto `max_tokens`. Zato so bile izvedene naslednje spremembe:
  - Odstranjeni so bili `temperature`/`top_p`/`max_tokens` iz vzorcev, ki zdaj privzeto uporabljajo `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, ter iz README-ja za RAG v lekciji 15).
  - Dodana je bila opomba **"Modeli za sklepanje ne uporabljajo `temperature`"** v lekcijo 06, ki pojasnjuje, da se
    modeli za sklepanje usmerjajo z **inženiringom pozivov in kontrolniki sklepanja** namesto z
    nastavitvami vzorčenja, medtem ko `temperature`/`top_p` ostanejo veljavni za modele, ki niso namenjeni sklepanju
    (GPT-4.x, Mistral, Llama, Phi in odprti modeli).
- **`gpt-5-mini` se ne uporablja v vadnici za fino prilagajanje (lekcija 18).** GPT-5 podpira samo
  fino prilagajanje s spodbujevanjem (RFT); vodič po nadzorovanem finem prilagajanju v lekciji 18 (SFT) še naprej uporablja
  `gpt-4.1-mini`, ki podpira SFT/in DPO.
- **Predstavitve temperature uporabljajo model Llama.** Da bi še naprej prikazovali `temperature` (katere modele za sklepanje
  zavrnejo), se model `Llama-3.3-70B-Instruct` uporablja prek končne točke Foundry Models. Dodana je bila nova
  `AZURE_INFERENCE_CHAT_MODEL` spremenljivka v `.env.copy`; zvezki za lekcijo 04 in/06 `githubmodels` vzorec
  jo `06` `js-githubmodels` uporabljata (s privzeto vrednostjo `Llama-3.3-70B-Instruct`) in ohranjata svoje
  `temperature`/`top_p`/`max_tokens` predstavitve.
- **JS / Vzorci za .NET, posodobljeni za GPT-5.** Odstranjeni so bili `temperature`/`top_p`/`max_tokens` iz vzorcev za GPT-5
  za (`06` `recipe-app` TypeScript, `06` `.dib` .NET – kar obenem zviša `MaxOutputTokenCount`
  da izpis sklepanja ne bo skrajšan). `06` `js-githubmodels` Vzorec
  za temperaturo zdaj uporablja Llama, da ohrani svojo `.dib` Opombe pojasnjujejo, da `Azure.AI.Inference` in model Llama omogočata
  prikaz `Temperature` v .NET.
- Ohranjeni so bili `gpt-4o-mini` / `gpt-5-mini` tam, kjer so še vedno pravilni: `tiktoken` sklici na kodiranje žetonov
  seznami razpoložljivosti v katalogu modelov in modeli za govor v lekciji 02 (`gpt-4o-transcribe`).
- Lekcija 20 o modelu (Mistral) in lekcija 21 o modelu (Meta) ohranjata `temperature`/`max_tokens` parametre,
  ki jih podpirajo modeli/Mistral in Llama.

## [2026-07-06] — Osvežitev posodobitve vsebine

Obsežna osvežitev za zagotavljanje točnosti učnega načrta za leto 2026: sodobni API-ji, aktualna imena izdelkov in
modelov, posodobljena navodila za ponudnike ter nova orodja za razvijalsko izkušnjo.

### Dodano

- **Microsoft Agent Framework** razdelek v lekciji `17-ai-agents` o enojnih klepetalnih agentih,
  orodjih,/klicanju funkcij, Azure OpenAI, (Microsoft Foundry,) konfiguraciji in orkestraciji potekov dela z več agenti
  in (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** je dokumentiran kot ponudnik za uporabo brez povezave / na napravi, (poleg Ollama) v lekciji
  `00-course-setup/03-providers.md` in lekciji `19-slm`.
- **Poteki dela za neprekinjeno integracijo**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (se uveljavljata v vzdrževanem `shared/`
    modulu, v preostalem učnem načrtu pa sta svetovalna preverjanja), poleg svetovalnega preverjanja ESLint in opravila pytest.
  - `.github/workflows/security.yml` — Analiza CodeQL (za Python + JavaScript,/TypeScript) in
    pregled odvisnosti ob zahtevah za spajanje.
- **Zbirka testov** z uporabo `tests/` — 41 testov pytest, ki pokrivajo modul skupnih pripomočkov.
- **Veščina za selitev iz Azure OpenAI → Responses API** z uporabo
  `.github/skills/azure-openai-to-responses/` za usmerjanje selitve API-ja.

### Spremenjeno

- **Chat Completions API → Responses API** v vseh vzorcih klepeta za Python in TypeScript
  (`client.responses.create(...)` → `response.output_text`), vključno z lekcijami 04, 06, 07, 11,
  15 in 18 ter njihovimi README-ji.
- **GitHub Models → Microsoft Foundry Models** v celotnem besedilu, povezavah in vzorčnih primerih. GitHub Models
  bo ukinjen konec julija 2026; vzorčni primeri zdaj kažejo na katalog modelov Microsoft Foundry in uporabljajo
  spremenljivki `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` okolja.
- **`.env.copy`, `AGENTS.md`, dokumentacija ponudnika pa** je posodobljena, da odraža, da je Azure OpenAI zdaj del
  Microsoft Foundry, privzeta različica API-ja pa je bila zvišana na `2024-10-21`.
- **Vzorčni primeri TypeScript** (lekcije 06, 07, 08, 11) so bili preneseni z zastarelega `@azure/openai`
  beta SDK-ja na paket `openai` package (aplikacije za klepet uporabljajo Responses API; iskalna aplikacija pa uporablja odjemalca
  embeddings).
- **.Zvezki .NET** (`dotnet/*.dib`) so bili poenoteni z `Azure.AI.OpenAI` **2.1.0**: lekciji 06 in 07
  uporabljata `ChatClient` API, lekcija 08 pa uporablja `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), lekcija
  09 pa uporablja `ImageClient` (`GenerateImage`) z `gpt-image-1`, s čimer nadomešča zastareli
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` iz `1.0.0-beta.9`.
- **Posodobitev imen izdelkov**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lekcij 14, 16, 17) in »Bing« → **Microsoft Copilot** (lekcija 12), kjer so se ta imena nanašala na
  trenutne izdelke.
- **DevContainer** (`.devcontainer/`) zdaj vključuje Pylance, Black, Ruff, ESLint, Prettier in razširitve Copilot
  omogoča formatiranje ob shranjevanju in namesti `ruff`, `black`, `mypy`, zato je mogoče `pytest` preverjanja CI
  ponoviti lokalno.
- **Ustvarjanje slik** (lekcija 09) priporoča `gpt-image-1` za Azure (je katalog Azure odstranil
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** posodobljeno, da odraža opravljeno delo (selitev API-ja, CI,
  DevContainer, testi) in aktualna dejstva (prevode samodejno ustvarja
  Azure Co-op Translator; API Assistants je nadomestil API Responses).

### Odpravljeno

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` zdaj vrne
  prazen niz za vhod, ki vsebuje samo presledke, namesto da bi sprožil napako »prekratko« (skladno s
  `None` primerom). Ugotovljeno in pokrito z novim naborom testov.
- **Vzorčni primeri slik v lekciji 09** — odpravljene so bile dejanske napake: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  in spremenljivka, ki je zasenčila `openai` modul.
- **Beležnica RAG v lekciji 15** — popravljena je bila nastavitev odjemalca, odstranjeni `DataFrame.append`
  je bil nadomeščen z `pd.concat`, uporaba zastarelega SDK-ja pa posodobljena.
- Zastarela / ukinjena imena modelov (`gpt-3.5-turbo`, `gpt-35-turbo`) so bila nadomeščena z `gpt-4o-mini`
  v aktivnih vzorčnih primerih; zgodovinski rezultati natančnega prilagajanja v lekciji 18 so bili ohranjeni in opremljeni z opombami
  namesto da bi bili prepisani.

### Zastarele / Opombe

- **Vzorčni primeri Microsoft Foundry Models** ki uporabljajo SDK `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — vzorčni primeri `githubmodels-*` in `js-githubmodels` ter lekcije 19, 20
  in 21 — še vedno uporabljajo API Model Inference, ki ne **podpira** API-ja Responses. Ti so
  namenoma še vedno vezani na ta SDK.
- `AzureOpenAI()` se namenoma ohranja tam, kjer je še vedno ustrezno (vdelave in ustvarjanje slik),
  saj ti poteki dela niso del selitve na API Responses.
- `text-embedding-ada-002` sklici so ohranjeni tam, kjer je od njih odvisen vnaprej izračunan indeks vdelav.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->