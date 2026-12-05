# AGENTS.md

## Projekto apžvalga

Šiame saugykloje yra išsamus 21 pamokos kursas, mokantis Generatyviosios dirbtinio intelekto pagrindų ir programėlių kūrimo. Kursas skirtas pradedantiesiems ir apima viską nuo pagrindinių koncepcijų iki gamybai paruoštų programų kūrimo.

**Pagrindinės technologijos:**
- Python 3.9+ su bibliotekomis: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript su Node.js ir bibliotekomis: `openai` (Azure OpenAI ir Microsoft Foundry modeliai, abu per `/openai/v1/` galinį tašką)
- Beta versijos `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK buvo nutrauktas 2026-08-26; jo nenaudokite - vietoje to naudokite `openai` SDK su Foundry `/openai/v1/` galiniu tašku
- Azure OpenAI paslauga, OpenAI API ir Microsoft Foundry modeliai (GitHub modeliai buvo nutraukti 2026 m. liepos pabaigoje)
- Jupyter užrašų knygelės interaktyviam mokymuisi
- Dev konteineriai nuosekliai vystymo aplinkai

**Saugyklos struktūra:**
- 21 numeruotos pamokų direktorijos (00-21), kuriose yra README, kodo pavyzdžiai ir užduotys
- Keli įgyvendinimai: Python, TypeScript ir kartais .NET pavyzdžiai
- Vertimų direktorija su daugiau nei 40 kalbų versijų
- Centralizuotas konfigūravimas per `.env` failą (naudoti `.env.copy` kaip šabloną)

## Sąrankos komandos

### Pradinė saugyklos sąranka

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python aplinkos sąranka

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

### Node.js/TypeScript sąranka

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev konteinerio sąranka (rekomenduojama)

Saugykloje yra `.devcontainer` konfigūracija GitHub Codespaces arba VS Code Dev konteineriams:

1. Atidarykite saugyklą GitHub Codespaces arba VS Code su Dev konteinerių plėtiniu
2. Dev konteineris automatiškai:
   - Įdiegia Python priklausomybes iš `requirements.txt`
   - Paleidžia post-create skriptą (`.devcontainer/post-create.sh`)
   - Nustato Jupyter branduolį

## Vystymo darbo eiga

### Aplinkos kintamieji

Visose pamokose, kur reikalingas API prieigos; naudojami aplinkos kintamieji, apibrėžti `.env` faile:

- `OPENAI_API_KEY` - OpenAI API
- `AZURE_OPENAI_API_KEY` - Azure OpenAI Microsoft Foundry (Azure OpenAI paslauga dabar yra Microsoft Foundry dalis: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI galinio taško URL (Foundry išteklių galinis taškas)
- `AZURE_OPENAI_DEPLOYMENT` - Pokalbių užbaigimo modelio diegimo pavadinimas (kurso numatytasis: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Embedding modelio diegimo pavadinimas (kurso numatytasis: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API versija (numatytoji: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face modeliams
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry išteklių pagrindinis URL (pvz., `https://<resource-name>.services.ai.azure.com`, be `/models` galūnės) daugiašaltinių modelių katalogui; pavyzdžiai prideda `/openai/v1/` ir naudoja `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry modelių API raktas (pakeičia nutrauktą `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Modelis be sprendimo (pvz., `Llama-3.3-70B-Instruct`) naudojamas `temperature` pavyzdžiuose, kadangi sprendimo modeliai nepalaiko mėginių valdymo

### Modelių konvencijos (svarbu)

- **Numatytasis pokalbių modelis yra `gpt-5-mini`** - dabartinis, nepasenęs **mąstymo** modelis. Nuo 2026 metų senesni temperatūrą palaikantys "mini" modeliai (`gpt-4o-mini`, `gpt-4.1-mini`) yra *atsisakomi*, todėl mokymo programa standartizuoja GPT-5 šeimą.
- **Mąstymo modeliai nepriima `temperature` ir `top_p`**, o naudoja `max_output_tokens` (Atsakymų API) / `max_completion_tokens` (pokalbių užbaigimai) vietoje `max_tokens`. **Nenaudokite** `temperature`/`top_p`/`max_tokens` pavyzdžiuose, kurie kviečia `gpt-5-mini`.
- **Norint demonstruoti `temperature`**, pavyzdžiai naudoja **Llama** modelį (`Llama-3.3-70B-Instruct`) per Microsoft Foundry Models galinį tašką (`AZURE_INFERENCE_CHAT_MODEL`). Valdykite mąstymo modelius naudodami užklausų inžineriją + mąstymo valdymą vietoje atsitiktinių nustatymų.
- **Tikslinis mokymas (18 pamoka)** palaiko `gpt-4.1-mini`: GPT-5 palaiko tik sustiprinto mokymo tikslinimą (RFT), o ne prižiūrimą tikslinimą (SFT), kaip parodyta ten.
- 20 (Mistral) ir 21 (Meta) pamokos palaiko `temperature`/`max_tokens`, nes jos taikomos Mistral/Llama modeliams, kurie juos palaiko.

### Python pavyzdžių vykdymas

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript pavyzdžių vykdymas

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter užrašų knygelių vykdymas

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Darbas su skirtingų tipų pamokomis

- **„Mokymosi“ pamokos**: dėmesys README.md dokumentacijai ir sąvokoms
- **„Kūrimo“ pamokos**: apima veikiamus kodo pavyzdžius Python ir TypeScript kalbomis
- Kiekviena pamoka turi README.md su teorija, kodo peržiūromis ir vaizdo turinio nuorodomis

## Kodo stiliaus gairės

### Python

- Naudokite `python-dotenv` aplinkos kintamiesiems valdyti
- Naudokite `openai` biblioteką API sąveikai
- Naudokite `pylint` lintinimui (kai kuriuose pavyzdžiuose naudojama `# pylint: disable=all` dėl paprastumo)
- Laikykitės PEP 8 pavadinimų konvencijų
- API kredencialus saugokite `.env` faile, niekada kode

### TypeScript

- Naudokite `dotenv` paketą aplinkos kintamiesiems
- TypeScript konfigūracija kiekvienoje programoje faile `tsconfig.json`
- Naudokite `openai` paketą tiek Azure OpenAI, tiek Microsoft Foundry Models (nukreipkite klientą į `/openai/v1/` galinį tašką). Kvieskite `client.responses.create` OpenAI modeliams, tokiems kaip `gpt-5-mini`; naudokite `client.chat.completions.create` ne OpenAI modeliams (pvz., Llama, Mistral) ir `temperature` demonstracijoms
- Naudokite `nodemon` kūrimui su automatinio perkrovimo funkcija
- Prieš paleisdami vykdykite: `npm run build` po to `npm start`

### Bendrosios konvencijos

- Išlaikykite kodo pavyzdžius paprastus ir mokomuosius
- Pridėkite komentarus, paaiškinančius pagrindines sąvokas
- Kiekvienos pamokos kodas turi būti savarankiškas ir paleidžiamas
- Naudokite nuoseklų pavadinimą: `aoai-` prefiksas Azure OpenAI, `oai-` OpenAI API, `githubmodels-` Microsoft Foundry Models (šlaunami prefiksai iš GitHub Models laikų)

## Dokumentacijos gairės

### Markdown stilius

- Visos URL turi būti įvyniotos į `[text](../../url)` formatą, be papildomų tarpų
- Santykinės nuorodos turi prasidėti `./` arba `../`
- Visos nuorodos į Microsoft domenus turi turėti sekimo ID: `?WT.mc_id=academic-105485-koreyst`
- Venkite šalių specifinių lokalizacijų URL (venkite `/en-us/`)
- Vaizdai saugomi `./images` aplanke su aprašomaisiais pavadinimais
- Naudokite anglų kalbos simbolius, skaičius ir brūkšnelius bylos pavadinimuose

### Vertimo palaikymas

- Saugykla palaiko 40+ kalbų automatizuotomis GitHub Actions
- Vertimai saugomi `translations/` kataloge
- Nepateikite dalinių vertimų
- Mašininiai vertimai nepriimami
- Išversti vaizdai saugomi `translated_images/` kataloge

## Testavimas ir validacija

### Prieš pateikiant patikrinimai

Ši saugykla naudoja GitHub Actions validacijai. Prieš siųsdami PR:

1. **Patikrinkite Markdown nuorodas**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Rankinis testavimas**:
   - Testuokite Python pavyzdžius: suaktyvinkite venv ir vykdykite scenarijus
   - Testuokite TypeScript pavyzdžius: `npm install`, `npm run build`, `npm start`
   - Patikrinkite, ar aplinkos kintamieji yra teisingai sukonfigūruoti
   - Įsitikinkite, kad API raktai veikia su kodo pavyzdžiais

3. **Kodo pavyzdžiai**:
   - Įsitikinkite, kad visas kodas veikia be klaidų
   - Testuokite tiek su Azure OpenAI, tiek su OpenAI API, kai taikoma
   - Patikrinkite, ar pavyzdžiai veikia su Microsoft Foundry Models, jei palaikoma

### Automatiniai testai nėra

Tai mokomoji saugykla, skirta pamokoms ir pavyzdžiams. Vienetinių ar integracinių testų paleisti nėra. Validacija daugiausia vykdoma:
- Rankiniu pavidalu testuojant kodo pavyzdžius
- GitHub Actions tikrinant Markdown
- Bendruomenės peržiūrint mokomąjį turinį

## Pull Request gairės

### Prieš pateikiant

1. Testuokite kodo pakeitimus tiek Python, tiek TypeScript, kai taikoma
2. Paleiskite Markdown validaciją (automatiškai vykdoma PR metu)
3. Įsitikinkite, kad visose Microsoft URL yra sekimo ID
4. Patikrinkite, ar santykinės nuorodos yra galiojančios
5. Patikrinkite, ar vaizdai yra tinkamai nurodyti

### PR antraštės formatas

- Naudokite aiškias antraštes: `[Lesson 06] Fix Python example typo` arba `Update README for lesson 08`
- Nurodykite susijusių problemų numerius, jei taikoma: `Fixes #123`

### PR aprašymas

- Paaiškinkite, kas pakeista ir kodėl
- Nurodykite susijusias problemas
- Jei keitėte kodą, nurodykite, kurie pavyzdžiai buvo testuoti
- Vertimo PR atveju pateikite visus failus pilnam vertimui

### Indėlio reikalavimai

- Pasirašykite Microsoft CLA (automatiškai pirmojo PR metu)
- Padarykite saugyklos šaką savo paskyroje prieš keisdami
- Vienas PR vienam loginį pokyčiui (nesujunkite nesusijusių pataisymų)
- Laikykite PR orientuotus ir mažus, jei įmanoma

## Dažniausios darbo eigos

### Naujo kodo pavyzdžio pridėjimas

1. Pereikite į atitinkamą pamokos katalogą
2. Sukurkite pavyzdį `python/` arba `typescript/` poaplankyje
3. Vadovaukitės pavadinimų sistema: `{provider}-{example-name}.{py|ts|js}`
4. Testuokite su tikrais API kredencialais
5. Dokumentuokite bet kokius naujus aplinkos kintamuosius pamokos README faile

### Dokumentacijos atnaujinimas

1. Redaguokite README.md pamokos kataloge
2. Vadovaukitės Markdown gairėmis (sekimo ID, santykinės nuorodos)
3. Vertimus tvarko GitHub Actions (nereikia redaguoti rankiniu būdu)
4. Patikrinkite, ar visos nuorodos galioja

### Darbas su Dev konteineriais

1. Saugykla turi `.devcontainer/devcontainer.json`
2. Sukūrimo po skriptas automatiškai įdiegia Python priklausomybes
3. Išplėtimai Python ir Jupyter iš anksto sukonfigūruoti
4. Aplinką pagrindžia `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Diegimas ir publikavimas

Tai mokymosi saugykla - diegimo proceso nėra. Mokymo medžiaga vartojama per:

1. **GitHub saugyklą**: tiesioginė prieiga prie kodo ir dokumentacijos
2. **GitHub Codespaces**: momentinė kūrimo aplinka su iš anksto sukonfigūruotu nustatymu
3. **Microsoft Learn**: turinys gali būti paskelbtas oficialiame mokymosi platformoje
4. **docsify**: dokumentacijos svetainė iš Markdown (žr. `docsifytopdf.js` ir `package.json`)

### Dokumentacijos svetainės kūrimas

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Gedimų šalinimas

### Dažnos problemos

**Python importo klaidos**:
- Įsitikinkite, kad virtuali aplinka yra suaktyvinta
- Vykdykite `pip install -r requirements.txt`
- Patikrinkite, kad Python versija būtų 3.9 ar naujesnė

**TypeScript kompiliatoriaus klaidos**:
- Vykdykite `npm install` atitinkamame programos kataloge
- Patikrinkite, ar Node.js versija yra suderinama
- Išvalykite `node_modules` ir, jei reikia, įdiekite iš naujo

**API autentifikacijos klaidos**:
- Patikrinkite, ar `.env` failas egzistuoja ir turi teisingas reikšmes
- Patikrinkite, ar API raktai galioja ir nėra pasibaigę
- Įsitikinkite, kad galinio taško URL yra teisingas jūsų regionui

**Trūksta aplinkos kintamųjų**:
- Nukopijuokite `.env.copy` į `.env`
- Užpildykite visus reikiamus reikšmes pamokos, kurioje dirbate, atveju
- Atnaujinus `.env`, perkraukite savo programą

## Papildomi ištekliai

- [Kurso nustatymo vadovas](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Indėlio gairės](./CONTRIBUTING.md)
- [Elgesio kodeksas](./CODE_OF_CONDUCT.md)
- [Saugumo politika](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Išplėstų kodo pavyzdžių rinkinys](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Projekto specifinės pastabos

- Tai **mokomoji saugykla**, orientuota į mokymą, o ne gamybinį kodą
- Pavyzdžiai yra tyčia paprasti ir skirti mokymuisi
- Kodo kokybė subalansuota su mokymosi aiškumu
- Kiekviena pamoka yra savarankiška ir gali būti užbaigta nepriklausomai
- Saugykla palaiko kelis API tiekėjus: Azure OpenAI, OpenAI, Microsoft Foundry Models ir neprisijungus veikiančius tiekėjus, tokius kaip Foundry Local ir Ollama
- Turinys daugiakalbis su automatizuotomis vertimo darbo eigos sistemomis
- Aktyvi bendruomenė Discord platformoje klausimams ir palaikymui

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->