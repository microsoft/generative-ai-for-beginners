# AGENTS.md

## Projekti ülevaade

See hoidla sisaldab põhjalikku 21-õppeplaani kursust Generatiivse tehisintellekti põhialuste ja rakenduste arenduse õpetamiseks. Kursus on mõeldud algajatele ja hõlmab kõike alates põhimõistetest kuni tootmiskõlblike rakenduste loomisega.

**Põhitehnoloogiad:**
- Python 3.9+ koos teekidega: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript Node.js-iga ja teekidega: `openai` (Azure OpenAI ja Microsoft Foundry mudelid, mõlemad `/openai/v1/` lõpp-punkti kaudu)
- Beetaversiooni `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK pensionile jäeti 2026-08-26; ära kasuta seda - kasuta `openai` SDK-d Foundry `/openai/v1/` lõpp-punkti vastu
- Azure OpenAI teenus, OpenAI API ja Microsoft Foundry mudelid (GitHub Mudelid pensionile jäeti 2026. aasta juuli lõpus)
- Jupyteri märkmikud interaktiivseks õppimiseks
- Arendus konteinerid ühtlase arenduskeskkonna jaoks

**Hoidla struktuur:**
- 21 nummerdatud õppetunni kataloogi (00-21), sisaldavad README-sid, koodinäiteid ja ülesandeid
- Mitmed rakendused: Python, TypeScript ja vahel .NET näited
- Tõlkekataloog üle 40 keeleversiooniga
- Keskne konfiguratsioon `.env` failiga (kasuta `.env.copy` mallina)

## Seadistus käsud

### Hoidla esmane seadistus

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Pythoni keskkonna seadistus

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

### Node.js/TypeScript seadistus

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Arenduse konteineri seadistus (soovitatav)

Hoidla sisaldab `.devcontainer` konfiguratsiooni GitHub Codespaces või VS Code Dev Containers jaoks:

1. Ava hoidla GitHub Codespaces'is või VS Code'is Dev Containers laiendusega
2. Arenduse konteiner teeb automaatselt:
   - Paigaldab Pythoni sõltuvused `requirements.txt` failist
   - Käivitab post-create skripti (`.devcontainer/post-create.sh`)
   - Seadistab Jupyteri tuuma

## Arenduse töövoog

### Keskkonnamuutujad

Kõik õppetunnid, mis nõuavad API ligipääsu, kasutavad keskkonnamuutujaid, mis on määratletud `.env`:

- `OPENAI_API_KEY` - OpenAI API jaoks
- `AZURE_OPENAI_API_KEY` - Azure OpenAI Microsoft Foundry's (Azure OpenAI teenus on nüüd osa Microsoft Foundry'st: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI lõpp-punkti URL (Foundry ressurssi lõpp-punkt)
- `AZURE_OPENAI_DEPLOYMENT` - Vestluse lõpetamise mudeli juurutuse nimi (kursuse vaikeväärtus: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Embeddingute mudeli juurutuse nimi (kursuse vaikeväärtus: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API versioon (vaikeväärtus: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face mudelite jaoks
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry ressurssi baasu URL (nt `https://<resource-name>.services.ai.azure.com`, ilma `/models` lõputa) mitme teenusepakkuja mudelikataloogile; näited lisavad `/openai/v1/` ja kasutavad `openai` SDK-d
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry mudelite API võti (asendab pensionile jäänud `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Mitte-põhjustav mudel (nt `Llama-3.3-70B-Instruct`), mida kasutavad `temperature` näited, sest põhjendavad mudelid ei toeta proovivõtu juhtimist

### Mudeli konventsioonid (tähtis)

- **Vaikimisi vestlusmudel on `gpt-5-mini`** - praegune, mitteardepeerunud **järeldus** mudel. Alates 2026. aastast vanemad temperatuuri toetavad "mini" mudelid (`gpt-4o-mini`, `gpt-4.1-mini`) jäetakse *ära*, seega standardiseerib õppekava GPT-5 perekonnale.
- **Järeldusmudelid keelduvad `temperature` ja `top_p` kasutamisest** ning kasutavad `max_output_tokens` (Responses API) / `max_completion_tokens` (vestluste täitmine) asemel `max_tokens`. Ära **lisa** `temperature`/`top_p`/`max_tokens` proovidele, mis kutsuvad `gpt-5-mini`.
- **`temperature` demonstreerimiseks** kasutavad proovimudelid **Llama** mudelit (`Llama-3.3-70B-Instruct`) Microsoft Foundry Models lõppu (`AZURE_INFERENCE_CHAT_MODEL`). Juhi järeldusmudeleid prompti inseneeria ja järelduskontrollidega, mitte proovimisseadistustega.
- **Peenhäälestus (õppetund 18)** hoiab alles `gpt-4.1-mini`: GPT-5 toetab ainult tugevdatud peenhäälestust (RFT), mitte seal näidatud juhendatud peenhäälestust (SFT).
- Õppetunnid 20 (Mistral) ja 21 (Meta) hoiavad `temperature`/`max_tokens`, sest need sihivad Mistral/Llama mudeleid, mis neid toetavad.

### Python näidete käivitamine

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript näidete käivitamine

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter märkmike käivitamine

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Töö erinevat tüüpi õppetundidega

- **"Õpi" õppetunnid**: Keskendu README.md dokumentatsioonile ja kontseptsioonidele
- **"Ehituse" õppetunnid**: Sisalda töötavad koodi näited Pythonis ja TypeScriptis
- Igal õppetunnil on README.md koos teooria, koodi läbivaatuste ja videomaterjalide linkidega

## Koodi stiili juhised

### Python

- Kasuta `python-dotenv` keskkonnamuutujate haldamiseks
- Impordi `openai` teek API interaktsioonide jaoks
- Kasuta `pylint` lintimiseks (mõned näited hõlmavad lihtsustamiseks `# pylint: disable=all`)
- Järgi PEP 8 nimetamise konventsioone
- Hoia API mandaadid `.env` failis, mitte kunagi koodis

### TypeScript

- Kasuta `dotenv` paketti keskkonnamuutujate jaoks
- TypeScripti konfiguratsioon iga rakenduse jaoks failis `tsconfig.json`
- Kasuta `openai` paketti nii Azure OpenAI kui Microsoft Foundry mudelite jaoks (suuna klient `/openai/v1/` lõpp-punktile). Kutsu `client.responses.create` OpenAI mudelite jaoks, näiteks `gpt-5-mini`; kasuta `client.chat.completions.create` mitte-OpenAI mudelite (nt Llama, Mistral) ja `temperature` demonstreerimiseks
- Kasuta `nodemon` arendamisel automaatseks uuesti laadimiseks
- Ehitamisel enne käivitamist: `npm run build`, siis `npm start`

### Üldsätted

- Hoia koodi näited lihtsad ja hariduslikud
- Lisa kommentaare, mis seletavad võtmekontseptsioone
- Iga õppetunni kood peaks olema iseseisev ja käivitatav
- Kasutage järjepidevat nimetust: `aoai-` esiülend Azure OpenAI jaoks, `oai-` OpenAI API jaoks, `githubmodels-` Microsoft Foundry mudelite jaoks (vana esiüli GitHubi mudelite ajastust säilitatud)

## Dokumenteerimise juhised

### Markdown stiil

- Kõik URL-id peavad olema ümbritsetud `[text](../../url)` formaadis ilma lisatühikuteta
- Suhtelised lingid peavad algama `./` või `../`
- Kõik Microsofti domeenide lingid peavad sisaldama jälgimise ID-d: `?WT.mc_id=academic-105485-koreyst`
- URL-ides ei tohi olla riigipõhiseid piirkondi (vältida `/en-us/`)
- Pildid hoitakse kaustas `./images` kirjeldavate nimedega
- Failinimedes kasutada inglise tähti, numbreid ja kriipse

### Tõlke tugi

- Repositoorium toetab 40+ keelt automaatsete GitHub Actionsi kaudu
- Tõlked hoitakse kaustas `translations/`
- Ärge esitage osalisi tõlkeid
- Masintõlked ei ole aktsepteeritud
- Tõlgitud pildid hoitakse kaustas `translated_images/`

## Testimine ja valideerimine

### Enne esitust tehtavad kontrollid

See repositoorium kasutab valideerimiseks GitHub Actionsi. Enne PR esitamist:

1. **Kontrolli Markdown linke**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Manuaalne testimine**:
   - Testi Python'i näiteid: aktiveeri venv ja käivita skriptid
   - Testi TypeScript'i näiteid: `npm install`, `npm run build`, `npm start`
   - Kontrolli, et keskkonnamuutujad on õigesti konfigureeritud
   - Kontrolli, et API võtmed töötavad koodinäidetega

3. **Koodinäited**:
   - Veendu, et kogu kood töötab ilma vigadeta
   - Testi nii Azure OpenAI kui ka OpenAI API-ga, kui see on kohaldatav
   - Kontrolli, et näited töötavad Microsoft Foundry mudelitega, kus see on toetatud

### Automaatseid teste ei ole

See on hariduslik repositoorium, mis keskendub juhenditele ja näidetele. Üksusteste või integreerimisteste ei ole. Valideerimine põhineb peamiselt:
- Koodinäidete manuaalsel testimisel
- GitHub Actionsil Markdowni valideerimiseks
- Kogukonna ülevaatel haridusliku sisu osas

## Pull Request'i juhised

### Enne esitamist

1. Testi koodimuudatusi nii Python'is kui ka TypeScript'is, kui see on kohaldatav
2. Käivita Markdown valideerimine (käivitatakse automaatselt PR-l)
3. Veendu, et kõigil Microsofti URL-idel on jälgimise ID-d
4. Kontrolli, et suhtelised lingid on kehtivad
5. Veendu, et pilte on õigesti viidatud

### PR pealkirja formaat

- Kasuta kirjeldavaid pealkirju: `[Lesson 06] Fix Python example typo` või `Update README for lesson 08`
- Viita probleeminumbritele, kui see on kohaldatav: `Fixes #123`

### PR kirjeldus

- Selgita, mis muutus ja miks
- Lisa lingid seotud probleemidele
- Koodimuudatuste korral märgi, milliseid näiteid testiti
- Tõlkepull-requestide puhul lisa kõik failid täielikuks tõlkeks

### Panustamise nõuded

- Allkirjasta Microsoft CLA (automaatne esimesel PR-il)
- Tee fork repositooriumist oma kontole enne muudatuste tegemist
- Üks PR ühe loogilise muudatuse kohta (ära kombineeri mitteseotud parandusi)
- Hoia PR-id fookustatud ja väikesed võimalusel

## Levinumad töölõigud

### Uue koodinäite lisamine

1. Liigu vastavasse õppetunni kausta
2. Loo näide kaustadesse `python/` või `typescript/`
3. Järgi nimetamise konventsiooni: `{provider}-{example-name}.{py|ts|js}`
4. Testi tegelike API volitustega
5. Dokumenteeri kõik uued keskkonnamuutujad õppetunni README's

### Dokumentatsiooni uuendamine

1. Muutke õppetunni kataloogis README.md
2. Järgige Markdowni juhiseid (tuvastusnumbrite jälgimine, suhtelised lingid)
3. Tõlkeid uuendatakse GitHub Actions abil (ära redigeeri käsitsi)
4. Kontrollige, et kõik lingid oleksid kehtivad

### Töötamine Dev konteineritega

1. Hoidla sisaldab `.devcontainer/devcontainer.json`
2. Post-create skript installib Python sõltuvused automaatselt
3. Pythonile ja Jupyterile mõeldud laiendused on eelkonfigureeritud
4. Keskkond põhineb `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Rakendamine ja avaldamine

See on õppematerjalide hoidla – rakendamisprotsessi ei ole. Õppetöö toimub järgmiste vahendite kaudu:

1. **GitHubi hoidla**: Otsejuurdepääs koodile ja dokumentatsioonile
2. **GitHub Codespaces**: Vahetu arenduskeskkond eelkonfigureeritud seadistusega
3. **Microsoft Learn**: Sisu võib olla saadetud ametlikule õppeplatvormile
4. **docsify**: Dokumentatsiooni sait, mis põhineb Markdownil (võrdle `docsifytopdf.js` ja `package.json`)

### Dokumentatsiooni saidi ehitamine

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Vigade otsimine

### Levinud probleemid

**Python importimise vead**:
- Veendu, et virtuaalne keskkond on aktiveeritud
- Käivita `pip install -r requirements.txt`
- Kontrolli, et Python versioon on 3.9 või uuem

**TypeScripti ehitamise vead**:
- Käivita `npm install` konkreetse rakenduse kataloogis
- Kontrolli, et Node.js versioon on ühilduv
- Kustuta `node_modules` ja vajadusel paigalda uuesti

**API autentimise vead**:
- Kontrolli, et `.env` fail eksisteerib ja sisaldab õigeid väärtusi
- Kontrolli, et API võtmed on kehtivad ega ole aegunud
- Veendu, et lõpp-punktide URL-id on sinu piirkonna jaoks õiged

**Puuduvad keskkonnamuutujad**:
- Kopeeri `.env.copy` faili `.env`
- Täida kõik nõutud väärtused õppetunni jaoks, millega tegeled
- Taaskäivita rakendus pärast `.env` uuendamist

## Lisamaterjalid

- [Kursuse seadistamise juhend](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Panustamise juhised](./CONTRIBUTING.md)
- [Käitumiskoodeks](./CODE_OF_CONDUCT.md)
- [Turvapoliitika](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Arendatud koodinäidiste kogu](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Projekti-spetsiifilised märkused

- See on **õppehoidla**, keskendudes õppimisele, mitte tootmiskoodile
- Näited on tahtlikult lihtsad ja mõeldud kontseptsioonide õpetamiseks
- Koodi kvaliteet on tasakaalus õppekaare selgusega
- Iga õppetükk on iseseisev ja saab eraldi lõpetada
- Hoidla toetab mitut API pakkujat: Azure OpenAI, OpenAI, Microsoft Foundry mudelid ja võrguühenduseta pakkujad nagu Foundry Local ja Ollama
- Sisu on mitmekeelne automatiseeritud tõlkevooludega
- Aktiivne kogukond Discordis küsimuste ja toe jaoks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->