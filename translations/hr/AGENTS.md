# AGENTS.md

## Pregled projekta

Ovaj repozitorij sadrži sveobuhvatan kurikulum od 21 lekcije o osnovama generativne umjetne inteligencije i razvoju aplikacija. Tečaj je namijenjen početnicima i obuhvaća sve od osnovnih pojmova do izrade aplikacija spremnih za produkciju.

**Ključne tehnologije:**
- Python 3.9+ s bibliotekama: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript s Node.js-om i bibliotekama: `openai` (Azure OpenAI i Microsoft Foundry Models, oba putem `/openai/v1/` krajnje točke)
- Beta SDK `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) ukinut je 26. kolovoza 2026.; nemojte ga upotrebljavati – umjesto toga upotrijebite `openai` SDK s krajnjom točkom `/openai/v1/` servisa Foundry
- Azure OpenAI Service, OpenAI API i Microsoft Foundry Models (GitHub Models ukinut je krajem srpnja 2026.)
- Jupyter Notebooks za interaktivno učenje
- Dev Containers za dosljedno razvojno okruženje

**Struktura repozitorija:**
- 21 numerirani direktorij lekcija (00-21) koji sadrže README datoteke, primjere koda i zadatke
- Više implementacija: primjeri u Pythonu, TypeScriptu i katkad .NET-u
- Direktorij s prijevodima na više od 40 jezika
- Centralizirana konfiguracija putem `.env` datoteke (upotrijebite `.env.copy` kao predložak)

## Naredbe za postavljanje

### Početno postavljanje repozitorija

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Postavljanje Python okruženja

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

Repozitorij sadrži `.devcontainer` konfiguraciju za GitHub Codespaces ili VS Code Dev Containers:

1. Otvorite repozitorij u GitHub Codespacesu ili VS Codeu s proširenjem Dev Containers
2. Dev Container automatski će:
   - Instalirati Python ovisnosti iz `requirements.txt`
   - Pokrenuti skriptu nakon stvaranja (`.devcontainer/post-create.sh`)
   - Postaviti Jupyter jezgru

## Razvojni tijek rada

### Varijable okruženja

Sve lekcije koje zahtijevaju pristup API-ju upotrebljavaju varijable okruženja definirane u `.env`:

- `OPENAI_API_KEY` - Za OpenAI API
- `AZURE_OPENAI_API_KEY` - Za Azure OpenAI u Microsoft Foundryju (Azure OpenAI Service sada je dio Microsoft Foundryja: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL krajnje točke za Azure OpenAI (krajnja točka resursa Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Naziv implementacije modela za dovršavanje razgovora (zadana vrijednost tečaja: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Naziv implementacije modela za vektorske prikaze (zadana vrijednost tečaja: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Verzija API-ja (zadana vrijednost: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Za modele Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - Osnovni URL resursa Microsoft Foundry (npr. `https://<resource-name>.services.ai.azure.com`, bez sufiksa `/models` na kraju) za katalog modela više pružatelja usluga; primjeri dodaju `/openai/v1/` i upotrebljavaju `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - API ključ za Microsoft Foundry Models (zamjenjuje ukinuti `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Model bez zaključivanja (npr. `Llama-3.3-70B-Instruct`) koji upotrebljavaju primjeri `temperature` jer modeli sa zaključivanjem ne podržavaju kontrole uzorkovanja

### Konvencije za modele (važno)

- **Zadani model za razgovor je `gpt-5-mini`** - aktualan, još uvijek podržan model **sa zaključivanjem** . Od 2026. stariji modeli "mini" koji podržavaju temperaturu (`gpt-4o-mini`, `gpt-4.1-mini`) postupno se *ukidaju*, pa se kurikulum standardizira na obitelj GPT-5.
- **Modeli sa zaključivanjem odbijaju `temperature` i `top_p`**, te upotrebljavaju `max_output_tokens` (Responses API) / `max_completion_tokens` (dovršavanje razgovora) umjesto `max_tokens`. **Nemojte** dodavati `temperature`/`top_p`/`max_tokens` u primjere koji pozivaju `gpt-5-mini`.
- **Za demonstraciju `temperature`**, primjeri upotrebljavaju **Llama** model (`Llama-3.3-70B-Instruct`) putem krajnje točke za Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). Modelima sa zaključivanjem upravljajte oblikovanjem upita i kontrolama zaključivanja umjesto postavkama uzorkovanja.
- **Dodatno prilagođavanje (lekcija 18)** zadržava `gpt-4.1-mini`: GPT-5 podržava samo dodatno prilagođavanje potkrepljivanjem (RFT), a ne nadzirano dodatno prilagođavanje (SFT) koje je tamo prikazano.
- Lekcije 20 (Mistral) i 21 (Meta) zadržavaju `temperature`/`max_tokens` jer su namijenjene modelima Mistral/Llama, koji ih podržavaju.

### Pokretanje Python primjera

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Pokretanje TypeScript primjera

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Pokretanje Jupyter bilježnica

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Rad s različitim vrstama lekcija

- **"Lekcije „Učenje”**: Usredotočene su na dokumentaciju README.md i koncepte
- **"Lekcije „Izrada”**: Sadrže funkcionalne primjere koda u Pythonu i TypeScriptu
- Svaka lekcija ima README.md s teorijom, objašnjenjima koda i poveznicama na videosadržaj

## Smjernice za stil koda

### Python

- Upotrijebite `python-dotenv` za upravljanje varijablama okruženja
- Uvezite `openai` biblioteku za rad s API-jem
- Upotrijebite `pylint` za analizu koda (neki primjeri uključuju `# pylint: disable=all` radi jednostavnosti)
- Slijedite konvencije imenovanja PEP 8
- Pohranite API vjerodajnice u `.env` datoteku, nikada u kod

### TypeScript

- Upotrijebite `dotenv` paket za varijable okruženja
- TypeScript konfiguracija nalazi se u `tsconfig.json` za svaku aplikaciju
- Upotrijebite `openai` paket i za Azure OpenAI i za Microsoft Foundry Models (usmjerite klijent na `/openai/v1/` krajnju točku). Pozovite `client.responses.create` za OpenAI modele kao što je `gpt-5-mini`; upotrijebite `client.chat.completions.create` za modele koji nisu OpenAI-jevi (npr. Llama, Mistral) i za demonstracije `temperature` modela
- Upotrijebite `nodemon` za razvoj s automatskim ponovnim učitavanjem
- Izgradite prije pokretanja: `npm run build` zatim `npm start`

### Opće konvencije

- Primjeri koda trebaju biti jednostavni i edukativni
- Uključite komentare koji objašnjavaju ključne koncepte
- Kod svake lekcije treba biti samostalan i izvršiv
- Dosljedno imenujte: prefiks `aoai-` za Azure OpenAI, `oai-` za OpenAI API, `githubmodels-` za Microsoft Foundry Models (zadržan je stari prefiks iz razdoblja GitHub Modelsa)

## Smjernice za dokumentaciju

### Markdown stil

- Svi URL-ovi moraju biti zapisani u `[text](../../url)` formatu bez dodatnih razmaka
- Relativne poveznice moraju počinjati s `./` ili `../`
- Sve poveznice na Microsoftove domene moraju sadržavati ID za praćenje: `?WT.mc_id=academic-105485-koreyst`
- U URL-ovima ne smije biti regionalnih oznaka specifičnih za državu (izbjegavajte `/en-us/`)
- Slike se pohranjuju u `./images` mapu s opisnim nazivima
- U nazivima datoteka upotrebljavajte engleske znakove, brojeve i crtice

### Podrška za prijevode

- Repozitorij podržava više od 40 jezika putem automatiziranih GitHub Actions tijekova rada
- Prijevodi se pohranjuju u `translations/` direktorij
- Nemojte slati djelomične prijevode
- Strojni prijevodi nisu prihvaćeni
- Prevedene slike pohranjuju se u `translated_images/` direktorij

## Testiranje i provjera

### Provjere prije slanja

Ovaj repozitorij upotrebljava GitHub Actions za provjeru. Prije slanja PR-ova:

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
   - Testirajte Python primjere: aktivirajte venv i pokrenite skripte
   - Testirajte TypeScript primjere: `npm install`, `npm run build`, `npm start`
   - Provjerite jesu li varijable okruženja ispravno konfigurirane
   - Provjerite rade li API ključevi s primjerima koda

3. **Primjeri koda**:
   - Provjerite izvodi li se sav kod bez pogrešaka
   - Prema potrebi testirajte i s Azure OpenAI-jem i s OpenAI API-jem
   - Provjerite rade li primjeri s Microsoft Foundry Models ondje gdje je to podržano

### Nema automatiziranih testova

Ovo je edukativni repozitorij usredotočen na vodiče i primjere. Nema jediničnih ni integracijskih testova za pokretanje. Provjera se prvenstveno sastoji od:
- Ručnog testiranja primjera koda
- GitHub Actions provjere Markdowna
- Pregleda edukativnog sadržaja u zajednici

## Smjernice za zahtjeve za spajanje

### Prije slanja

1. Prema potrebi testirajte izmjene koda i u Pythonu i u TypeScriptu
2. Pokrenite provjeru Markdowna (automatski se pokreće pri slanju PR-a)
3. Provjerite jesu li ID-ovi za praćenje prisutni u svim Microsoftovim URL-ovima
4. Provjerite jesu li relativne poveznice valjane
5. Provjerite jesu li reference na slike ispravne

### Format naslova PR-a

- Upotrijebite opisne naslove: `[Lesson 06] Fix Python example typo` ili `Update README for lesson 08`
- Prema potrebi navedite brojeve prijavljenih problema: `Fixes #123`

### Opis PR-a

- Objasnite što je promijenjeno i zašto
- Povežite povezane prijavljene probleme
- Za izmjene koda navedite koji su primjeri testirani
- Za PR-ove s prijevodima uključite sve datoteke potrebne za potpun prijevod

### Zahtjevi za doprinos

- Potpišite Microsoft CLA (automatski pri prvom PR-u)
- Prije izmjena izradite vlastitu kopiju repozitorija na svojem računu
- Jedan PR po logičkoj promjeni (nemojte kombinirati nepovezane ispravke)
- Kad god je moguće, neka PR-ovi budu usredotočeni i mali

## Uobičajeni tijekovi rada

### Dodavanje novog primjera koda

1. Idite u direktorij odgovarajuće lekcije
2. Izradite primjer u `python/` ili `typescript/` poddirektoriju
3. Slijedite konvenciju imenovanja: `{provider}-{example-name}.{py|ts|js}`
4. Testirajte sa stvarnim API vjerodajnicama
5. Dokumentirajte sve nove varijable okruženja u README datoteci lekcije

### Ažuriranje dokumentacije

1. Uredite README.md u direktoriju lekcije
2. Slijedite Markdown smjernice (ID-ovi za praćenje, relativne poveznice)
3. Ažuriranje prijevoda obavlja GitHub Actions (nemojte ih ručno uređivati)
4. Provjerite jesu li sve poveznice valjane

### Rad s Dev Containerima

1. Repozitorij sadrži `.devcontainer/devcontainer.json`
2. Skripta nakon stvaranja automatski instalira Python ovisnosti
3. Proširenja za Python i Jupyter unaprijed su konfigurirana
4. Okruženje se temelji na `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Uvođenje i objavljivanje

Ovo je repozitorij za učenje – nema procesa uvođenja. Kurikulumu se pristupa putem:

1. **GitHub repozitorija**: Izravan pristup kodu i dokumentaciji
2. **GitHub Codespacesa**: Trenutačno dostupno razvojno okruženje s unaprijed određenim postavkama
3. **Microsoft Learna**: Sadržaj se može objaviti na službenoj platformi za učenje
4. **docsifyja**: Stranica dokumentacije izrađena iz Markdowna (pogledajte `docsifytopdf.js` i `package.json`)

### Izgradnja stranice dokumentacije

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Rješavanje problema

### Uobičajeni problemi

**Pogreške pri uvozu u Pythonu**:
- Provjerite je li virtualno okruženje aktivirano
- Pokrenite `pip install -r requirements.txt`
- Provjerite je li verzija Pythona 3.9 ili novija

**Pogreške pri izgradnji TypeScripta**:
- Pokrenite `npm install` u direktoriju određene aplikacije
- Provjerite je li verzija Node.js-a kompatibilna
- Očistite `node_modules` i po potrebi ponovno instalirajte

**Pogreške pri autentifikaciji API-ja**:
- Provjerite postoji li `.env` datoteka i sadrži li ispravne vrijednosti
- Provjerite jesu li API ključevi valjani i nisu li istekli
- Provjerite jesu li URL-ovi krajnjih točaka ispravni za vašu regiju

**Nedostajuće varijable okruženja**:
- Kopirajte `.env.copy` u `.env`
- Unesite sve potrebne vrijednosti za lekciju na kojoj radite
- Ponovno pokrenite aplikaciju nakon ažuriranja `.env`

## Dodatni resursi

- [Vodič za postavljanje tečaja](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Smjernice za doprinos](./CONTRIBUTING.md)
- [Kodeks ponašanja](./CODE_OF_CONDUCT.md)
- [Sigurnosna politika](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Zbirka naprednih primjera koda](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Napomene specifične za projekt

- Ovo je **edukativni repozitorij** usredotočen na učenje, a ne na produkcijski kod
- Primjeri su namjerno jednostavni i usredotočeni na poučavanje koncepata
- Kvaliteta koda uravnotežena je s jasnoćom za potrebe učenja
- Svaka je lekcija samostalna i može se dovršiti neovisno o ostalima
- Repozitorij podržava više pružatelja API-ja: Azure OpenAI, OpenAI, Microsoft Foundry Models i izvanmrežne pružatelje kao što su Foundry Local i Ollama
- Sadržaj je višejezičan, s automatiziranim tijekovima rada za prevođenje
- Aktivna zajednica na Discordu za pitanja i podršku

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->