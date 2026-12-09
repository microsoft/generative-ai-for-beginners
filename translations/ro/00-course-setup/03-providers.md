# Alegerea și configurarea unui furnizor LLM 🔑

Temele **pot** fi, de asemenea, configurate să funcționeze cu una sau mai multe implementări ale unui Large Language Model (LLM) prin intermediul unui furnizor de servicii suportat precum OpenAI, Azure sau Hugging Face. Acestea oferă un _endpoint găzduit_ (API) la care putem accesa programatic cu acreditările corecte (cheie API sau token). În acest curs, discutăm despre acești furnizori:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) cu modele diverse, inclusiv seria principală GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) pentru modelele OpenAI, axat pe pregătirea pentru mediul enterprise
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pentru modelele de la OpenAI, Meta, Mistral, Cohere, Microsoft și altele, cu autentificare Microsoft Entra ID sau cheie API a resursei, așa cum este suportat de endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) pentru modele open-source și server de inferență
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) sau [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) dacă preferi să rulezi modelele complet offline pe propriul dispozitiv, fără abonament cloud necesar

**Va trebui să folosești propriile conturi pentru aceste exerciții**. Temele sunt opționale, deci poți alege să configurezi unul, toate - sau niciunul - dintre furnizori în funcție de interesele tale. Iată câteva îndrumări pentru înregistrare:

| Înregistrare | Cost | Cheie API | Playground | Comentarii |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Prețuri](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Pe bază de proiect](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Fără cod, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Multiple modele disponibile |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Prețuri](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK Quickstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio Quickstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Este necesară aplicarea în prealabil pentru acces](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Prețuri](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Configurare proiect](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Este necesar abonament Azure; verifică taxele pentru modele/unelte, eligibilitatea pentru trial și cote |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Prețuri](https://huggingface.co/pricing) | [Tokenuri de acces](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat are modele limitate](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Gratuit (rulează pe dispozitivul tău) | Nu este necesară | [CLI/SDK Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Endpoint complet offline, compatibil OpenAI |
| | | | | |

Urmează instrucțiunile de mai jos pentru a _configura_ acest repository pentru utilizare cu diferiți furnizori. Temele care necesită un anumit furnizor vor conține una dintre aceste etichete în numele fișierului:

- `aoai` - necesită endpoint Azure OpenAI, cheie
- `oai` - necesită endpoint OpenAI, cheie
- `hf` - necesită token Hugging Face
- `githubmodels` - prefix de fișier vechi; aceste exemple migrate necesită endpoint și cheie Microsoft Foundry Models

Poți configura unul, niciunul sau toți furnizorii. Temele relevante vor da eroare dacă lipsește acreditarea.

## Creează fișierul `.env`

Presupunem că ai citit deja îndrumările de mai sus, te-ai înregistrat la furnizorul relevant și ai obținut acreditările de autentificare necesare (API_KEY sau token). În cazul Azure OpenAI, presupunem că ai și o implementare validă a unui serviciu Azure OpenAI (endpoint) cu cel puțin un model GPT implementat pentru completare în chat.

Următorul pas este să configurezi **variabilele de mediu locale** astfel:

1. Caută în folderul rădăcină un fișier `.env.copy` care ar trebui să conțină ceva de genul:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Copiază acel fișier în `.env` folosind comanda de mai jos. Acest fișier este _ignorată de git_, pentru a păstra secretele în siguranță.

   ```bash
   cp .env.copy .env
   ```

3. Completează valorile (înlocuiește locurile rezervate din partea dreaptă a `=`) după cum este explicat în secțiunea următoare.

4. (Opțional) Dacă folosești GitHub Codespaces, ai opțiunea de a salva variabilele de mediu ca _secrete Codespaces_ asociate cu acest repository. În acest caz, nu va trebui să configurezi un fișier .env local. **Totuși, observă că această opțiune funcționează numai dacă utilizezi GitHub Codespaces.** Vei avea nevoie să configurezi fișierul .env dacă folosești Docker Desktop în schimb.

## Completează fișierul `.env`

Haide să aruncăm o privire rapidă asupra numelor variabilelor pentru a înțelege ce reprezintă:

| Variabilă  | Descriere  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Acesta este token-ul de acces al utilizatorului pe care îl configurezi în profilul tău |
| OPENAI_API_KEY | Aceasta este cheia de autorizare pentru utilizarea serviciului la endpoint-urile non-Azure OpenAI |
| AZURE_OPENAI_API_KEY | Aceasta este cheia de autorizare pentru folosirea serviciului Azure OpenAI |
| AZURE_OPENAI_ENDPOINT | Acesta este endpoint-ul implementat pentru o resursă Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Acesta este endpoint-ul pentru modelul de _generare text_ implementat |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Acesta este endpoint-ul pentru modelul de _embedding text_ implementat |
| AZURE_INFERENCE_ENDPOINT | Acesta este endpoint-ul de bază al resursei Microsoft Foundry (ex. `https://<resource-name>.services.ai.azure.com`), folosit pentru Microsoft Foundry Models. Exemplele adaugă `/openai/v1/` la el |
| AZURE_INFERENCE_CREDENTIAL | Aceasta este cheia API pentru proiectul tău Microsoft Foundry |
| | |

Notă: Ultimele două variabile Azure OpenAI reflectă un model implicit pentru completare în chat (generare text) și căutare vectorială (embedding) respectiv. Instrucțiunile de configurare vor fi definite în temele relevante.

## Configurarea Azure OpenAI: Din Portal

> **Notă:** Serviciul Azure OpenAI face acum parte din [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resursele și implementările apar încă în Portalul Azure, dar gestionarea zilnică a modelelor (implementări, playground, monitorizare) se realizează acum în portalul Foundry în locul vechiului „Azure OpenAI Studio” independent.

Valorile pentru endpoint și cheia Azure OpenAI pot fi găsite în [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), așa că să începem de acolo.

1. Accesați [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Faceți clic pe opțiunea **Keys and Endpoint** în bara laterală (meniul din stânga).
1. Faceți clic pe **Show Keys** – ar trebui să vedeți următoarele: KEY 1, KEY 2 și Endpoint.
1. Folosiți valoarea KEY 1 pentru AZURE_OPENAI_API_KEY
1. Folosiți valoarea Endpoint pentru AZURE_OPENAI_ENDPOINT

Următorul pas este să obținem endpoint-urile pentru modelele specifice pe care le-am implementat.

1. Faceți clic pe opțiunea **Model deployments** în bara laterală (meniul din stânga) pentru resursa Azure OpenAI.
1. În pagina de destinație, faceți clic pe **Go to Microsoft Foundry portal** (sau **Manage Deployments**, în funcție de tipul resursei dvs.)

Aceasta vă va duce la portalul Microsoft Foundry, unde vom găsi celelalte valori, așa cum este descris mai jos.

## Configurare Azure OpenAI: Din portalul Microsoft Foundry

1. Navigați către [portalul Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **din resursa dvs.** așa cum este descris mai sus.
1. Faceți clic pe fila **Deployments** (bara laterală, stânga) pentru a vedea modelele implementate momentan.
1. Dacă modelul dorit nu este implementat, folosiți **Deploy model** pentru a-l implementa din [catalogul de modele](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Veți avea nevoie de un model _text-generation_ – recomandăm: **gpt-5-mini**
1. Veți avea nevoie de un model _text-embedding_ – recomandăm **text-embedding-3-small**

Acum actualizați variabilele de mediu pentru a reflecta _Numele implementării_ folosit. Acesta va fi de obicei același cu numele modelului, dacă nu l-ați schimbat explicit. De exemplu, ați putea avea:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Nu uitați să salvați fișierul .env după ce terminați**. Acum puteți închide fișierul și reveni la instrucțiunile pentru rularea notebook-ului.

## Configurare OpenAI: Din profil

Cheia API OpenAI poate fi găsită în contul dvs. [OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Dacă nu aveți unul, vă puteți înregistra și crea o cheie API. Odată ce aveți cheia, o puteți folosi pentru a completa variabila `OPENAI_API_KEY` în fișierul `.env`.

## Configurare Hugging Face: Din profil

Tokenul Hugging Face poate fi găsit în profilul dvs. la secțiunea [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Nu postați sau distribuiți aceste informații public. În schimb, creați un token nou pentru utilizarea acestui proiect și copiați-l în fișierul `.env` sub variabila `HUGGING_FACE_API_KEY`. _Notă:_ Tehnic acesta nu este o cheie API, dar este folosit pentru autentificare, așa că păstrăm această convenție de denumire pentru consistență.

## Configurare modele Microsoft Foundry: Din portal

> **Notă:** Modelele Microsoft Foundry oferă un catalog de modele de la mai mulți furnizori. Utilizarea nu este neapărat gratuită: verificați abonamentul, tarifele pentru modele și cotele. Exemplele existente de curs folosesc SDK-ul OpenAI standard prin endpoint-ul `/openai/v1/` al unei resurse.

1. Accesați [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) și creați (sau deschideți) un proiect Foundry.
1. Răsfoiți [catalogul de modele](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) și implementați un model, de exemplu `gpt-5-mini`.
1. Pe pagina **Overview** a proiectului, copiați **endpoint-ul** și **cheia API**.
1. Folosiți valoarea cheii pentru `AZURE_INFERENCE_CREDENTIAL` și URL-ul de bază al resursei pentru `AZURE_INFERENCE_ENDPOINT` în fișierul dvs. `.env` – doar `https://<resource-name>.services.ai.azure.com`, fără niciun sufix `/models` sau `/api/projects/...`. Exemplele adaugă `/openai/v1/` la acesta și folosesc SDK-ul `openai`, astfel încât același endpoint funcționează pentru modelele OpenAI (ex. `gpt-5-mini`) și pentru alte modele din catalog (ex. `Llama-3.3-70B-Instruct`).

### Lecția 17: configurarea agentului fără cheie

[Lecția 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) folosește **proiectul
endpoint**, nu URL-ul de bază al resursei de mai sus. Necesită Python 3.11+ (sau SDK-ul .NET 8
), o implementare a modelului și o identitate Entra cu rolul **Foundry User**
(anterior **Utilizator Azure AI**) la
aria adecvată. Crearea resursei / implementării necesită permisiuni suplimentare.
Urmați [pornirea rapidă a resursei Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Rulează `az login`, selectează abonamentul tău, apoi copiază
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) al Lecției 17 în `.env` în directorul acelei lecții:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Instalează cerințele fixate ale lecției în loc să adaugi Agent Framework
în mediul de curs pe scară largă. Exemplele folosesc `AzureCliCredential` în Python și
`DefaultAzureCredential` în .NET. Pentru aplicațiile implementate, configurează o identitate
gestionată în mod explicit. Nu este nevoie de nicio cheie API a modelului sau credential GitHub.

## Furnizori Offline / Locali

Dacă preferi să nu folosești deloc un abonament cloud, poți rula modele deschise compatibile direct pe propriul dispozitiv:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - runtime-ul Microsoft pe dispozitiv. Selectează automat cel mai bun furnizor de execuție (NPU, GPU sau CPU) și expune un endpoint compatibil OpenAI, astfel încât să poți reutiliza majoritatea codului exemplu din acest curs cu modificări minime. Vezi [documentația Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) pentru a începe, sau instalează cu `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - o alternativă populară pentru rularea locală a modelelor deschise precum Llama, Phi, Mistral și Gemma.

Vezi [Lecția 19: Construind cu SLM-uri](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) pentru exemple practice folosind ambele opțiuni.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->