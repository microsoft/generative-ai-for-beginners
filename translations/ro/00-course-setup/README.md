# Noțiuni introductive despre acest curs

Suntem foarte încântați că începeți acest curs și abia așteptăm să vedem ce vă inspiră să creați cu IA generativă!

Pentru a vă asigura reușita, această pagină prezintă pașii de configurare, cerințele tehnice și locurile unde puteți cere ajutor, dacă este nevoie.

## Pașii de configurare

Pentru a începe acest curs, va trebui să parcurgeți pașii următori.

### 1. Creați un fork al acestui repo

[Creați un fork al întregului repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) în propriul cont GitHub, pentru a putea modifica orice cod și a finaliza provocările. De asemenea, puteți [să acordați o stea repo-ului (🌟) acestui repo](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) pentru a-l găsi mai ușor, împreună cu repo-urile asociate.

### 2. Creați un codespace

Pentru a evita problemele legate de dependențe la rularea codului, vă recomandăm să parcurgeți acest curs într-un [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

În fork-ul dvs.: **Code -> Codespaces -> Nou pe main**

![Casetă de dialog cu butoane pentru crearea unui codespace](../../../translated_images/ro/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Adăugați un secret pentru exemplele OpenAI

1. ⚙️ Pictograma rotiță -> Paleta de comenzi-> Codespaces : Gestionați secretele utilizatorului -> Adăugați un secret nou.
2. Nume OPENAI_API_KEY, lipiți cheia și salvați.

Pentru [Lecția 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), omiteți acest pas privind cheia API. Exemplele sale Python și .NET folosesc autentificarea Microsoft Entra ID cu un proiect Foundry. Urmați instrucțiunile specifice lecției pentru configurarea dependențelor și a mediului, inclusiv Python 3.12+ (se recomandă 3.14.11) sau SDK-ul .NET 8 ori o versiune ulterioară.

### 3. Ce urmează?

| Vreau să…          | Accesați…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Începeți lecția 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Lucrați offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Configurați un furnizor LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Cunoașteți alți cursanți | [Alăturați-vă serverului nostru Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Depanare


| Simptom                                   | Soluție                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Crearea containerului s-a blocat > 10 min            | **Codespaces ➜ „Reconstruiți containerul”**                            |
| `python: command not found`               | Terminalul nu s-a conectat; faceți clic pe **+** ➜ *bash*                    |
| `401 Unauthorized` de la OpenAI            | Greșită / expirată `OPENAI_API_KEY`                                |
| În VS Code apare „Se montează containerul de dezvoltare…”   | Reîmprospătați fila browserului — uneori Codespaces pierde conexiunea   |
| Lipsește nucleul notebookului                   | Meniul Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Sisteme Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Editați `.env` fișierul**: Deschideți `.env` fișierul într-un editor de text (de exemplu, VS Code, Notepad++ sau orice alt editor). Adăugați următoarele rânduri în fișier, înlocuind valorile substituente cu punctul final și cheia Microsoft Foundry Models reale (consultați [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) pentru a afla cum să le obțineți):

   > **Notă:** Folosiți [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pentru modelele găzduite. [Lecția 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) folosește Microsoft Entra ID în locul cheilor API pentru modele; urmați instrucțiunile de configurare specifice lecției.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salvați fișierul**: Salvați modificările și închideți editorul de text.

5. **Instalați `python-dotenv`**: Dacă nu ați făcut-o deja, va trebui să instalați pachetul `python-dotenv` pentru a încărca variabilele de mediu din fișierul `.env` în aplicația Python. Îl puteți instala folosind `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Încărcarea variabilelor de mediu în scriptul Python**: În scriptul Python, folosiți pachetul `python-dotenv` pentru a încărca variabilele de mediu din fișierul `.env` :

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

Gata! Ați creat cu succes un fișier `.env` , ați adăugat acreditările Microsoft Foundry Models și le-ați încărcat în aplicația Python.

## Cum să rulați local pe computer

Pentru a rula exemplele Python local, [instalați Python 3.14.11](https://www.python.org/downloads/release/python-31411/) și urmați [ghidul de configurare locală](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Versiunea minimă necesară pentru curs este Python 3.12. Lecția 17 are propriile dependențe; alternativa sa .NET necesită SDK-ul .NET 8 sau o versiune ulterioară.

Apoi, pentru a folosi repo-ul, trebuie să îl clonați:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

După ce ați descărcat toate fișierele, puteți începe!

## Pași opționali

### Instalarea Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) este un program de instalare simplu pentru instalarea [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python și a câtorva pachete.
Conda este un manager de pachete care facilitează configurarea și comutarea între diferite [**medii virtuale**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python și pachete. Este util și pentru instalarea pachetelor care nu sunt disponibile prin `pip`.

Puteți urma [ghidul de instalare MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) pentru a o configura.

După instalarea Miniconda, trebuie să clonați [repo-ul](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (dacă nu ați făcut-o deja)

Folosiți fișierul `.devcontainer/environment.yml` furnizat. Acesta selectează cea mai recentă versiune Python
3.14 disponibilă în canalul `defaults` Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Versiunile Conda pot apărea cu întârziere față de cele de pe Python.org. Pentru a folosi exact versiunea Python 3.14.11,
urmați opțiunea de instalare nativă Python din [ghidul de configurare locală](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Pentru o lecție cu propriul fișier de cerințe, creați un mediu separat și
instalați acele cerințe, în loc să combinați stive SDK.

După ce ați făcut acest lucru, puteți crea mediul Conda rulând comenzile de mai jos în linia de comandă/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consultați [ghidul pentru mediile Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) dacă întâmpinați probleme.

### Utilizarea Visual Studio Code cu extensia de asistență Python

Vă recomandăm să folosiți editorul [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) cu extensia [de asistență Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) instalată pentru acest curs. Totuși, aceasta este doar o recomandare, nu o cerință obligatorie

> **Notă**: Dacă deschideți repo-ul cursului în VS Code, puteți configura proiectul într-un container. Acest lucru este posibil datorită directorului [special `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) din repo-ul cursului. Vom reveni asupra acestui aspect mai târziu.

> **Notă**: După ce clonați și deschideți directorul în VS Code, vi se va sugera automat să instalați o extensie de asistență Python.

> **Notă**: Dacă VS Code vă sugerează să redeschideți repo-ul într-un container, refuzați solicitarea pentru a folosi versiunea Python instalată local.

### Utilizarea Jupyter în browser

De asemenea, puteți lucra la proiect folosind mediul [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direct în browser. Atât Jupyter clasic, cât și [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) oferă un mediu de dezvoltare foarte plăcut, cu funcții precum completarea automată, evidențierea codului etc.

Pentru a porni Jupyter local, deschideți terminalul/din linia de comandă, navigați la directorul cursului și executați:

```bash
jupyter notebook
```

sau

```bash
jupyterhub
```

Această comandă va porni o instanță Jupyter, iar adresa URL de acces va fi afișată în fereastra liniei de comandă.

După ce accesați adresa URL, ar trebui să vedeți structura cursului și să puteți naviga la orice `*.ipynb` fișier. De exemplu, `08-building-search-applications/python/oai-solution.ipynb`.

### Rularea într-un container

O alternativă la configurarea tuturor componentelor pe computer sau în Codespace este să folosiți un [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Directorul special `.devcontainer` din repo-ul cursului permite VS Code să configureze proiectul într-un container. În afara Codespaces, va trebui să instalați Docker și, sincer, este nevoie de ceva muncă, așa că recomandăm această opțiune doar celor cu experiență în lucrul cu containere.

Una dintre cele mai bune modalități de a vă păstra în siguranță cheile API când folosiți GitHub Codespaces este să utilizați secretele Codespace. Pentru mai multe informații, consultați [ghidul de gestionare a secretelor Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Lecțiile și cerințele tehnice

Cursul include lecții „Learn”, care explică concepte de IA generativă, și lecții „Build”, cu exemple practice de cod atât în **Python** cât și în **TypeScript** acolo unde este posibil.

Pentru lecțiile de programare, folosim Azure OpenAI în Microsoft Foundry. Veți avea nevoie de un abonament Azure și de o cheie API. Accesul este deschis — nu este necesară nicio solicitare — așa că puteți [crea o resursă Microsoft Foundry și implementa un model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) pentru a obține punctul final și cheia.

Fiecare lecție de programare include și un fișier `README.md` în care puteți vedea codul și rezultatele fără să rulați nimic.

## Utilizarea pentru prima dată a serviciului Azure OpenAI

Dacă folosiți pentru prima dată serviciul Azure OpenAI, urmați acest ghid pentru a afla cum să [creați și implementați o resursă Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Utilizarea pentru prima dată a API-ului OpenAI

Dacă folosiți pentru prima dată API-ul OpenAI, urmați ghidul care explică cum să [creați și să utilizați interfața.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Cunoașteți alți cursanți

Am creat canale pe serverul nostru oficial [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) pentru a vă întâlni cu alți cursanți. Este o ocazie excelentă de a vă conecta cu antreprenori, creatori, studenți și cu oricine dorește să-și aprofundeze cunoștințele despre IA generativă.

[![Alăturați-vă canalului Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Echipa proiectului va fi și ea pe acest server Discord, pentru a-i ajuta pe cursanți.

## Contribuiți

Acest curs este un proiect open source. Dacă observați aspecte care pot fi îmbunătățite sau probleme, vă rugăm să creați o [cerere de integrare](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) sau să raportați o problemă pe [GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Echipa proiectului va urmări toate contribuțiile. Contribuția la proiecte open source este o modalitate excelentă de a vă dezvolta cariera în domeniul IA generative.

Pentru majoritatea contribuțiilor, trebuie să acceptați un Acord de licență pentru colaboratori (CLA) prin care declarați că aveți dreptul să ne acordați drepturile de utilizare a contribuției dvs. și că ni le acordați efectiv. Pentru detalii, vizitați [site-ul CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Important: când traduceți text din acest repo, vă rugăm să nu folosiți traducerea automată. Vom verifica traducerile împreună cu comunitatea, așa că vă rugăm să vă oferiți voluntar pentru traduceri doar în limbile pe care le stăpâniți.

Când trimiteți o cerere de integrare, un bot CLA va stabili automat dacă trebuie să furnizați un CLA și va marca cererea în consecință (de exemplu, cu o etichetă sau un comentariu). Urmați pur și simplu instrucțiunile furnizate de bot. Va trebui să faceți acest lucru o singură dată pentru toate repo-urile care folosesc CLA-ul nostru.

Acest proiect a adoptat [Codul de conduită Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Pentru mai multe informații, citiți întrebările frecvente despre Codul de conduită sau contactați [Trimiteți un e-mail echipei opencode](mailto:opencode@microsoft.com) dacă aveți întrebări sau comentarii suplimentare.

## Să începem

Acum că ați parcurs pașii necesari pentru acest curs, să începem cu o [introducere în IA generativă și LLM-uri](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->