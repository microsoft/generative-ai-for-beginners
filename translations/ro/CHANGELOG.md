# Jurnal de modificări

Toate modificările notabile aduse curriculumului Generative AI for Beginners sunt documentate în acest fișier.

Formatul se bazează pe [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Deoarece acesta este un
curriculum de învățare, nu un pachet software cu versiuni, intrările sunt grupate după dată.

## [2026-12-04] — Actualizarea dezvoltării agenților din lecția 17

### Modificări

- Microsoft Agent Framework a devenit cadrul principal pentru lecția 17, înlocuind tutorialele vechi despre
  executor și proiectul de cercetare cu Foundry Models, cicluri de viață ale agenților gestionate,
  permisiuni pentru instrumente, observabilitate și un flux de lucru pentru un startup educațional.
- Au fost adăugate exemple fixate la Python 3.11+ și un echivalent .NET care folosesc Entra ID, instrumente tipizate
  și sesiuni persistente; au fost actualizate instrucțiunile comune de configurare și textul alternativ al imaginilor.
- Traducerile generate și metadatele imaginilor au fost marcate pentru regenerarea fluxului de lucru;
  fișierele traduse rămân neschimbate.

## [2026-11-03] — Migrarea de la SDK-ul retras Azure AI Inference

### Modificări

- SDK-ul beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) a fost
  [retras pe 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Exemplele Microsoft Foundry Models din lecțiile 04, 06, 07, 08, 11 și 21 (`githubmodels-*` și
  `js-githubmodels`) folosesc acum SDK-ul stabil `openai` pentru endpointul Foundry `/openai/v1/` :
  `client.responses.create()` pentru `gpt-5-mini`, iar `client.chat.completions.create()` pentru demonstrațiile
  Llama `temperature` și modelele Llama din lecția 21. Exemplul JS de apelare a instrumentelor din lecția 11 folosește acum
  elemente `function_call` / `function_call_output` din Responses API.
- `AZURE_INFERENCE_ENDPOINT` este acum adresa URL de bază a resursei Foundry
  (`https://<resource-name>.services.ai.azure.com`, fără `/models` sufix); exemplele adaugă `/openai/v1/`.
- Eliminat `azure-ai-inference` din `requirements.txt`, `pyproject.toml`, precum și mediul containerului de dezvoltare
  și `@azure-rest/ai-inference` / `@azure/core-auth` din fișierele
  `js-githubmodels` `package.json` rădăcină și `openai` minimul Python la `>=1.66.0` (Responses API).

## [2026-07-16] — Validarea conținutului + resursele de imagini din lecția 09

### Modificări

- **Lecția 10 (aplicații AI fără cod):** au fost actualizate două `docs.microsoft.com/powerapps/...` Dataverse
  linkuri retrase cu cele actuale `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (verificate și funcționale).
- **Lecția 17 (agenți AI):** a modernizat un exemplu învechit de model (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) și un nume de implementare substituent din exemplul Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Rădăcina proiectului `README.md`:** a adăugat ID-ul de urmărire lipsă la `?WT.mc_id=academic-105485-koreyst` linkul
  *Microsoft for Startups* .
- **Resursele de imagini din lecția 09** au fost regenerate cu `gpt-image` modelul: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, iar
  `images/startup.png` (perechea înainte și după din exemplul de editare a fost produsă printr-un/apel real
  `client.images.edit` cu o mască generată).

### Validare

- Au fost auditate fișierele README pentru lecțiile 01, 03, 05, 12, 14 și 16 — toate sunt actualizate (cu denumirile și linkurile Microsoft Foundry corecte
  și); nu au fost necesare modificări.
- A fost efectuată o validare completă Markdown pentru toate cele 41 de fișiere Markdown din depozit (cu excluderea traducerilor) pentru a verifica
  căile de documentație depreciate, `/en-us/` localizările Microsoft, denumirile învechite ale produselor și modelelor,/ID-urile de urmărire lipsă
  și linkurile relative nefuncționale/către imagini. Doar lipsa unui singur *ID de urmărire pentru Microsoft for Startups* a necesitat intervenție; toate celelalte semnalări au fost confirmate ca rezultate fals pozitive
  — linkuri de traducere generate automat, (substituenți comentați și
  URL-uri structurale terțe `/en/` .).

## [2026-07-15] — Lecția 09 (Aplicații de imagistică) Rescriere pentru modelele GPT Image

### Modificări

- **Lecția 09 „Crearea aplicațiilor de generare a imaginilor” a fost rescrisă"** în jurul familiei actuale de modele **`gpt-image`**
  și al (modelului implicit **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` care este, de asemenea, disponibil în general), înlocuind conținutul
  vechi despre DALL·E 2 și/3. Corecturi esențiale:
  - `gpt-image` modelele returnează imaginea ca **date base64 (`b64_json`)**, nu ca URL. Toate exemplele au fost actualizate pentru a
    `base64.b64decode(...)` în loc să descarce un `url` cu `requests`.
  - Versiunea API pentru imagini a fost actualizată la `2025-04-01-preview`.
  - A fost înlocuită secțiunea fictivă „temperature” (modelele de imagini nu acceptă `temperature`) iar
    secțiunea de conținut despre variațiile imaginilor **exclusiv DALL·E 2** a fost înlocuită cu o secțiune despre **editarea imaginilor** (cu mască/și inpainting) .
  - Au fost actualizate `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, ambele
    notebookuri pentru exerciții (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)și `.dib` notebookul .NET.

### Eliminat

- Au fost șterse exemplele învechite `python/aoai-app-variation.py` și `python/oai-app-variation.py` eșantioanele
  (`images.create_variation` sunt exclusiv pentru DALL·E 2 și nu sunt acceptate de `gpt-image`).
- Au fost șterse 4 resurse de imagini orfane asociate secțiunii eliminate despre compararea temperaturii
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- A fost eliminată dependența inutilă `requests` din exemplele Python și fișierul requirements al lecției.

### Validare

- A fost efectuată o verificare `aoai-app.py` cap-coadă cu un model `gpt-image-1.5` implementat, confirmând că fluxul de decodare și salvare a datelor base64
  produce un fișier/PNG. Notebookurile au fost confirmate ca JSON valid.

## [2026-07-14] — Actualizarea modelului implicit + îndrumări privind modelele de raționament

### Modificări

- **Modelul implicit de chat `gpt-4o-mini` → `gpt-5-mini`** în exemplele executabile, documentația și configurația curriculumului
  . Schimbarea a fost determinată de starea ciclului de viață al modelelor: în Microsoft Foundry,
  `gpt-4o-mini` (este retras la 2026-10-01) și întreaga familie `gpt-4.1` de modele (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`se retrage la 2026-10-14) sunt **în curs de depreciere**, , în timp ce **familia GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) este disponibilă în general** (se retrage la 2027-02-06). Au fost actualizate:
  - `.env.copy`, `00-course-setup/03-providers.md` (implementarea recomandată și `az cognitiveservices`
    comenzile de implementare), precum și fișierele README pentru lecțiile 04, 06, 07 și 15.
  - Exemplele Python din lecția 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) și scripturile din lecția 08.
  - Exemplele TypeScript / și JavaScript din lecțiile 06, 07 și 11, precum și `.dib` notebookurile .NET pentru
    lecțiile 06 și 07.
  - Notebookurile pentru exerciții din lecțiile 04, 06, 07 și 11 (celulele de cod), precum și `shared/python/api_utils.py`
    exemplele din docstringuri.
- **Îndrumări privind parametrii modelelor de raționament (Noul).** `gpt-5-mini` este un model de *raționament* : nu **acceptă**
  și `temperature`/`top_p`folosește `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) în schimb `max_tokens`. În consecință:
  - Eliminat `temperature`/`top_p`/`max_tokens` din exemplele care folosesc acum implicit `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, precum și din fișierul README RAG al lecției 15).
  - A fost adăugată o notă **"Modelele de raționament nu folosesc `temperature`"** în lecția 06, care explică faptul că
    modelele de raționament sunt ghidate prin **ingineria prompturilor + controale de raționament** și nu prin
    parametri de eșantionare, care `temperature`/`top_p` rămân valizi pentru modelele fără raționament
    (GPT-4.x, Mistral, Llama, Phi și modelele deschise).
- **`gpt-5-mini` nu este folosit pentru tutorialul de ajustare fină (din lecția 18).** GPT-5 acceptă doar
  ajustarea fină prin învățare prin consolidare (RFT); tutorialul de ajustare fină supravegheată din lecția 18 (SFT) păstrează
  `gpt-4.1-mini`, care acceptă SFT/și DPO.
- **Demonstrațiile temperature folosesc un model Llama.** Pentru a continua să predăm `temperature` (ce modele de raționament
  resping), este folosit un model `Llama-3.3-70B-Instruct` prin endpointul Foundry Models. A fost adăugată o nouă variabilă
  `AZURE_INFERENCE_CHAT_MODEL` în `.env.copy`; notebookurile lecției 04/06 `githubmodels` și
  exemplul `06` `js-githubmodels` o citește (cu valoarea de rezervă `Llama-3.3-70B-Instruct`) și păstrează demonstrațiile
  `temperature`/`top_p`/`max_tokens` .
- **Exemplele JS / și .NET au fost actualizate pentru GPT-5.** Eliminat `temperature`/`top_p`/`max_tokens` din exemplele GPT-5
  în (`06` `recipe-app` TypeScript, `06` `.dib` .NET — ceea ce mărește, de asemenea, `MaxOutputTokenCount`
  pentru ca rezultatul raționamentului să nu fie trunchiat). Exemplul `06` `js-githubmodels` folosește acum Llama pentru a păstra demonstrația
  temperature. Exemplul `.dib` menționează că `Azure.AI.Inference` + un model Llama este modalitatea de a
  demonstra `Temperature` în .NET.
- Păstrate `gpt-4o-mini` / `gpt-5-mini` acolo unde rămân corecte: `tiktoken` referințele la codificarea tokenurilor
  , listele de disponibilitate a modelelor din catalog și modelele de vorbire din lecția 02 (`gpt-4o-transcribe`).
- Exemplele Mistral din lecțiile 20 (și) Meta din lecția 21 (păstrează) deoarece vizează `temperature`/`max_tokens` modelele
  Mistral și/Llama, care acceptă acești parametri.

## [2026-07-06] — Actualizare amplă a conținutului

O actualizare amplă pentru a menține curriculumul corect pentru 2026: API-uri moderne, denumiri actuale ale produselor și
modelelor, îndrumări actualizate pentru furnizori și noi instrumente pentru experiența dezvoltatorilor.

### Adăugat

- **Microsoft Agent Framework** secțiune în lecția `17-ai-agents` despre agenți de chat individuali,
  instrumente,/apelarea funcțiilor, Azure OpenAI (și Microsoft Foundry) configurare și orchestrarea fluxurilor de lucru
  cu mai mulți agenți (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** documentat ca furnizor offline / pe dispozitiv (alături de Ollama) în lecția
  `00-course-setup/03-providers.md` și lecția `19-slm`.
- **Fluxuri de integrare continuă**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (impuse pentru modulul întreținut `shared/`
    și consultative pentru restul curriculumului), o verificare ESLint consultativă și un job pytest.
  - `.github/workflows/security.yml` — Analiză CodeQL (pentru Python + JavaScript/și TypeScript) și
    revizuirea dependențelor la solicitările de extragere.
- **Suita de teste** sub `tests/` — 41 de teste pytest care acoperă modulul utilitar comun.
- **Competența de migrare Azure OpenAI → Responses API** în
  `.github/skills/azure-openai-to-responses/` a fost folosită pentru a ghida migrarea API-ului.

### Modificări

- **Chat Completions API → Responses API** în toate exemplele de chat Python și TypeScript
  (`client.responses.create(...)` → `response.output_text`), inclusiv în lecțiile 04, 06, 07, 11,
  15 și 18, precum și în fișierele README aferente.
- **GitHub Models → Microsoft Foundry Models** în întregul text, linkuri și exemple. GitHub Models
  se retrage la sfârșitul lunii iulie 2026; exemplele indică acum catalogul de modele Microsoft Foundry și folosesc
  următoarele `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` variabile de mediu.
- **`.env.copy`, `AGENTS.md`, iar documentația furnizorului** a fost actualizată pentru a reflecta faptul că Azure OpenAI face acum parte
  din Microsoft Foundry, iar versiunea implicită a API-ului a fost actualizată la `2024-10-21`.
- **Exemplele TypeScript** (lecțiile 06, 07, 08, 11) au fost migrate de la SDK-ul `@azure/openai`
  beta la pachetul `openai` pachet (aplicațiile de chat folosesc API-ul Responses; aplicația de căutare folosește clientul de
  embeddings).
- **.Notebookurile .NET** (`dotnet/*.dib`) au standardizat utilizarea `Azure.AI.OpenAI` **2.1.0**: lecțiile 06 și 07
  folosesc `ChatClient` API-ul, lecția 08 folosește `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), iar
  lecția 09 folosește `ImageClient` (`GenerateImage`) cu `gpt-image-1`, înlocuind vechiul
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` din `1.0.0-beta.9`.
- **Modernizarea denumirilor produselor**: ""Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lecțiile 14, 16, 17) și „Bing” → **Microsoft Copilot** (lecția 12), când acestea se refereau la
  produsele actuale.
- **DevContainer** (`.devcontainer/`) include acum Pylance, Black, Ruff, ESLint, Prettier și Copilot
  extensiile, activează formatarea la salvare și instalează `ruff`, `black`, `mypy`, iar `pytest` verificările CI
  pot fi reproduse local.
- **Generarea imaginilor** (lecția 09) recomandă `gpt-image-1` pentru Azure (catalogul Azure a eliminat
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** actualizat pentru a reflecta munca finalizată (migrarea API-ului, CI,
  DevContainer, teste) și informații actuale (traducerile sunt generate automat de Azure Co-op Translator; API-ul Assistants a fost înlocuit de API-ul Responses
  API-ul Responses).

### Remediat

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` returnează acum un
  șir gol pentru intrările care conțin doar spații albe, în loc să genereze o eroare „prea scurt” (în concordanță cu
  `None` cazul). Identificată și acoperită de noua suită de teste.
- **Exemplele de imagini din lecția 09** — au fost corectate erori reale: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  și o variabilă care umbrea `openai` modulul.
- **Notebookul RAG din lecția 15** — a fost reparată configurarea clientului, înlocuit `DataFrame.append`
  cu `pd.concat`, iar utilizarea SDK-ului vechi a fost modernizată.
- Depreciate / nume de modele retrase (`gpt-3.5-turbo`, `gpt-35-turbo`) înlocuite cu `gpt-4o-mini`
  în exemplele active; rezultatele istorice de fine-tuning din lecția 18 au fost păstrate și adnotate
  în loc să fie rescrise.

### Depreciate / Note

- **Exemplele Microsoft Foundry Models** care folosesc `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK-ul (`client.complete()`) — cele `githubmodels-*` și `js-githubmodels` exemplele și lecțiile 19, 20,
  și 21 — rămân pe Model Inference API, care nu **acceptă** API-ul Responses. Acestea sunt
  menținute intenționat pe acel SDK.
- `AzureOpenAI()` se păstrează în mod intenționat acolo unde este încă potrivit (embeddings și generarea de imagini),
  deoarece aceste fluxuri de lucru nu fac parte din migrarea la API-ul Responses.
- `text-embedding-ada-002` referințele sunt păstrate atunci când un index de embeddings precomputat depinde de ele.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->