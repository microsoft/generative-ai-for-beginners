# AGENTS.md

## Prezentarea proiectului

Acest depozit conține un curriculum cuprinzător de 21 de lecții despre fundamentele inteligenței artificiale generative și dezvoltarea aplicațiilor. Cursul este conceput pentru începători și acoperă totul, de la conceptele de bază până la construirea aplicațiilor pregătite pentru producție.

**Tehnologii principale:**
- Python 3.9+ cu bibliotecile: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript cu Node.js și bibliotecile: `openai` (Azure OpenAI și Microsoft Foundry Models, ambele prin punctul de acces `/openai/v1/` corespunzător)
- SDK-ul beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) a fost retras la 2026-08-26; nu îl utilizați - folosiți în schimb SDK-ul `openai` cu punctul de acces Foundry `/openai/v1/` corespunzător
- Azure OpenAI Service, OpenAI API și Microsoft Foundry Models (GitHub Models a fost retras la sfârșitul lunii iulie 2026)
- Jupyter Notebooks pentru învățare interactivă
- Dev Containers pentru un mediu de dezvoltare consecvent

**Structura depozitului:**
- 21 de directoare de lecții numerotate (00-21) care conțin fișiere README, exemple de cod și exerciții
- Implementări multiple: exemple în Python, TypeScript și uneori .NET
- Director de traduceri cu versiuni în peste 40 de limbi
- Configurare centralizată prin fișierul `.env` corespunzător (utilizați `.env.copy` ca șablon)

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

### Node.js/Configurare TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Configurarea Dev Container (Recomandat)

Depozitul include o configurație `.devcontainer` pentru GitHub Codespaces sau VS Code Dev Containers:

1. Deschideți depozitul în GitHub Codespaces sau VS Code cu extensia Dev Containers
2. Dev Container va efectua automat următoarele:
   - Instalarea dependențelor Python din `requirements.txt`
   - Rularea scriptului post-creare (`.devcontainer/post-create.sh`)
   - Configurarea kernelului Jupyter

## Fluxul de dezvoltare

### Variabile de mediu

Toate lecțiile care necesită acces la API folosesc variabile de mediu definite în `.env`:

- `OPENAI_API_KEY` - Pentru OpenAI API
- `AZURE_OPENAI_API_KEY` - Pentru Azure OpenAI în Microsoft Foundry (Azure OpenAI Service face acum parte din Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL-ul punctului de acces Azure OpenAI (punctul de acces al resursei Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Numele implementării modelului pentru completări de chat (valoarea implicită a cursului: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Numele implementării modelului de embeddings (valoarea implicită a cursului: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Versiunea API (valoare implicită: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Pentru modelele Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL-ul de bază al resursei Microsoft Foundry (de exemplu `https://<resource-name>.services.ai.azure.com`, fără sufixul `/models` corespunzător) pentru catalogul de modele de la mai mulți furnizori; exemplele adaugă `/openai/v1/` și folosesc SDK-ul `openai` corespunzător
- `AZURE_INFERENCE_CREDENTIAL` - Cheia API pentru Microsoft Foundry Models (înlocuiește variabila retrasă `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Un model fără raționament (de exemplu `Llama-3.3-70B-Instruct`) folosit de exemplele `temperature` , deoarece modelele cu raționament nu acceptă controale de eșantionare

### Convenții pentru modele (important)

- **Modelul de chat implicit este `gpt-5-mini`** - un model actual, nedepreciat, **cu raționament** . În 2026, modelele mai vechi „mini” care permit setarea temperaturii (`gpt-4o-mini`, `gpt-4.1-mini`) sunt *în curs de depreciere*, așadar curriculumul standardizează utilizarea familiei GPT-5.
- **Modelele cu raționament resping `temperature` și `top_p`**, și folosesc `max_output_tokens` (Responses API) / `max_completion_tokens` (completări de chat) în loc de `max_tokens`. **Nu** adăugați `temperature`/`top_p`/`max_tokens` în exemplele care apelează `gpt-5-mini`.
- **Pentru a demonstra `temperature`**, exemplele folosesc un model **Llama** corespunzător (`Llama-3.3-70B-Instruct`) prin punctul de acces Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). Dirijați modelele cu raționament prin ingineria prompturilor și controale de raționament, în locul parametrilor de eșantionare.
- **Ajustarea fină (lecția 18)** păstrează `gpt-4.1-mini`: GPT-5 acceptă doar ajustarea fină prin învățare prin recompensă (RFT), nu ajustarea fină supervizată (SFT) prezentată acolo.
- Lecțiile 20 (Mistral) și 21 (Meta) păstrează `temperature`/`max_tokens` deoarece vizează modelele Mistral/Llama, care le acceptă.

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

### Rularea Jupyter Notebooks

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Lucrul cu diferite tipuri de lecții

- **"Learn”**: Se concentrează pe documentația README.md și pe concepte
- **"Build”**: Includ exemple de cod funcționale în Python și TypeScript
- Fiecare lecție are un fișier README.md cu teorie, explicații ale codului și linkuri către conținut video

## Ghid de stil pentru cod

### Python

- Folosiți `python-dotenv` pentru gestionarea variabilelor de mediu
- Importați biblioteca `openai` pentru interacțiunile cu API-ul
- Folosiți `pylint` pentru verificarea statică a codului (unele exemple includ `# pylint: disable=all` pentru simplitate)
- Respectați convențiile de denumire PEP 8
- Stocați acreditările API în fișierul `.env` , niciodată în cod

### TypeScript

- Folosiți pachetul `dotenv` pentru variabilele de mediu
- Configurația TypeScript se află în `tsconfig.json` pentru fiecare aplicație
- Folosiți pachetul `openai` atât pentru Azure OpenAI, cât și pentru Microsoft Foundry Models (configurați clientul să folosească punctul de acces `/openai/v1/` corespunzător). Apelați `client.responses.create` pentru modele OpenAI precum `gpt-5-mini`; folosiți `client.chat.completions.create` pentru modele care nu sunt OpenAI (de exemplu Llama, Mistral) și pentru demonstrațiile `temperature` corespunzătoare
- Folosiți `nodemon` pentru dezvoltare cu reîncărcare automată
- Compilați înainte de rulare: `npm run build` apoi `npm start`

### Convenții generale

- Păstrați exemplele de cod simple și educative
- Includeți comentarii care explică conceptele principale
- Codul fiecărei lecții trebuie să fie autonom și executabil
- Folosiți denumiri consecvente: prefixul `aoai-` pentru Azure OpenAI, `oai-` pentru OpenAI API, `githubmodels-` pentru Microsoft Foundry Models (prefix vechi păstrat din perioada GitHub Models)

## Ghid de documentare

### Stil Markdown

- Toate URL-urile trebuie încadrate în formatul `[text](../../url)` fără spații suplimentare
- Linkurile relative trebuie să înceapă cu `./` sau `../`
- Toate linkurile către domenii Microsoft trebuie să includă ID-ul de urmărire: `?WT.mc_id=academic-105485-koreyst`
- Fără setări regionale specifice unei țări în URL-uri (evitați `/en-us/`)
- Imaginile sunt stocate în folderul `./images` cu nume descriptive
- Folosiți caractere englezești, cifre și cratime în numele fișierelor

### Suport pentru traduceri

- Depozitul acceptă peste 40 de limbi prin GitHub Actions automatizate
- Traducerile sunt stocate în directorul `translations/` corespunzător
- Nu trimiteți traduceri parțiale
- Traducerile automate nu sunt acceptate
- Imaginile traduse sunt stocate în directorul `translated_images/` corespunzător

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
   - Verificați configurarea corectă a variabilelor de mediu
   - Verificați dacă cheile API funcționează cu exemplele de cod

3. **Exemple de cod**:
   - Asigurați-vă că tot codul rulează fără erori
   - Testați atât cu Azure OpenAI, cât și cu OpenAI API, acolo unde este cazul
   - Verificați dacă exemplele funcționează cu Microsoft Foundry Models acolo unde există suport

### Fără teste automate

Acesta este un depozit educațional axat pe tutoriale și exemple. Nu există teste unitare sau de integrare de rulat. Validarea constă în principal în:
- Testarea manuală a exemplelor de cod
- GitHub Actions pentru validarea Markdown
- Revizuirea conținutului educațional de către comunitate

## Ghid pentru pull request-uri

### Înainte de trimitere

1. Testați modificările de cod atât în Python, cât și în TypeScript, acolo unde este cazul
2. Rulați validarea Markdown (declanșată automat la PR)
3. Asigurați-vă că toate URL-urile Microsoft conțin ID-uri de urmărire
4. Verificați dacă linkurile relative sunt valide
5. Verificați dacă imaginile sunt referite corect

### Formatul titlului PR-ului

- Folosiți titluri descriptive: `[Lesson 06] Fix Python example typo` sau `Update README for lesson 08`
- Menționați numerele issue-urilor, acolo unde este cazul: `Fixes #123`

### Descrierea PR-ului

- Explicați ce s-a modificat și de ce
- Adăugați linkuri către issue-urile asociate
- Pentru modificările de cod, precizați ce exemple au fost testate
- Pentru PR-urile de traducere, includeți toate fișierele necesare unei traduceri complete

### Cerințe pentru contribuții

- Semnați Microsoft CLA (automat la primul PR)
- Creați un fork al depozitului în contul propriu înainte de a face modificări
- Un PR pentru fiecare modificare logică (nu combinați remedieri fără legătură)
- Mențineți PR-urile concentrate și de mici dimensiuni, când este posibil

## Fluxuri de lucru uzuale

### Adăugarea unui nou exemplu de cod

1. Navigați la directorul lecției corespunzătoare
2. Creați exemplul în subdirectorul `python/` sau `typescript/` corespunzător
3. Respectați convenția de denumire: `{provider}-{example-name}.{py|ts|js}`
4. Testați cu acreditări API reale
5. Documentați orice variabile de mediu noi în README-ul lecției

### Actualizarea documentației

1. Editați README.md în directorul lecției
2. Respectați regulile Markdown (ID-uri de urmărire, linkuri relative)
3. Actualizarea traducerilor este gestionată de GitHub Actions (nu le editați manual)
4. Testați dacă toate linkurile sunt valide

### Lucrul cu Dev Containers

1. Depozitul include `.devcontainer/devcontainer.json`
2. Scriptul post-creare instalează automat dependențele Python
3. Extensiile pentru Python și Jupyter sunt preconfigurate
4. Mediul este bazat pe `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Implementare și publicare

Acesta este un depozit pentru învățare - nu există un proces de implementare. Curriculumul este accesat prin:

1. **Depozitul GitHub**: Acces direct la cod și documentație
2. **GitHub Codespaces**: Mediu de dezvoltare disponibil imediat, cu setări preconfigurate
3. **Microsoft Learn**: Conținutul poate fi republicat pe platforma oficială de învățare
4. **docsify**: Site de documentație construit din Markdown (consultați `docsifytopdf.js` și `package.json`)

### Construirea site-ului de documentație

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Depanare

### Probleme frecvente

**Erori de import Python**:
- Asigurați-vă că mediul virtual este activat
- Rulați `pip install -r requirements.txt`
- Verificați dacă versiunea Python este 3.9 sau mai recentă

**Erori de compilare TypeScript**:
- Rulați `npm install` în directorul aplicației respective
- Verificați dacă versiunea Node.js este compatibilă
- Ștergeți `node_modules` și reinstalați dacă este necesar

**Erori de autentificare API**:
- Verificați dacă fișierul `.env` există și conține valorile corecte
- Verificați dacă cheile API sunt valide și nu au expirat
- Asigurați-vă că URL-urile punctelor de acces sunt corecte pentru regiunea dumneavoastră

**Variabile de mediu lipsă**:
- Copiați `.env.copy` în `.env`
- Completați toate valorile necesare pentru lecția la care lucrați
- Reporniți aplicația după actualizare `.env`

## Resurse suplimentare

- [Ghidul de configurare a cursului](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Ghidul pentru contribuții](./CONTRIBUTING.md)
- [Codul de conduită](./CODE_OF_CONDUCT.md)
- [Politica de securitate](./SECURITY.md)
- [Discord Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Colecție de exemple avansate de cod](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Note specifice proiectului

- Acesta este un **depozit educațional** axat pe învățare, nu pe cod de producție
- Exemplele sunt intenționat simple și axate pe predarea conceptelor
- Calitatea codului este echilibrată cu claritatea pedagogică
- Fiecare lecție este autonomă și poate fi parcursă independent
- Depozitul acceptă mai mulți furnizori de API: Azure OpenAI, OpenAI, Microsoft Foundry Models și furnizori offline precum Foundry Local și Ollama
- Conținutul este multilingv, cu fluxuri de traducere automatizate
- Comunitate activă pe Discord pentru întrebări și asistență

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->