# Dnevnik promjena

Sve značajne promjene u obrazovnom programu Generative AI for Beginners dokumentirane su u ovoj datoteci.

Format se temelji na [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Budući da je ovo
obrazovni program, a ne softverski paket s verzijama, unosi su grupirani po datumu.

## [2026-12-04] — Ažuriranje razvoja agenata u lekciji 17

### Promijenjeno

- Microsoft Agent Framework postao je glavni okvir u lekciji 17, zamjenjujući zastarjele
  vodiče za izvršitelje i istraživačke projekte sadržajem o Foundry Models, upravljanim
  životnim ciklusima agenata, dopuštenjima za alate, opažljivosti i tijeku rada obrazovnog startupa.
- Dodani su primjeri za Python 3.11+ s fiksiranim verzijama ovisnosti i ekvivalent za .NET koji upotrebljava Entra ID, tipizirane alate
  i trajno pohranjene sesije; ažurirane su zajedničke upute za postavljanje i alternativni tekst slika.
- Generirani prijevodi i metapodaci slika označeni su za ponovno generiranje putem tijeka rada;
  prevedene datoteke ostaju nepromijenjene.

## [2026-11-03] — Migracija s ukinutog Azure AI Inference SDK-a

### Promijenjeno

- Beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK
  [ukinut je 26. 8. 2026.](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Primjeri za Microsoft Foundry Models u lekcijama 04, 06, 07, 08, 11 i 21 (`githubmodels-*` i
  `js-githubmodels`) sada upotrebljavaju stabilni `openai` SDK s Foundry `/openai/v1/` krajnjom točkom:
  `client.responses.create()` za `gpt-5-mini`, i `client.chat.completions.create()` za
  Llama `temperature` demonstracije i modele Llama u lekciji 21. Primjer pozivanja alata u JS-u u lekciji 11 sada upotrebljava
  Responses API `function_call` / `function_call_output` stavke.
- `AZURE_INFERENCE_ENDPOINT` sada je osnovni URL resursa Foundry
  (`https://<resource-name>.services.ai.azure.com`, bez `/models` sufiksa); primjeri dodaju `/openai/v1/`.
- Uklonjen je `azure-ai-inference` iz `requirements.txt`, `pyproject.toml`i okruženja razvojnog spremnika
  te `@azure-rest/ai-inference` / `@azure/core-auth` iz korijenske datoteke i
  `js-githubmodels` `package.json` datoteka. Najniža verzija Python `openai` povećana je na `>=1.66.0` (Responses API).

## [2026-07-16] — Provjera sadržaja i slikovni resursi lekcije 09

### Promijenjeno

- **Lekcija 10 (AI aplikacije s malo kodiranja):** ažurirane su dvije poveznice na ukinuti `docs.microsoft.com/powerapps/...` Dataverse
  na trenutačni `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (provjereno aktivan).
- **Lekcija 17 (AI agenti):** osuvremenjen je zastarjeli primjer modela (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) i zamjenski naziv implementacije u primjeru za Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Korijenski `README.md`:** dodan je nedostajući `?WT.mc_id=academic-105485-koreyst` ID za praćenje u
  *Microsoft for Startups* poveznicu.
- **Slikovni resursi lekcije 09** ponovno su generirani s `gpt-image` modelom: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`i
  `images/startup.png` (par prije/poslije za primjer uređivanja izrađen je stvarnim
  `client.images.edit` pozivom s generiranom maskom).

### Provjereno

- Pregledane su README datoteke za lekcije 01, 03, 05, 12, 14 i 16 — sve su ažurne (točni Microsoft Foundry
  nazivi i poveznice); promjene nisu potrebne.
- Provedena je potpuna provjera svih 41 Markdown datoteka u repozitoriju (prijevodi su isključeni) za
  zastarjele putanje dokumentacije, `/en-us/` Microsoftove lokalne oznake, zastarjele nazive proizvoda/modela, nedostajuće
  ID-ove za praćenje i neispravne relativne poveznice/slike. Samo je nedostajući *Microsoft for Startups* ID za praćenje zahtijevao
  ispravak; sve ostale oznake potvrđene su kao lažno pozitivne (automatski generirane poveznice na prijevode,
  zakomentirani rezervirani elementi i strukturni URL-ovi `/en/` trećih strana).

## [2026-07-15] — Lekcija 09 (Slikovne aplikacije) prepisana za modele GPT Image

### Promijenjeno

- **Prepisana lekcija 09 „Izrada aplikacija za generiranje slika"** oko trenutačne **`gpt-image`**
  obitelji modela (zadani **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` također općenito dostupni), čime je zamijenjen
  zastarjeli sadržaj za DALL·E 2/3. Ključni ispravci:
  - `gpt-image` modeli vraćaju sliku kao **base64 (`b64_json`)**, a ne URL. Svi primjeri ažurirani su tako da upotrebljavaju
    `base64.b64decode(...)` umjesto preuzimanja `url` s pomoću `requests`.
  - Verzija slikovnog API-ja povećana je na `2025-04-01-preview`.
  - Zamijenjen je izmišljeni odjeljak o „temperaturi” (slikovni modeli ne prihvaćaju `temperature`) i
    sadržaj o slikovnim **varijacijama** koje podržava samo DALL·E 2 odjeljkom o **uređivanju slika** (maska/popunjavanje slike) .
  - Ažurirani su `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, obje
    bilježnice sa zadacima (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)i .NET `.dib` bilježnica.

### Uklonjeno

- Izbrisani su zastarjeli primjeri `python/aoai-app-variation.py` i `python/oai-app-variation.py` .
  (`images.create_variation` podržava samo DALL·E 2 i ne podržava ga `gpt-image`).
- Izbrisana su 4 nepovezana slikovna resursa vezana uz uklonjeni odjeljak za usporedbu temperatura
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Uklonjena je nepotrebna `requests` ovisnost iz Python primjera i zahtjeva lekcije.

### Provjereno

- Pokrenut je `aoai-app.py` od početka do kraja s implementiranim `gpt-image-1.5` modelom i potvrđeno je da base64
  dekodiranje/spremanje proizvodi PNG. Potvrđeno je da su bilježnice valjani JSON.

## [2026-07-14] — Ažuriranje zadanog modela i smjernice za modele za zaključivanje

### Promijenjeno

- **Zadani model za razgovor `gpt-4o-mini` → `gpt-5-mini`** u svim izvršivim primjerima,
  dokumentaciji i konfiguraciji obrazovnog programa. Razlog je status životnog ciklusa modela: na platformi Microsoft Foundry
  `gpt-4o-mini` (ukida se 1. 10. 2026.) i cijela `gpt-4.1` obitelj (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, ukida se 14. 10. 2026.) imaju status **u postupku ukidanja**, dok je **obitelj GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) općenito dostupna** (ukida se 6. 2. 2027.). Ažurirano:
  - `.env.copy`, `00-course-setup/03-providers.md` (preporučena implementacija i `az cognitiveservices`
    naredbe za implementaciju)te README datoteke za lekcije 04, 06, 07 i 15.
  - Python primjeri u lekciji 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) i skripte lekcije 08.
  - TypeScript / JavaScript primjeri u lekcijama 06, 07 i 11 te `.dib` .NET bilježnice za
    lekcije 06 i 07.
  - Bilježnice sa zadacima u lekcijama 04, 06, 07 i 11 (ćelije s kodom)te `shared/python/api_utils.py`
    primjeri u dokumentacijskim nizovima.
- **Smjernice za parametre modela za zaključivanje (novo).** `gpt-5-mini` je model za *zaključivanje* i **ne**
  podržava `temperature`/`top_p`, a upotrebljava `max_completion_tokens` (dovršavanje razgovora) /
  `max_output_tokens` (Responses API) umjesto `max_tokens`. Sukladno tomu:
  - Uklonjen je `temperature`/`top_p`/`max_tokens` iz primjera koji sada zadano upotrebljavaju `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, README za RAG u lekciji 15).
  - Dodana je napomena **"Modeli za zaključivanje ne upotrebljavaju `temperature`"** u lekciju 06, koja objašnjava da se
    modeli za zaključivanje usmjeravaju s pomoću **oblikovanja upita i kontrola zaključivanja** umjesto
    parametara uzorkovanja, dok `temperature`/`top_p` ostaju valjani za modele koji ne zaključuju
    (GPT-4.x, Mistral, Llama, Phi, otvoreni modeli).
- **`gpt-5-mini` ne upotrebljava se u vodiču za fino podešavanje (lekcija 18).** GPT-5 podržava samo
  fino podešavanje potkrepljivanjem (RFT); vodič za nadzirano fino podešavanje u lekciji 18 (SFT) zadržava
  `gpt-4.1-mini`, koji podržava SFT/DPO.
- **Demonstracije temperature upotrebljavaju model Llama.** Radi nastavka podučavanja `temperature` (koji modeli za zaključivanje
  odbijaju), `Llama-3.3-70B-Instruct` model upotrebljava se putem krajnje točke Foundry Models. Dodana je nova
  `AZURE_INFERENCE_CHAT_MODEL` varijabla u `.env.copy`;/06 `githubmodels` bilježnice lekcije 04 i
  primjer `06` `js-githubmodels` čitaju je (uz zamjensku vrijednost `Llama-3.3-70B-Instruct`) i zadržavaju svoje
  `temperature`/`top_p`/`max_tokens` demonstracije.
- **JS / .NET primjeri ažurirani za GPT-5.** Uklonjen je `temperature`/`top_p`/`max_tokens` iz GPT-5
  primjera (`06` `recipe-app` TypeScript, `06` `.dib` .NET — u kojem se povećava i `MaxOutputTokenCount`
  kako se izlaz zaključivanja ne bi skratio). Primjer `06` `js-githubmodels` sada upotrebljava Llamu kako bi zadržao svoju
  demonstraciju temperature. `.dib` navodi da je `Azure.AI.Inference` s modelom Llama način za
  demonstriranje `Temperature` u .NET-u.
- Zadržani su `gpt-4o-mini` / `gpt-5-mini` ondje gdje su i dalje točni: `tiktoken` reference za kodiranje tokena
  popisi dostupnosti u katalogu modela i govorni modeli lekcije 02 (`gpt-4o-transcribe`).
- Primjeri u lekcijama 20 (Mistral) i 21 (Meta) zadržavaju `temperature`/`max_tokens` jer su namijenjeni
  Mistral/Llama modelima koji podržavaju te parametre.

## [2026-07-06] — Osuvremenjivanje sadržaja

Opsežno ažuriranje radi održavanja točnosti obrazovnog programa za 2026.: moderni API-ji, trenutačni nazivi proizvoda i
modela, ažurirane smjernice za pružatelje usluga i novi alati za razvojno iskustvo.

### Dodano

- **Microsoft Agent Framework** odjeljak u lekciji `17-ai-agents` koji obuhvaća pojedinačne agente za razgovor,
  alate/pozivanje funkcija, Azure OpenAI (Microsoft Foundry) konfiguraciju i orkestraciju
  tijekova rada s više agenata (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** dokumentiran kao izvanmrežni / pružatelj na uređaju (uz Ollamu) u
  `00-course-setup/03-providers.md` i lekciji `19-slm`.
- **Tijekovi rada za kontinuiranu integraciju**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (obavezno za održavani `shared/`
    modul, savjetodavno za ostatak obrazovnog programa), savjetodavna provjera ESLintom i pytest zadatak.
  - `.github/workflows/security.yml` — analiza CodeQL (Python + JavaScript/TypeScript) i
    pregled ovisnosti u zahtjevima za povlačenje.
- **Skup testova** u `tests/` — 41 pytest test koji pokriva zajednički pomoćni modul.
- **Vještina migracije s Azure OpenAI na Responses API** u
  `.github/skills/azure-openai-to-responses/` upotrebljava se za usmjeravanje migracije API-ja.

### Promijenjeno

- **Chat Completions API → Responses API** u svim Python i TypeScript primjerima za razgovor
  (`client.responses.create(...)` → `response.output_text`), uključujući lekcije 04, 06, 07, 11,
  15 i 18 te njihove README datoteke.
- **GitHub Models → Microsoft Foundry Models** u tekstu, poveznicama i primjerima. GitHub Models
  prestaje s radom krajem srpnja 2026.; primjeri sada upućuju na katalog modela Microsoft Foundry i koriste
  varijable `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` okruženja.
- **`.env.copy`, `AGENTS.md`, i dokumentacija pružatelja usluga** ažurirani su kako bi odražavali da je Azure OpenAI sada dio
  platforme Microsoft Foundry, a zadana verzija API-ja podignuta je na `2024-10-21`.
- **Primjeri za TypeScript** (lekcije 06, 07, 08, 11) prešli su sa zastarjelog `@azure/openai`
  beta SDK-a na `openai` paket (aplikacije za čavrljanje koriste Responses API; aplikacija za pretraživanje koristi
  klijent za ugradnje).
- **.NET bilježnice** (`dotnet/*.dib`) standardizirane su na `Azure.AI.OpenAI` **2.1.0**: lekcije 06 i 07
  koriste `ChatClient` API, lekcija 08 koristi `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), a
  lekcija 09 koristi `ImageClient` (`GenerateImage`) s `gpt-image-1`, čime se zamjenjuju zastarjeli
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` iz `1.0.0-beta.9`.
- **Modernizacija naziva proizvoda**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lekcije 14, 16, 17) i "Bing" → **Microsoft Copilot** (lekcija 12), gdje su se ti nazivi odnosili na
  trenutačne proizvode.
- **DevContainer** (`.devcontainer/`) sada uključuje proširenja Pylance, Black, Ruff, ESLint, Prettier i Copilot,
  omogućuje formatiranje pri spremanju i instalira `ruff`, `black`, `mypy`, i `pytest` kako bi se CI
  provjere mogle ponoviti lokalno.
- **Generiranje slika** (lekcija 09) preporučuje `gpt-image-1` za Azure (Azureov katalog više ne sadrži
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** ažuriran kako bi odražavao dovršeni rad (migracija API-ja, CI,
  DevContainer, testovi) i trenutačne činjenice (prijevodi se automatski izrađuju pomoću alata
  Azure Co-op Translator; Responses API zamijenio je Assistants API).

### Ispravljeno

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` sada vraća
  prazan niz za unos koji sadrži samo bjeline umjesto da prijavi pogrešku "prekratko" (u skladu s ponašanjem za
  `None` ulaz). Otkriveno i obuhvaćeno novim skupom testova.
- **Primjeri slika u lekciji 09** — ispravljene su stvarne pogreške: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  i varijabla koja je zasjenjivala `openai` modul.
- **RAG bilježnica u lekciji 15** — popravljeno je postavljanje klijenta, uklonjeni `DataFrame.append`
  zamijenjen je s `pd.concat`, a upotreba zastarjelog SDK-a modernizirana je.
- Zastarjeli / povučeni nazivi modela (`gpt-3.5-turbo`, `gpt-35-turbo`) zamijenjeni su nazivom `gpt-4o-mini`
  u aktivnim primjerima; povijesni izlazi finog podešavanja u lekciji 18 sačuvani su i označeni
  umjesto da budu prepisani.

### Zastarjelo / Napomene

- **Primjeri za Microsoft Foundry Models** koji koriste SDK `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — primjeri `githubmodels-*` i `js-githubmodels` te lekcije 19, 20
  i 21 — ostaju na Model Inference API-ju, koji **ne** podržava Responses API. Oni su
  namjerno ostavljeni na tom SDK-u.
- `AzureOpenAI()` namjerno je zadržan ondje gdje je i dalje prikladan (ugradnje i generiranje slika),
  jer ti tijekovi rada nisu dio migracije na Responses API.
- `text-embedding-ada-002` reference zadržane su ondje gdje o njima ovisi unaprijed izračunati indeks ugradnji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->