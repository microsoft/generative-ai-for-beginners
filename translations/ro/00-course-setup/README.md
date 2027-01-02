# Cum să începi acest curs

Suntem foarte încântați să începi acest curs și să vedem ce te inspiră să creezi cu IA generativă!

Pentru a-ți asigura succesul, această pagină prezintă pașii de configurare, cerințele tehnice și unde poți cere ajutor, dacă ai nevoie.

## Pașii de configurare

Pentru a începe cursul, trebuie să parcurgi următorii pași.

Mai întâi, alege unde va rula **model** ul tău. Rularea Python pe laptopul tău nu
înseamnă automat că o lecție funcționează offline: exemplele din cloud trimit în continuare solicitări către
furnizorul configurat. Consultă ghidul despre [furnizori și ciclul de viață](./03-providers.md?WT.mc_id=academic-105485-koreyst)
înainte de a alege un model sau de a plăti pentru o implementare.

| Obiectivul tău | Punct de pornire |
| --- | --- |
| Folosește modele cloud Microsoft Foundry | Urmează pașii de configurare pentru [furnizorul cloud](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Fiecare model necesită o implementare, o metodă de autentificare permisă și o verificare a ciclului de viață. |
| Folosește o resursă Foundry cu cheile API dezactivate | Folosește [exemplul Python fără cheie din Lecția 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) sau configurarea proprie a Lecției 17. Alte exemple care folosesc chei trebuie adaptate; simpla autentificare prin CLI nu le schimbă metoda de autentificare. |
| Inspectează un model descărcat pe propriul dispozitiv | Urmează [diagnosticul text Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Este o verificare preliminară opțională, nu un înlocuitor aprobat pentru șase luni pentru laboratoarele din cloud. Rulează-l nativ, în afara Codespaces. |

### 1. Creează un fork al acestui depozit

[Creează un fork al întregului depozit](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) în contul tău GitHub, pentru a putea modifica orice cod și a rezolva provocările. De asemenea, poți [acorda o stea acestui (🌟) depozit](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ca să-l găsești mai ușor, împreună cu depozitele asociate.

### 2. Creează un codespace

Pentru a evita problemele de dependențe la rularea codului, îți recomandăm să parcurgi acest curs într-un [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

În fork-ul tău: **Code -> Codespaces -> New on main**

![Fereastră de dialog care afișează butoanele pentru crearea unui codespace](../../../translated_images/ro/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Adaugă un secret pentru exemplele OpenAI

1. ⚙️ Pictograma rotiță -> Command Pallete-> Codespaces : Manage user secret -> Adaugă un secret nou.
2. Nume OPENAI_API_KEY, lipește cheia și apasă Save.

Pentru [Lecția 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), omite acest pas pentru cheia API. Exemplele sale Python și .NET folosesc autentificarea Microsoft Entra ID cu un proiect Foundry. Urmează pașii proprii lecției pentru dependențe și configurarea mediului, inclusiv Python 3.12+ (se recomandă 3.14.11) sau SDK-ul .NET 8 ori o versiune ulterioară.

### 3. Ce urmează?

| Vreau să…          | Accesează…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Începe Lecția 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Lucrează offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Configurează un furnizor LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Cunoaște alți cursanți | [Alătură-te serverului nostru Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Depanare


| Simptom                                   | Remediere                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Crearea containerului s-a blocat > 10 min            | **Codespaces ➜ „Rebuild Container””**                            |
| `python: command not found`               | Terminalul nu s-a conectat; apasă **+** ➜ *bash*                    |
| `401 Unauthorized` de la OpenAI            | Greșit / expirat `OPENAI_API_KEY`                                |
| VS Code afișează „Dev container mounting…”   | Reîmprospătează fila browserului — uneori Codespaces pierde conexiunea   |
| Lipsește nucleul notebookului                   | Meniul Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Sisteme bazate pe Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Editează `.env` fișierul**: Deschide `.env` fișierul într-un editor de text (de exemplu, VS Code, Notepad++ sau orice alt editor). Adaugă următoarele linii în fișier, înlocuind substituenții cu adresa endpoint și cheia reale pentru Microsoft Foundry Models (consultă [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) pentru a afla cum le obții):

   > **Notă:** Folosește [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pentru modelele găzduite. [Lecția 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) folosește Microsoft Entra ID, nu chei API pentru modele; urmează pașii de configurare specifici lecției.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salvează fișierul**: Salvează modificările și închide editorul de text.

5. **Instalează `python-dotenv`**: Dacă nu ai făcut-o deja, va trebui să instalezi pachetul `python-dotenv` pentru a încărca variabilele de mediu din fișierul `.env` în aplicația ta Python. Îl poți instala folosind `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Încarcă variabilele de mediu în scriptul Python**: În scriptul Python, folosește pachetul `python-dotenv` pentru a încărca variabilele de mediu din fișierul `.env` :

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

Gata! Ai creat cu succes fișierul `.env` , ai adăugat acreditările Microsoft Foundry Models și le-ai încărcat în aplicația ta Python.

## Cum să rulezi local pe computer

Pentru a rula exemplele Python local, [instalează Python 3.14.11](https://www.python.org/downloads/release/python-31411/) și urmează ghidul de [configurare locală](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 este versiunea minimă pentru curs. Lecția 17 are propriile dependențe; alternativa .NET necesită SDK-ul .NET 8 sau o versiune ulterioară.

Apoi, pentru a folosi depozitul, trebuie să-l clonezi:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

După ce ai clonat totul, poți începe!

## Pași opționali

### Instalarea Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) este un program de instalare simplu pentru [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, precum și câteva pachete.
Conda este un manager de pachete care facilitează configurarea și comutarea între diferite [**medii virtuale**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python și pachete. Este util și pentru instalarea pachetelor care nu sunt disponibile prin `pip`.

Poți urma [ghidul de instalare MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) pentru a-l configura.

După instalarea Miniconda, trebuie să clonezi depozitul [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (dacă nu ai făcut-o deja)

Folosește fișierul `.devcontainer/environment.yml` furnizat. Acesta selectează cea mai recentă versiune Python
3.14 disponibilă în canalul `defaults` Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Versiunile Conda pot apărea cu întârziere față de Python.org. Pentru a folosi exact versiunea Python 3.14.11,
urmează opțiunea Python nativă din [ghidul de configurare locală](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Pentru o lecție cu propriul fișier de cerințe, creează un mediu separat și
instalează cerințele respective, în loc să amesteci seturi de SDK-uri.

După aceea, poți crea mediul Conda rulând comenzile de mai jos în/terminalul

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consultă ghidul despre [mediile Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) dacă întâmpini probleme.

### Folosirea Visual Studio Code cu extensia de suport Python

Îți recomandăm să folosești editorul [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) cu extensia de suport [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) instalată pentru acest curs. Totuși, aceasta este doar o recomandare, nu o cerință strictă

> **Notă**: Când deschizi depozitul cursului în VS Code, poți configura proiectul într-un container. Acest lucru este posibil datorită directorului [special `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) din depozitul cursului. Vom reveni asupra acestui subiect mai târziu.

> **Notă**: După ce clonezi și deschizi directorul în VS Code, ți se va sugera automat să instalezi o extensie de suport Python.

> **Notă**: Dacă VS Code îți sugerează să redeschizi depozitul într-un container, refuză solicitarea pentru a folosi versiunea Python instalată local.

### Folosirea Jupyter în browser

Poți lucra la proiect și folosind mediul [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direct în browser. Atât Jupyter clasic, cât și [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) oferă un mediu de dezvoltare plăcut, cu funcții precum completarea automată, evidențierea codului etc.

Pentru a porni Jupyter local, deschide terminalul/din linia de comandă, accesează directorul cursului și execută:

```bash
jupyter notebook
```

sau

```bash
jupyterhub
```

Aceasta va porni o instanță Jupyter, iar adresa URL pentru acces va fi afișată în fereastra liniei de comandă.

După ce accesezi adresa URL, ar trebui să vezi cuprinsul cursului și să poți naviga la orice `*.ipynb` fișier. De exemplu, `08-building-search-applications/python/oai-solution.ipynb`.

### Rularea într-un container

O alternativă la configurarea tuturor componentelor pe computerul tău sau în Codespace este să folosești un [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Directorul special `.devcontainer` din depozitul cursului permite configurarea proiectului într-un container în VS Code. În afara Codespaces, va trebui să instalezi Docker și, sincer, este nevoie de ceva efort, așa că recomandăm această variantă doar celor cu experiență în lucrul cu containere.

Una dintre cele mai bune modalități de a-ți păstra în siguranță cheile API când folosești GitHub Codespaces este să utilizezi secretele Codespaces. Consultă ghidul [de gestionare a secretelor Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) pentru a afla mai multe.


## Lecții și cerințe tehnice

Cursul include lecții „Learn”, care explică concepte de IA generativă, și lecții „Build”, cu exemple practice de cod atât în **Python** cât și în **TypeScript** acolo unde este posibil.

Multe lecții de programare folosesc Azure OpenAI în Microsoft Foundry. Ai nevoie de un abonament
Azure, de o implementare eligibilă a modelului și de metoda de autentificare acceptată
de exemplul respectiv. Accesul la modele, regiunile, cotele și ciclurile de viață diferă. Urmează pașii de configurare pentru
[furnizor](./03-providers.md?WT.mc_id=academic-105485-koreyst) în loc să
presupui că toate resursele permit chei API sau că toate modelele din catalog pot fi implementate.

Fiecare lecție de programare include și un fișier `README.md` în care poți vedea codul și rezultatele fără să rulezi nimic.

## Folosirea pentru prima dată a serviciului Azure OpenAI

Dacă folosești pentru prima dată serviciul Azure OpenAI, urmează acest ghid pentru a [crea și implementa o resursă Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Folosirea pentru prima dată a API-ului OpenAI

Dacă folosești pentru prima dată API-ul OpenAI, urmează ghidul pentru a [crea și utiliza interfața.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Cunoaște alți cursanți

Am creat canale pe serverul nostru oficial [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) pentru a-i întâlni pe ceilalți cursanți. Este o ocazie excelentă de a intra în legătură cu alți antreprenori, creatori, studenți și cu oricine dorește să-și aprofundeze cunoștințele despre IA generativă.

[![Alătură-te canalului Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Echipa proiectului va fi și ea pe acest server Discord, pentru a-i ajuta pe cursanți.

## Contribuie

Acest curs este un proiect cu sursă deschisă. Dacă observi aspecte care pot fi îmbunătățite sau probleme, te rugăm să creezi o [cerere de integrare](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) sau să raportezi o [problemă pe GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Echipa proiectului va urmări toate contribuțiile. Contribuția la proiecte cu sursă deschisă este o modalitate excelentă de a-ți construi o carieră în IA generativă.

Pentru majoritatea contribuțiilor, trebuie să accepți un Acord de licență pentru contribuitori (CLA) care declară că ai dreptul să ne acorzi și că ne acorzi efectiv drepturile de a-ți utiliza contribuția. Pentru detalii, vizitează [site-ul Acordului de licență pentru contribuitori (CLA)](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Important: când traduci text în acest depozit, te rugăm să nu folosești traducerea automată. Vom verifica traducerile prin intermediul comunității, așa că oferă-te voluntar să traduci doar în limbile pe care le stăpânești.

Când trimiți o cerere de integrare, un CLA-bot va stabili automat dacă trebuie să furnizezi un CLA și va adăuga etichetele corespunzătoare cererii (de exemplu, o etichetă sau un comentariu). Urmează pur și simplu instrucțiunile oferite de bot. Va trebui să faci acest lucru o singură dată pentru toate depozitele care folosesc CLA-ul nostru.

Acest proiect a adoptat [Codul de conduită Microsoft pentru proiecte cu sursă deschisă](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Pentru mai multe informații, citește întrebările frecvente despre Codul de conduită sau contactează [trimite un e-mail echipei opencode](mailto:opencode@microsoft.com) dacă ai întrebări sau comentarii suplimentare.

## Să începem

Acum că ai parcurs pașii necesari pentru a finaliza acest curs, să începem cu o [introducere în IA generativă și LLM-uri](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->