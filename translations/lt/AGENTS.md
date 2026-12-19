# AGENTS.md

## Projekto apžvalga

Šioje saugykloje pateikiama išsami 21 pamokos mokymo programa, kurioje mokoma generatyviojo DI pagrindų ir programų kūrimo. Kursas skirtas pradedantiesiems ir apima viską – nuo pagrindinių sąvokų iki gamybai paruoštų programų kūrimo.

**Pagrindinės technologijos:**
- Python 3.12+ (Rekomenduojama Python 3.14.11) su bibliotekomis: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript su Node.js ir bibliotekomis: `openai` (Azure OpenAI ir Microsoft Foundry Models – abiem naudojant `/openai/v1/` galinį tašką)
- Beta versijos `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK palaikymas buvo nutrauktas 2026-08-26; jo nenaudokite – vietoj jo naudokite `openai` SDK su Foundry `/openai/v1/` galiniu tašku
- Azure OpenAI Service, OpenAI API ir Microsoft Foundry Models (GitHub Models palaikymas buvo nutrauktas 2026 m. liepos pabaigoje)
- Jupyter Notebooks interaktyviajam mokymuisi
- Dev Containers nuosekliai kūrimo aplinkai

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

### Dev Container sąranka (Rekomenduojama)

Saugykloje yra `.devcontainer` konfigūracija, skirta GitHub Codespaces arba VS Code Dev Containers:

1. Atidarykite saugyklą GitHub Codespaces arba VS Code su Dev Containers plėtiniu
2. Dev Container automatiškai:
   - Įdiegia Python priklausomybes iš `requirements.txt`
   - Paleidžia kūrimo pabaigos scenarijų (`.devcontainer/post-create.sh`)
   - Sukonfigūruoja Jupyter branduolį

## Kūrimo darbo eiga

### Aplinkos kintamieji

Visose pamokose, kurioms reikia API prieigos, naudojami aplinkos kintamieji, apibrėžti faile `.env`:

- `OPENAI_API_KEY` - OpenAI API
- `OPENAI_IMAGE_MODEL` - Pasirenkamas tiesioginis OpenAI vaizdo momentinės kopijos perrašymas (numatytoji reikšmė: `gpt-image-2.5-flare-2026-09-08`; gyvavimo ciklo vartai lieka atviri)
- `AZURE_OPENAI_API_KEY` - Azure OpenAI Microsoft Foundry aplinkoje (Azure OpenAI Service dabar yra Microsoft Foundry dalis: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI galinio taško URL (Foundry ištekliaus galinis taškas)
- `AZURE_OPENAI_DEPLOYMENT` - Teksto modelio diegimo pavadinimas (siūlomas kursui: `gpt-6-luna`, Azure versija `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Įterpinių modelio diegimo pavadinimas (numatytoji reikšmė kursui: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Atskiras vaizdų diegimas 09 pamokai; niekada nenaudokite teksto diegimo
- `AZURE_OPENAI_API_VERSION` - API versija (numatytoji reikšmė: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face modeliams
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry ištekliaus bazinis URL (pvz., `https://<resource-name>.services.ai.azure.com`, be `/models` priesagos) kelių teikėjų modelių katalogui; pavyzdžiuose pridedama `/openai/v1/` ir naudojamas `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API raktas (pakeičia nebenaudojamą `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Tik atskiram 06 pamokos Python recepto pavyzdžiui: `key` (numatytoji reikšmė) arba `entra` naudojant Azure CLI kredencialus. Kiti pavyzdžiai, kuriuose naudojami raktai, šio jungiklio neskaito.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` diegimas, naudojamas atskiram 06 pamokos receptui ir `temperature` pavyzdžiai, kuriuose išjungtas samprotavimas
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` diegimas, naudojamas tiek dokumentų, tiek užklausų įterpiniams 20 pamokoje

### Modelių konvencijos (svarbu)

- **Nagrinėkite nebenaudojimo ir palaikymo nutraukimo datas atskirai.** Peržiūra, atlikta **2026-12-11** apima **2027-06-11**. Užfiksuokite teikėją, prieglobos kelią, tikslią versiją, diegimo tipą, gyvavimo ciklo etapą ir datas. GA žyma arba datos nebuvimas negarantuoja palaikymo. Žr. [teikėjo gyvavimo ciklo kontrolinį sąrašą](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Teksto migracijos kandidatas yra `gpt-6-luna`**, naudojantis Responses API. Patvirtintas Azure GA išleidimas įvyko `2026-09-22` ; kartu su įprasta 12 mėnesių politika tai reiškia, kad pagal politiką apskaičiuota nebenaudojimo riba yra `2027-09-22`; atskirai numatoma palaikymo nutraukimo data – `2028-03-11`. Tai pagrindžia peržiūros laikotarpį, bet ne praktinių laboratorinių darbų užbaigimą. Nenustatykite datų vien iš versijų eilučių. 1 versijos įterpinių palaikymo nutraukimo data nepatvirtina, kad per visą laikotarpį naujos prenumeratos galės jais naudotis. Tiesioginiam OpenAI taikomas atskiras gyvavimo ciklas.
- **Pavyzdžių palaikymas priklauso nuo modelio.** 04 pamokos/06 pratimams naudojama `gpt-6-luna` per Chat Completions su `reasoning_effort="none"`, `temperature`/`top_p` ir `max_completion_tokens`. Nesiųskite `max_tokens` ir nemanykite, kad kiti samprotavimo modeliai priima šias nuostatas.
- **Pasirūpinkite, kad mažos išvesties ribos būtų tinkamos naudoti.** Paprastuose teksto pratimuose, kuriuose griežtai ribojamas žetonų skaičius, samprotavimas išjungiamas (`reasoning={"effort": "none"}` Responses atveju). Pratimuose, kuriems reikia samprotavimo, numatykite žetonų tiek samprotavimui, tiek matomai išvesčiai. Grąžindami funkcijų rezultatus išsaugokite visus atsakymo išvesties elementus.
- **Palikite užblokuotus mokymosi tikslus.** 18 pamokos SFT pratimas ir 20 bei/21 pamokų Mistral/Meta generavimas peržiūros laikotarpiu lieka užblokuoti. Išvadų generavimo palaikymas arba RFT nepakeičia SFT; kitas leidėjas nėra lygiavertė Mistral/Meta laboratorinis darbas. 20 pamokoje iš naujo sugeneruojami visi dokumentų/užklausų vektoriai ir FAISS indeksas, naudojant tą patį įterpinių diegimą.
- **Vaizdams naudojamas atskiras diegimas ir API.** 09 pamokos kandidatinėje Python/TypeScript migracijoje naudojama `gpt-image-2.5-flare` su v1 Images API, vidutine kokybe ir PNG/išvestimi base64 formatu, be datuotos API versijos ar senosios `response_format`. Tikslus gyvavimo ciklas ir tiesioginio vaizdų generavimo patvirtinimas lieka užblokuoti; .NET kelias nepatvirtintas.
- **Foundry Local nėra tiesiogiai pakeičiamas debesijos galinis taškas.** Patvirtinta CLI 0.14.0 teksto diagnostika naudoja `/v1/chat/completions`, o ne debesijos `/openai/v1/responses`. Peržiūros palaikymo laikotarpis neišspręstas. Talpykloje esantis Phi teksto atsakymas nepatvirtina įterpinių, vaizdų, priglobtų agentų, SFT, Mistral ar Meta palaikymo. Niekada netaikykite Azure priglobtų paslaugų palaikymo nutraukimo datų atsisiųstiems svoriams.
- **Apribokite vietinę diagnostiką.** `19-slm/python/foundrylocal-chat.py` aptinka esamo serverio dinaminį prievadą ir talpykloje esantį modelio ID, nepaleisdama serverio ir neatsisiųsdama modelių. Naudokite pagrindinį kompiuterį, o ne Codespace ar konteinerio grįžtamojo ryšio sąsają.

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

### Jupyter Notebooks vykdymas

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Darbas su skirtingų tipų pamokomis

- **"Mokymosi“ pamokos**: Daugiausia dėmesio skirkite README.md dokumentacijai ir sąvokoms
- **"Kūrimo“ pamokos**: Pateikite veikiančius kodo pavyzdžius Python ir TypeScript kalbomis
- Kiekvienoje pamokoje yra README.md su teorija, kodo paaiškinimais ir nuorodomis į vaizdo įrašus

## Kodo stiliaus gairės

### Python

- Naudokite `python-dotenv` aplinkos kintamiesiems tvarkyti
- Importuokite `openai` biblioteką sąveikai su API
- Naudokite `pylint` kodo stiliaus tikrinimui (kai kuriuose pavyzdžiuose paprastumo dėlei naudojama `# pylint: disable=all` biblioteka)
- Laikykitės PEP 8 pavadinimų konvencijų
- API kredencialus saugokite faile `.env` , niekada kode

### TypeScript

- Naudokite `dotenv` paketą aplinkos kintamiesiems
- Kiekvienai programai TypeScript konfigūraciją laikykite faile `tsconfig.json` (
- Naudokite `openai` paketą Azure OpenAI ir Microsoft Foundry Models (nurodykite klientui `/openai/v1/` galinį tašką). Naudokite `client.responses.create` teksto ir funkcijų iškvietimo pavyzdžiams su `gpt-6-luna`; naudokite `client.chat.completions.create` teikėjui būdingiems modeliams ir demonstracijoms, kuriose temperatūra sukonfigūruota aiškiai
- Naudokite `nodemon` kūrimui su automatiniu perkrovimu
- Prieš vykdymą sukurkite programą: `npm run build` tada `npm start`

### Bendrosios konvencijos

- Kodo pavyzdžiai turi būti paprasti ir mokomieji
- Įtraukite komentarų, paaiškinančių pagrindines sąvokas
- Kiekvienos pamokos kodas turi būti savarankiškas ir vykdomas
- Naudokite nuoseklius pavadinimus: `aoai-` Azure OpenAI prefiksas – `oai-` OpenAI API – `githubmodels-` Microsoft Foundry Models – (senasis prefiksas, išlikęs nuo GitHub Models laikų)

## Dokumentacijos gairės

### Markdown stilius

- Naudokite aprašomąsias Markdown nuorodas: nuorodos tekstą rašykite laužtiniuose skliaustuose, o URL – skliaustuose
- Santykinės nuorodos turi prasidėti `./` arba `../`
- Visose nuorodose į Microsoft domenus turi būti stebėjimo ID: `?WT.mc_id=academic-105485-koreyst`
- Nuorodoms į sugeneruotą katalogą `translations/` stebėjimo ID nereikia; tiksliniai failai vis tiek turi egzistuoti
- URL nenaudokite konkrečioms šalims skirtų lokalių (venkite `/en-us/`)
- Vaizdus saugokite aplanke `./images` ir naudokite aprašomuosius pavadinimus
- Failų pavadinimuose naudokite lotyniškas raides, skaičius ir brūkšnelius

### Vertimų palaikymas

- Saugykloje automatizuotais GitHub Actions procesais palaikoma daugiau nei 40 kalbų
- Vertimai saugomi kataloge `translations/` (
- Net提交ikite dalinių vertimų
- Mašininiai vertimai nepriimami
- Išversti vaizdai saugomi kataloge `translated_images/` (

## Testavimas ir tikrinimas

### Patikros prieš pateikimą

Šioje saugykloje patikrai naudojami GitHub Actions. Prieš pateikdami PR:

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
   - Išbandykite Python pavyzdžius: aktyvinkite venv ir paleiskite scenarijus
   - Išbandykite TypeScript pavyzdžius: `npm install`, `npm run build`, `npm start`
   - Patikrinkite, ar tinkamai sukonfigūruoti aplinkos kintamieji
   - Patikrinkite, ar API raktai veikia su kodo pavyzdžiais

3. **Kodo pavyzdžiai**:
   - Įsitikinkite, kad visas kodas vykdomas be klaidų
   - Jei taikoma, išbandykite ir su Azure OpenAI, ir su OpenAI API
   - Patikrinkite, ar pavyzdžiai veikia su Microsoft Foundry Models, kai tai palaikoma

### Automatizuoti testai

Saugyklos šakniniame kataloge paleiskite bendrųjų paslaugų testus ir mokslinių pavyzdžių regresijos patikras:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Atliekant mokslines patikras vykdomas užrašinės kodas su tikromis skaitmeninėmis bibliotekomis ir sintetiniais
teikėjų atsakymais. Šios patikros nepatvirtina modelių prieinamumo realiuoju laiku, kredencialų ar
paslaugos veikimo. Tiesiogines teikėjų patikras atlikite atskirai ir niekada neįtraukite jų paslapčių į saugyklą.
Modelių užklausų testams naudojamas tikras Python OpenAI SDK su imituojama HTTP transporto priemone;
jais tikrinamas užklausų serializavimas ir atsakymų apdorojimas, o ne priglobtas išvadų generavimas.

## Pull Request gairės

### Prieš pateikdami

1. Jei taikoma, išbandykite kodo pakeitimus ir Python, ir TypeScript aplinkose
2. Paleiskite Markdown patikrą (ji automatiškai paleidžiama pateikus PR)
3. Įsitikinkite, kad visuose Microsoft URL yra stebėjimo ID
4. Patikrinkite, ar santykinės nuorodos galioja
5. Patikrinkite, ar nuorodos į vaizdus nurodytos tinkamai

### PR pavadinimo formatas

- Naudokite aprašomuosius pavadinimus: `[Lesson 06] Fix Python example typo` arba `Update README for lesson 08`
- Jei taikoma, nurodykite problemų numerius: `Fixes #123`

### PR aprašas

- Paaiškinkite, kas buvo pakeista ir kodėl
- Pateikite nuorodas į susijusias problemas
- Keisdami kodą nurodykite, kurie pavyzdžiai buvo išbandyti
- Vertimų PR turi apimti visus failus, kad vertimas būtų užbaigtas

### Dalyvavimo reikalavimai

- Pasirašykite Microsoft CLA (automatiškai pateikiama su pirmuoju PR)
- Prieš atlikdami pakeitimus, susikurkite saugyklos šaką savo paskyroje
- Vienam loginiam pakeitimui – vienas PR (nejunkite nesusijusių pataisymų)
- Jei įmanoma, PR turi būti tikslingi ir nedideli

## Dažniausios darbo eigos

### Naujo kodo pavyzdžio pridėjimas

1. Eikite į atitinkamos pamokos katalogą
2. Sukurkite pavyzdį pakatalogyje `python/` arba `typescript/` (
3. Laikykitės pavadinimų konvencijos: `{provider}-{example-name}.{py|ts|js}`
4. Išbandykite naudodami tikrus API kredencialus
5. Aprašykite visus naujus aplinkos kintamuosius pamokos README faile

### Dokumentacijos atnaujinimas

1. Redaguokite pamokos katalogo README.md failą
2. Laikykitės Markdown gairių (stebėjimo ID, santykinės nuorodos)
3. Vertimų atnaujinimus tvarko GitHub Actions (neredaguokite jų rankiniu būdu)
4. Patikrinkite, ar visos nuorodos galioja

### Darbas su Dev Containers

1. Saugykloje yra `.devcontainer/devcontainer.json`
2. Kūrimo pabaigos scenarijus automatiškai įdiegia Python priklausomybes
3. Python ir Jupyter plėtiniai iš anksto sukonfigūruoti
4. Aplinka pagrįsta `mcr.microsoft.com/devcontainers/universal:2.13`, o Python funkcija parenka Python 3.14.11

## Diegimas ir publikavimas

Tai mokomoji saugykla – joje nėra diegimo proceso. Mokymo programa naudojama per:

1. **GitHub saugykla**: Tiesioginė prieiga prie kodo ir dokumentacijos
2. **GitHub Codespaces**: Momentinė kūrimo aplinka su iš anksto sukonfigūruota sąranka
3. **Microsoft Learn**: Turinys gali būti platinamas oficialioje mokymosi platformoje
4. **docsify**: Markdown pagrindu sukurta dokumentacijos svetainė (žr. `docsifytopdf.js` ir `package.json`)

### Dokumentacijos svetainės kūrimas

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Trikčių šalinimas

### Dažnos problemos

**Python importavimo klaidos**:
- Įsitikinkite, kad virtualioji aplinka aktyvinta
- Paleiskite `pip install -r requirements.txt`
- Patikrinkite, ar Python versija yra 3.12 arba naujesnė (rekomenduojama)

**TypeScript komponavimo klaidos**:
- Paleiskite `npm install` konkrečiame programos kataloge
- Patikrinkite, ar Node.js versija suderinama
- Išvalykite `node_modules` ir, jei reikia, įdiekite iš naujo

**API autentifikavimo klaidos**:
- Patikrinkite, ar `.env` failas yra ir jame nurodytos teisingos reikšmės
- Patikrinkite, ar API raktai galioja ir jų galiojimo laikas nepasibaigęs
- Įsitikinkite, kad galinių punktų URL adresai yra teisingi jūsų regionui

**Trūksta aplinkos kintamųjų**:
- Nukopijuokite `.env.copy` į `.env`
- Nurodykite visas būtinas reikšmes pamokai, su kuria dirbate
- Atnaujinę iš naujo paleiskite programą `.env`

## Papildomi ištekliai

- [Kurso sąrankos vadovas](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Gairės norintiems prisidėti](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Elgesio kodeksas](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Saugumo politika](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Išplėstinių kodo pavyzdžių rinkinys](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Konkretaus projekto pastabos

- Tai yra **mokomoji saugykla** skirta mokymuisi, o ne gamybinio kodo kūrimui
- Pavyzdžiai sąmoningai yra paprasti ir skirti sąvokoms paaiškinti
- Kodo kokybė derinama su aiškumu mokymo tikslais
- Kiekviena pamoka yra savarankiška ir gali būti atliekama nepriklausomai
- Saugykla palaiko kelis API teikėjus: Azure OpenAI, OpenAI, Microsoft Foundry Models ir neprisijungus veikiančius teikėjus, tokius kaip Foundry Local ir Ollama
- Turinys yra daugiakalbis, o jo vertimo procesai automatizuoti
- Aktyvi bendruomenė Discord platformoje, kur galima užduoti klausimų ir gauti pagalbos

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->