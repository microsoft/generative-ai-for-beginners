# AGENTS.md

## Ülevaade projektist

See hoidla sisaldab põhjalikku 21 õppetunnist koosnevat õppekava, mis õpetab generatiivse tehisintellekti põhialuseid ja rakenduste arendamist. Kursus on mõeldud algajatele ning käsitleb kõike alates põhimõistetest kuni tootmisvalmis rakenduste loomiseni.

**Põhitehnoloogiad:**
- Python 3.12+ (soovitatav on Python 3.14.11) koos teekidega: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript koos Node.js-iga ja teekidega: `openai` (Azure OpenAI ja Microsoft Foundry mudelid, mõlemad `/openai/v1/` lõpp-punkti kaudu)
- beeta `azure-ai-inference` (Pythoni) / `@azure-rest/ai-inference` (JS-i) SDK kasutus lõpetati 2026-08-26; ärge seda kasutage – kasutage selle asemel `openai` SDK-d Foundry `/openai/v1/` lõpp-punktiga
- Azure OpenAI Service, OpenAI API ja Microsoft Foundry mudelid (GitHub Modelsi kasutus lõpetati 2026. aasta juuli lõpus)
- Jupyter Notebookid interaktiivseks õppimiseks
- Dev Containerid ühtse arenduskeskkonna tagamiseks

**Hoidla struktuur:**
- 21 nummerdatud õppetunni kataloogi (00-21) mis sisaldavad README-faile, koodinäiteid ja ülesandeid
- Mitu teostust: Pythoni, TypeScripti ja mõnikord ka .NET-i näited
- Tõlkekataloog, kus on üle 40 keeleversiooni
- Tsentraliseeritud konfiguratsioon faili `.env` kaudu (kasutage `.env.copy` mallina)

## Seadistuskäsud

### Hoidla esialgne seadistamine

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Pythoni keskkonna seadistamine

Uute keskkondade jaoks kasutage Python 3.14.11. Minimaalne toetatud versioon on Python 3.12.
Looge eraldi keskkond nende õppetundide jaoks, millel on oma nõuete fail.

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

1. Avage hoidla GitHub Codespacesis või VS Codes, kuhu on installitud Dev Containersi laiendus
2. Dev Container teeb automaatselt järgmist:
   - Installib Pythoni sõltuvused failist `requirements.txt`
   - Käivitab loomisejärgse skripti (`.devcontainer/post-create.sh`)
   - Seadistab Jupyteri kerneli

## Arenduse töövoog

### Keskkonnamuutujad

Kõigis API-juurdepääsu vajavates õppetundides kasutatakse keskkonnamuutujaid, mis on määratletud failis `.env`:

- `OPENAI_API_KEY` - OpenAI API jaoks
- `OPENAI_IMAGE_MODEL` - Valikuline OpenAI pildihetktõmmise otseülekirjutus (vaikimisi: `gpt-image-2.5-flare-2026-09-08`; elutsükli värav jääb avatuks)
- `AZURE_OPENAI_API_KEY` - Azure OpenAI jaoks Microsoft Foundrys (Azure OpenAI Service kuulub nüüd Microsoft Foundry alla: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI lõpp-punkti URL (Foundry ressursi lõpp-punkt)
- `AZURE_OPENAI_DEPLOYMENT` - Tekstimudeli juurutuse nimi (kursuse kandidaat: `gpt-6-luna`, Azure'i versioon `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Manuste mudeli juurutuse nimi (kursuse vaikevalik: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Eraldi pildijuurutus õppetunnile 09; ärge kunagi kasutage tekstijuurutust
- `AZURE_OPENAI_API_VERSION` - API versioon (vaikimisi: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face'i mudelite jaoks
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry ressursi baas-URL (nt `https://<resource-name>.services.ai.azure.com`, ilma `/models` järelliiteta) mitme teenusepakkuja mudelikataloogi jaoks; näidised lisavad `/openai/v1/` ja kasutavad `openai` SDK-d
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Modelsi API võti (asendab kasutuselt kõrvaldatud `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Eraldiseisev õppetunni 06 Pythoni retsepti näidis: `key` (vaikimisi) või `entra` kasutades Azure CLI mandaate. Muud võtmel põhinevad näidised seda lülitit ei loe.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` juurutus, mida kasutavad eraldiseisev õppetunni 06 retsept ja `temperature` näited, kus arutlus on keelatud
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` juurutus, mida kasutatakse nii dokumentide kui ka päringute manusteks õppetunnis 20

### Mudelite kokkulepped (oluline)

- **Vaadake aegumine ja kasutuselt kõrvaldamine üle eraldi.** Ülevaade kuupäevaga **2026-12-11** on suunatud **2027-06-11**. Pange kirja teenusepakkuja, majutusviis, täpne versioon, juurutuse tüüp, elutsükli etapp ja kuupäevad. GA-märgis või puuduva kuupäeva olemasolu ei taga tuge. Vt [teenusepakkuja elutsükli kontrollnimekirja](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Teksti migratsioonikandidaat on `gpt-6-luna`**, kasutades Responses API-t. Selle Azure'i GA käivitamine, mis on kinnitatud kuupäevaga `2026-09-22` koos tavapärase 12-kuulise poliitikaga annab poliitikast tuletatud aegumise piirkuupäevaks `2027-09-22`; kavandatud kasutuselt kõrvaldamine on eraldi `2028-03-11`. See toetab ülevaatusperioodi, mitte reaalajas laboritööde lõpetamist. Ärge tuletage kuupäevi ainult versioonistringidest. Manuste versiooni 1 kasutuselt kõrvaldamise kuupäev ei tõenda, et see oleks kogu perioodi vältel uutele tellimustele saadaval. OpenAI otse kasutamisel kehtib eraldi elutsükkel.
- **Valimivõime tugi sõltub mudelist.** Õppetunni 04/ja õppetunni 06 harjutustes kasutatakse `gpt-6-luna` Chat Completionsi kaudu koos `reasoning_effort="none"`, `temperature`/`top_p` ja `max_completion_tokens`. Ärge saatke `max_tokens` ega eeldage, et teised arutlusmudelid neid seadeid aktsepteerivad.
- **Hoidke väikesed väljundieelarved kasutuskõlblikena.** Piiratud tokenieelarvega lihtsad tekstiharjutused keelavad arutluse (`reasoning={"effort": "none"}` Responsesi jaoks). Arutlust vajavate harjutuste korral arvestage nii arutlustokenite kui ka nähtava väljundi mahuga. Funktsioonitulemuste tagastamisel säilitage kõik vastuse väljundüksused.
- **Säilitage blokeeritud eesmärgid.** Õppetunni 18 SFT-harjutus ja õppetundide 20/ja 21 Mistrali/ja Meta genereerimine jäävad ülevaatusperioodiks blokeerituks. Järeldustugi või RFT ei asenda SFT-d; teine väljaandja ei paku samaväärset Mistrali/ja Meta laborit. Õppetunnis 20 luuakse kõik dokumendi-/ja päringuvektorid ning FAISS-i indeks uuesti sama manuste juurutusega.
- **Piltide jaoks kasutatakse eraldi juurutust ja API-t.** Õppetunni 09 kandidaadi Pythoni-/ja TypeScripti migratsioonis kasutatakse `gpt-image-2.5-flare` v1 Images API-t, keskmist kvaliteeti ja PNG/vormingus base64-väljundit ilma kuupäevaga API versiooni või pärand- `response_format`ta. Täpne elutsükkel ja reaalajas pildi valideerimine jäävad blokeerituks; .NET-i rada pole valideeritud.
- **Foundry Local ei ole pilve lõpp-punkti otsene asendus.** Kinnitatud CLI 0.14.0 tekstidiagnostikas kasutatakse `/v1/chat/completions`, mitte pilve `/openai/v1/responses`. Eelversiooni toe kestus pole lahendatud. Vahemällu salvestatud Phi tekstivastus ei valideeri manuseid, pilte, majutatud agente, SFT-d, Mistrali ega Metat. Ärge kunagi rakendage Azure'is majutatud teenuse kasutuselt kõrvaldamise kuupäevi allalaaditud kaaludele.
- **Hoidke kohaliku keskkonna diagnostika piiratud.** `19-slm/python/foundrylocal-chat.py` leiab olemasoleva serveri dünaamilise pordi ja vahemällu salvestatud mudeli ID ilma serverit käivitamata või mudeleid alla laadimata. Kasutage hosti enda liidest, mitte Codespace'i või konteineri loopback-liidest.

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

### Jupyter Notebookide käivitamine

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Töötamine eri tüüpi õppetundidega

- **"„Õpi“-õppetunnid**: Keskenduge faili README.md dokumentatsioonile ja mõistetele
- **"„Ehita“-õppetunnid**: Lisage toimivad koodinäited Pythonis ja TypeScriptis
- Igas õppetunnis on fail README.md, mis sisaldab teooriat, koodi ülevaadet ja linke videosisule

## Koodistiili juhised

### Python

- Kasutage `python-dotenv` keskkonnamuutujate haldamiseks
- Importige `openai` teek API-ga suhtlemiseks
- Kasutage `pylint` lintimiseks (mõned näited sisaldavad `# pylint: disable=all` lihtsuse huvides)
- Järgige PEP 8 nimetamistavasid
- Salvestage API mandaadid faili `.env` , mitte kunagi koodi

### TypeScript

- Kasutage `dotenv` paketti keskkonnamuutujate jaoks
- Seadistage TypeScript `tsconfig.json` iga rakenduse jaoks
- Kasutage `openai` paketti Azure OpenAI ja Microsoft Foundry mudelite jaoks (suunake klient `/openai/v1/` lõpp-punkti poole). Kutsuge `client.responses.create` teksti- ja funktsioonikutsete näidete jaoks, kasutades `gpt-6-luna`; teenusepakkujapõhiste mudelite ja selgesõnaliselt seadistatud temperatuuri demode jaoks kasutage `client.chat.completions.create` -i
- Kasutage `nodemon` automaatse taaskäivitusega arendamiseks
- Enne käivitamist looge järk: `npm run build` seejärel `npm start`

### Üldised tavad

- Hoidke koodinäited lihtsad ja õpetlikud
- Lisage kommentaare, mis selgitavad põhimõisteid
- Iga õppetunni kood peaks olema iseseisev ja käivitatav
- Kasutage ühtset nimetamist: `aoai-` Azure OpenAI eesliide, `oai-` OpenAI API jaoks, `githubmodels-` Microsoft Foundry mudelite jaoks (GitHub Modelsi ajastust päritud eesliide)

## Dokumentatsiooni juhised

### Markdowni stiil

- Kasutage kirjeldavaid Markdowni linke, mille lingitekst on nurksulgudes ja URL sulgudes
- Suhtelised lingid peavad algama märgiga `./` või `../`
- Kõik Microsofti domeenide lingid peavad sisaldama jälgimis-ID-d: `?WT.mc_id=academic-105485-koreyst`
- Genereeritud kataloogi `translations/` viitavad lingid ei vaja jälgimis-ID-sid; sihtfailid peavad siiski olemas olema
- Ärge kasutage URL-ides riigipõhiseid lokaate (vältige `/en-us/`)
- Pildid salvestatakse kataloogi `./images` kirjeldavate nimedega kausta
- Kasutage failinimedes inglise tähti, numbreid ja sidekriipse

### Tõlgete tugi

- Hoidla toetab automatiseeritud GitHub Actionsi kaudu üle 40 keele
- Tõlked salvestatakse kataloogi `translations/` kataloogi
- Ärge esitage osalisi tõlkeid
- Masintõlkeid ei aktsepteerita
- Tõlgitud pildid salvestatakse kataloogi `translated_images/` kataloogi

## Testimine ja valideerimine

### Esitamiseelsed kontrollid

See hoidla kasutab valideerimiseks GitHub Actionsit. Enne PR-ide esitamist:

1. **Kontrollige Markdowni linke**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Käsitsi testimine**:
   - Testige Pythoni näiteid: aktiveerige venv ja käivitage skriptid
   - Testige TypeScripti näiteid: `npm install`, `npm run build`, `npm start`
   - Veenduge, et keskkonnamuutujad oleksid õigesti seadistatud
   - Kontrollige, et API võtmed töötaksid koodinäidetega

3. **Koodinäited**:
   - Veenduge, et kogu kood töötaks vigadeta
   - Võimaluse korral testige nii Azure OpenAI kui ka OpenAI API-ga
   - Veenduge, et näited töötaksid toetatud juhtudel Microsoft Foundry mudelitega

### Automaattestid

Käivitage hoidla juurkataloogist jagatud utiliitide testid ja teaduslike näidete regressioonikontrollid:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Teaduslikes kontrollides käivitatakse notebookide kood päris arvuteekide ja sünteetiliste
teenusepakkuja vastustega. Need ei valideeri mudelite reaalajas saadavust, mandaate ega
teenuse käitumist. Hoidke reaalajas teenusepakkuja kontrollid eraldi ja ärge kunagi lisage nende saladusi hoidlasse.
Mudelipäringute testides kasutatakse päris Pythoni OpenAI SDK-d koos võltsitud HTTP transpordiga;
need valideerivad päringute serialiseerimist ja vastuste töötlemist, mitte majutatud järeldamist.

## Tõmbepäringu juhised

### Enne esitamist

1. Võimaluse korral testige koodimuudatusi nii Pythonis kui ka TypeScriptis
2. Käivitage Markdowni valideerimine (käivitub PR-i korral automaatselt)
3. Veenduge, et kõigil Microsofti URL-idel oleks jälgimis-ID
4. Kontrollige, et suhtelised lingid oleksid kehtivad
5. Veenduge, et piltidele oleks õigesti viidatud

### PR-i pealkirja vorming

- Kasutage kirjeldavaid pealkirju: `[Lesson 06] Fix Python example typo` või `Update README for lesson 08`
- Vajaduse korral viidake probleemide numbritele: `Fixes #123`

### PR-i kirjeldus

- Selgitage, mida ja miks muudeti
- Lisage lingid seotud probleemidele
- Koodimuudatuste korral märkige, milliseid näiteid testiti
- Tõlke PR-ide puhul lisage täieliku tõlke jaoks kõik failid

### Panustamise nõuded

- Allkirjastage Microsoft CLA (esimese PR-i korral automaatselt)
- Enne muudatuste tegemist tehke hoidlast oma konto alla hark
- Üks PR ühe loogilise muudatuse kohta (ärge ühendage omavahel mitteseotud parandusi)
- Võimaluse korral hoidke PR-id keskendununa ja väikesena

## Levinud töövood

### Uue koodinäite lisamine

1. Liikuge sobiva õppetunni kataloogi
2. Looge näide kataloogis `python/` või `typescript/` alamkataloogis
3. Järgige nimetamistava: `{provider}-{example-name}.{py|ts|js}`
4. Testige tegelike API mandaatidega
5. Dokumenteerige kõik uued keskkonnamuutujad õppetunni README-failis

### Dokumentatsiooni värskendamine

1. Muutke õppetunni kataloogis faili README.md
2. Järgige Markdowni juhiseid (jälgimis-ID-d, suhtelised lingid)
3. Tõlgete värskendamist haldab GitHub Actions (ärge muutke neid käsitsi)
4. Kontrollige, et kõik lingid oleksid kehtivad

### Dev Containeritega töötamine

1. Hoidla sisaldab `.devcontainer/devcontainer.json`
2. Loomisjärgne skript installib Pythoni sõltuvused automaatselt
3. Pythoni ja Jupyteri laiendused on eelkonfigureeritud
4. Keskkond põhineb versioonil `mcr.microsoft.com/devcontainers/universal:2.13`, Pythoni funktsioonis on valitud Python 3.14.11

## Juurutamine ja avaldamine

See on õppehoidla – juurutusprotsessi pole. Õppekava kasutatakse järgmiste vahendite kaudu:

1. **GitHubi hoidla**: Otsene juurdepääs koodile ja dokumentatsioonile
2. **GitHub Codespaces**: Kohene arenduskeskkond eelkonfigureeritud seadistusega
3. **Microsoft Learn**: Sisu võidakse levitada ametlikule õppeplatvormile
4. **docsify**: Markdowni põhjal loodud dokumentatsioonisait (vaata `docsifytopdf.js` ja `package.json`)

### Dokumentatsioonisaidi loomine

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Tõrkeotsing

### Levinud probleemid

**Pythoni importimisvead**:
- Veendu, et virtuaalkeskkond oleks aktiveeritud
- Käivita `pip install -r requirements.txt`
- Kontrolli, et Pythoni versioon oleks 3.12 või uuem (soovitatav on 3.14.11)

**TypeScripti kompileerimisvead**:
- Käivita `npm install` konkreetses rakenduse kataloogis
- Kontrolli, et Node.js-i versioon oleks ühilduv
- Tühjenda `node_modules` ja installi vajadusel uuesti

**API autentimisvead**:
- Veendu, et `.env` fail on olemas ja selle väärtused on õiged
- Kontrolli, et API-võtmed kehtivad ega ole aegunud
- Veendu, et lõpp-punktide URL-id oleksid sinu piirkonna jaoks õiged

**Puuduvad keskkonnamuutujad**:
- Kopeeri `.env.copy` faili `.env`
- Täida kõik vajalikud väärtused tunnis, millega töötad
- Taaskäivita rakendus pärast uuendamist `.env`

## Täiendavad ressursid

- [Kursuse seadistusjuhend](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Kaastöö juhised](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Käitumisjuhend](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Turvapoliitika](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Täiustatud koodinäidete kogu](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Projektipõhised märkused

- See on **hariduslik hoidla** mis keskendub õppimisele, mitte tootmiskoodile
- Näited on teadlikult lihtsad ja keskenduvad mõistete õpetamisele
- Koodi kvaliteet on tasakaalus õppimise selgusega
- Iga õppetund on iseseisev ja selle saab läbida eraldi
- Hoidla toetab mitut API-pakkujat: Azure OpenAI, OpenAI, Microsoft Foundry Models ning võrguühenduseta pakkujaid, nagu Foundry Local ja Ollama
- Sisu on mitmekeelne ja selle tõlkimiseks kasutatakse automatiseeritud töövooge
- Discordis on aktiivne kogukond, kust saab küsimustele vastuseid ja tuge

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->