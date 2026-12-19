# AGENTS.md

## Pregled projekta

To skladišče vsebuje obsežen učni načrt z 21 lekcijami, ki obravnavajo temelje generativne umetne inteligence in razvoj aplikacij. Tečaj je namenjen začetnikom in pokriva vse od osnovnih konceptov do izdelave aplikacij, pripravljenih za produkcijsko uporabo.

**Ključne tehnologije:**
- Python 3.12+ (priporočamo Python 3.14.11) s knjižnicami: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript z Node.js in knjižnicami: `openai` (Azure OpenAI in modeli Microsoft Foundry, oboje prek `/openai/v1/` končne točke)
- beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK je bil ukinjen 2026-08-26; ne uporabljajte ga – namesto tega uporabite `openai` SDK s končno točko Foundry `/openai/v1/` namesto tega
- Azure OpenAI Service, OpenAI API in modeli Microsoft Foundry (GitHub Models je bil ukinjen konec julija 2026)
- Jupyter Notebooks za interaktivno učenje
- Dev Containers za dosledno razvojno okolje

**Struktura skladišča:**
- 21 oštevilčenih imenikov lekcij (00-21) ki vsebujejo datoteke README, primere kode in naloge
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
Za lekcije z lastno datoteko zahtev uporabite ločeno okolje.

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

Skladišče vključuje `.devcontainer` konfiguracijo za GitHub Codespaces ali VS Code z Dev Containers:

1. Odprite skladišče v GitHub Codespaces ali VS Code z razširitvijo Dev Containers
2. Dev Container bo samodejno:
   - Namestil odvisnosti Pythona iz `requirements.txt`
   - Zagnal skript po ustvarjanju (`.devcontainer/post-create.sh`)
   - Nastavil jedro Jupyter

## Potek razvoja

### Spremenljivke okolja

Vse lekcije, ki zahtevajo dostop do API-ja, uporabljajo spremenljivke okolja, določene v `.env`:

- `OPENAI_API_KEY` - Za OpenAI API
- `OPENAI_IMAGE_MODEL` - Izbirna neposredna preglasitev posnetka slike OpenAI (privzeto: `gpt-image-2.5-flare-2026-09-08`; časovno obdobje za življenjski cikel ostaja odprto)
- `AZURE_OPENAI_API_KEY` - Za Azure OpenAI v Microsoft Foundry (Azure OpenAI Service je zdaj del okolja Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL končne točke Azure OpenAI (končna točka vira Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Ime uvedbe besedilnega modela (predlagana različica za tečaj: `gpt-6-luna`, različica Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Ime uvedbe vdelavnega modela (privzeto za tečaj: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Ločena uvedba za slike za lekcijo 09; nikoli ne uporabite uvedbe za besedilo
- `AZURE_OPENAI_API_VERSION` - Različica API-ja (privzeto: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Za modele Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - Osnovni URL vira Microsoft Foundry (npr. `https://<resource-name>.services.ai.azure.com`, brez `/models` pripone) za katalog modelov z več ponudniki; vzorci dodajo `/openai/v1/` in uporabljajo `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Ključ API-ja za modele Microsoft Foundry (nadomešča ukinjeni `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Samo za samostojni vzorec recepta Python za lekcijo 06: `key` (privzeto) ali `entra` z uporabo poverilnic Azure CLI. Drugi vzorci, ki uporabljajo ključ, te nastavitve ne berejo.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` uvedba, ki jo uporabljata samostojni recept za lekcijo 06 in `temperature` primeri z onemogočenim sklepanjem
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` uvedba, ki se uporablja za vdelave dokumentov in poizvedb v lekciji 20

### Pravila za modele (pomembno)

- **Zastaranje in ukinitev obravnavajte ločeno.** Pregled z datumom **2026-12-11** zadeva **2027-06-11**. Zabeležite ponudnika, način gostovanja, točno različico, vrsto uvedbe, stopnjo življenjskega cikla in datume. Oznaka GA ali manjkajoči datum ne zagotavlja podpore. Glejte [kontrolni seznam življenjskega cikla ponudnika](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Kandidat za migracijo besedilnega modela je `gpt-6-luna`**, z uporabo Responses API. Njegov preverjeni začetek splošne razpoložljivosti v Azure na dan `2026-09-22` skupaj z običajnim pravilnikom za dvanajst mesecev pomeni, da je meja zastaranja, izpeljana iz pravilnika, `2027-09-22`; načrtovana ukinitev je ločeno določena na `2028-03-11`. To podpira časovno obdobje pregleda, ne pa zaključka praktičnega dela v živo. Datumov ne sklepajte zgolj iz nizov različic. Datum ukinitve vdelavne različice 1 ne dokazuje njene razpoložljivosti za nove naročnine v celotnem obdobju. OpenAI Direct ima ločen življenjski cikel.
- **Podpora za vzorčenje je odvisna od modela.** Lekciji 04/in 06 uporabljata `gpt-6-luna` prek Chat Completions z nastavitvama `reasoning_effort="none"`, `temperature`/`top_p` in `max_completion_tokens`. Ne pošiljajte `max_tokens` in ne predpostavljajte, da drugi modeli za sklepanje sprejemajo te nastavitve.
- **Ohranite uporabnost majhnih omejitev izhoda.** Preproste besedilne vaje z nizkimi omejitvami števila žetonov onemogočijo sklepanje (`reasoning={"effort": "none"}` za Responses). Pri vajah, ki zahtevajo sklepanje, predvidite žetone za sklepanje in vidni izhod. Pri vračanju rezultatov funkcij ohranite vse elemente izhoda odgovora.
- **Ohranite blokirane cilje.** Vaja SFT v lekciji 18 ter lekciji 20 in/21 z generiranjem Mistral/in Meta ostajajo blokirane v obdobju pregleda. Podpora za sklepanje ali RFT ne nadomešča SFT; drug založnik ni enakovredna laboratorijska vaja za Mistral/in Meta. Lekcija 20 ponovno ustvari vse vektorje dokumentov in poizvedb/ter njihov indeks FAISS z isto uvedbo vdelav.
- **Slike uporabljajo ločeno uvedbo in API.** Kandidat za lekcijo 09: migracija v Pythonu/in TypeScriptu uporablja `gpt-image-2.5-flare` z Images API v1, srednjo kakovostjo in izhodom PNG/v base64, brez datirane različice API-ja ali starega `response_format`. Življenjski cikel in preverjanje slik v živo ostajata blokirana; pot .NET ni potrjena.
- **Foundry Local ni neposredna zamenjava za končno točko v oblaku.** Preverjena besedilna diagnostika CLI 0.14.0 uporablja `/v1/chat/completions`, ne pa končne točke v oblaku `/openai/v1/responses`. Časovno obdobje podpore za predogled ni razjasnjeno. Predpomnjeni besedilni odziv Phi ne potrjuje vdelav, slik, gostujočih agentov, SFT, Mistral ali Meta. Datumov ukinitve za gostovanje v Azure nikoli ne uporabljajte za prenesene uteži.
- **Lokalno diagnostiko ohranite v omejenem obsegu.** `19-slm/python/foundrylocal-chat.py` poišče dinamična vrata obstoječega strežnika in ID predpomnjenega modela, ne da bi zagnal strežnik ali prenesel modele. Uporabite izvorni gostitelj, ne povratne zanke Codespacea ali vsebnika.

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

### Zagon beležnic Jupyter

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Delo z različnimi vrstami lekcij

- **"Lekcije »Learn«**: Osredotočite se na dokumentacijo README.md in koncepte
- **"Lekcije »Build«**: Vključite delujoče primere kode v Pythonu in TypeScriptu
- Vsaka lekcija vsebuje README.md s teorijo, pregledom kode in povezavami do videov

## Smernice za slog kode

### Python

- Uporabite `python-dotenv` za upravljanje spremenljivk okolja
- Uvozite `openai` knjižnico za interakcije z API-jem
- Uporabite `pylint` za preverjanje sloga kode (nekateri primeri vključujejo `# pylint: disable=all` zaradi preprostosti)
- Upoštevajte pravila poimenovanja PEP 8
- Poverilnice API-ja shranite v `.env` datoteko, nikoli v kodo

### TypeScript

- Uporabite `dotenv` paket za spremenljivke okolja
- Konfigurirajte TypeScript v `tsconfig.json` za vsako aplikacijo
- Uporabite paket `openai` za Azure OpenAI in modele Microsoft Foundry (odjemalca usmerite na `/openai/v1/` končno točko). Za vzorce besedila in klicanja funkcij uporabite `client.responses.create` z uporabo `gpt-6-luna`; za modele določenih ponudnikov in predstavitve s posebej nastavljeno temperaturo uporabite `client.chat.completions.create` namesto tega
- Uporabite `nodemon` za razvoj s samodejnim ponovnim nalaganjem
- Pred zagonom izvedite gradnjo: `npm run build` nato `npm start`

### Splošna pravila

- Primeri kode naj bodo preprosti in poučni
- Vključite komentarje, ki pojasnjujejo ključne koncepte
- Koda vsake lekcije naj bo samostojna in izvedljiva
- Uporabljajte dosledno poimenovanje: `aoai-` predpona za Azure OpenAI, `oai-` za OpenAI API, `githubmodels-` za modele Microsoft Foundry (stara predpona, ohranjena iz obdobja GitHub Models)

## Smernice za dokumentacijo

### Slog Markdown

- Uporabljajte opisne povezave Markdown, pri katerih je besedilo povezave v oglatih oklepajih, URL pa v oklepajih
- Relativne povezave se morajo začeti z `./` ali `../`
- Vse povezave do Microsoftovih domen morajo vključevati ID za sledenje: `?WT.mc_id=academic-105485-koreyst`
- Povezave do ustvarjenega imenika `translations/` ne potrebujejo ID-jev za sledenje; ciljne datoteke morajo kljub temu obstajati
- V URL-jih ne uporabljajte lokalnih različic za posamezne države (izogibajte se `/en-us/`)
- Slike shranjujte v mapi `./images` z opisnimi imeni
- V imenih datotek uporabljajte angleške znake, številke in vezaje

### Podpora prevodom

- Skladišče podpira več kot 40 jezikov prek avtomatiziranih dejanj GitHub Actions
- Prevodi so shranjeni v imeniku `translations/` imenik
- Ne oddajajte delnih prevodov
- Strojni prevodi niso sprejeti
- Prevedene slike so shranjene v imeniku `translated_images/` imenik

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
   - Prepričajte se, da se vsa koda izvaja brez napak
   - Kjer je ustrezno, preizkusite tako z Azure OpenAI kot z OpenAI API
   - Preverite, ali primeri delujejo z modeli Microsoft Foundry, kjer so podprti

### Samodejni testi

Zaženite teste skupnih pripomočkov in regresijske teste znanstvenih vzorcev iz korena skladišča:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Znanstveni testi izvajajo kodo beležnic z dejanskimi numeričnimi knjižnicami in sintetičnimi
odzivi ponudnikov. Ne preverjajo razpoložljivosti modelov v živo, poverilnic ali
delovanja storitve. Preverjanja ponudnikov v živo izvajajte ločeno in nikoli ne objavite njihovih skrivnosti.
Testi zahtev za modele uporabljajo pravi Python OpenAI SDK z navideznim HTTP-transportom;
preverjajo serializacijo zahtev in obravnavo odgovorov, ne pa sklepanja na gostovanem modelu.

## Smernice za zahtevke PR

### Pred oddajo

1. Po potrebi preizkusite spremembe kode v Pythonu in TypeScriptu
2. Zaženite preverjanje Markdown (ki se samodejno sproži pri zahtevku PR)
3. Prepričajte se, da so ID-ji za sledenje vključeni v vse Microsoftove URL-je
4. Preverite veljavnost relativnih povezav
5. Preverite, ali so slike pravilno navedene

### Oblika naslova zahtevka PR

- Uporabljajte opisne naslove: `[Lesson 06] Fix Python example typo` ali `Update README for lesson 08`
- Kjer je ustrezno, navedite številke zadev: `Fixes #123`

### Opis zahtevka PR

- Pojasnite, kaj je bilo spremenjeno in zakaj
- Dodajte povezave do povezanih zadev
- Pri spremembah kode navedite, kateri primeri so bili preizkušeni
- Pri zahtevkih PR za prevode vključite vse datoteke za celoten prevod

### Pogoji za prispevanje

- Podpišite Microsoft CLA (samodejno ob prvem zahtevku PR)
- Pred spremembami razcepite skladišče v svojem računu
- En zahtevek PR za vsako logično spremembo (ne združujte nepovezanih popravkov)
- Kjer je mogoče, naj bodo zahtevki PR osredotočeni in majhni

## Pogosti delovni postopki

### Dodajanje novega primera kode

1. Odprite ustrezen imenik lekcije
2. Ustvarite primer v podimeniku `python/` ali `typescript/` podimeniku
3. Upoštevajte pravilo poimenovanja: `{provider}-{example-name}.{py|ts|js}`
4. Preizkusite z dejanskimi poverilnicami API-ja
5. Vse nove spremenljivke okolja dokumentirajte v datoteki README lekcije

### Posodabljanje dokumentacije

1. Uredite README.md v imeniku lekcije
2. Upoštevajte smernice za Markdown (ID-ji za sledenje, relativne povezave)
3. Posodobitve prevodov obravnava GitHub Actions (ne urejajte jih ročno)
4. Preverite veljavnost vseh povezav

### Delo z Dev Containers

1. Skladišče vključuje `.devcontainer/devcontainer.json`
2. Skript po ustvarjanju samodejno namesti odvisnosti Pythona
3. Razširitve za Python in Jupyter so vnaprej konfigurirane
4. Okolje temelji na `mcr.microsoft.com/devcontainers/universal:2.13`, pri čemer je s funkcijo Python izbran Python 3.14.11

## Uvedba in objava

To je učno skladišče – postopek uvedbe ne obstaja. Učni načrt uporabljajo:

1. **Skladišče GitHub**: Neposreden dostop do kode in dokumentacije
2. **GitHub Codespaces**: Takojšnje razvojno okolje z vnaprej konfigurirano nastavitvijo
3. **Microsoft Learn**: Vsebina se lahko objavi tudi na uradni učni platformi
4. **docsify**: Spletno mesto z dokumentacijo, zgrajeno iz Markdowna (glejte `docsifytopdf.js` in `package.json`)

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
- Preverite, ali je različica Pythona 3.12 ali novejša (priporočena je različica 3.14.11)

**Napake pri gradnji TypeScripta**:
- Zaženite `npm install` v ustreznem imeniku aplikacije
- Preverite, ali je različica Node.js združljiva
- Počistite `node_modules` in po potrebi znova namestite

**Napake pri preverjanju pristnosti API-ja**:
- Preverite, ali datoteka `.env` obstaja in vsebuje pravilne vrednosti
- Preverite, ali so ključi API veljavni in še niso potekli
- Prepričajte se, da so URL-ji končnih točk pravilni za vašo regijo

**Manjkajoče okoljske spremenljivke**:
- Kopirajte `.env.copy` v `.env`
- Izpolnite vse zahtevane vrednosti za lekcijo, ki jo obravnavate
- Po posodobitvi znova zaženite aplikacijo `.env`

## Dodatni viri

- [Vodnik za nastavitev tečaja](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Smernice za prispevanje](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Kodeks ravnanja](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Varnostna politika](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Zbirka naprednih vzorcev kode](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Opombe za posamezne projekte

- To je **izobraževalni repozitorij** ki je namenjen učenju, ne produkcijski uporabi kode
- Primeri so namenoma preprosti in osredotočeni na poučevanje konceptov
- Kakovost kode je uravnotežena z jasnostjo za izobraževalne namene
- Vsaka lekcija je samostojna in jo je mogoče opraviti neodvisno
- Repozitorij podpira več ponudnikov API-jev: Azure OpenAI, OpenAI, Microsoft Foundry Models ter ponudnike za uporabo brez povezave, kot sta Foundry Local in Ollama
- Vsebina je večjezična, prevajanje pa poteka samodejno
- Aktivna skupnost na Discordu za vprašanja in podporo

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->