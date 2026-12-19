# Dnevnik promjena

Sve značajne promjene u nastavnom programu Generative AI for Beginners dokumentirane su u ovoj datoteci.

Format se temelji na [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Budući da je riječ o
nastavnom programu, a ne o softverskom paketu s verzijama, unosi su grupirani po datumu.

## [2026-12-04] — Osvježavanje razvoja agenata u lekciji 17

### Promijenjeno

- Microsoft Agent Framework postavljen je kao primarni okvir u lekciji 17, zamijenivši zastarjele vodiče za
  izvršitelje i istraživačke projekte vodičima za Foundry Models, upravljane životne cikluse
  agenata, dozvole za alate, mogućnost praćenja i tijek rada za obrazovni startup.
- Dodani su primjeri za Python 3.11+ s fiksiranom verzijom i ekvivalent za .NET koji upotrebljava Entra ID, tipizirane alate
  i trajne sesije; ažurirane su zajedničke upute za postavljanje i zamjenski tekst slika.
- Označeni su generirani prijevodi i metapodaci slika za ponovno generiranje tijeka rada;
  prevedene datoteke ostaju nepromijenjene.

## [2026-11-03] — Prelazak sa zastarjelog Azure AI Inference SDK-a

### Promijenjeno

- Beta-verzija `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK-a povučena je iz upotrebe
  [26. 8. 2026.](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Primjeri Microsoft Foundry Models u lekcijama 04, 06, 07, 08, 11 i 21 (`githubmodels-*` sada
  `js-githubmodels`) upotrebljavaju stabilni `openai` SDK s krajnjom točkom Foundry `/openai/v1/` :
  `client.responses.create()` za `gpt-5-mini`, i `client.chat.completions.create()` za
  Llama `temperature` demonstracije i modele Llama u lekciji 21. Primjer pozivanja alata JS u lekciji 11 sada upotrebljava
  stavke `function_call` / `function_call_output` .
- `AZURE_INFERENCE_ENDPOINT` sada je osnovni URL resursa Foundry
  (`https://<resource-name>.services.ai.azure.com`, bez `/models` sufiksa); primjeri dodaju `/openai/v1/`.
- Uklonjeni su `azure-ai-inference` iz `requirements.txt`, `pyproject.toml`, a razvojni spremnik
  okruženja, kao i `@azure-rest/ai-inference` / `@azure/core-auth` iz korijenskih datoteka i datoteka
  `js-githubmodels` `package.json` . Minimalna verzija Pythona podignuta je na `openai` za `>=1.66.0` (Responses API).

## [2026-07-16] — Provjera valjanosti sadržaja + slikovna sredstva za lekciju 09

### Promijenjeno

- **Lekcija 10 (AI aplikacije s malo koda):** ažurirane su dvije zastarjele poveznice na `docs.microsoft.com/powerapps/...` Dataverse
  aktualnim poveznicama na `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (potvrđene kao aktivne).
- **Lekcija 17 (AI agenti):** zastarjeli primjer modela moderniziran je (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) kao i naziv rezerviranog mjesta za implementaciju u primjeru Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Korijenska mapa `README.md`:** dodana je nedostajuća `?WT.mc_id=academic-105485-koreyst` oznaka za praćenje poveznici na
  *Microsoft for Startups* .
- **Slikovna sredstva za lekciju 09** ponovno su generirana pomoću `gpt-image` modela: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, a
  `images/startup.png` (par slika prije i poslije u primjeru uređivanja izrađen je stvarnim/pozivom
  `client.images.edit` s generiranom maskom).

### Provjereno

- Revidirane su datoteke README za lekcije 01, 03, 05, 12, 14 i 16 — sve su aktualne (i upotrebljavaju ispravno nazivlje i poveznice za Microsoft Foundry
  nazivlje i poveznice); nisu bile potrebne promjene.
- Provedena je potpuna provjera valjanosti Markdowna u svih 41 Markdown datoteka u repozitoriju (bez prijevoda) radi provjere
  zastarjelih putanja dokumentacije, `/en-us/` lokalizacija Microsofta, zastarjelih naziva proizvoda/i modela, nedostajućih oznaka za praćenje
  i neispravnih relativnih poveznica na/slike. Samo je jedan nedostatak *oznake za praćenje za Microsoft for Startups* bio potrebno ispraviti; sve ostale oznake bile su
  lažno pozitivni rezultati (automatski generiranih poveznica na prijevode,
  komentiranih rezerviranih mjesta i strukturnih URL-ova `/en/` trećih strana).

## [2026-07-15] — Lekcija 09 (Aplikacije za slike) Prerada za GPT Image Models

### Promijenjeno

- **Prerađena je lekcija 09 „Izrada aplikacija za generiranje slika"** tako da se temelji na aktualnoj **`gpt-image`**
  obitelji modela (prema zadanim postavkama **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` također je općenito dostupna), a sadržaj za
  zastarjele modele DALL·E 2/i 3 zamijenjen je. Glavni ispravci:
  - `gpt-image` modeli vraćaju sliku kao **base64 (`b64_json`)**, Svi su primjeri ažurirani tako da umjesto preuzimanja
    `base64.b64decode(...)` s adrese URL upotrebljavaju `url` s `requests`.
  - Verzija API-ja za slike ažurirana je na `2025-04-01-preview`.
  - Izmišljen odjeljak „temperature” zamijenjen je (modeli za slike ne prihvaćaju `temperature`) a
    sadržaj o varijacijama slika **samo za DALL·E-2** odjeljkom o **uređivanju slika** (maskama/i popunjavanju) .
  - Ažurirane su `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, obje
    bilježnice sa zadacima (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), kao i bilježnica za .NET `.dib` .

### Uklonjeno

- Izbrisan je zastarjeli primjer `python/aoai-app-variation.py` i `python/oai-app-variation.py` primjeri
  (`images.create_variation` odnosi se samo na DALL·E-2 i nije podržan na `gpt-image`).
- Izbrisana su 4 nepovezana slikovna sredstva vezana uz uklonjeni odjeljak za usporedbu temperature
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Uklonjena je nepotrebna `requests` ovisnost iz primjera za Python u lekciji i datoteke requirements.

### Provjereno

- Proveden je `aoai-app.py` cjelovit test s implementiranim modelom; potvrđeno je da tijek dekodiranja base64 `gpt-image-1.5` i spremanja
  stvara PNG datoteku. Potvrđeno je da su bilježnice valjani JSON./tijek spremanja

## [2026-07-14] — Ažuriranje zadanog modela + upute za modele s rezoniranjem

### Promijenjeno

- **Zadani model za razgovor `gpt-4o-mini` → `gpt-5-mini`** u izvršivim primjerima nastavnog programa,
  dokumentaciji i konfiguraciji. Razlog su bile promjene u životnom ciklusu modela: u Microsoft Foundryju
  `gpt-4o-mini` (povlači se iz upotrebe 1. 10. 2026.) a cijela `gpt-4.1` obitelj (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, povlači se iz upotrebe 14. 10. 2026.) modela **zastarijeva**, dok je **obitelj GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) općenito dostupna** (povlači se iz upotrebe 6. 2. 2027.). Ažurirani su:
  - `.env.copy`, `00-course-setup/03-providers.md` (preporučena implementacija i naredbe za `az cognitiveservices`
    implementaciju), kao i datoteke README za lekcije 04, 06, 07 i 15.
  - Primjeri za Python u lekciji 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) i skripte za lekciju 08.
  - Primjeri za TypeScript / i JavaScript u lekcijama 06, 07 i 11 te `.dib` bilježnice za .NET za
    lekcije 06 i 07.
  - Bilježnice sa zadacima u lekcijama 04, 06, 07 i 11 (ćelije koda), kao i `shared/python/api_utils.py`
    primjeri u docstringovima.
- **Upute za parametre modela s rezoniranjem (novi).** `gpt-5-mini` jest model *s rezoniranjem* ne **podržava**
  i upotrebljava `temperature`/`top_p`, umjesto toga, `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) umjesto `max_tokens`. U skladu s tim:
  - Uklonjeni su `temperature`/`top_p`/`max_tokens` iz primjera koji sada prema zadanim postavkama upotrebljavaju `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, kao i iz datoteke README za RAG u lekciji 15).
  - Dodana je bilješka **"Modeli s rezoniranjem ne upotrebljavaju `temperature`"** u lekciju 06 koja objašnjava da se
    modeli s rezoniranjem usmjeravaju pomoću **inženjerstva upita + kontrola rezoniranja** umjesto
    parametara uzorkovanja, dok `temperature`/`top_p` ostaju valjani za modele bez rezoniranja
    (GPT-4.x, Mistral, Llama, Phi, otvoreni modeli).
- **`gpt-5-mini` ne upotrebljava se za vodič za fino podešavanje (lekciji 18).** GPT-5 podržava samo
  fino podešavanje uz potkrepljujuće učenje (RFT); vodič za nadzirano fino podešavanje u lekciji 18 (SFT) zadržava
  `gpt-4.1-mini`, koji podržava SFT/i DPO.
- **Demonstracije temperature upotrebljavaju model Llama.** Kako bi se i dalje podučavalo `temperature` (što modeli s rezoniranjem
  odbijaju), model `Llama-3.3-70B-Instruct` upotrebljava se putem krajnje točke Foundry Models. Dodana je nova
  `AZURE_INFERENCE_CHAT_MODEL` varijabla u `.env.copy`; bilježnice za lekciju 04 i/06 `githubmodels` primjer
  za `06` `js-githubmodels` je čita (uz rezervnu vrijednost `Llama-3.3-70B-Instruct`) i zadržavaju svoje
  `temperature`/`top_p`/`max_tokens` demonstracije.
- **Primjeri za JS / i .NET ažurirani su za GPT-5.** Uklonjeni su `temperature`/`top_p`/`max_tokens` iz primjera za GPT-5
  primjera (`06` `recipe-app` TypeScript `06` `.dib` i .NET — čime se također povećava `MaxOutputTokenCount`
  kako se izlaz rezoniranja ne bi skratio). Primjer `06` `js-githubmodels` sada upotrebljava Llama kako bi zadržao svoju
  demonstraciju temperature. U `.dib` napomenama je navedeno da je `Azure.AI.Inference` + model Llama način da se
  demonstrira `Temperature` u .NET-u.
- Zadržane su `gpt-4o-mini` / `gpt-5-mini` na mjestima gdje su i dalje točne: `tiktoken` reference na kodiranje tokena
  popisi dostupnosti u katalogu modela i modeli govora u lekciji 02 (`gpt-4o-transcribe`).
- U lekciji 20 primjeri za (Mistral) i u lekciji 21 za (Meta) zadržavaju `temperature`/`max_tokens` jer su namijenjeni
  modelima Mistral/i Llama, koji podržavaju te parametre.

## [2026-07-06] — Osvježavanje modernizacije sadržaja

Opsežno osvježavanje radi točnosti nastavnog programa za 2026.: moderni API-ji, aktualni nazivi proizvoda i
modela, ažurirane upute za pružatelje usluga i novi alati za razvojno iskustvo.

### Dodano

- **Microsoft Agent Framework** odjeljak u lekciji `17-ai-agents` koji obuhvaća agente za pojedinačni razgovor,
  alate/pozivanje funkcija, Azure OpenAI (i konfiguraciju Microsoft Foundry te orkestraciju tijeka rada) s više agenata
  orkestracija tijeka rada (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** dokumentiran je kao izvanmrežni / pružatelj usluga na uređaju (uz Ollama) u
  `00-course-setup/03-providers.md` i lekciji `19-slm`.
- **Tijekovi rada za kontinuiranu integraciju**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (nametnuti su u održavanom `shared/`
    modulu i savjetodavno se primjenjuju u ostatku nastavnog programa), uz savjetodavnu provjeru ESLintom i posao pytest.
  - `.github/workflows/security.yml` — Analiza CodeQL (za Python + JavaScript/i) za TypeScript
    te provjera ovisnosti na zahtjevima za povlačenje.
- **Skup testova** ispod `tests/` — 41 pytest test za zajednički pomoćni modul.
- **Vještina za migraciju s Azure OpenAI → Responses API** ispod
  `.github/skills/azure-openai-to-responses/` upotrijebljena je za usmjeravanje migracije API-ja.

### Promijenjeno

- **Chat Completions API → Responses API** u svim primjerima za razgovor u Pythonu i TypeScriptu
  (`client.responses.create(...)` → `response.output_text`), uključujući lekcije 04, 06, 07, 11,
  15 i 18 te pripadajuće datoteke README.
- **GitHub Models → Microsoft Foundry Models** kroz tekst, poveznice i primjere. GitHub Models
  prestaje s radom krajem srpnja 2026.; primjeri sada upućuju na katalog modela Microsoft Foundry i upotrebljavaju
  potrebne `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` varijable okruženja.
- **`.env.copy`, `AGENTS.md`, a dokumentacija pružatelja** ažurirana je kako bi odražavala da je Azure OpenAI sada dio
  Microsoft Foundry, a zadana verzija API-ja podignuta je na `2024-10-21`.
- **Primjeri za TypeScript** (lekcije 06, 07, 08, 11) prebačene su sa zastarjelog `@azure/openai`
  beta SDK-a na `openai` paket (aplikacije za čavrljanje upotrebljavaju Responses API; aplikacija za pretraživanje upotrebljava
  klijent za ugradnje).
- **.bilježnice za .NET** (`dotnet/*.dib`) standardizirane su na `Azure.AI.OpenAI` **2.1.0**: lekcije 06 i 07
  upotrebljavaju `ChatClient` API, a lekcija 08 upotrebljava `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), a
  lekcija 09 upotrebljava `ImageClient` (`GenerateImage`) s `gpt-image-1`, zamjenjujući naslijeđeni
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` iz `1.0.0-beta.9`.
- **Modernizacija naziva proizvoda**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lekcije 14, 16, 17) i „Bing” → **Microsoft Copilot** (lekcija 12), gdje su se odnosili na
  trenutačne proizvode.
- **DevContainer** (`.devcontainer/`) sada uključuje Pylance, Black, Ruff, ESLint, Prettier i proširenje Copilot
  omogućuje formatiranje pri spremanju i instalira `ruff`, `black`, `mypy`, a `pytest` provjere
  CI-ja mogu se ponoviti lokalno.
- **Generiranje slika** (lekcija 09) preporučuje `gpt-image-1` za Azure (katalog Azure uklonio je
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** ažurirano kako bi odražavalo dovršeni posao (migracija API-ja, CI-
  a, DevContainer, testova) i aktualnih činjenica (prijevode automatski izrađuje
  Azure Co-op Translator; Assistants API zamijenjen je API-jem Responses).

### Ispravci

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` sada vraća
  prazan niz za unos koji sadrži samo razmake, umjesto da javlja pogrešku „prekratko” (u skladu sa
  `None` slučajem). Pronađeno i obuhvaćeno novim skupom testova.
- **Primjeri slika iz lekcije 09** — ispravljene su stvarne pogreške: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  i varijabla koja je zasjenjivala `openai` modul.
- **RAG bilježnica iz lekcije 15** — popravljeno je postavljanje klijenta, zamijenjen je uklonjeni `DataFrame.append`
  s `pd.concat`, a upotreba naslijeđenog SDK-a modernizirana je.
- Zastarjeli / povučeni nazivi modela (`gpt-3.5-turbo`, `gpt-35-turbo`) zamijenjeni su `gpt-4o-mini`
  u aktivnim primjerima; povijesni rezultati ugađanja modela u lekciji 18 sačuvani su i označeni
  umjesto da budu prepisani.

### Zastarjele / Napomene

- **Primjeri za Microsoft Foundry Models** koji upotrebljavaju `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` i `js-githubmodels` primjeri te lekcije 19, 20
  i 21 — i dalje upotrebljavaju Model Inference API, koji ne **podržava** Responses API. Ti su primjeri
  namjerno ostavljeni na tom SDK-u.
- `AzureOpenAI()` namjerno se zadržavaju ondje gdje su i dalje prikladne (ugradnje i generiranje slika),
  jer ti tijekovi rada nisu dio migracije na Responses API.
- `text-embedding-ada-002` reference se zadržavaju ondje gdje o njima ovisi unaprijed izračunani indeks ugradnji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->