# Jurnal de modificări

Toate modificările notabile aduse curriculumului Inteligență Artificială Generativă pentru Începători sunt documentate în acest fișier.

Formatul se bazează pe [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Deoarece acesta este un curriculum educațional și nu un pachet software cu versiuni, înregistrările sunt grupate după dată.






- Au fost adăugate exemple fixate pentru Python 3.11+ și un echivalent .NET care folosește Entra ID, instrumente tipizate și sesiuni persistente; ghidul de configurare comun și textul alternativ pentru imagini au fost actualizate.
- Au fost marcate traducerile generate și metadatele imaginilor pentru regenerarea fluxului de lucru; fișierele traduse rămân nemodificate.

- Au fost adăugate exemple fixe pentru Python 3.11+ și un echivalent .NET folosind Entra ID, unelte tipizate
  și sesiuni persistente; ghidul de configurare comun și textul alternativ al imaginilor au fost actualizate.
- Traducerile generate și metadatele imaginilor au fost marcate pentru regenerarea fluxului de lucru;
  fișierele traduse rămân nemodificate.

## [2026-11-03] — Migrați de pe SDK-ul Azure AI Inference retras

### Modificat

- SDK-ul beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) a fost
  [retras pe 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Mostrele Microsoft Foundry Models din lecțiile 04, 06, 07, 08, 11 și 21 (`githubmodels-*` și
  `js-githubmodels`) folosesc acum SDK-ul stabil `openai` împotriva endpoint-ului Foundry `/openai/v1/`:
  `client.responses.create()` pentru `gpt-5-mini` și `client.chat.completions.create()` pentru
  demo-urile Llama `temperature` și modelele Llama din lecția 21. Eșantionul de apelare a instrumentelor JS din lecția 11 folosește acum
  elementele Responses API `function_call` / `function_call_output`.
- `AZURE_INFERENCE_ENDPOINT` este acum URL-ul de bază al resursei Foundry
  (`https://<resource-name>.services.ai.azure.com`, fără sufix `/models`); mostrele adaugă `/openai/v1/`.
- A fost eliminat `azure-ai-inference` din `requirements.txt`, `pyproject.toml`, și din mediul containerului de dezvoltare,
  precum și `@azure-rest/ai-inference` / `@azure/core-auth` din fișierele rădăcină și
  `js-githubmodels` `package.json`. Pragul minim Python `openai` a fost ridicat la `>=1.66.0` (Responses API).

## [2026-07-16] — Validarea conținutului + resursele imaginii lecției 09

### Modificat

- **Lecția 10 (aplicații AI low-code):** actualizat două linkuri `docs.microsoft.com/powerapps/...` Dataverse
  retrase spre `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  curent (verificat live).
- **Lecția 17 (agenți AI):** modernizat un exemplu de model învechit (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) și un nume de implementare temporar în exemplul Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Root `README.md`:** adăugat ID-ul lipsă de urmărire `?WT.mc_id=academic-105485-koreyst` pentru
  linkul *Microsoft for Startups*.
- **Resursele imaginii lecției 09** regenerate cu modelul `gpt-image`: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png` și
  `images/startup.png` (perechea înainte/după din exemplul de editare a fost realizată printr-un apel real
  `client.images.edit` cu o mască generată).

### Validat

- Au fost auditate fișierele README pentru lecțiile 01, 03, 05, 12, 14 și 16 — toate actuale (denumiri și linkuri corecte Microsoft Foundry);
  nu sunt necesare modificări.
- A fost rulată o validare completă markdown pe toate cele 41 de fișiere markdown din depozit (excluzând traducerile) pentru
  căi de documentație învechite, `/en-us/` localizări Microsoft, nume de produs/model învechite, ID-uri de urmărire lipsă,
  și linkuri/imagine relative nefuncționale. Singura problemă identificată a fost lipsa unui ID de urmărire pentru *Microsoft for Startups*;
  toate celelalte semnale s-au dovedit a fi false pozitive (linkuri de traducere autogenerate,
  șabloane comentate și URL-uri structurale terțe `/en/`).

## [2026-07-15] — Rescriere lecția 09 (Aplicații imagine) pentru modelele GPT Image

### Modificat

- **Lecția 09 "Construirea aplicațiilor de generare a imaginii" a fost rescrisă** în jurul actualului **`gpt-image`**
  familia modelului (implicit **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` de asemenea GA), înlocuind
  conținutul vechi DALL·E 2/3. Corecții esențiale:
  - modelele `gpt-image` returnează imaginea ca **base64 (`b64_json`)**, nu un URL. Toate exemplele au fost actualizate să
    folosească `base64.b64decode(...)` în loc să descarce un `url` cu `requests`.
  - Versiunea API-ului pentru imagini a fost ridicată la `2025-04-01-preview`.
  - A fost înlocuită secțiunea fabricată "temperature" (modelele de imagine nu primesc `temperature`) și conținutul
    pentru **variații** de imagini exclusiv DALL·E-2 cu o secțiune de **editare a imaginii** (mască/pictură).
  - Au fost actualizate `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, atât
    caietele cu teme (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), cât și caietul .NET `.dib`.

### Eliminat

- Au fost șterse exemplele învechite `python/aoai-app-variation.py` și `python/oai-app-variation.py`
  (`images.create_variation` este exclusiv DALL·E-2 și nu este suportat de `gpt-image`).
- Au fost șterse 4 resurse de imagine orfane legate de secțiunea eliminată de comparare a temperaturii
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- A fost eliminată dependența inutilă `requests` din exemplele și cerințele Python ale lecției.

### Validat

- A fost rulat end-to-end `aoai-app.py` pe un model `gpt-image-1.5` implementat și s-a confirmat că fluxul de decodare/salvare base64
  generează un PNG. Caietele au fost confirmate ca fiind JSON valid.

## [2026-07-14] — Actualizare implicită model + Ghidare model de raționament

### Modificat

- **Modelul implicit de chat `gpt-4o-mini` → `gpt-5-mini`** în toate exemplele executabile ale curriculumului,
  în documentație și configurare. Aceasta a fost determinată de stadiul ciclului de viață al modelului: pe Microsoft Foundry,
  `gpt-4o-mini` (iese din uz 2026-10-01) și întreaga familie `gpt-4.1` (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, ies în uz 2026-10-14) sunt **depreciate**, în timp ce **familia GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) este Disponibilă în General** (iese din uz 2027-02-06). Actualizat:
  - `.env.copy`, `00-course-setup/03-providers.md` (comenzi recomandate pentru implementare și `az cognitiveservices`
    implementare), și README-urile pentru lecțiile 04, 06, 07 și 15.
  - Exemple Python în lecția 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) și scripturile lecției 08.
  - Exemple TypeScript / JavaScript în lecțiile 06, 07 și 11, și caietele `.dib` .NET pentru
    lecțiile 06 și 07.
  - Caietele cu teme la lecțiile 04, 06, 07 și 11 (celule de cod), plus `shared/python/api_utils.py`
    exemple de docstring.
- **Ghid pentru parametrii modelelor de raționament (noi).** `gpt-5-mini` este un model de *raționament*: el **nu**
  suportă `temperature`/`top_p`, și folosește `max_completion_tokens` (completări de chat) /
  `max_output_tokens` (API pentru Răspunsuri) în loc de `max_tokens`. În consecință:
  - Au fost eliminate `temperature`/`top_p`/`max_tokens` din exemplele care acum au ca valoare implicită `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, lecția 15 din README RAG).
  - A fost adăugat un **"Modelele de raționament nu folosesc `temperature`"** la lecția 06, explicând că
    modelele de raționament sunt ghidate prin **inginerie de prompt + controale de raționament** mai degrabă decât
    prin reglaje de eșantionare, în timp ce `temperature`/`top_p` rămân valabile pentru modelele non-raționament
    (GPT-4.x, Mistral, Llama, Phi, modele open).
- **`gpt-5-mini` nu este folosit pentru tutorialul de fine-tuning (lecția 18).** GPT-5 suportă doar
  fine-tuning prin întărire (RFT); tutorialul de fine-tuning supravegheat (SFT) din lecția 18 păstrează
  `gpt-4.1-mini`, care suportă SFT/DPO.
- **Demo-urile de temperatură folosesc un model Llama.** Pentru a continua să se predea `temperature` (pe care modelele de raționament
  îl resping), se folosește un model `Llama-3.3-70B-Instruct` prin endpoint-ul Foundry Models. A fost adăugat o nouă
  variabilă `AZURE_INFERENCE_CHAT_MODEL` în `.env.copy`; notebook-urile din lecțiile 04/06 `githubmodels` și
  exemplul `06` `js-githubmodels` îl citesc (cu fallback la `Llama-3.3-70B-Instruct`) și își păstrează
  demo-urile `temperature`/`top_p`/`max_tokens`.
- **Exemplele JS / .NET au fost actualizate pentru GPT-5.** Au fost eliminate `temperature`/`top_p`/`max_tokens` din
  exemplele GPT-5 (`06` `recipe-app` TypeScript, `06` `.dib` .NET - care ridică și `MaxOutputTokenCount`
  pentru a preveni truncarea rezultatelor de raționament). Exemplul `06` `js-githubmodels` folosește acum Llama
  pentru a-și menține demo-ul de temperatură. `.dib` menționează că `Azure.AI.Inference` + un model Llama este
  modul de a demonstra `Temperature` în .NET.
- Au fost păstrate `gpt-4o-mini` / `gpt-5-mini` acolo unde rămân corecte: referințe la codificarea tokenilor `tiktoken`,
  liste de disponibilitate în catalogul de modele și modelele de vorbire din lecția 02 (`gpt-4o-transcribe`).
- Exemplele din lecțiile 20 (Mistral) și 21 (Meta) păstrează `temperature`/`max_tokens` pentru că vizează
  modelele Mistral/Llama, care suportă acei parametri.

## [2026-07-06] — Actualizare pentru Modernizarea Conținutului

O actualizare amplă pentru a menține curriculumul exact pentru 2026: API-uri moderne, denumiri actuale ale produselor și
modelelor, ghiduri actualizate pentru furnizori și noi unelte pentru experiența dezvoltatorului.

### Adăugat

- Secțiunea **Microsoft Agent Framework** din lecția `17-ai-agents` care acoperă agenți de chat individuali,
  apelarea uneltelor/functiilor, configurarea Azure OpenAI (Microsoft Foundry) și
  orchestrarea workflow-ului multi-agent (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** documentat ca un furnizor offline / pe dispozitiv (alături de Ollama) în
  `00-course-setup/03-providers.md` și lecția `19-slm`.
- **Fluxuri de integrare continuă**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (impus pe modulul menținut `shared/`,
    recomandat pe restul curriculumului), o trecere ESLint recomandată și un job pytest.
  - `.github/workflows/security.yml` — Analiză CodeQL (Python + JavaScript/TypeScript) și
    revizuire a dependențelor în cererile de pull.
- **Suita de teste** sub `tests/` — 41 teste pytest acoperind modulul utilitar comun.
- **Competență de migrare Azure OpenAI → Responses API** sub
  `.github/skills/azure-openai-to-responses/` utilizată pentru a ghida migrarea API-ului.

### Modificat

- **Chat Completions API → Responses API** în toate exemplele de chat Python și TypeScript
  (`client.responses.create(...)` → `response.output_text`), incluzând lecțiile 04, 06, 07, 11,
  15 și 18, plus fișierele lor README.
- **GitHub Models → Microsoft Foundry Models** pe tot parcursul textului, linkurilor și exemplelor. GitHub Models
  se retrag la sfârșitul lui iulie 2026; exemplele indică acum către catalogul modelelor Microsoft Foundry și folosesc
  variabilele de mediu `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL`.
- **`.env.copy`, `AGENTS.md` și documentația providerului** actualizate pentru a reflecta faptul că Azure OpenAI face acum parte
  din Microsoft Foundry, iar versiunea API implicită a fost crescută la `2024-10-21`.
- **Exemple TypeScript** (lecțiile 06, 07, 08, 11) migrate de la SDK-ul beta `@azure/openai`
  depreciat la pachetul `openai` (aplicațiile de chat folosesc API-ul Responses; aplicația de căutare folosește
  clientul embeddings).
- **Caietele .NET** (`dotnet/*.dib`) standardizate pe `Azure.AI.OpenAI` **2.1.0**: lecțiile 06 și 07
  folosesc API-ul `ChatClient`, lecția 08 folosește `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), iar
  lecția 09 folosește `ImageClient` (`GenerateImage`) cu `gpt-image-1`, înlocuind vechiul
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` din `1.0.0-beta.9`.
- **Modernizarea numelor produselor**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lecțiile 14, 16, 17) și "Bing" → **Microsoft Copilot** (lecția 12), acolo unde se refereau la
  produsele actuale.
- **DevContainer** (`.devcontainer/`) include acum extensiile Pylance, Black, Ruff, ESLint, Prettier și Copilot,
  activează formatarea la salvare și instalează `ruff`, `black`, `mypy` și `pytest` pentru ca verificările CI
  să poată fi reproduce local.
- **Generarea imaginilor** (lecția 09) recomandă `gpt-image-1` pentru Azure (catalogul Azure a renunțat la
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** actualizat pentru a reflecta lucrările încheiate (migrarea API, CI,
  DevContainer, teste) și faptele actuale (traducerile sunt produse automat de
  Azure Co-op Translator; API-ul Assistants este înlocuit de API-ul Responses).

### Remediate

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` returnează acum un
  șir gol pentru inputul format doar din spații albe în loc să returneze o eroare de "prea scurt" (consistent cu
  cazul `None`). Găsit și acoperit de noul set de teste.
- **Eșantioane imagine lecția 09** — remediate bug-uri reale: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  și o variabilă care umbrit modulul `openai`.
- **Caietul RAG Lecția 15** — reparat setup-ul clientului, înlocuit `DataFrame.append` eliminat
  cu `pd.concat`, și modernizat utilizarea SDK-ului vechi.
- Numele modelelor depreciate / retrase (`gpt-3.5-turbo`, `gpt-35-turbo`) înlocuite cu `gpt-4o-mini`
  în eșantioane active; ieșirile istorice de fine-tuning din lecția 18 au fost păstrate și notate
  în loc să fie rescrise.

### Depreciate / Note

- **Eșantioane cu Modele Microsoft Foundry** care folosesc `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — mostrele `githubmodels-*` și `js-githubmodels` și lecțiile 19, 20,
  și 21 — rămân pe Model Inference API, care **nu** suportă Responses API. Acestea sunt
  lăsate intenționat pe acel SDK.
- `AzureOpenAI()` este păstrat intenționat acolo unde este încă adecvat (embedding-uri și generare de imagini),
  deoarece acele fluxuri de lucru nu fac parte din migrarea Responses API.
- Referințele `text-embedding-ada-002` sunt păstrate acolo unde un index embedding precomputat depinde de ele.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->