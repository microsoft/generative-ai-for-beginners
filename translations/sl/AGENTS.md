# AGENTS.md

## Pregled projekta

Ta repozitorij vsebuje celovit učni program z 21 lekcijami o osnovah generativne umetne inteligence in razvoju aplikacij. Tečaj je namenjen začetnikom in zajema vse od osnovnih pojmov do izdelave aplikacij, pripravljenih za produkcijo.

**Ključne tehnologije:**
- Python 3.9+ s knjižnicami: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript z Node.js in knjižnicami: `openai` (Azure OpenAI in Microsoft Foundry Models, oba prek `/openai/v1/` končne točke)
- Beta SDK `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) je bil ukinjen 26. 8. 2026; ne uporabljajte ga – namesto njega uporabite `openai` SDK za `/openai/v1/` končno točko Foundry
- Azure OpenAI Service, OpenAI API in Microsoft Foundry Models (GitHub Models je bil ukinjen konec julija 2026)
- Jupyter Notebooks za interaktivno učenje
- Dev Containers za enotno razvojno okolje

**Struktura repozitorija:**
- 21 oštevilčenih imenikov lekcij (00-21) z datotekami README, primeri kode in nalogami
- Več implementacij: primeri v Pythonu, TypeScriptu in včasih .NET
- Imenik prevodov z več kot 40 jezikovnimi različicami
- Centralizirana konfiguracija prek datoteke `.env` za konfiguracijo (uporabite `.env.copy` kot predlogo)

## Ukazi za nastavitev

### Začetna nastavitev repozitorija

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Nastavitev okolja Python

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

### Node.js/nastavitev TypeScripta

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Nastavitev Dev Containerja (Priporočeno)

Repozitorij vključuje konfiguracijo `.devcontainer` za GitHub Codespaces ali VS Code Dev Containers:

1. Odprite repozitorij v GitHub Codespaces ali VS Code z razširitvijo Dev Containers
2. Dev Container bo samodejno:
   - Namestil odvisnosti Pythona iz `requirements.txt`
   - Zagnal skript po ustvarjanju (`.devcontainer/post-create.sh`)
   - Nastavil jedro Jupyter

## Potek razvoja

### Okoljske spremenljivke

Vse lekcije, ki zahtevajo dostop do API-ja, uporabljajo okoljske spremenljivke, določene v `.env`:

- `OPENAI_API_KEY` - Za OpenAI API
- `AZURE_OPENAI_API_KEY` - Za Azure OpenAI v Microsoft Foundry (Azure OpenAI Service je zdaj del Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL končne točke Azure OpenAI (končna točka vira Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Ime uvedbe modela za dokončanje pogovora (privzeta vrednost tečaja: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Ime uvedbe modela za vektorske vložitve (privzeta vrednost tečaja: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Različica API-ja (privzeto: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Za modele Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - Osnovni URL vira Microsoft Foundry (npr. `https://<resource-name>.services.ai.azure.com`, brez pripone `/models` na koncu) za katalog modelov več ponudnikov; primeri dodajo `/openai/v1/` in uporabijo `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Ključ API za Microsoft Foundry Models (nadomešča ukinjeni `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Model brez sklepanja (npr. `Llama-3.3-70B-Instruct`) ki ga uporabljajo `temperature` primeri, saj modeli s sklepanjem ne podpirajo nastavitev vzorčenja

### Konvencije za modele (pomembno)

- **Privzeti model za pogovor je `gpt-5-mini`** – aktualen, nezastarel model **s sklepanjem** . Od leta 2026 se starejši modeli »mini«, ki omogočajo nastavitev temperature (`gpt-4o-mini`, `gpt-4.1-mini`) postopoma *opuščajo*, zato učni program standardno uporablja družino GPT-5.
- **Modeli s sklepanjem zavračajo `temperature` in `top_p`**, ter uporabljajo `max_output_tokens` (Responses API) / `max_completion_tokens` (dokončanje pogovora) namesto `max_tokens`. V primere, ki kličejo **ne** dodajajte `temperature`/`top_p`/`max_tokens` pri klicih `gpt-5-mini`.
- **Za prikaz `temperature`**, primeri uporabljajo **Llama** model (`Llama-3.3-70B-Instruct`) prek končne točke Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). Modele s sklepanjem usmerjajte z oblikovanjem pozivov in nastavitvami sklepanja namesto z nastavitvami vzorčenja.
- **Dodatno prilagajanje (lekcija 18)** ohranja `gpt-4.1-mini`: GPT-5 podpira samo dodatno prilagajanje z okrepitvenim učenjem (RFT), ne pa nadzorovanega dodatnega prilagajanja (SFT) ki je prikazano tam.
- Lekciji 20 (Mistral) in 21 (Meta) ohranjata `temperature`/`max_tokens` ker sta namenjeni modelom Mistral/Llama, ki jih podpirajo.

### Zagon primerov v Pythonu

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Zagon primerov v TypeScriptu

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

- **"Lekcije Learn"**: Osredotočajo se na dokumentacijo README.md in koncepte
- **"Lekcije Build"**: Vključujejo delujoče primere kode v Pythonu in TypeScriptu
- Vsaka lekcija ima README.md s teorijo, razlago kode in povezavami do videovsebin

## Smernice za slog kode

### Python

- Uporabite `python-dotenv` za upravljanje okoljskih spremenljivk
- Uvozite `openai` knjižnico za interakcijo z API-ji
- Uporabite `pylint` za statično preverjanje kode (nekateri primeri zaradi preprostosti vključujejo `# pylint: disable=all` kot poenostavitev)
- Upoštevajte konvencije poimenovanja PEP 8
- Poverilnice za API shranjujte v datoteki `.env` in nikoli v kodi

### TypeScript

- Uporabite paket `dotenv` za okoljske spremenljivke
- Konfiguracija TypeScripta je v `tsconfig.json` za vsako aplikacijo
- Uporabite paket `openai` za Azure OpenAI in Microsoft Foundry Models (odjemalca usmerite na `/openai/v1/` končno točko). Kličite `client.responses.create` za modele OpenAI, kot je `gpt-5-mini`; uporabite `client.chat.completions.create` za modele, ki niso OpenAI (npr. Llama, Mistral) in za predstavitve `temperature` v primerih
- Uporabite `nodemon` za razvoj s samodejnim ponovnim nalaganjem
- Pred zagonom zgradite projekt: `npm run build` nato `npm start`

### Splošne konvencije

- Primeri kode naj bodo preprosti in poučni
- Dodajte komentarje, ki pojasnjujejo ključne koncepte
- Koda vsake lekcije naj bo samostojna in pripravljena za zagon
- Uporabljajte dosledno poimenovanje: `aoai-` predpona za Azure OpenAI, `oai-` za OpenAI API, `githubmodels-` za Microsoft Foundry Models (stara predpona, ohranjena iz obdobja GitHub Models)

## Smernice za dokumentacijo

### Slog Markdown

- Vsi URL-ji morajo biti zapisani v obliki `[text](../../url)` brez dodatnih presledkov
- Relativne povezave se morajo začeti z `./` ali `../`
- Vse povezave do Microsoftovih domen morajo vsebovati ID za sledenje: `?WT.mc_id=academic-105485-koreyst`
- Brez področno specifičnih oznak v URL-jih (izogibajte se `/en-us/`)
- Slike so shranjene v imeniku `./images` z opisnimi imeni
- V imenih datotek uporabljajte angleške črke, številke in vezaje

### Podpora za prevajanje

- Repozitorij podpira več kot 40 jezikov prek avtomatiziranih GitHub Actions
- Prevodi so shranjeni v `translations/` imeniku
- Ne oddajajte delnih prevodov
- Strojni prevodi niso sprejeti
- Prevedene slike so shranjene v `translated_images/` imeniku

## Testiranje in preverjanje

### Preverjanja pred oddajo

Ta repozitorij za preverjanje uporablja GitHub Actions. Pred oddajo PR-jev:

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
   - Preizkusite primere v Pythonu: aktivirajte venv in zaženite skripte
   - Preizkusite primere v TypeScriptu: `npm install`, `npm run build`, `npm start`
   - Preverite, ali so okoljske spremenljivke pravilno nastavljene
   - Preverite, ali ključi API delujejo s primeri kode

3. **Primeri kode**:
   - Zagotovite, da se vsa koda izvaja brez napak
   - Kjer je ustrezno, preizkusite tako Azure OpenAI kot OpenAI API
   - Preverite, ali primeri delujejo z Microsoft Foundry Models, kjer je to podprto

### Brez avtomatiziranih testov

To je izobraževalni repozitorij, osredotočen na vodiče in primere. Testov enot ali integracijskih testov za zagon ni. Preverjanje poteka predvsem z:
- Ročnim testiranjem primerov kode
- GitHub Actions za preverjanje Markdowna
- Pregledom izobraževalne vsebine s strani skupnosti

## Smernice za zahtevke za združitev

### Pred oddajo

1. Kjer je ustrezno, preizkusite spremembe kode v Pythonu in TypeScriptu
2. Zaženite preverjanje Markdowna (ob PR-ju se sproži samodejno)
3. Zagotovite, da so ID-ji za sledenje prisotni v vseh Microsoftovih URL-jih
4. Preverite veljavnost relativnih povezav
5. Preverite, ali so sklici na slike pravilni

### Oblika naslova PR-ja

- Uporabljajte opisne naslove: `[Lesson 06] Fix Python example typo` ali `Update README for lesson 08`
- Kjer je ustrezno, navedite številke prijavljenih težav: `Fixes #123`

### Opis PR-ja

- Pojasnite, kaj je bilo spremenjeno in zakaj
- Dodajte povezave do povezanih težav
- Pri spremembah kode navedite, kateri primeri so bili preizkušeni
- Pri PR-jih za prevode vključite vse datoteke za popoln prevod

### Zahteve za prispevke

- Podpišite Microsoft CLA (samodejno ob prvem PR-ju)
- Pred spreminjanjem ustvarite kopijo repozitorija v svojem računu
- En PR na logično spremembo (ne združujte nepovezanih popravkov)
- PR-ji naj bodo po možnosti osredotočeni in majhni

## Pogosti delovni postopki

### Dodajanje novega primera kode

1. Pojdite v ustrezni imenik lekcije
2. Ustvarite primer v podimeniku `python/` ali `typescript/` znotraj lekcije
3. Upoštevajte konvencijo poimenovanja: `{provider}-{example-name}.{py|ts|js}`
4. Preizkusite z dejanskimi poverilnicami za API
5. Vse nove okoljske spremenljivke dokumentirajte v datoteki README lekcije

### Posodabljanje dokumentacije

1. Uredite README.md v imeniku lekcije
2. Upoštevajte smernice za Markdown (ID-ji za sledenje, relativne povezave)
3. Za posodabljanje prevodov skrbijo GitHub Actions (ne urejajte jih ročno)
4. Preverite veljavnost vseh povezav

### Delo z Dev Containers

1. Repozitorij vključuje `.devcontainer/devcontainer.json`
2. Skript po ustvarjanju samodejno namesti odvisnosti Pythona
3. Razširitve za Python in Jupyter so vnaprej nastavljene
4. Okolje temelji na `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Uvajanje in objavljanje

To je učni repozitorij – postopka uvajanja ni. Učni program je dostopen prek:

1. **Repozitorij GitHub**: Neposreden dostop do kode in dokumentacije
2. **GitHub Codespaces**: Takojšnje razvojno okolje z vnaprejšnjo konfiguracijo
3. **Microsoft Learn**: Vsebina je lahko objavljena na uradni učni platformi
4. **docsify**: Spletno mesto z dokumentacijo, izdelano iz Markdowna (glejte `docsifytopdf.js` in `package.json`)

### Izdelava spletnega mesta z dokumentacijo

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Odpravljanje težav

### Pogoste težave

**Napake pri uvozu v Pythonu**:
- Prepričajte se, da je virtualno okolje aktivirano
- Zaženite `pip install -r requirements.txt`
- Preverite, ali je različica Pythona 3.9 ali novejša

**Napake pri gradnji TypeScripta**:
- Zaženite `npm install` v imeniku posamezne aplikacije
- Preverite, ali je različica Node.js združljiva
- Počistite `node_modules` in po potrebi znova namestite

**Napake pri preverjanju pristnosti API-ja**:
- Preverite, ali datoteka `.env` obstaja in vsebuje pravilne vrednosti
- Preverite, ali so ključi API veljavni in niso potekli
- Prepričajte se, da so URL-ji končnih točk pravilni za vašo regijo

**Manjkajoče okoljske spremenljivke**:
- Kopirajte `.env.copy` v `.env`
- Izpolnite vse zahtevane vrednosti za lekcijo, s katero delate
- Po posodobitvi znova zaženite aplikacijo `.env`

## Dodatni viri

- [Vodnik za nastavitev tečaja](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Smernice za prispevanje](./CONTRIBUTING.md)
- [Kodeks ravnanja](./CODE_OF_CONDUCT.md)
- [Varnostni pravilnik](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Zbirka naprednih primerov kode](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Opombe, značilne za projekt

- To je **izobraževalni repozitorij** osredotočen na učenje, ne na produkcijsko kodo
- Primeri so namenoma preprosti in osredotočeni na poučevanje konceptov
- Kakovost kode je uravnotežena z jasnostjo za učenje
- Vsaka lekcija je samostojna in jo je mogoče opraviti neodvisno
- Repozitorij podpira več ponudnikov API-jev: Azure OpenAI, OpenAI, Microsoft Foundry Models in ponudnike brez povezave, kot sta Foundry Local in Ollama
- Vsebina je večjezična, prevajanje pa poteka avtomatizirano
- Aktivna skupnost na Discordu za vprašanja in podporo

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->