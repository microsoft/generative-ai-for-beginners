# AGENTS.md

## Projekti ülevaade

See hoidla sisaldab põhjalikku 21 õppetunnist koosnevat õppekava, mis õpetab generatiivse tehisintellekti aluseid ja rakenduste arendamist. Kursus on mõeldud algajatele ning käsitleb kõike alates põhimõistetest kuni tootmiskõlblike rakenduste loomiseni.

**Peamised tehnoloogiad:**
- Python 3.12+ (soovitatav on Python 3.14.11) ja teegid: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript koos Node.js-i ja teekidega: `openai` (Azure OpenAI ja Microsoft Foundry Models, mõlemad järgmise kaudu: `/openai/v1/` lõpp-punkt)
- beeta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK kasutus lõpetati 2026-08-26; ära kasuta seda – kasuta `openai` SDK-d Foundry `/openai/v1/` lõpp-punkti kaudu
- Azure OpenAI Service, OpenAI API ja Microsoft Foundry Models (GitHub Modelsi kasutus lõpetati 2026. aasta juuli lõpus)
- Jupyteri märkmikud interaktiivseks õppimiseks
- Dev Containers ühtse arenduskeskkonna tagamiseks

**Hoidla struktuur:**
- 21 nummerdatud õppetunnikausta (00-21) mis sisaldavad README-faile, koodinäiteid ja ülesandeid
- Mitu teostust: Pythoni, TypeScripti ja mõnikord ka .NET-i näited
- Tõlkekataloog, kus on üle 40 keeleversiooni
- Tsentraliseeritud konfiguratsioon faili `.env` faili kaudu (kasuta `.env.copy` mallina)

## Seadistuskäsud

### Hoidla esmane seadistamine

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Pythoni keskkonna seadistamine

Uute keskkondade loomisel kasuta Python 3.14.11. Minimaalne toetatud versioon on Python 3.12.
Loo eraldi keskkond õppetundide jaoks, millel on oma requirements-fail.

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

### Node.js-i/TypeScripti seadistamine

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Containeri seadistamine (Soovitatav)

Hoidla sisaldab `.devcontainer` konfiguratsiooni GitHub Codespacesi või VS Code Dev Containersi jaoks:

1. Ava hoidla GitHub Codespacesis või VS Codes, kuhu on paigaldatud Dev Containersi laiendus
2. Dev Container teeb automaatselt järgmist:
   - Paigaldab Pythoni sõltuvused failist `requirements.txt`
   - Käivitab loomisejärgse skripti (`.devcontainer/post-create.sh`)
   - Seadistab Jupyteri kerneli

## Arendustöövoog

### Keskkonnamuutujad

Kõik API-juurdepääsu vajavad õppetunnid kasutavad failis määratletud keskkonnamuutujaid `.env`:

- `OPENAI_API_KEY` - OpenAI API jaoks
- `AZURE_OPENAI_API_KEY` - Azure OpenAI jaoks Microsoft Foundrys (Azure OpenAI Service on nüüd Microsoft Foundry osa: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI lõpp-punkti URL (Foundry ressursi lõpp-punkt)
- `AZURE_OPENAI_DEPLOYMENT` - Vestluse lõpetamise mudeli juurutuse nimi (kursuse vaikeväärtus: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Manustuste mudeli juurutuse nimi (kursuse vaikeväärtus: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API versioon (vaikimisi: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face'i mudelite jaoks
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry ressursi baas-URL (nt `https://<resource-name>.services.ai.azure.com`, ilma `/models` järelliiteta) mitme teenusepakkujaga mudelikataloogi jaoks; näidetes lisatakse `/openai/v1/` ja kasutatakse `openai` SDK-d
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API võti (asendab kasutuselt kõrvaldatud `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - mittemõtlev mudel (nt `Llama-3.3-70B-Instruct`) mida kasutavad `temperature` näited, sest arutlevad mudelid ei toeta valimi võtmise juhtelemente

### Mudelikonventsioonid (oluline)

- **Vestluse vaikemudel on `gpt-5-mini`** - praegune, kasutuselt kõrvaldamata **arutlev** mudel. 2026. aasta seisuga on vanemad temperatuuri toetavad "mini"-mudelid (`gpt-4o-mini`, `gpt-4.1-mini`) järk-järgult *kasutuselt kõrvaldatavad*, seetõttu kasutab õppekava standardina GPT-5 perekonda.
- **Arutlevad mudelid ei toeta `temperature` ega `top_p`**, ning kasutavad `max_output_tokens` (Responses API-t) / `max_completion_tokens` (vestluse lõpetamise asemel) selle asemel. Ära `max_tokens`lisa **neid** näidetesse, mis kasutavad `temperature`/`top_p`/`max_tokens` -i. `gpt-5-mini`.
- **Näitamaks `temperature`**, kasutavad näited **Llama** mudelit (`Llama-3.3-70B-Instruct`) Microsoft Foundry Models lõpp-punkti kaudu (`AZURE_INFERENCE_CHAT_MODEL`). Juhi arutlevaid mudeleid viipade kujundamise ja arutlemise juhtelementidega, mitte valimi võtmise parameetritega.
- **Peenhäälestus (18. õppetund)** käsitleb `gpt-4.1-mini`: GPT-5 toetab ainult tugevdamisega peenhäälestust ((RFT),)mitte juhendatud peenhäälestust ((SFT),) mida seal näidatakse.
- Õppetunnid 20 (Mistrali) ja 21 (Meta) kasutavad `temperature`/`max_tokens` sest need käsitlevad Mistrali/ja Llama mudeleid, mis neid toetavad.

### Pythoni näidete käivitamine

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScripti näidete käivitamine

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyteri märkmike käivitamine

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Erinevat tüüpi õppetundidega töötamine

- **"„Learn”-õppetunnid**: Keskendu README.md dokumentatsioonile ja põhimõistetele
- **"„Build”-õppetunnid**: Sisaldavad töötavaid Pythoni ja TypeScripti koodinäiteid
- Igal õppetunnil on README.md, mis sisaldab teooriat, koodi ülevaadet ja linke videotele

## Koodistiili juhised

### Python

- Kasuta `python-dotenv` keskkonnamuutujate haldamiseks
- Impordi `openai` teek API-ga suhtlemiseks
- Kasuta `pylint` linterdamiseks (mõned näited sisaldavad `# pylint: disable=all` lihtsuse huvides)
- Järgi PEP 8 nimetamiskonventsioone
- Hoia API mandaate failis `.env` ja ära kunagi lisa neid koodi

### TypeScript

- Kasuta `dotenv` paketti keskkonnamuutujate jaoks
- Seadista TypeScript failis `tsconfig.json` iga rakenduse jaoks
- Kasuta `openai` paketti nii Azure OpenAI kui ka Microsoft Foundry Modelsi jaoks (suuna klient `/openai/v1/` lõpp-punkti poole). Kutsu `client.responses.create` OpenAI mudelite jaoks, näiteks `gpt-5-mini`; muude kui OpenAI mudelite jaoks kasuta `client.chat.completions.create` -i ((nt Llama, Mistral)) ning `temperature` demode jaoks
- Kasuta `nodemon` arenduseks koos automaatse taaskäivitusega
- Loo enne käivitamist järguga: `npm run build` seejärel `npm start`

### Üldised konventsioonid

- Hoia koodinäited lihtsad ja õpetlikud
- Lisa kommentaarid, mis selgitavad põhimõisteid
- Iga õppetunni kood peab olema iseseisev ja käivitatav
- Kasuta järjekindlat nimetamist: `aoai-` Azure OpenAI eesliide, `oai-` OpenAI API eesliide, `githubmodels-` Microsoft Foundry Modelsi eesliide (pärand-eesliide GitHub Modelsi ajastust)

## Dokumentatsiooni juhised

### Markdowni stiil

- Kasuta kirjeldavaid Markdowni linke: lingi tekst nurksulgudes ja URL sulgudes
- Suhtelised lingid peavad algama märgiga `./` või `../`
- Kõik Microsofti domeenidele viivad lingid peavad sisaldama jälgimis-ID-d: `?WT.mc_id=academic-105485-koreyst`
- genereeritud `translations/` kataloogi viivad lingid ei vaja jälgimis-ID-sid, kuid sihtfailid peavad siiski olemas olema
- Ära kasuta URL-ides riigipõhiseid lokaate (väldi `/en-us/`)
- Pildid asuvad kaustas `./images` ja neil on kirjeldavad nimed
- Kasuta failinimedes ingliskeelseid tähti, numbreid ja sidekriipse

### Tõlgete tugi

- Hoidla toetab automatiseeritud GitHub Actionsi kaudu üle 40 keele
- Tõlked asuvad kataloogis `translations/` directory
- Ära esita osalisi tõlkeid
- Masintõlkeid ei aktsepteerita
- Tõlgitud pildid asuvad kataloogis `translated_images/` directory

## Testimine ja valideerimine

### Esitamisele eelnevad kontrollid

See hoidla kasutab valideerimiseks GitHub Actionsit. Enne PR-i esitamist:

1. **Kontrolli Markdowni linke**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Käsitsi testimine**:
   - Testi Pythoni näiteid: aktiveeri venv ja käivita skriptid
   - Testi TypeScripti näiteid: `npm install`, `npm run build`, `npm start`
   - Veendu, et keskkonnamuutujad on õigesti seadistatud
   - Kontrolli, et API võtmed töötavad koodinäidetega

3. **Koodinäited**:
   - Veendu, et kogu kood käivitub vigadeta
   - Võimaluse korral testi nii Azure OpenAI kui ka OpenAI API-ga
   - Kontrolli, et näited töötavad toetatud Microsoft Foundry Modelsi mudelitega

### Automatiseeritud testid

Käivita hoidla juurkataloogist jagatud utiliitide testid ja teaduslike näidete regressioonikontrollid:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Teaduslikud kontrollid käivitavad märkmikukoodi päris arvutusteekide ja sünteetiliste
teenusepakkuja vastustega. Need ei kontrolli reaalajas mudelite saadavust, mandaate ega
teenuse toimimist. Hoia reaalajas teenusepakkuja kontrollid eraldi ja ära kunagi lisa nende saladusi hoidlasse.

## Tõmbepäringu juhised

### Enne esitamist

1. Võimaluse korral testi koodimuudatusi nii Pythonis kui ka TypeScriptis
2. Käivita Markdowni valideerimine (käivitub automaatselt PR-i loomisel)
3. Veendu, et kõigil Microsofti URL-idel on jälgimis-ID-d
4. Kontrolli, et suhtelised lingid kehtivad
5. Veendu, et piltidele viidatakse õigesti

### PR-i pealkirja vorming

- Kasuta kirjeldavaid pealkirju: `[Lesson 06] Fix Python example typo` või `Update README for lesson 08`
- Vajaduse korral viita probleemide numbritele: `Fixes #123`

### PR-i kirjeldus

- Selgita, mida ja miks muudeti
- Lisa lingid seotud probleemidele
- Koodimuudatuste korral täpsusta, milliseid näiteid testiti
- Tõlke-PR-ide puhul lisa kõik täielikuks tõlkeks vajalikud failid

### Kaastöö nõuded

- Allkirjasta Microsofti CLA (esimese PR-i puhul automaatselt)
- Enne muudatuste tegemist tee hoidlast oma konto alla fork
- Üks PR loogilise muudatuse kohta (ära ühenda omavahel mitteseotud parandusi)
- Võimaluse korral hoia PR-id sihipärased ja väikesed

## Levinud töövood

### Uue koodinäite lisamine

1. Liigu sobiva õppetunni kataloogi
2. Loo näide kataloogis `python/` või `typescript/` alamkataloogis
3. Järgi nimetamiskonventsiooni: `{provider}-{example-name}.{py|ts|js}`
4. Testi päris API mandaatidega
5. Dokumenteeri kõik uued keskkonnamuutujad õppetunni README-failis

### Dokumentatsiooni uuendamine

1. Muuda õppetunni kataloogis README.md faili
2. Järgi Markdowni juhiseid (jälgimis-ID-d, suhtelised lingid)
3. Tõlkeid uuendatakse GitHub Actionsi abil (ära muuda neid käsitsi)
4. Kontrolli, et kõik lingid kehtivad

### Dev Containeritega töötamine

1. Hoidla sisaldab `.devcontainer/devcontainer.json`
2. Loomisjärgne skript paigaldab Pythoni sõltuvused automaatselt
3. Pythoni ja Jupyteri laiendused on eelkonfigureeritud
4. Keskkond põhineb failil `mcr.microsoft.com/devcontainers/universal:2.13`, Python 3.14.11 on valitud Pythoni funktsiooniga

## Juurutamine ja avaldamine

See on õppehoidla – juurutusprotsessi pole. Õppekava kasutatakse järgmistes keskkondades:

1. **GitHubi hoidla**: Otsene juurdepääs koodile ja dokumentatsioonile
2. **GitHub Codespaces**: Kohe kasutusvalmis arenduskeskkond eelkonfigureeritud seadistusega
3. **Microsoft Learn**: Sisu võidakse avaldada ametlikul õppeplatvormil
4. **docsify**: Markdownist loodud dokumentatsiooni veebisait (vaata `docsifytopdf.js` ja `package.json`)

### Dokumentatsiooni saidi loomine

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Tõrkeotsing

### Levinud probleemid

**Pythoni impordivead**:
- Veendu, et virtuaalkeskkond on aktiveeritud
- Käivita `pip install -r requirements.txt`
- Kontrolli, et Pythoni versioon on 3.12 või uuem (soovitatav on 3.14.11)

**TypeScripti järguvead**:
- Käivita `npm install` konkreetses rakenduse kataloogis
- Kontrolli, kas Node.js-i versioon ühildub
- Tühjenda `node_modules` ja vajaduse korral paigalda uuesti

**API autentimisvead**:
- Kontrolli, et `.env` fail on olemas ja sisaldab õigeid väärtusi
- Kontrolli, et API võtmed on kehtivad ega ole aegunud
- Veendu, et lõpp-punktide URL-id on sinu piirkonna jaoks õiged

**Puuduvad keskkonnamuutujad**:
- Kopeeri `.env.copy` faili nimega `.env`
- Täida kõik vajaliku õppetunni jaoks nõutavad väärtused
- Pärast uuendamist taaskäivita rakendus `.env`

## Lisamaterjalid

- [Kursuse seadistusjuhend](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Kaastöö juhised](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Käitumiskoodeks](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Turvapoliitika](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Täiustatud koodinäidete kogu](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Projektipõhised märkused

- See on **õppeotstarbeline hoidla** mis keskendub õppimisele, mitte tootmiskoodile
- Näited on teadlikult lihtsad ja keskenduvad mõistete õpetamisele
- Koodi kvaliteedi tasakaalustamisel peetakse silmas õppimise selgust
- Iga õppetund on iseseisev ja seda saab läbida eraldi
- Hoidla toetab mitut API teenusepakkujat: Azure OpenAI, OpenAI, Microsoft Foundry Models ning võrguühenduseta teenusepakkujaid, näiteks Foundry Local ja Ollama
- Sisu on mitmekeelne ja kasutab automatiseeritud tõlketöövooge
- Aktiivne kogukond Discordis küsimuste ja toe saamiseks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->