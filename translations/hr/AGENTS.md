# AGENTS.md

## Pregled projekta

Ovaj repozitorij sadrži sveobuhvatan kurikulum od 21 lekcije za podučavanje osnovama generativne umjetne inteligencije i razvoju aplikacija. Tečaj je namijenjen početnicima i obuhvaća sve, od osnovnih pojmova do izrade aplikacija spremnih za produkciju.

**Ključne tehnologije:**
- Python 3.12+ (Preporučuje se Python 3.14.11) s bibliotekama: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript s Node.jsom i bibliotekama: `openai` (Azure OpenAI i Microsoft Foundry Models, oba putem krajnje točke `/openai/v1/` krajnje točke)
- Beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK je povučen iz upotrebe 2026-08-26; nemojte ga upotrebljavati – umjesto njega koristite `openai` SDK uz krajnju točku Foundryja `/openai/v1/` umjesto toga
- Azure OpenAI Service, OpenAI API i Microsoft Foundry Models (GitHub Models povučen je iz upotrebe krajem srpnja 2026.)
- Jupyter Notebooks za interaktivno učenje
- Dev Containers za dosljedno razvojno okruženje

**Struktura repozitorija:**
- 21 direktorij lekcija s numeriranim nazivima (00-21) koji sadrže datoteke README, primjere koda i zadatke
- Više implementacija: primjeri za Python, TypeScript, a ponekad i .NET
- Direktorij prijevoda s više od 40 jezičnih inačica
- Centralizirana konfiguracija putem datoteke `.env` datoteka (upotrijebite `.env.copy` kao predložak)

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

Za nova okruženja upotrijebite Python 3.14.11. Najniža podržana verzija je Python 3.12.
Za lekcije koje imaju vlastitu datoteku zahtjeva izradite zasebno okruženje.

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

1. Otvorite repozitorij u GitHub Codespacesu ili u VS Codeu s proširenjem Dev Containers
2. Dev Container automatski će:
   - instalirati ovisnosti za Python iz `requirements.txt`
   - pokrenuti skriptu nakon izrade (`.devcontainer/post-create.sh`)
   - postaviti jezgru Jupytera

## Tijek razvoja

### Varijable okruženja

Sve lekcije koje zahtijevaju pristup API-ju upotrebljavaju varijable okruženja definirane u `.env`:

- `OPENAI_API_KEY` - Za OpenAI API
- `OPENAI_IMAGE_MODEL` - Neobavezna izravna zamjena za snimku OpenAI slike (zadano: `gpt-image-2.5-flare-2026-09-08`; uvjet životnog ciklusa ostaje otvoren)
- `AZURE_OPENAI_API_KEY` - Za Azure OpenAI u Microsoft Foundryju (Azure OpenAI Service sada je dio Microsoft Foundryja: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL krajnje točke Azure OpenAI (Krajnja točka resursa Foundryja)
- `AZURE_OPENAI_DEPLOYMENT` - Naziv implementacije tekstnog modela (preporučeni kandidat za tečaj: `gpt-6-luna`, verzija Azurea `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Naziv implementacije modela za ugradnje (zadana vrijednost za tečaj: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Zasebna implementacija slike za lekciju 09; nikad nemojte upotrijebiti implementaciju teksta
- `AZURE_OPENAI_API_VERSION` - Verzija API-ja (zadano: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Za modele Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - Osnovni URL resursa Microsoft Foundry (npr. `https://<resource-name>.services.ai.azure.com`, bez `/models` sufiksa) za katalog modela s više pružatelja; primjeri dodaju `/openai/v1/` i upotrebljavaju `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Ključ API-ja Microsoft Foundry Models (zamjenjuje povučeni iz upotrebe `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Samo za samostalni primjer recepta za Python u lekciji 06: `key` (zadano) ili `entra` uz vjerodajnice Azure CLI-ja. Drugi primjeri koji se oslanjaju na ključ ne čitaju ovu postavku.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` implementacija koja se upotrebljava u samostalnom receptu iz lekcije 06 i `temperature` primjeri s onemogućenim zaključivanjem
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` implementacija koja se upotrebljava za ugradnje dokumenata i upita u lekciji 20

### Konvencije za modele (važno)

- **Zasebno pregledajte zastarijevanje i povlačenje iz upotrebe.** Pregled od **2026-12-11** obuhvaća **2027-06-11**. Zabilježite pružatelja, put hostinga, točnu verziju, vrstu implementacije, fazu životnog ciklusa i datume. Oznaka GA ili nedostajući datum ne jamče podršku. Pogledajte [kontrolni popis životnog ciklusa pružatelja](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Kandidat za migraciju teksta jest `gpt-6-luna`**, koji upotrebljava Responses API. Njegovo potvrđeno izdanje Azure GA od `2026-09-22` uz uobičajeno pravilo od dvanaest mjeseci daje granicu zastarijevanja izvedenu iz pravila: `2027-09-22`; planirano povlačenje iz upotrebe zasebno je `2028-03-11`. To podupire razdoblje pregleda, a ne dovršetak praktičnog rada uživo. Nemojte zaključivati o datumima samo na temelju nizova verzija. Datum povlačenja iz upotrebe verzije 1 za ugradnje ne dokazuje dostupnost novim pretplatama tijekom cijelog razdoblja. Izravni OpenAI ima zaseban životni ciklus.
- **Podrška za uzorkovanje ovisi o modelu.** Lekcije 04/i 06 upotrebljavaju `gpt-6-luna` putem Chat Completions s `reasoning_effort="none"`, `temperature`/`top_p` i `max_completion_tokens`. Nemojte slati `max_tokens` niti pretpostavljati da drugi modeli zaključivanja prihvaćaju te postavke.
- **Održavajte male proračune izlaza upotrebljivima.** Jednostavne tekstne vježbe s ograničenim brojem tokena onemogućuju zaključivanje (`reasoning={"effort": "none"}` za Responses). Za vježbe koje zahtijevaju zaključivanje predvidite tokene za zaključivanje kao i tokene za vidljivi izlaz. Prilikom vraćanja rezultata funkcija sačuvajte sve stavke izlaznog odgovora.
- **Sačuvajte blokirane ciljeve.** Vježba SFT-a iz lekcije 18 te lekcije 20 i/21 s generiranjem modela Mistral/i Meta ostaju blokirane tijekom razdoblja pregleda. Podrška za zaključivanje ili RFT nisu zamjena za SFT; drugi izdavač nije ekvivalentan laboratorijskoj vježbi za Mistral/i Meta. Lekcija 20 ponovno generira sve vektore dokumenata i upita/te njihov indeks FAISS istom implementacijom modela za ugradnje.
- **Slike upotrebljavaju zasebnu implementaciju i API.** Kandidat za Python u lekciji 09/migracija TypeScripta upotrebljava `gpt-image-2.5-flare` s Images API-jem v1, srednjom kvalitetom i PNG/izlazom u Base64 formatu, bez datirane verzije API-ja ili naslijeđenog `response_format`. Točan životni ciklus i provjera slika uživo ostaju blokirani; put za .NET nije potvrđen.
- **Foundry Local nije zamjena za krajnju točku oblaka.** Potvrđena tekstna dijagnostika CLI-ja 0.14.0 upotrebljava `/v1/chat/completions`, a ne oblak `/openai/v1/responses`. Razdoblje podrške za pretpregled nije razjašnjeno. Predmemorirani tekstni odgovor Phi ne potvrđuje ugradnje, slike, hostirane agente, SFT, Mistral ni Meta. Nikad nemojte primjenjivati datume povlačenja iz upotrebe za Azure hosting na preuzete težine modela.
- **Ograničite lokalnu dijagnostiku.** `19-slm/python/foundrylocal-chat.py` otkriva dinamički priključak postojećeg poslužitelja i ID predmemoriranog modela, a da pritom ne pokreće poslužitelj niti preuzima modele. Upotrijebite izvorno računalo, a ne povratnu petlju Codespacea ili spremnika.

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

- **"Nauči" lekcije**: Usredotočite se na dokumentaciju i pojmove u README.md
- **"Izradi" lekcije**: Uključite funkcionalne primjere koda za Python i TypeScript
- Svaka lekcija sadrži README.md s teorijom, pregledom koda i poveznicama na videosadržaj

## Smjernice za stil koda

### Python

- Upotrijebite `python-dotenv` za upravljanje varijablama okruženja
- Uvezite `openai` biblioteku za interakcije s API-jem
- Upotrijebite `pylint` za lintiranje (neki primjeri uključuju `# pylint: disable=all` radi jednostavnosti)
- Pridržavajte se konvencija imenovanja iz PEP-a 8
- Pohranite vjerodajnice API-ja u datoteku `.env` , nikad u kodu

### TypeScript

- Upotrijebite `dotenv` paket za varijable okruženja
- Konfiguraciju TypeScripta postavite u `tsconfig.json` za svaku aplikaciju
- Upotrijebite paket `openai` za Azure OpenAI i Microsoft Foundry Models (usmjerite klijenta na krajnju točku `/openai/v1/` krajnje točke). Pozovite `client.responses.create` za primjere teksta i pozivanja funkcija koji upotrebljavaju `gpt-6-luna`; upotrijebite `client.chat.completions.create` za modele specifične za pružatelja i demonstracije temperature s izričitom konfiguracijom
- Upotrijebite `nodemon` za razvoj s automatskim ponovnim učitavanjem
- Izgradite prije pokretanja: `npm run build` zatim `npm start`

### Opće konvencije

- Primjeri koda neka budu jednostavni i edukativni
- Uključite komentare koji objašnjavaju ključne pojmove
- Kod svake lekcije treba biti samostalan i izvršiv
- Upotrebljavajte dosljedne nazive: `aoai-` prefiks za Azure OpenAI, `oai-` za OpenAI API, `githubmodels-` za Microsoft Foundry Models (naslijeđeni prefiks zadržan iz razdoblja GitHub Modelsa)

## Smjernice za dokumentaciju

### Stil Markdowna

- Upotrebljavajte opisne poveznice Markdown, s tekstom poveznice u uglatim zagradama, a URL-om u oblim zagradama
- Relativne poveznice moraju počinjati s `./` ili `../`
- Sve poveznice na Microsoftove domene moraju sadržavati ID za praćenje: `?WT.mc_id=academic-105485-koreyst`
- Poveznice na generirani direktorij `translations/` ne trebaju ID-jeve za praćenje; ciljne datoteke ipak moraju postojati
- U URL-ovima nemojte upotrebljavati lokalizacije specifične za pojedine države (izbjegavajte `/en-us/`)
- Slike pohranjujte u mapu `./images` s opisnim nazivima
- U nazivima datoteka upotrebljavajte engleska slova, brojeve i crtice

### Podrška za prijevode

- Repozitorij podržava više od 40 jezika putem automatiziranih GitHub Actions postupaka
- Prijevodi se pohranjuju u direktorij `translations/` direktorij
- Nemojte slati djelomične prijevode
- Strojni prijevodi nisu prihvatljivi
- Prevedene slike pohranjuju se u direktorij `translated_images/` direktorij

## Testiranje i provjera

### Provjere prije slanja

Ovaj repozitorij upotrebljava GitHub Actions za provjeru valjanosti. Prije slanja zahtjeva za povlačenje:

1. **Provjerite poveznice u Markdownu**:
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
   - Provjerite rade li ključevi API-ja s primjerima koda

3. **Primjeri koda**:
   - Provjerite izvršava li se sav kod bez pogrešaka
   - Po potrebi testirajte s Azure OpenAI i OpenAI API-jem
   - Provjerite rade li primjeri s Microsoft Foundry Models kada su podržani

### Automatizirani testovi

Pokrenite testove dijeljenih uslužnih programa i regresijske provjere znanstvenih primjera iz korijena repozitorija:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Znanstvene provjere izvršavaju kod bilježnica sa stvarnim numeričkim bibliotekama i sintetičkim odgovorima
pružatelja. Ne provjeravaju dostupnost modela uživo, vjerodajnice ni ponašanje
usluge. Provjere pružatelja uživo držite odvojeno i nikad nemojte uvrstiti njihove tajne u repozitorij.
Testovi zahtjeva za modele upotrebljavaju stvarni Pythonov OpenAI SDK s lažnim HTTP prijenosom;
provjeravaju serijalizaciju zahtjeva i obradu odgovora, a ne zaključivanje na hostiranoj usluzi.

## Smjernice za zahtjeve za povlačenje

### Prije slanja

1. Po potrebi testirajte promjene koda u Pythonu i TypeScriptu
2. Pokrenite provjeru Markdowna (pokreće se automatski pri zahtjevu za povlačenje)
3. Provjerite jesu li ID-jevi za praćenje prisutni u svim Microsoftovim URL-ovima
4. Provjerite jesu li relativne poveznice valjane
5. Provjerite jesu li slike ispravno navedene

### Format naslova zahtjeva za povlačenje

- Upotrebljavajte opisne naslove: `[Lesson 06] Fix Python example typo` ili `Update README for lesson 08`
- Po potrebi navedite brojeve problema: `Fixes #123`

### Opis zahtjeva za povlačenje

- Objasnite što je promijenjeno i zašto
- Povežite povezane probleme
- Za promjene koda navedite koji su primjeri testirani
- Za zahtjeve za povlačenje prijevoda uključite sve datoteke potrebne za cjelovit prijevod

### Uvjeti za doprinos

- Potpišite Microsoftov CLA (automatski pri prvom zahtjevu za povlačenje)
- Prije izmjena izradite račvu repozitorija na svom računu
- Jedan zahtjev za povlačenje po logičkoj promjeni (nemojte objedinjavati nepovezane ispravke)
- Kad god je moguće, zahtjeve za povlačenje usmjerite na jednu temu i neka budu mali

## Uobičajeni tijekovi rada

### Dodavanje novog primjera koda

1. Otvorite odgovarajući direktorij lekcije
2. Izradite primjer u poddirektoriju `python/` ili `typescript/` poddirektorij
3. Pridržavajte se konvencije imenovanja: `{provider}-{example-name}.{py|ts|js}`
4. Testirajte sa stvarnim vjerodajnicama API-ja
5. U README lekcije dokumentirajte sve nove varijable okruženja

### Ažuriranje dokumentacije

1. Uredite README.md u direktoriju lekcije
2. Pridržavajte se smjernica za Markdown (ID-jevi za praćenje, relativne poveznice)
3. Ažuriranje prijevoda obrađuje GitHub Actions (nemojte ih ručno uređivati)
4. Provjerite jesu li sve poveznice valjane

### Rad s Dev Containersima

1. Repozitorij sadrži `.devcontainer/devcontainer.json`
2. Skripta nakon izrade automatski instalira ovisnosti za Python
3. Proširenja za Python i Jupyter unaprijed su konfigurirana
4. Okruženje se temelji na `mcr.microsoft.com/devcontainers/universal:2.13`, a značajka Python odabire Python 3.14.11

## Implementacija i objavljivanje

Ovo je repozitorij za učenje – ne postoji postupak implementacije. Kurikulum se upotrebljava putem:

1. **GitHub repozitorija**: Izravan pristup kodu i dokumentaciji
2. **GitHub Codespaces**: Trenutačno razvojno okruženje s unaprijed konfiguriranim postavkama
3. **Microsoft Learn**: Sadržaj se može objaviti i na službenoj platformi za učenje
4. **docsify**: Web-mjesto s dokumentacijom izrađeno iz Markdowna (pogledajte `docsifytopdf.js` i `package.json`)

### Izrada web-mjesta s dokumentacijom

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Rješavanje problema

### Česti problemi

**Pogreške pri uvozu u Pythonu**:
- Provjerite je li virtualno okruženje aktivirano
- Pokrenite `pip install -r requirements.txt`
- Provjerite je li verzija Pythona 3.12 ili novija (preporučuje se 3.14.11)

**Pogreške pri izgradnji u TypeScriptu**:
- Pokrenite `npm install` u direktoriju odgovarajuće aplikacije
- Provjerite je li verzija Node.js-a kompatibilna
- Očistite `node_modules` i po potrebi ponovno instalirajte

**Pogreške pri provjeri autentičnosti API-ja**:
- Provjerite postoji li datoteka `.env` i sadrži li ispravne vrijednosti
- Provjerite jesu li API ključevi valjani i nisu li istekli
- Provjerite jesu li URL-ovi krajnjih točaka ispravni za vašu regiju

**Nedostaju varijable okruženja**:
- Kopirajte `.env.copy` u `.env`
- Unesite sve obavezne vrijednosti za lekciju na kojoj radite
- Nakon ažuriranja ponovno pokrenite aplikaciju `.env`

## Dodatni resursi

- [Vodič za postavljanje tečaja](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Smjernice za doprinos](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Kodeks ponašanja](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Sigurnosna pravila](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord za Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Zbirka naprednih primjera koda](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Napomene specifične za projekt

- Ovo je **obrazovni repozitorij** usmjeren na učenje, a ne na produkcijski kod
- Primjeri su namjerno jednostavni i usmjereni na poučavanje koncepata
- Kvaliteta koda uravnotežena je s jasnoćom u obrazovne svrhe
- Svaka je lekcija samostalna i može se odraditi neovisno
- Repozitorij podržava više pružatelja API-ja: Azure OpenAI, OpenAI, Microsoft Foundry Models te izvanmrežne pružatelje kao što su Foundry Local i Ollama
- Sadržaj je višejezičan, a tijekovi rada za prevođenje automatizirani
- Aktivna zajednica na Discordu za pitanja i podršku

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->