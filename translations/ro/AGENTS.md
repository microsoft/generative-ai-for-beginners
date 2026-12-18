# AGENTS.md

## Prezentarea proiectului

Acest depozit conține un curriculum cuprinzător de 21 de lecții, care predă noțiunile fundamentale despre IA generativă și dezvoltarea de aplicații. Cursul este conceput pentru începători și acoperă totul, de la concepte de bază până la crearea de aplicații pregătite pentru producție.

**Tehnologii cheie:**
- Python 3.12+ (Se recomandă Python 3.14.11) cu biblioteci: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript cu Node.js și biblioteci: `openai` (Azure OpenAI și Microsoft Foundry Models, ambele prin intermediul `/openai/v1/` punctului final)
- Versiunea beta a `azure-ai-inference` (pentru Python) / `@azure-rest/ai-inference` (pentru JS) SDK-ului a fost retrasă la 2026-08-26; nu îl utilizați — folosiți în schimb `openai` SDK-ul cu punctul final Foundry `/openai/v1/` în schimb
- Azure OpenAI Service, OpenAI API și Microsoft Foundry Models (GitHub Models a fost retras la sfârșitul lunii iulie 2026)
- Jupyter Notebooks pentru învățare interactivă
- Dev Containers pentru un mediu de dezvoltare consecvent

**Structura depozitului:**
- Directoare de lecții numerotate, în total 21 (00-21) care conțin fișiere README, exemple de cod și exerciții
- Implementări multiple: exemple în Python, TypeScript și, uneori, .NET
- Directorul Translations, cu versiuni în peste 40 de limbi
- Configurare centralizată prin intermediul fișierului `.env` fișier (utilizați `.env.copy` ca șablon)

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

Depozitul include o `.devcontainer` configurare pentru GitHub Codespaces sau VS Code Dev Containers:

1. Deschideți depozitul în GitHub Codespaces sau în VS Code cu extensia Dev Containers
2. Dev Container va efectua automat următoarele:
   - Instalarea dependențelor Python din `requirements.txt`
   - Rularea scriptului post-creare (`.devcontainer/post-create.sh`)
   - Configurarea kernelului Jupyter

## Flux de dezvoltare

### Variabile de mediu

Toate lecțiile care necesită acces la API folosesc variabile de mediu definite în `.env`:

- `OPENAI_API_KEY` - Pentru OpenAI API
- `AZURE_OPENAI_API_KEY` - Pentru Azure OpenAI în Microsoft Foundry (Azure OpenAI Service face acum parte din Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL-ul punctului final Azure OpenAI (Punctul final al resursei Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Numele implementării modelului de completare a conversației (valoare implicită pentru curs: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Numele implementării modelului de încorporări (valoare implicită pentru curs: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Versiunea API (implicită: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Pentru modelele Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL-ul de bază al resursei Microsoft Foundry (de exemplu, `https://<resource-name>.services.ai.azure.com`, fără sufix `/models` sufix) pentru catalogul de modele cu furnizori multipli; exemplele adaugă `/openai/v1/` și folosesc SDK-ul `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Cheia API Microsoft Foundry Models (înlocuiește `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Un model care nu folosește raționament (de exemplu, `Llama-3.3-70B-Instruct`) utilizat de exemplele `temperature` deoarece modelele de raționament nu acceptă controale de eșantionare

### Convenții privind modelele (important)

- **Modelul de chat implicit este `gpt-5-mini`** - un model actual, care nu este depreciat și nu folosește **raționament** modelele mai vechi „mini”, compatibile cu parametrul temperature. Începând din 2026, acestea (`gpt-4o-mini`, `gpt-4.1-mini`) sunt *în curs de depreciere*, așa că programa se standardizează pe familia GPT-5.
- **Modelele de raționament resping `temperature` și `top_p`**, și folosesc `max_output_tokens` (Responses API) / `max_completion_tokens` (completările de chat) în loc de `max_tokens`. Nu **adăugați** parametrul `temperature`/`top_p`/`max_tokens` în exemplele care apelează `gpt-5-mini`.
- **Pentru a demonstra `temperature`**, exemplele folosesc un model **Llama** prin intermediul punctului final Microsoft Foundry Models (`Llama-3.3-70B-Instruct`) model (`AZURE_INFERENCE_CHAT_MODEL`). Dirijați modelele de raționament prin ingineria prompturilor și controalele de raționament, nu prin parametrii de eșantionare.
- **Ajustare fină (Lecția 18)** păstrează `gpt-4.1-mini`: GPT-5 acceptă doar ajustarea fină prin consolidare (RFT), nu ajustarea fină supravegheată (SFT) prezentată acolo.
- Lecțiile 20 (Mistral) și 21 (Meta) păstrează `temperature`/`max_tokens` deoarece vizează modelele Mistral/și Llama, care le acceptă.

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

- **"Lecțiile „Learn”**: Concentrați-vă pe documentația și conceptele din README.md
- **"Lecțiile „Build”**: Includ exemple de cod funcționale în Python și TypeScript
- Fiecare lecție are un fișier README.md cu teoria, explicații despre cod și linkuri către conținut video

## Ghid de stil pentru cod

### Python

- Utilizați `python-dotenv` pentru gestionarea variabilelor de mediu
- Importați biblioteca `openai` pentru interacțiunile cu API-ul
- Utilizați `pylint` pentru verificarea stilului de cod (unele exemple includ `# pylint: disable=all` pentru simplitate)
- Respectați convențiile de denumire PEP 8
- Stocați acreditările API în fișierul `.env` , niciodată în cod

### TypeScript

- Utilizați `dotenv` pachetul pentru variabilele de mediu
- Configurarea TypeScript în `tsconfig.json` pentru fiecare aplicație
- Utilizați pachetul `openai` atât pentru Azure OpenAI, cât și pentru Microsoft Foundry Models (direcționați clientul către punctul final `/openai/v1/` punct final). Apelați `client.responses.create` pentru modele OpenAI, precum `gpt-5-mini`; utilizați `client.chat.completions.create` pentru modelele care nu sunt OpenAI (de exemplu, Llama, Mistral) și pentru demonstrațiile `temperature` demonstrații
- Utilizați `nodemon` pentru dezvoltare cu reîncărcare automată
- Compilați înainte de rulare: `npm run build` apoi `npm start`

### Convenții generale

- Păstrați exemplele de cod simple și instructive
- Includeți comentarii care explică conceptele-cheie
- Codul fiecărei lecții trebuie să fie autonom și executabil
- Folosiți o denumire consecventă: `aoai-` prefix pentru Azure OpenAI, `oai-` pentru OpenAI API, `githubmodels-` pentru Microsoft Foundry Models (prefix vechi păstrat din perioada GitHub Models)

## Ghid de documentare

### Stil Markdown

- Folosiți linkuri Markdown descriptive, cu textul linkului între paranteze drepte și URL-ul între paranteze rotunde
- Linkurile relative trebuie să înceapă cu `./` sau `../`
- Toate linkurile către domenii Microsoft trebuie să includă ID-ul de urmărire: `?WT.mc_id=academic-105485-koreyst`
- Linkurile către directorul `translations/` generat nu au nevoie de ID-uri de urmărire; fișierele țintă trebuie totuși să existe
- Nu folosiți în URL-uri variante localizate specifice unei țări (evitați `/en-us/`)
- Imaginile sunt stocate în folderul `./images` cu nume descriptive
- Folosiți în numele fișierelor caractere englezești, cifre și cratime

### Suport pentru traduceri

- Depozitul acceptă peste 40 de limbi prin fluxuri GitHub Actions automatizate
- Traducerile sunt stocate în directorul `translations/` director
- Nu trimiteți traduceri parțiale
- Traducerile automate nu sunt acceptate
- Imaginile traduse sunt stocate în directorul `translated_images/` director

## Testare și validare

### Verificări înainte de trimitere

Acest depozit folosește GitHub Actions pentru validare. Înainte de a trimite cereri PR:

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
   - Testați exemplele Python: activați mediul virtual și rulați scripturile
   - Testați exemplele TypeScript: `npm install`, `npm run build`, `npm start`
   - Verificați dacă variabilele de mediu sunt configurate corect
   - Verificați dacă cheile API funcționează cu exemplele de cod

3. **Exemple de cod**:
   - Asigurați-vă că tot codul rulează fără erori
   - Testați atât cu Azure OpenAI, cât și cu OpenAI API, acolo unde este cazul
   - Verificați dacă exemplele funcționează cu Microsoft Foundry Models, acolo unde este acceptat

### Teste automatizate

Rulați testele utilitare comune și verificările de regresie pentru exemplele științifice din rădăcina depozitului:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Verificările științifice rulează codul notebook-urilor folosind biblioteci numerice reale și răspunsuri sintetice ale
furnizorului. Ele nu validează disponibilitatea modelelor active, acreditările sau
comportamentul serviciului. Separați verificările furnizorilor activi și nu includeți niciodată secretele acestora în commit-uri.

## Ghid pentru cererile PR

### Înainte de trimitere

1. Testați modificările de cod atât în Python, cât și în TypeScript, dacă este cazul
2. Rulați validarea Markdown (se declanșează automat la crearea unei cereri PR)
3. Asigurați-vă că toate URL-urile Microsoft au ID-uri de urmărire
4. Verificați validitatea linkurilor relative
5. Verificați dacă referințele la imagini sunt corecte

### Formatul titlului PR

- Folosiți titluri descriptive: `[Lesson 06] Fix Python example typo` sau `Update README for lesson 08`
- Adăugați numerele problemelor, dacă este cazul: `Fixes #123`

### Descrierea PR

- Explicați ce s-a modificat și de ce
- Adăugați linkuri către problemele asociate
- Pentru modificările de cod, precizați ce exemple au fost testate
- Pentru cererile PR de traducere, includeți toate fișierele necesare unei traduceri complete

### Cerințe pentru contribuții

- Semnați Microsoft CLA (automat la prima cerere PR)
- Forkați depozitul în contul dumneavoastră înainte de a face modificări
- O singură cerere PR pentru fiecare modificare logică (nu combinați remedieri fără legătură între ele)
- Păstrați cererile PR concentrate și mici, dacă este posibil

## Fluxuri de lucru uzuale

### Adăugarea unui exemplu de cod nou

1. Accesați directorul lecției corespunzătoare
2. Creați exemplul în subdirectorul `python/` sau `typescript/` subdirector
3. Respectați convenția de denumire: `{provider}-{example-name}.{py|ts|js}`
4. Testați cu acreditări API reale
5. Documentați toate variabilele de mediu noi în README-ul lecției

### Actualizarea documentației

1. Editați README.md în directorul lecției
2. Respectați ghidul Markdown (ID-uri de urmărire, linkuri relative)
3. Actualizarea traducerilor este gestionată de GitHub Actions (nu le editați manual)
4. Testați validitatea tuturor linkurilor

### Lucrul cu Dev Containers

1. Depozitul include `.devcontainer/devcontainer.json`
2. Scriptul post-creare instalează automat dependențele Python
3. Extensiile pentru Python și Jupyter sunt preconfigurate
4. Mediul se bazează pe `mcr.microsoft.com/devcontainers/universal:2.13`, cu Python 3.14.11 selectat de caracteristica Python

## Implementare și publicare

Acesta este un depozit educațional — nu există un proces de implementare. Curriculumul este utilizat prin intermediul:

1. **Depozitului GitHub**: Acces direct la cod și documentație
2. **GitHub Codespaces**: Mediu de dezvoltare instantaneu, cu configurare predefinită
3. **Microsoft Learn**: Conținutul poate fi republicat pe platforma oficială de învățare
4. **docsify**: Site de documentație generat din Markdown (consultați `docsifytopdf.js` și `package.json`)

### Crearea site-ului de documentație

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Depanare

### Probleme frecvente

**Erori la importul Python**:
- Asigurați-vă că mediul virtual este activat
- Rulați `pip install -r requirements.txt`
- Verificați dacă versiunea Python este 3.12 sau ulterioară (Se recomandă versiunea 3.14.11)

**Erori la compilarea TypeScript**:
- Rulați `npm install` în directorul aplicației respective
- Verificați dacă versiunea Node.js este compatibilă
- Ștergeți `node_modules` și reinstalați dacă este necesar

**Erori de autentificare API**:
- Verificați dacă fișierul `.env` există și conține valorile corecte
- Verificați dacă cheile API sunt valide și nu au expirat
- Asigurați-vă că URL-urile punctelor finale sunt corecte pentru regiunea dumneavoastră

**Variabile de mediu lipsă**:
- Copiați `.env.copy` în `.env`
- Completați toate valorile necesare pentru lecția la care lucrați
- Reporniți aplicația după actualizare `.env`

## Resurse suplimentare

- [Ghid de configurare a cursului](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Ghid de contribuție](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Cod de conduită](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Politică de securitate](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Colecție de exemple avansate de cod](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Note specifice proiectului

- Acesta este un depozit **educațional** axat pe învățare, nu pe cod pentru producție
- Exemplele sunt intenționat simple și axate pe predarea conceptelor
- Calitatea codului este echilibrată cu claritatea didactică
- Fiecare lecție este autonomă și poate fi parcursă independent
- Depozitul acceptă mai mulți furnizori API: Azure OpenAI, OpenAI, Microsoft Foundry Models și furnizori offline precum Foundry Local și Ollama
- Conținut multilingv cu fluxuri de lucru de traducere automatizate
- Comunitate activă pe Discord pentru întrebări și asistență

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->