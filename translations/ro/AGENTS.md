# AGENTS.md

## Prezentarea proiectului

Acest depozit conține un curriculum cuprinzător, alcătuit din 21 de lecții, care predă noțiunile fundamentale despre IA generativă și dezvoltarea de aplicații. Cursul este conceput pentru începători și acoperă totul, de la concepte de bază până la crearea de aplicații gata pentru producție.

**Tehnologii-cheie:**
- Python 3.12+ (Se recomandă Python 3.14.11) cu biblioteci: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript cu Node.js și biblioteci: `openai` (Azure OpenAI și modelele Microsoft Foundry, ambele prin `/openai/v1/` endpoint)
- SDK-ul beta pentru `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) a fost retras pe 2026-08-26; nu îl utilizați - folosiți `openai` SDK-ul împreună cu endpointul Foundry `/openai/v1/` în schimb
- Serviciul Azure OpenAI, API-ul OpenAI și modelele Microsoft Foundry (GitHub Models a fost retras la sfârșitul lunii iulie 2026)
- Notebook-uri Jupyter pentru învățare interactivă
- Dev Containers pentru un mediu de dezvoltare consecvent

**Structura depozitului:**
- 21 de directoare de lecții numerotate (00-21) care conțin fișiere README, exemple de cod și teme
- Implementări multiple: exemple în Python, TypeScript și uneori .NET
- Directorul de traduceri, cu peste 40 de versiuni lingvistice
- Configurare centralizată prin fișierul `.env` fișier (folosiți `.env.copy` drept șablon)

## Comenzi de configurare

### Configurarea inițială a depozitului

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Configurarea mediului Python

Folosiți Python 3.14.11 pentru medii noi. Python 3.12 este versiunea minimă acceptată.
Creați un mediu separat pentru lecțiile care au propriul fișier de cerințe.

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/Configurarea TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Configurarea Dev Container (Recomandat)

Depozitul include o `.devcontainer` configurație pentru GitHub Codespaces sau VS Code Dev Containers:

1. Deschideți depozitul în GitHub Codespaces sau VS Code cu extensia Dev Containers
2. Dev Container va efectua automat următoarele:
   - Instalați dependențele Python din `requirements.txt`
   - Rulați scriptul de după creare (`.devcontainer/post-create.sh`)
   - Configurați nucleul Jupyter

## Fluxul de dezvoltare

### Variabile de mediu

Toate lecțiile care necesită acces la API folosesc variabilele de mediu definite în `.env`:

- `OPENAI_API_KEY` - Pentru API-ul OpenAI
- `OPENAI_IMAGE_MODEL` - Opțional, suprascriere directă a instantaneului de imagine OpenAI (implicit: `gpt-image-2.5-flare-2026-09-08`; poarta ciclului de viață rămâne deschisă)
- `AZURE_OPENAI_API_KEY` - Pentru Azure OpenAI în Microsoft Foundry (Serviciul Azure OpenAI face acum parte din Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL-ul endpointului Azure OpenAI (Endpointul resursei Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Numele implementării modelului de text (candidat pentru curs: `gpt-6-luna`, versiunea Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Numele implementării modelului de încorporări (implicit pentru curs: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Implementare separată de imagini pentru lecția 09; nu utilizați niciodată implementarea de text
- `AZURE_OPENAI_API_VERSION` - Versiunea API (implicit: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Pentru modelele Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL-ul de bază al resursei Microsoft Foundry (de exemplu `https://<resource-name>.services.ai.azure.com`, fără sufixul `/models` sufix) pentru catalogul de modele cu mai mulți furnizori; exemplele adaugă `/openai/v1/` și folosesc SDK-ul `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Cheia API pentru modelele Microsoft Foundry (înlocuiește SDK-ul retras `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Doar pentru exemplul autonom de rețetă Python din lecția 06: `key` (implicit) sau `entra` folosind acreditările Azure CLI. Alte exemple care folosesc chei nu citesc această opțiune.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` implementarea utilizată de rețeta autonomă din lecția 06 și `temperature` exemple cu raționamentul dezactivat
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` implementarea utilizată atât pentru încorporările documentelor, cât și pentru cele ale interogărilor din lecția 20

### Convenții privind modelele (important)

- **Analizați separat deprecierea și retragerea.** Analiza din data de **2026-12-11** vizează **2027-06-11**. Înregistrați furnizorul, calea de găzduire, versiunea exactă, tipul implementării, etapa ciclului de viață și datele. Eticheta GA sau lipsa unei date nu reprezintă o garanție de asistență. Consultați [lista de verificare a ciclului de viață al furnizorului](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Candidatul pentru migrarea textului este `gpt-6-luna`**, folosind Responses API. Lansarea sa GA verificată în Azure, la data de `2026-09-22` împreună cu politica obișnuită de douăsprezece luni, oferă o limită de depreciere derivată din politică de `2027-09-22`; retragerea programată este separată `2028-03-11`. Acest lucru susține perioada de analiză, nu finalizarea laboratoarelor live. Nu deduceți datele doar din șirurile versiunilor. Data retragerii versiunii 1 a modelului de încorporări nu demonstrează disponibilitatea pentru abonamente noi pe toată durata perioadei. OpenAI direct are un ciclu de viață separat.
- **Asistența pentru eșantionare depinde de model.** Lecția 04/exercițiile din lecția 06 folosesc `gpt-6-luna` prin Chat Completions cu `reasoning_effort="none"`, `temperature`/`top_p` și `max_completion_tokens`. Nu trimiteți `max_tokens` și nu presupuneți că alte modele de raționament acceptă aceste setări.
- **Păstrați utilizabile limitele mici de ieșire.** Exercițiile simple de text, cu limite stricte de tokenuri, dezactivează raționamentul (`reasoning={"effort": "none"}` pentru Responses). Pentru exercițiile care necesită raționament, luați în calcul atât tokenurile de raționament, cât și ieșirea vizibilă. Păstrați toate elementele de ieșire ale răspunsului atunci când returnați rezultatele funcțiilor.
- **Păstrați obiectivele blocate.** Exercițiul SFT din lecția 18 și lecțiile 20 și/21 privind generarea Mistral/Meta rămân blocate pe durata perioadei de analiză. Asistența pentru inferență sau RFT nu înlocuiește SFT; un alt editor nu oferă un laborator Mistral/Meta echivalent. Lecția 20 regenerează toate vectorii documentelor și/interogărilor, precum și indexul FAISS, cu aceeași implementare de încorporări.
- **Imaginile folosesc o implementare și un API separate.** Candidatul Python din lecția 09/Migrarea TypeScript folosește `gpt-image-2.5-flare` cu Images API v1, calitate medie și ieșire PNG/în format base64, fără o versiune API datată sau un API `response_format`vechi. Ciclul de viață exact și validarea imaginilor live rămân blocate; calea .NET nu este validată.
- **Foundry Local nu este un endpoint cloud interschimbabil.** Diagnosticul verificat de text din CLI 0.14.0 folosește `/v1/chat/completions`, nu cloud `/openai/v1/responses`. Orizontul de asistență pentru versiunea preview nu este clarificat. Un răspuns Phi de text din cache nu validează încorporările, imaginile, agenții găzduiți, SFT, Mistral sau Meta. Nu aplicați niciodată datelor de retragere pentru serviciile găzduite în Azure greutățile descărcate.
- **Păstrați diagnosticele locale în limite clare.** `19-slm/python/foundrylocal-chat.py` detectează portul dinamic al serverului existent și un ID de model din cache, fără a porni un server sau a descărca modele. Folosiți gazda nativă, nu interfața loopback a unui Codespace sau container.

### Rularea exemplelor Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Rularea exemplelor TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Rularea notebook-urilor Jupyter

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Lucrul cu diferite tipuri de lecții

- **"Lecții „Learn**: Concentrați-vă pe documentația README.md și pe concepte
- **"Lecții „Build**: Includeți exemple de cod funcționale în Python și TypeScript
- Fiecare lecție are un fișier README.md cu teorie, explicații ale codului și linkuri către materiale video

## Instrucțiuni privind stilul codului

### Python

- Folosiți `python-dotenv` pentru gestionarea variabilelor de mediu
- Importați biblioteca `openai` pentru interacțiuni cu API-ul
- Folosiți `pylint` pentru linting (unele exemple includ `# pylint: disable=all` pentru simplitate)
- Respectați convențiile de denumire PEP 8
- Stocați acreditările API în fișierul `.env` , niciodată în cod

### TypeScript

- Folosiți pachetul `dotenv` pentru variabilele de mediu
- Configurarea TypeScript în `tsconfig.json` pentru fiecare aplicație
- Folosiți pachetul `openai` pentru Azure OpenAI și modelele Microsoft Foundry (direcționați clientul către endpointul `/openai/v1/` endpoint). Apelați `client.responses.create` pentru exemplele de text și de apelare a funcțiilor care folosesc `gpt-6-luna`; folosiți `client.chat.completions.create` pentru modelele specifice furnizorilor și demonstrațiile cu temperatură configurată explicit
- Folosiți `nodemon` pentru dezvoltarea cu reîncărcare automată
- Compilați înainte de rulare: `npm run build` apoi `npm start`

### Convenții generale

- Păstrați exemplele de cod simple și educative
- Includeți comentarii care explică conceptele-cheie
- Codul fiecărei lecții trebuie să fie autonom și executabil
- Folosiți denumiri consecvente: `aoai-` prefix pentru Azure OpenAI, `oai-` pentru API-ul OpenAI, `githubmodels-` pentru modelele Microsoft Foundry (prefix vechi păstrat din perioada GitHub Models)

## Instrucțiuni privind documentația

### Stil Markdown

- Folosiți linkuri Markdown descriptive, cu textul linkului între paranteze drepte și URL-ul între paranteze rotunde
- Linkurile relative trebuie să înceapă cu `./` sau `../`
- Toate linkurile către domenii Microsoft trebuie să includă ID-ul de urmărire: `?WT.mc_id=academic-105485-koreyst`
- Linkurile către directorul generat `translations/` nu necesită ID-uri de urmărire; fișierele destinație trebuie totuși să existe
- Nu folosiți locale specifice unei țări în URL-uri (evitați `/en-us/`)
- Imagini stocate în folderul `./images` cu nume descriptive
- Folosiți caractere englezești, cifre și cratime în numele fișierelor

### Asistență pentru traduceri

- Depozitul acceptă peste 40 de limbi prin GitHub Actions automatizate
- Traducerile sunt stocate în directorul `translations/` director
- Nu trimiteți traduceri parțiale
- Traducerile automate nu sunt acceptate
- Imaginile traduse sunt stocate în directorul `translated_images/` director

## Testare și validare

### Verificări înainte de trimitere

Acest depozit folosește GitHub Actions pentru validare. Înainte de a trimite PR-uri:

1. **Verificați linkurile Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Testare manuală**:
   - Testați exemplele Python: activați venv și rulați scripturile
   - Testați exemplele TypeScript: `npm install`, `npm run build`, `npm start`
   - Verificați dacă variabilele de mediu sunt configurate corect
   - Verificați dacă cheile API funcționează cu exemplele de cod

3. **Exemple de cod**:
   - Asigurați-vă că tot codul rulează fără erori
   - Testați atât cu Azure OpenAI, cât și cu API-ul OpenAI, dacă este cazul
   - Verificați dacă exemplele funcționează cu modelele Microsoft Foundry, acolo unde sunt acceptate

### Teste automatizate

Rulați testele utilitare comune și verificările de regresie pentru exemplele științifice din rădăcina depozitului:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Verificările științifice rulează codul notebook-urilor cu biblioteci numerice reale și răspunsuri sintetice de la
furnizori. Ele nu validează disponibilitatea modelelor live, acreditările sau
comportamentul serviciilor. Păstrați separat verificările furnizorilor live și nu trimiteți niciodată secretele acestora.
Testele pentru solicitările către modele folosesc SDK-ul Python OpenAI real, cu un transport HTTP simulat;
ele validează serializarea solicitărilor și gestionarea răspunsurilor, nu inferența găzduită.

## Instrucțiuni pentru pull request-uri

### Înainte de trimitere

1. Testați modificările de cod atât în Python, cât și în TypeScript, dacă este cazul
2. Rulați validarea Markdown (declanșată automat la crearea unui PR)
3. Asigurați-vă că toate URL-urile Microsoft au ID-uri de urmărire
4. Verificați dacă linkurile relative sunt valide
5. Verificați dacă imaginile sunt referențiate corect

### Formatul titlului PR-ului

- Folosiți titluri descriptive: `[Lesson 06] Fix Python example typo` sau `Update README for lesson 08`
- Menționați numerele problemelor, dacă este cazul: `Fixes #123`

### Descrierea PR-ului

- Explicați ce s-a modificat și de ce
- Adăugați linkuri către problemele asociate
- Pentru modificările de cod, specificați ce exemple au fost testate
- Pentru PR-urile de traducere, includeți toate fișierele necesare pentru o traducere completă

### Cerințe pentru contribuții

- Semnați Microsoft CLA (automat la primul PR)
- Creați un fork al depozitului în contul dvs. înainte de a face modificări
- Un PR pentru fiecare modificare logică (nu combinați remedieri fără legătură între ele)
- Când este posibil, păstrați PR-urile concise și concentrate

## Fluxuri de lucru uzuale

### Adăugarea unui exemplu de cod nou

1. Navigați la directorul lecției corespunzătoare
2. Creați exemplul în subdirectorul `python/` sau `typescript/` subdirector
3. Respectați convenția de denumire: `{provider}-{example-name}.{py|ts|js}`
4. Testați cu acreditări API reale
5. Documentați toate variabilele de mediu noi în fișierul README al lecției

### Actualizarea documentației

1. Editați README.md din directorul lecției
2. Respectați instrucțiunile Markdown (ID-uri de urmărire, linkuri relative)
3. Actualizarea traducerilor este gestionată de GitHub Actions (nu editați manual)
4. Testați dacă toate linkurile sunt valide

### Lucrul cu Dev Containers

1. Depozitul include `.devcontainer/devcontainer.json`
2. Scriptul de după creare instalează automat dependențele Python
3. Extensiile pentru Python și Jupyter sunt preconfigurate
4. Mediul se bazează pe `mcr.microsoft.com/devcontainers/universal:2.13`, cu Python 3.14.11 selectat de funcționalitatea Python

## Implementare și publicare

Acesta este un depozit educațional - nu există un proces de implementare. Curriculumul este utilizat prin:

1. **Depozitul GitHub**: Acces direct la cod și documentație
2. **GitHub Codespaces**: Mediu de dezvoltare instantaneu, cu configurare predefinită
3. **Microsoft Learn**: Conținutul poate fi sindicalizat pe platforma oficială de învățare
4. **docsify**: Site de documentație construit din Markdown (consultați `docsifytopdf.js` și `package.json`)

### Crearea site-ului de documentație

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Depanare

### Probleme frecvente

**Erori de importare Python**:
- Asigurați-vă că mediul virtual este activat
- Rulați `pip install -r requirements.txt`
- Verificați dacă versiunea Python este 3.12 sau o versiune ulterioară (se recomandă 3.14.11)

**Erori de compilare TypeScript**:
- Rulați `npm install` în directorul aplicației respective
- Verificați dacă versiunea Node.js este compatibilă
- Ștergeți `node_modules` și reinstalați, dacă este necesar

**Erori de autentificare API**:
- Verificați dacă `.env` fișierul există și conține valorile corecte
- Verificați dacă cheile API sunt valide și nu au expirat
- Asigurați-vă că URL-urile punctelor finale sunt corecte pentru regiunea dvs.

**Variabile de mediu lipsă**:
- Copiați `.env.copy` în `.env`
- Completați toate valorile obligatorii pentru lecția la care lucrați
- Reporniți aplicația după actualizare `.env`

## Resurse suplimentare

- [Ghid de configurare a cursului](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Ghid de contribuție](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Cod de conduită](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Politica de securitate](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Colecție de exemple de cod avansate](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Note specifice proiectului

- Acesta este un **repository educațional** axat pe învățare, nu pe cod destinat producției
- Exemplele sunt intenționat simple și axate pe predarea conceptelor
- Calitatea codului este echilibrată cu claritatea în scop educațional
- Fiecare lecție este autonomă și poate fi parcursă independent
- Repository-ul acceptă mai mulți furnizori API: Azure OpenAI, OpenAI, Microsoft Foundry Models și furnizori offline precum Foundry Local și Ollama
- Conținutul este multilingv, cu fluxuri de lucru automate pentru traducere
- Comunitate activă pe Discord pentru întrebări și asistență

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->