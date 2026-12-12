# AGENTS.md

## Pregled projekta

Ovo spremište sadrži sveobuhvatan kurikulum od 21 lekcije koji podučava temelje generativne umjetne inteligencije i razvoj aplikacija. Tečaj je osmišljen za početnike i obuhvaća sve, od osnovnih koncepata do izrade aplikacija spremnih za produkciju.

**Ključne tehnologije:**
- Python 3.12+ (preporučuje se Python 3.14.11) s bibliotekama: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript s Node.jsom i bibliotekama: `openai` (Azure OpenAI i Microsoft Foundry Models, oba putem `/openai/v1/` krajnje točke)
- Beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ukinut je 2026-08-26; nemojte ga upotrebljavati – umjesto toga upotrijebite `openai` SDK s krajnjom točkom Foundryja `/openai/v1/` umjesto toga
- Azure OpenAI Service, OpenAI API i Microsoft Foundry Models (GitHub Models ukinut je krajem srpnja 2026.)
- Jupyter Notebooks za interaktivno učenje
- Dev Containers za dosljedno razvojno okruženje

**Struktura spremišta:**
- 21 numerirani direktorij lekcija (00-21) koji sadrže datoteke README, primjere koda i zadatke
- Više implementacija: primjeri za Python, TypeScript i ponekad .NET
- Direktorij prijevoda s više od 40 jezičnih inačica
- Centralizirana konfiguracija putem datoteke `.env` datoteke (upotrijebite `.env.copy` kao predložak)

## Naredbe za postavljanje

### Početno postavljanje spremišta

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Postavljanje Python okruženja

Za nova okruženja upotrijebite Python 3.14.11. Minimalna podržana verzija je Python 3.12.
Za lekcije s vlastitom datotekom zahtjeva izradite zasebno okruženje.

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

### Node.js/Postavljanje TypeScripta

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Postavljanje Dev Containera (Preporučeno)

Spremište sadrži `.devcontainer` konfiguraciju za GitHub Codespaces ili VS Code Dev Containers:

1. Otvorite spremište u GitHub Codespacesu ili VS Codeu s proširenjem Dev Containers
2. Dev Container automatski će:
   - Instalirati ovisnosti za Python iz `requirements.txt`
   - Pokrenuti skriptu nakon stvaranja (`.devcontainer/post-create.sh`)
   - Postaviti Jupyter kernel

## Tijek rada razvoja

### Varijable okruženja

Sve lekcije kojima je potreban pristup API-ju upotrebljavaju varijable okruženja definirane u `.env`:

- `OPENAI_API_KEY` - Za OpenAI API
- `AZURE_OPENAI_API_KEY` - Za Azure OpenAI u Microsoft Foundryju (Azure OpenAI Service sada je dio Microsoft Foundryja: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL krajnje točke Azure OpenAI (Krajnja točka resursa Foundryja)
- `AZURE_OPENAI_DEPLOYMENT` - Naziv implementacije modela za dovršavanje čavrljanja (zadana vrijednost tečaja: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Naziv implementacije modela za ugradnje (zadana vrijednost tečaja: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Verzija API-ja (zadano: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Za modele Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - Osnovni URL resursa Microsoft Foundry (npr. `https://<resource-name>.services.ai.azure.com`, bez `/models` sufiksa) za katalog modela s više pružatelja; primjeri dodaju `/openai/v1/` i upotrebljavaju `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - API ključ za Microsoft Foundry Models (zamjenjuje ukinuti `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Model bez zaključivanja (npr. `Llama-3.3-70B-Instruct`) koji upotrebljavaju primjeri `temperature` jer modeli za zaključivanje ne podržavaju kontrole uzorkovanja

### Pravila za modele (važno)

- **Zadani model za čavrljanje je `gpt-5-mini`** - aktualni, neukinut **model za zaključivanje** model. Od 2026. stariji modeli „mini” koji podržavaju temperaturu (`gpt-4o-mini`, `gpt-4.1-mini`) se *ukidaju*, stoga se u kurikulumu kao standard upotrebljava obitelj GPT-5.
- **Modeli za zaključivanje odbacuju `temperature` i `top_p`**, te upotrebljavaju `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) umjesto `max_tokens`. Nemojte **dodavati** parametar `temperature`/`top_p`/`max_tokens` u primjere koji pozivaju `gpt-5-mini`.
- **Za prikaz `temperature`**, primjeri upotrebljavaju model **Llama** putem krajnje točke Microsoft Foundry Models (`Llama-3.3-70B-Instruct`) . Upravljajte modelima za zaključivanje prompt engineeringom i kontrolama zaključivanja umjesto postavkama uzorkovanja. (`AZURE_INFERENCE_CHAT_MODEL`)Fino podešavanje
- **lekcija 18 (zadržava)** : GPT-5 podržava samo fino podešavanje uz potkrepljivanje `gpt-4.1-mini`RFT (, a ne nadzirano fino podešavanje)SFT (koje je ondje prikazano.) Lekcije 20
- Mistral (i 21) Meta (zadržavaju) jer su namijenjene modelima Mistral `temperature`/`max_tokens` i/Llama, koji ih podržavaju.

### Pokretanje primjera za Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Pokretanje primjera za TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Pokretanje Jupyter Notebooks bilježnica

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Rad s različitim vrstama lekcija

- **"Naučite” lekcije**: Usredotočite se na dokumentaciju README.md i koncepte
- **"Izradite” lekcije**: Uključite funkcionalne primjere koda za Python i TypeScript
- Svaka lekcija sadrži datoteku README.md s teorijom, objašnjenjem koda i poveznicama na videozapise

## Smjernice za stil koda

### Python

- Upotrijebite `python-dotenv` za upravljanje varijablama okruženja
- Uvezite `openai` biblioteku za interakciju s API-jem
- Upotrijebite `pylint` za lintanje (neki primjeri uključuju `# pylint: disable=all` radi jednostavnosti)
- Slijedite pravila imenovanja iz PEP-a 8
- Pohranite vjerodajnice API-ja u datoteku `.env` , nikad u kod

### TypeScript

- Upotrijebite `dotenv` paket za varijable okruženja
- Konfiguracija TypeScripta u `tsconfig.json` za svaku aplikaciju
- Upotrijebite paket `openai` za Azure OpenAI i Microsoft Foundry Models (usmjerite klijent na krajnju točku `/openai/v1/` endpoint). Pozovite `client.responses.create` za modele OpenAI, kao što je `gpt-5-mini`; upotrijebite `client.chat.completions.create` za modele koji nisu OpenAIjevi (npr. Llama, Mistral) i za `temperature` demonstracije
- Upotrijebite `nodemon` za razvoj uz automatsko ponovno učitavanje
- Izgradite prije pokretanja: `npm run build` zatim `npm start`

### Opća pravila

- Neka primjeri koda budu jednostavni i poučni
- Uključite komentare koji objašnjavaju ključne koncepte
- Kod svake lekcije treba biti samostalan i pokretati se
- Upotrebljavajte dosljedne nazive: `aoai-` prefiks za Azure OpenAI, `oai-` za OpenAI API, `githubmodels-` za Microsoft Foundry Models (naslijeđeni prefiks zadržan iz razdoblja GitHub Modelsa)

## Smjernice za dokumentaciju

### Stil Markdowna

- Upotrebljavajte opisne Markdown poveznice, s tekstom poveznice u uglatim zagradama, a URL-om u zagradama
- Relativne poveznice moraju počinjati s `./` ili `../`
- Sve poveznice na Microsoftove domene moraju sadržavati ID praćenja: `?WT.mc_id=academic-105485-koreyst`
- Poveznice na generirani direktorij `translations/` ne trebaju ID-jeve praćenja; ciljane datoteke ipak moraju postojati
- U URL-ovima nemojte upotrebljavati lokalizacije za pojedine države (izbjegavajte `/en-us/`)
- Slike pohranite u mapu `./images` s opisnim nazivima
- U nazivima datoteka upotrebljavajte engleska slova, brojke i crtice

### Podrška za prijevode

- Spremište podržava više od 40 jezika putem automatiziranih GitHub Actions tijekova rada
- Prijevodi su pohranjeni u direktoriju `translations/` direktorij
- Nemojte slati djelomične prijevode
- Strojni prijevodi nisu prihvatljivi
- Prevedene slike pohranjene su u direktoriju `translated_images/` direktorij

## Testiranje i provjera

### Provjere prije slanja

Ovo spremište upotrebljava GitHub Actions za provjeru valjanosti. Prije slanja PR-ova:

1. **Provjerite Markdown poveznice**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Ručno testiranje**:
   - Testirajte primjere za Python: aktivirajte venv i pokrenite skripte
   - Testirajte primjere za TypeScript: `npm install`, `npm run build`, `npm start`
   - Provjerite jesu li varijable okruženja ispravno konfigurirane
   - Provjerite rade li API ključevi s primjerima koda

3. **Primjeri koda**:
   - Provjerite pokreće li se sav kod bez pogrešaka
   - Kad je primjenjivo, testirajte i s Azure OpenAI i s OpenAI API-jem
   - Provjerite rade li primjeri s Microsoft Foundry Models ako su podržani

### Automatizirani testovi

Pokrenite testove zajedničkih pomoćnih alata i regresijske provjere znanstvenih primjera iz korijena spremišta:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Znanstvene provjere pokreću kod bilježnica sa stvarnim numeričkim bibliotekama i sintetičkim
odgovorima pružatelja. Ne provjeravaju dostupnost modela uživo, vjerodajnice ni
ponašanje usluge. Provjere pružatelja uživo držite odvojenima i nikad nemojte pohraniti njihove tajne.

## Smjernice za zahtjeve za povlačenje

### Prije slanja

1. Kad je primjenjivo, testirajte promjene koda i u Pythonu i u TypeScriptu
2. Pokrenite provjeru valjanosti Markdowna (pokreće se automatski pri otvaranju PR-a)
3. Provjerite jesu li ID-jevi praćenja prisutni u svim Microsoftovim URL-ovima
4. Provjerite jesu li relativne poveznice valjane
5. Provjerite jesu li slike ispravno navedene

### Format naslova PR-a

- Upotrebljavajte opisne naslove: `[Lesson 06] Fix Python example typo` ili `Update README for lesson 08`
- Kad je primjenjivo, navedite brojeve povezanih problema: `Fixes #123`

### Opis PR-a

- Objasnite što je promijenjeno i zašto
- Dodajte poveznice na povezane probleme
- Za promjene koda navedite koji su primjeri testirani
- Za PR-ove s prijevodima uključite sve datoteke potrebne za cjelovit prijevod

### Preduvjeti za doprinos

- Potpišite Microsoft CLA (automatski pri prvom PR-u)
- Prije izmjena izradite račvanje spremišta na svojem računu
- Jedan PR po logičkoj promjeni (nemojte spajati nepovezane popravke)
- Kad god je moguće, neka PR-ovi budu usmjereni na određenu temu i malog opsega

## Uobičajeni tijekovi rada

### Dodavanje novog primjera koda

1. Otvorite odgovarajući direktorij lekcije
2. Izradite primjer u poddirektoriju `python/` ili `typescript/` poddirektorij
3. Slijedite pravila imenovanja: `{provider}-{example-name}.{py|ts|js}`
4. Testirajte s valjanim API vjerodajnicama
5. Dokumentirajte sve nove varijable okruženja u datoteci README lekcije

### Ažuriranje dokumentacije

1. Uredite README.md u direktoriju lekcije
2. Slijedite smjernice za Markdown (ID-jevi praćenja, relativne poveznice)
3. Ažuriranje prijevoda obrađuje GitHub Actions (nemojte ih uređivati ručno)
4. Provjerite jesu li sve poveznice valjane

### Rad s Dev Containers

1. Spremište uključuje `.devcontainer/devcontainer.json`
2. Skripta nakon stvaranja automatski instalira ovisnosti za Python
3. Proširenja za Python i Jupyter unaprijed su konfigurirana
4. Okruženje se temelji na `mcr.microsoft.com/devcontainers/universal:2.13`, a značajka Python odabrala je Python 3.14.11

## Implementacija i objavljivanje

Ovo je obrazovno spremište – ne postoji postupak implementacije. Kurikulum se upotrebljava putem:

1. **GitHub spremište**: Izravan pristup kodu i dokumentaciji
2. **GitHub Codespaces**: Trenutačno razvojno okruženje s unaprijed konfiguriranim postavkama
3. **Microsoft Learn**: Sadržaj se može objaviti na službenoj platformi za učenje
4. **docsify**: Stranica dokumentacije izrađena iz Markdowna (pogledajte `docsifytopdf.js` i `package.json`)

### Izrada stranice dokumentacije

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Otklanjanje poteškoća

### Uobičajeni problemi

**Pogreške pri uvozu u Pythonu**:
- Provjerite je li virtualno okruženje aktivirano
- Pokrenite `pip install -r requirements.txt`
- Provjerite je li verzija Pythona 3.12 ili novija (preporučuje se 3.14.11)

**Pogreške pri izgradnji TypeScripta**:
- Pokrenite `npm install` u određenom direktoriju aplikacije
- Provjerite je li verzija Node.js kompatibilna
- Očistite `node_modules` i po potrebi ponovno instalirajte

**Pogreške pri provjeri autentičnosti API-ja**:
- Provjerite postoji li datoteka `.env` i sadrži li ispravne vrijednosti
- Provjerite jesu li API ključevi valjani i nisu li istekli
- Provjerite jesu li URL-ovi krajnjih točaka ispravni za vašu regiju

**Nedostaju varijable okruženja**:
- Kopirajte `.env.copy` u `.env`
- Ispunite sve obavezne vrijednosti za lekciju na kojoj radite
- Nakon ažuriranja ponovno pokrenite aplikaciju `.env`

## Dodatni resursi

- [Vodič za postavljanje tečaja](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Smjernice za doprinošenje](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Kodeks ponašanja](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Sigurnosna pravila](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Zbirka naprednih primjera koda](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Napomene specifične za projekt

- Ovo je **obrazovno spremište** usmjereno na učenje, a ne na produkcijski kod
- Primjeri su namjerno jednostavni i usmjereni na poučavanje koncepata
- Kvaliteta koda uravnotežena je s jasnoćom u obrazovne svrhe
- Svaka je lekcija samostalna i može se dovršiti neovisno
- Spremište podržava više pružatelja API-ja: Azure OpenAI, OpenAI, Microsoft Foundry Models te izvanmrežne pružatelje kao što su Foundry Local i Ollama
- Sadržaj je višejezičan uz automatizirane tijekove rada za prevođenje
- Aktivna zajednica na Discordu za pitanja i podršku

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->