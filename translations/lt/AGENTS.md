# AGENTS.md

## Projekto apžvalga

Šioje saugykloje pateikiama išsami 21 pamokos mokymo programa, kurioje mokoma generatyvinio DI pagrindų ir programų kūrimo. Kursas skirtas pradedantiesiems ir apima viską – nuo pagrindinių sąvokų iki gamybai paruoštų programų kūrimo.

**Pagrindinės technologijos:**
- Python 3.12+ (Rekomenduojama Python 3.14.11 versija) su bibliotekomis: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript su Node.js ir bibliotekomis: `openai` („Azure OpenAI“ ir „Microsoft Foundry Models“ – abiem naudojant `/openai/v1/` galinį punktą)
- Beta versijos `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK nebenaudojamas nuo 2026-08-26; jo nenaudokite – vietoj jo naudokite `openai` SDK su „Foundry“ `/openai/v1/` galiniu punktu
- „Azure OpenAI Service“, „OpenAI API“ ir „Microsoft Foundry Models“ („GitHub Models“ paslauga nutraukta 2026 m. liepos pabaigoje)
- „Jupyter“ bloknotai interaktyviam mokymuisi
- „Dev Containers“ nuosekliai kūrimo aplinkai užtikrinti

**Saugyklos struktūra:**
- 21 sunumeruotas pamokų katalogas (00-21) su README failais, kodo pavyzdžiais ir užduotimis
- Kelios realizacijos: Python, TypeScript ir kartais .NET pavyzdžiai
- Vertimų katalogas su daugiau nei 40 kalbų versijomis
- Centralizuota konfigūracija per `.env` failą (naudokite `.env.copy` kaip šabloną)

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

Naujoms aplinkoms naudokite Python 3.14.11. Mažiausia palaikoma versija – Python 3.12.
Pamokoms, turinčioms atskirą reikalavimų failą, sukurkite atskirą aplinką.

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

### „Dev Container“ sąranka (Rekomenduojama)

Saugykloje yra `.devcontainer` konfigūracija, skirta „GitHub Codespaces“ arba VS Code „Dev Containers“:

1. Atidarykite saugyklą „GitHub Codespaces“ arba VS Code su „Dev Containers“ plėtiniu
2. „Dev Container“ automatiškai atliks šiuos veiksmus:
   - Įdiegs Python priklausomybes iš `requirements.txt`
   - Paleis kūrimo pabaigos scenarijų (`.devcontainer/post-create.sh`)
   - Sukonfigūruos „Jupyter“ branduolį

## Kūrimo eiga

### Aplinkos kintamieji

Visose pamokose, kurioms reikalinga API prieiga, naudojami aplinkos kintamieji, apibrėžti faile `.env`:

- `OPENAI_API_KEY` „OpenAI API“ atveju
- `AZURE_OPENAI_API_KEY` „Azure OpenAI“ „Microsoft Foundry“ aplinkoje atveju („Azure OpenAI Service“ dabar yra „Microsoft Foundry“ dalis: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` „Azure OpenAI“ galinio punkto URL („Foundry“ ištekliaus galinis punktas)
- `AZURE_OPENAI_DEPLOYMENT` Pokalbių užbaigimo modelio diegimo pavadinimas (numatytoji kurso reikšmė: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` Įterpinių modelio diegimo pavadinimas (numatytoji kurso reikšmė: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` API versija (numatytoji reikšmė: `2024-10-21`)
- `HUGGING_FACE_API_KEY` „Hugging Face“ modeliams
- `AZURE_INFERENCE_ENDPOINT` „Microsoft Foundry“ ištekliaus bazinis URL (pvz. `https://<resource-name>.services.ai.azure.com`, be `/models` priesagos) kelių teikėjų modelių katalogui; pavyzdžiuose pridedama `/openai/v1/` ir naudojamas `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` „Microsoft Foundry Models“ API raktas (pakeičia nebenaudojamą `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` Nesamprotaujantis modelis (pvz. `Llama-3.3-70B-Instruct`) naudojamas `temperature` pavyzdžiuose, nes samprotaujantys modeliai nepalaiko atrankos valdiklių

### Modelių naudojimo taisyklės (svarbu)

- **Numatytasis pokalbių modelis yra `gpt-5-mini`** – šiuolaikinis, nebenaudojamas ne **samprotaujantis** modelis. 2026 m. senesni temperatūros parametrą palaikantys „mini“ modeliai (`gpt-4o-mini`, `gpt-4.1-mini`) yra *nebenaudojami*, todėl mokymo programoje standartizuojamas GPT-5 šeimos modelių naudojimas.
- **Samprotaujantys modeliai atmeta parametrus `temperature` ir `top_p`**, ir vietoj jų naudoja `max_output_tokens` (Responses API) / `max_completion_tokens` (pokalbių užbaigimo API) vietoj `max_tokens`. Nedarykite **to** pridėdami `temperature`/`top_p`/`max_tokens` prie pavyzdžių, kuriuose kviečiama `gpt-5-mini`.
- **Norint pademonstruoti `temperature`**, pavyzdžiuose naudojamas **„Llama“** modelis (`Llama-3.3-70B-Instruct`) per „Microsoft Foundry Models“ galinį punktą (`AZURE_INFERENCE_CHAT_MODEL`). Samprotaujantiems modeliams valdyti naudokite raginimų inžineriją ir samprotavimo valdiklius, o ne atrankos parametrus.
- **Tikslusis derinimas (18 pamokoje)** išlaikomas `gpt-4.1-mini`: GPT-5 palaiko tik tikslųjį derinimą pastiprinamuoju mokymusi (RFT), o ne prižiūrimąjį tikslųjį derinimą (SFT) kaip parodyta ten.
- 20 pamoka („Mistral“) ir 21 pamoka („Meta“) išlaiko `temperature`/`max_tokens` nes jos skirtos „Mistral“ ir/„Llama“ modeliams, kurie tai palaiko.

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

### „Jupyter“ bloknotų vykdymas

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Darbas su skirtingų tipų pamokomis

- **"„Learn“ pamokos**: Daugiausia dėmesio skirkite README.md dokumentacijai ir sąvokoms
- **"„Build“ pamokos**: Pateikiami veikiantys kodo pavyzdžiai Python ir TypeScript kalbomis
- Kiekvienoje pamokoje yra README.md failas su teorija, kodo paaiškinimu ir nuorodomis į vaizdo įrašus

## Kodo stiliaus gairės

### Python

- Naudokite `python-dotenv` aplinkos kintamiesiems tvarkyti
- Importuokite `openai` biblioteką API sąveikai
- Naudokite `pylint` kodo stiliaus tikrinimui (kai kuriuose pavyzdžiuose paprastumo dėlei naudojama `# pylint: disable=all` biblioteka)
- Laikykitės PEP 8 vardų suteikimo taisyklių
- API prisijungimo duomenis laikykite faile `.env` , niekada ne kode

### TypeScript

- Naudokite `dotenv` paketą aplinkos kintamiesiems
- Kiekvienoje programoje TypeScript konfigūruokite faile `tsconfig.json` kiekvienai programai
- Naudokite `openai` paketą „Azure OpenAI“ ir „Microsoft Foundry Models“ (nustatykite kliento galinį punktą į `/openai/v1/` galinį punktą). Naudokite `client.responses.create` „OpenAI“ modeliams, pvz., `gpt-5-mini`; naudokite `client.chat.completions.create` ne „OpenAI“ modeliams (pvz., „Llama“, „Mistral“) ir `temperature` demonstracijoms
- Naudokite `nodemon` kūrimui su automatiniu perkrovimu
- Prieš vykdydami, sukurkite programą: `npm run build` tada `npm start`

### Bendrosios taisyklės

- Kodo pavyzdžiai turi būti paprasti ir mokomieji
- Įtraukite komentarus, paaiškinančius pagrindines sąvokas
- Kiekvienos pamokos kodas turi būti savarankiškas ir vykdomas
- Laikykitės nuoseklaus vardų suteikimo: `aoai-` priešdėlis „Azure OpenAI“ `oai-` „OpenAI API“ atveju, `githubmodels-` „Microsoft Foundry Models“ atveju (senasis priešdėlis, išlikęs iš „GitHub Models“ laikotarpio)

## Dokumentacijos gairės

### Markdown stilius

- Naudokite aprašomąsias Markdown nuorodas: nuorodos tekstą rašykite laužtiniuose skliaustuose, o URL – skliaustuose
- Santykinės nuorodos turi prasidėti `./` arba `../`
- Visose nuorodose į „Microsoft“ domenus turi būti sekimo ID: `?WT.mc_id=academic-105485-koreyst`
- Nuorodoms į sugeneruotą `translations/` katalogą sekimo ID nereikia; tiksliniai failai vis tiek turi egzistuoti
- URL nenaudokite konkrečiai šaliai skirtų lokalės žymų (venkite `/en-us/`)
- Paveikslėliai saugomi aplanke `./images` su aprašomaisiais pavadinimais
- Failų pavadinimuose naudokite lotyniškas raides, skaičius ir brūkšnelius

### Vertimų palaikymas

- Saugykla palaiko daugiau nei 40 kalbų, naudojant automatizuotas „GitHub Actions“ darbo eigas
- Vertimai saugomi kataloge `translations/` katalogas
- Net teikite dalinių vertimų
- Mašininiai vertimai nepriimami
- Išversti paveikslėliai saugomi kataloge `translated_images/` katalogas

## Testavimas ir tikrinimas

### Patikros prieš pateikiant

Šioje saugykloje tikrinimui naudojamos „GitHub Actions“. Prieš pateikdami PR:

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
   - Išbandykite Python pavyzdžius: suaktyvinkite venv ir paleiskite scenarijus
   - Išbandykite TypeScript pavyzdžius: `npm install`, `npm run build`, `npm start`
   - Patikrinkite, ar aplinkos kintamieji sukonfigūruoti teisingai
   - Patikrinkite, ar API raktai veikia su kodo pavyzdžiais

3. **Kodo pavyzdžiai**:
   - Įsitikinkite, kad visas kodas vykdomas be klaidų
   - Jei taikoma, išbandykite su „Azure OpenAI“ ir „OpenAI API“
   - Patikrinkite, ar pavyzdžiai veikia su „Microsoft Foundry Models“, jei palaikoma

### Automatizuoti testai

Paleiskite bendrųjų paslaugų testus ir mokslinių pavyzdžių regresijos patikras iš saugyklos šakninio katalogo:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Atliekant mokslines patikras bloknotų kodas vykdomas naudojant tikras skaitinių skaičiavimų bibliotekas ir sintetinius
teikėjų atsakymus. Jomis netikrinamas tiesioginis modelių pasiekiamumas, prisijungimo duomenys ar
paslaugos veikimas. Tiesioginio teikėjų tikrinimo patikras vykdykite atskirai ir niekada neįkelkite jų paslapčių į saugyklą.

## Pull request gairės

### Prieš pateikiant

1. Jei taikoma, išbandykite kodo pakeitimus ir Python, ir TypeScript kalbomis
2. Paleiskite Markdown tikrinimą (automatiškai paleidžiamas pateikus PR)
3. Įsitikinkite, kad visuose „Microsoft“ URL yra sekimo ID
4. Patikrinkite, ar santykinės nuorodos galioja
5. Patikrinkite, ar paveikslėliai nurodyti teisingai

### PR pavadinimo formatas

- Naudokite aprašomuosius pavadinimus: `[Lesson 06] Fix Python example typo` arba `Update README for lesson 08`
- Jei taikoma, nurodykite susijusių problemų numerius: `Fixes #123`

### PR aprašas

- Paaiškinkite, kas buvo pakeista ir kodėl
- Pateikite nuorodas į susijusias problemas
- Keisdami kodą nurodykite, kurie pavyzdžiai buvo išbandyti
- Pateikdami vertimo PR, įtraukite visus failus, reikalingus užbaigtam vertimui

### Dalyvavimo reikalavimai

- Pasirašykite „Microsoft CLA“ (automatiškai pateikiama su pirmuoju PR)
- Prieš atlikdami pakeitimus, išsišakokite saugyklą į savo paskyrą
- Viename PR pateikite vieną logišką pakeitimą (nejunkite nesusijusių pataisymų)
- Kai įmanoma, PR apimtis turi būti nedidelė ir sutelkta į vieną tikslą

## Įprastos darbo eigos

### Naujo kodo pavyzdžio pridėjimas

1. Atverkite atitinkamą pamokos katalogą
2. Sukurkite pavyzdį pakatalogyje `python/` arba `typescript/` pakatalogyje
3. Laikykitės vardų suteikimo taisyklės: `{provider}-{example-name}.{py|ts|js}`
4. Išbandykite naudodami tikrus API prisijungimo duomenis
5. Pamokos README faile dokumentuokite visus naujus aplinkos kintamuosius

### Dokumentacijos atnaujinimas

1. Redaguokite README.md failą pamokos kataloge
2. Laikykitės Markdown gairių (sekimo ID, santykinės nuorodos)
3. Vertimų atnaujinimus tvarko „GitHub Actions“ (neredaguokite jų rankiniu būdu)
4. Patikrinkite, ar visos nuorodos galioja

### Darbas su „Dev Containers“

1. Saugykloje yra `.devcontainer/devcontainer.json`
2. Kūrimo pabaigos scenarijus automatiškai įdiegia Python priklausomybes
3. Python ir „Jupyter“ plėtiniai iš anksto sukonfigūruoti
4. Aplinka pagrįsta `mcr.microsoft.com/devcontainers/universal:2.13`, o Python funkcijoje pasirinkta Python 3.14.11 versija

## Diegimas ir publikavimas

Tai mokomoji saugykla, todėl diegimo proceso nėra. Mokymo programa naudojama per:

1. **„GitHub“ saugykla**: Tiesioginė prieiga prie kodo ir dokumentacijos
2. **„GitHub Codespaces“**: Momentinė kūrimo aplinka su iš anksto sukonfigūruota sąranka
3. **„Microsoft Learn“**: Turinys gali būti sinchronizuojamas su oficialia mokymosi platforma
4. **docsify**: Iš Markdown sukuriama dokumentacijos svetainė (žr. `docsifytopdf.js` ir `package.json`)

### Dokumentacijos svetainės kūrimas

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Trikčių šalinimas

### Dažniausios problemos

**Python importavimo klaidos**:
- Įsitikinkite, kad virtualioji aplinka suaktyvinta
- Paleiskite `pip install -r requirements.txt`
- Patikrinkite, ar naudojama Python 3.12 arba naujesnė versija (Rekomenduojama 3.14.11 versija)

**TypeScript kūrimo klaidos**:
- Paleiskite `npm install` konkrečios programos kataloge
- Patikrinkite, ar Node.js versija suderinama
- Išvalykite `node_modules` ir, jei reikia, įdiekite iš naujo

**API autentifikavimo klaidos**:
- Patikrinkite, ar `.env` failas yra ir jame nurodytos teisingos reikšmės
- Patikrinkite, ar API raktai galioja ir nėra nebegaliojantys
- Įsitikinkite, kad jūsų regionui skirti galinių punktų URL yra teisingi

**Trūksta aplinkos kintamųjų**:
- Nukopijuokite `.env.copy` į `.env`
- Užpildykite visas reikalingas reikšmes pamokai, su kuria dirbate
- Atnaujinę programą, paleiskite ją iš naujo `.env`

## Papildomi ištekliai

- [Kurso sąrankos vadovas](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Dalyvavimo gairės](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Elgesio kodeksas](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Saugumo politika](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [„Azure AI“ „Discord“ serveris](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Pažangių kodo pavyzdžių rinkinys](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Su projektu susijusios pastabos

- Tai **mokomoji saugykla** skirta mokymuisi, o ne gamybiniam kodui
- Pavyzdžiai sąmoningai paprasti ir skirti sąvokoms mokyti
- Kodo kokybė derinama su aiškumu mokymosi tikslais
- Kiekviena pamoka yra savarankiška ir ją galima atlikti atskirai
- Saugykla palaiko kelis API teikėjus: „Azure OpenAI“, „OpenAI“, „Microsoft Foundry Models“ ir neprisijungus veikiančius teikėjus, pvz., „Foundry Local“ ir „Ollama“
- Turinys pateikiamas keliomis kalbomis, o vertimo procesai automatizuoti
- Aktyvi bendruomenė Discord platformoje klausimams ir pagalbai

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->