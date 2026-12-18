# AGENTS.md

## Pregled projekta

To skladišče vsebuje obsežen učni načrt z 21 lekcijami, ki obravnavajo osnove generativne umetne inteligence in razvoj aplikacij. Tečaj je namenjen začetnikom ter zajema vse od osnovnih pojmov do izdelave aplikacij, pripravljenih za produkcijo.

**Ključne tehnologije:**
- Python 3.12+ (priporočamo Python 3.14.11) s knjižnicami: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript z Node.js in knjižnicami: `openai` (Azure OpenAI in modeli Microsoft Foundry, oboje prek končne točke `/openai/v1/` endpoint)
- Beta SDK za `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) je bil ukinjen 2026-08-26; ne uporabljajte ga – namesto tega uporabite `openai` SDK za končno točko Foundry `/openai/v1/` namesto tega
- Azure OpenAI Service, API OpenAI in modeli Microsoft Foundry (GitHub Models je bil ukinjen konec julija 2026)
- Zvezki Jupyter za interaktivno učenje
- Dev Containers za dosledno razvojno okolje

**Struktura skladišča:**
- 21 oštevilčenih imenikov lekcij (00-21) z datotekami README, primeri kode in nalogami
- Več izvedb: primeri v Pythonu, TypeScriptu in včasih .NET
- Imenik prevodov z več kot 40 jezikovnimi različicami
- Centralizirana konfiguracija prek datoteke `.env` datoteke (uporabite `.env.copy` kot predlogo)

## Ukazi za nastavitev

### Začetna nastavitev skladišča

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Nastavitev okolja Python

Za nova okolja uporabite Python 3.14.11. Najnižja podprta različica je Python 3.12.
Za lekcije z lastno datoteko zahtev ustvarite ločeno okolje.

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

### Node.js/Nastavitev TypeScripta

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Nastavitev Dev Containerja (Priporočeno)

Skladišče vključuje `.devcontainer` konfiguracijo za GitHub Codespaces ali VS Code Dev Containers:

1. Odprite skladišče v GitHub Codespaces ali v VS Code z razširitvijo Dev Containers
2. Dev Container bo samodejno:
   - Namestil odvisnosti Pythona iz `requirements.txt`
   - Zagnal skript po ustvarjanju (`.devcontainer/post-create.sh`)
   - Nastavil jedro Jupyter

## Potek razvoja

### Spremenljivke okolja

Vse lekcije, ki zahtevajo dostop do API-ja, uporabljajo spremenljivke okolja, določene v `.env`:

- `OPENAI_API_KEY` - Za API OpenAI
- `AZURE_OPENAI_API_KEY` - Za Azure OpenAI v Microsoft Foundry (Azure OpenAI Service je zdaj del Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL končne točke Azure OpenAI (Končna točka vira Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Ime uvedbe modela za dokončanje klepeta (privzeto za tečaj: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Ime uvedbe modela za vdelave (privzeto za tečaj: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Različica API-ja (privzeto: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Za modele Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - Osnovni URL vira Microsoft Foundry (npr. `https://<resource-name>.services.ai.azure.com`, brez `/models` pripone) za katalog modelov z več ponudniki; primeri dodajo `/openai/v1/` in uporabljajo SDK `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Ključ API-ja za modele Microsoft Foundry (nadomešča ukinjeni `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Model brez sklepanja (npr. `Llama-3.3-70B-Instruct`) ki ga uporabljajo primeri `temperature` , saj modeli za sklepanje ne podpirajo kontrol vzorčenja

### Pravila za modele (pomembno)

- **Privzeti model klepeta je `gpt-5-mini`** - aktualen, neopuščen model za **sklepanje** model. Leta 2026 so starejši modeli »mini«, ki podpirajo temperaturo, (`gpt-4o-mini`, `gpt-4.1-mini`) v postopku *opuščanja*, zato učni načrt uporablja družino GPT-5.
- **Modeli za sklepanje zavračajo `temperature` in `top_p`**, uporabljajo `max_output_tokens` (Responses API) / `max_completion_tokens` (dokončanje klepeta) namesto `max_tokens`. Ne **dodajajte** parametra `temperature`/`top_p`/`max_tokens` v primere, ki kličejo `gpt-5-mini`.
- **Za prikaz `temperature`**, primeri uporabljajo model **Llama** prek končne točke Microsoft Foundry Models (`Llama-3.3-70B-Instruct`) prek končne točke Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). Modele za sklepanje usmerjajte z inženiringom pozivov in kontrolami sklepanja, ne z nastavitvami vzorčenja.
- **Fino uravnavanje (lekcija 18)** obravnava `gpt-4.1-mini`: GPT-5 podpira samo fino uravnavanje z ojačitvenim učenjem (RFT), ne pa nadzorovanega finega uravnavanja (SFT) ki je tam prikazano.
- Lekciji 20 (Mistral) in 21 (Meta) ohranjata `temperature`/`max_tokens` ker obravnavata modele Mistral/in Llama, ki ju podpirajo.

### Zagon primerov Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Zagon primerov TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Zagon zvezkov Jupyter

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Delo z različnimi vrstami lekcij

- **"Lekcije »Learn«**: Osredotočite se na dokumentacijo in pojme v README.md
- **"Lekcije »Build«**: Vključujejo delujoče primere kode v Pythonu in TypeScriptu
- Vsaka lekcija ima datoteko README.md s teorijo, razlago kode in povezavami do videov

## Smernice za slog kode

### Python

- Uporabite `python-dotenv` za upravljanje spremenljivk okolja
- Uvozite `openai` knjižnico za interakcije z API-jem
- Uporabite `pylint` za preverjanje sloga kode (nekateri primeri zaradi preprostosti vključujejo `# pylint: disable=all` zaradi preprostosti)
- Upoštevajte pravila poimenovanja PEP 8
- Poverilnice API-ja shranjujte v datoteko `.env` datoteko, nikoli v kodi

### TypeScript

- Uporabite `dotenv` paket za spremenljivke okolja
- Konfigurirajte TypeScript v `tsconfig.json` za vsako aplikacijo
- Uporabite paket `openai` za Azure OpenAI in modele Microsoft Foundry (usmerite odjemalca na končno točko `/openai/v1/` končno točko)Kličite `client.responses.create` za modele OpenAI, kot je `gpt-5-mini`; uporabite `client.chat.completions.create` za modele, ki niso OpenAI (npr. Llama, Mistral) in za predstavitve `temperature` predstavitve
- Uporabite `nodemon` za razvoj s samodejnim ponovnim nalaganjem
- Pred zagonom izdelajte: `npm run build` nato `npm start`

### Splošna pravila

- Primeri kode naj bodo preprosti in poučni
- Vključite komentarje, ki pojasnjujejo ključne pojme
- Koda vsake lekcije mora biti samostojna in izvedljiva
- Uporabljajte dosledno poimenovanje: `aoai-` predpona za Azure OpenAI, `oai-` za API OpenAI, `githubmodels-` za modele Microsoft Foundry (podedovana predpona iz obdobja GitHub Models)

## Smernice za dokumentacijo

### Slog Markdown

- Uporabljajte opisne povezave Markdown, pri katerih je besedilo povezave v oglatih oklepajih, URL pa v okroglih oklepajih
- Relativne povezave se morajo začeti z `./` ali `../`
- Vse povezave do Microsoftovih domen morajo vsebovati ID za sledenje: `?WT.mc_id=academic-105485-koreyst`
- Povezave do ustvarjenega imenika `translations/` ne potrebujejo ID-jev za sledenje; ciljne datoteke pa morajo vseeno obstajati
- V URL-jih ne uporabljajte območno specifičnih jezikovnih oznak (izogibajte se `/en-us/`)
- Slike so shranjene v mapi `./images` mapi z opisnimi imeni
- V imenih datotek uporabljajte angleške črke, številke in vezaje

### Podpora prevodom

- Skladišče podpira več kot 40 jezikov prek avtomatiziranih dejanj GitHub Actions
- Prevodi so shranjeni v `translations/` imeniku
- Ne oddajajte delnih prevodov
- Strojni prevodi niso sprejeti
- Prevedene slike so shranjene v `translated_images/` imeniku

## Testiranje in preverjanje

### Preverjanja pred oddajo

To skladišče za preverjanje uporablja GitHub Actions. Pred oddajo zahtevkov PR:

1. **Preverite povezave Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Ročno testiranje**:
   - Preizkusite primere Python: aktivirajte venv in zaženite skripte
   - Preizkusite primere TypeScript: `npm install`, `npm run build`, `npm start`
   - Preverite, ali so spremenljivke okolja pravilno nastavljene
   - Preverite, ali ključi API-ja delujejo s primeri kode

3. **Primeri kode**:
   - Prepričajte se, da se vsa koda izvede brez napak
   - Po potrebi preizkusite tako z Azure OpenAI kot z API-jem OpenAI
   - Preverite, ali primeri delujejo z modeli Microsoft Foundry, kjer je to podprto

### Avtomatizirani testi

Zaženite teste skupnih pripomočkov in preverjanja regresije znanstvenih primerov v korenskem imeniku skladišča:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Znanstvena preverjanja izvedejo kodo zvezkov z dejanskimi numeričnimi knjižnicami in sintetičnimi
odzivi ponudnikov. Ne preverjajo razpoložljivosti modelov v živo, poverilnic ali
delovanja storitev. Preverjanja ponudnikov v živo izvajajte ločeno in njihovih skrivnosti nikoli ne oddajte v skladišče.

## Smernice za zahtevke PR

### Pred oddajo

1. Po potrebi preizkusite spremembe kode v Pythonu in TypeScriptu
2. Zaženite preverjanje Markdown (se samodejno sproži ob zahtevku PR)
3. Prepričajte se, da so ID-ji za sledenje prisotni v vseh Microsoftovih URL-jih
4. Preverite veljavnost relativnih povezav
5. Preverite, ali so slike pravilno navedene

### Oblika naslova zahtevka PR

- Uporabljajte opisne naslove: `[Lesson 06] Fix Python example typo` ali `Update README for lesson 08`
- Po potrebi navedite številke zahtevkov: `Fixes #123`

### Opis zahtevka PR

- Pojasnite, kaj je bilo spremenjeno in zakaj
- Dodajte povezave do povezanih zahtevkov
- Pri spremembah kode navedite, kateri primeri so bili preizkušeni
- Pri zahtevkih PR za prevode vključite vse datoteke za celoten prevod

### Zahteve za prispevanje

- Podpišite Microsoft CLA (samodejno ob prvem zahtevku PR)
- Pred spremembami razvejite skladišče v svojem računu
- En zahtevek PR za vsako logično spremembo (ne združujte nepovezanih popravkov)
- Če je mogoče, naj bodo zahtevki PR osredotočeni in majhni

## Pogosti delovni postopki

### Dodajanje novega primera kode

1. Odprite ustrezen imenik lekcije
2. Ustvarite primer v podimeniku `python/` ali `typescript/` podimeniku
3. Upoštevajte pravilo poimenovanja: `{provider}-{example-name}.{py|ts|js}`
4. Preizkusite z dejanskimi poverilnicami API-ja
5. V datoteki README lekcije dokumentirajte vse nove spremenljivke okolja

### Posodabljanje dokumentacije

1. Uredite README.md v imeniku lekcije
2. Upoštevajte smernice za Markdown (ID-ji za sledenje, relativne povezave)
3. Posodobitve prevodov obravnava GitHub Actions (ne urejajte jih ročno)
4. Preverite veljavnost vseh povezav

### Delo z Dev Containers

1. Skladišče vključuje `.devcontainer/devcontainer.json`
2. Skript po ustvarjanju samodejno namesti odvisnosti Pythona
3. Razširitve za Python in Jupyter so že konfigurirane
4. Okolje temelji na `mcr.microsoft.com/devcontainers/universal:2.13`, funkcija Python pa izbere Python 3.14.11

## Uvajanje in objavljanje

To je učno skladišče – postopka uvajanja ni. Učni načrt uporabljajo:

1. **Skladišče GitHub**: Neposreden dostop do kode in dokumentacije
2. **GitHub Codespaces**: Takojšnje razvojno okolje s predhodno konfigurirano nastavitvijo
3. **Microsoft Learn**: Vsebina je lahko objavljena tudi na uradni učni platformi
4. **docsify**: Spletno mesto z dokumentacijo, ustvarjeno iz Markdowna (glejte `docsifytopdf.js` in `package.json`)

### Izdelava spletnega mesta z dokumentacijo

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Odpravljanje težav

### Pogoste težave

**Napake pri uvažanju v Pythonu**:
- Prepričajte se, da je navidezno okolje aktivirano
- Zaženite `pip install -r requirements.txt`
- Preverite, ali je različica Pythona 3.12 ali novejša (priporočamo 3.14.11)

**Napake pri gradnji TypeScripta**:
- Zaženite `npm install` v ustreznem imeniku aplikacije
- Preverite, ali je različica Node.js združljiva
- Po potrebi počistite `node_modules` in znova namestite

**Napake pri preverjanju pristnosti API-ja**:
- Preverite, ali datoteka `.env` obstaja in vsebuje pravilne vrednosti
- Preverite, ali so ključi API-ja veljavni in še niso potekli
- Preverite, ali so URL-ji končnih točk pravilni za vašo regijo

**Manjkajoče spremenljivke okolja**:
- Kopirajte `.env.copy` v `.env`
- Izpolnite vse zahtevane vrednosti za lekcijo, na kateri delate
- Po posodobitvi znova zaženite aplikacijo `.env`

## Dodatni viri

- [Vodnik za nastavitev tečaja](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Smernice za prispevanje](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Kodeks ravnanja](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Varnostna politika](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Zbirka naprednih vzorcev kode](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Opombe, specifične za projekt

- To je **izobraževalno skladišče** ki je namenjeno učenju, ne produkcijski kodi
- Primeri so namenoma preprosti in osredotočeni na poučevanje pojmov
- Kakovost kode je uravnotežena z jasnostjo za učenje
- Vsaka lekcija je samostojna in jo je mogoče opraviti neodvisno
- Skladišče podpira več ponudnikov API-jev: Azure OpenAI, OpenAI, Microsoft Foundry Models in ponudnike brez povezave, kot sta Foundry Local in Ollama
- Vsebina je večjezična z avtomatiziranimi prevajalskimi poteki dela
- Aktivna skupnost na Discordu za vprašanja in podporo

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->