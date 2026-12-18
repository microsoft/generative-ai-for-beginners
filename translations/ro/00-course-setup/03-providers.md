# Alegerea și configurarea unui furnizor LLM 🔑

Exercițiile **pot** fi configurate și pentru a funcționa cu una sau mai multe implementări de modele lingvistice mari (LLM) prin intermediul unui furnizor de servicii acceptat, precum OpenAI, Azure sau Hugging Face. Acestea oferă un _endpoint găzduit_ (API) pe care îl putem accesa programatic cu acreditările potrivite (cheie API sau token). În acest curs, discutăm despre acești furnizori:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) cu diverse modele, inclusiv seria GPT de bază.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) pentru modele OpenAI, cu accent pe utilizarea în mediul enterprise
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pentru modele de la OpenAI, Meta, Mistral, Cohere, Microsoft și alții, cu autentificare Microsoft Entra ID sau cu cheia API a resursei, în funcție de endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) pentru modele open-source și servere de inferență
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) sau [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) dacă preferați să rulați modelele complet offline pe propriul dispozitiv, fără a avea nevoie de un abonament cloud

**Va trebui să vă folosiți propriile conturi pentru aceste exerciții**. Exercițiile sunt opționale, așa că puteți alege să configurați unul, toți sau niciunul dintre furnizori, în funcție de interesele voastre. Iată câteva indicații pentru înregistrare:

| Înregistrare | Cost | Cheie API | Mediu de testare | Comentarii |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Prețuri](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Bazat pe proiecte](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Fără cod, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Sunt disponibile mai multe modele |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Prețuri](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Ghid de pornire rapidă pentru SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Ghid de pornire rapidă pentru Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Accesul trebuie solicitat în prealabil](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Prețuri](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Configurarea proiectului](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Mediul de testare Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Este necesar un abonament Azure; verificați costurile pentru utilizarea modelului, eligibilitatea pentru perioada de probă și cotele/și cotele |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Prețuri](https://huggingface.co/pricing) | [Tokenuri de acces](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat oferă un număr limitat de modele](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Gratuit (rulează pe dispozitivul dvs.) | Nu este necesar | [CLI local/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Complet offline, cu endpoint compatibil cu OpenAI |
| | | | | |

Urmați instrucțiunile de mai jos pentru a _configura_ acest depozit pentru a-l folosi cu diferiți furnizori. Exercițiile care necesită un anumit furnizor vor avea unul dintre aceste marcaje în numele fișierului:

- `aoai` - necesită endpoint și cheie Azure OpenAI
- `oai` - necesită endpoint și cheie OpenAI
- `hf` - necesită token Hugging Face
- `githubmodels` - prefix de nume de fișier vechi; aceste exemple migrate necesită un endpoint și o cheie Microsoft Foundry Models

Puteți configura unul, niciunul sau toți furnizorii. Exercițiile corespunzătoare vor genera pur și simplu o eroare dacă lipsesc acreditările.

## Creați `.env` fișierul

Presupunem că ați citit deja îndrumările de mai sus, v-ați înregistrat la furnizorul relevant și ați obținut acreditările de autentificare necesare (API_KEY sau tokenul). În cazul Azure OpenAI, presupunem și că aveți o implementare validă a unui serviciu Azure OpenAI (endpoint) cu cel puțin un model GPT implementat pentru completarea conversațiilor.

Următorul pas este să configurați **variabilele de mediu locale** după cum urmează:

1. Căutați în folderul rădăcină un `.env.copy` fișier care ar trebui să aibă un conținut similar cu acesta:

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

2. Copiați acel fișier în `.env` folosind comanda de mai jos. Acest fișier este _exclus din Git_, pentru a păstra secretele în siguranță.

   ```bash
   cp .env.copy .env
   ```

3. Completați valorile (înlocuind substituenții din partea dreaptă a `=`) conform descrierii din secțiunea următoare.

4. (Opțiune) Dacă folosiți GitHub Codespaces, aveți opțiunea de a salva variabilele de mediu ca _secrete Codespaces_ asociate cu acest depozit. În acest caz, nu va trebui să configurați un fișier .env local. **Totuși, rețineți că această opțiune funcționează numai dacă folosiți GitHub Codespaces.** Dacă folosiți Docker Desktop, va trebui în continuare să configurați fișierul .env.

## Completați `.env` fișierul

Să aruncăm o privire rapidă asupra numelor variabilelor pentru a înțelege la ce se referă:

| Variabilă  | Descriere  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Acesta este tokenul de acces al utilizatorului pe care l-ați configurat în profilul dvs. |
| OPENAI_API_KEY | Aceasta este cheia de autorizare pentru utilizarea serviciului cu endpointuri OpenAI care nu sunt Azure |
| AZURE_OPENAI_API_KEY | Aceasta este cheia de autorizare pentru utilizarea serviciului respectiv |
| AZURE_OPENAI_ENDPOINT | Acesta este endpointul implementat pentru o resursă Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Acesta este endpointul de implementare al modelului de _generare de text_ Acesta este endpointul de implementare al modelului |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Acesta este endpointul de implementare al modelului de _vectori de încorporare textuală_ Acesta este endpointul de implementare al modelului |
| AZURE_INFERENCE_ENDPOINT | Acesta este endpointul de bază al resursei Microsoft Foundry (de ex. `https://<resource-name>.services.ai.azure.com`), utilizat pentru Microsoft Foundry Models. Exemplele adaugă `/openai/v1/` la acesta |
| AZURE_INFERENCE_CREDENTIAL | Aceasta este cheia API pentru proiectul dvs. Microsoft Foundry |
| | |

Notă: Ultimele două variabile Azure OpenAI indică modelul implicit pentru completarea conversațiilor (generarea de text) și căutarea vectorială (vectorii de încorporare) respectiv. Instrucțiunile pentru configurarea lor vor fi incluse în exercițiile relevante.

## Configurarea Azure OpenAI: din portal

> **Notă:** Azure OpenAI Service face acum parte din [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resursele și implementările sunt în continuare vizibile în Azure Portal, dar gestionarea de zi cu zi a modelelor (implementările, mediul de testare și monitorizarea) se desfășoară acum în portalul Foundry, în locul vechiului „Azure OpenAI Studio” independent.

Valorile pentru endpointul și cheia Azure OpenAI se găsesc în [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) așadar, să începem de acolo.

1. Accesați [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Faceți clic pe opțiunea **Keys and Endpoint** din bara laterală (din meniul din stânga).
1. Faceți clic pe **Show Keys** — ar trebui să vedeți următoarele: KEY 1, KEY 2 și Endpoint.
1. Folosiți valoarea KEY 1 pentru AZURE_OPENAI_API_KEY
1. Folosiți valoarea Endpoint pentru AZURE_OPENAI_ENDPOINT

În continuare, avem nevoie de endpointurile pentru modelele specifice pe care le-am implementat.

1. Faceți clic pe opțiunea **Model deployments** din bara laterală (din meniul din stânga) pentru resursa Azure OpenAI.
1. Pe pagina de destinație, faceți clic pe **Go to Microsoft Foundry portal** (sau **Manage Deployments**, în funcție de tipul resursei dvs.)

Aceasta vă va duce la portalul Microsoft Foundry, unde vom găsi celelalte valori, conform descrierii de mai jos.

## Configurarea Azure OpenAI: din portalul Microsoft Foundry

1. Navigați la [portalul Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **din resursa dvs.** conform descrierii de mai sus.
1. Faceți clic pe fila **Deployments** fila (din bara laterală din stânga) pentru a vedea modelele implementate în prezent.
1. Dacă modelul dorit nu este implementat, folosiți opțiunea **Deploy model** pentru a-l implementa din [catalogul de modele](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Veți avea nevoie de un model de _generare de text_ — vă recomandăm: **gpt-5-mini**
1. Veți avea nevoie de un model de _vectori de încorporare textuală_ — vă recomandăm **text-embedding-3-small**

Acum actualizați variabilele de mediu pentru a reflecta _numele implementării_ utilizate. De obicei, acesta va fi același cu numele modelului, dacă nu l-ați schimbat explicit. De exemplu, este posibil să aveți:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Nu uitați să salvați fișierul .env când ați terminat**. Acum puteți închide fișierul și reveni la instrucțiunile pentru rularea notebookului.

## Configurarea OpenAI: din profil

Cheia API OpenAI se găsește în contul dvs. [OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Dacă nu aveți un cont, vă puteți înregistra și crea o cheie API. După ce aveți cheia, o puteți folosi pentru a completa variabila `OPENAI_API_KEY` din fișierul `.env` .

## Configurarea Hugging Face: din profil

Tokenul Hugging Face se găsește în profilul dvs., la secțiunea [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Nu publicați și nu distribuiți aceste tokenuri. În schimb, creați un token nou pentru acest proiect și copiați-l în `.env` fișier, la variabila `HUGGING_FACE_API_KEY` . _Notă:_ Din punct de vedere tehnic, acesta nu este o cheie API, ci este folosit pentru autentificare; păstrăm această denumire pentru consecvență.

## Configurarea Microsoft Foundry Models: din portal

> **Notă:** Microsoft Foundry Models oferă un catalog de modele de la mai mulți furnizori. Utilizarea nu este neapărat gratuită: verificați facturarea abonamentului, prețurile modelelor și cotele. Exemplele existente din curs folosesc SDK-ul OpenAI standard prin intermediul unui `/openai/v1/` endpoint al resursei.

1. Accesați [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) și creați (sau deschideți) un proiect Foundry.
1. Răsfoiți [catalogul de modele](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) și implementați un model, de exemplu `gpt-5-mini`.
1. Pe pagina **Overview** a proiectului, copiați **endpointul** și **cheia API**.
1. Folosiți valoarea cheii pentru `AZURE_INFERENCE_CREDENTIAL` și adresa URL de bază a resursei pentru `AZURE_INFERENCE_ENDPOINT` în fișierul `.env` — doar `https://<resource-name>.services.ai.azure.com`, fără niciun sufix `/models` sau `/api/projects/...` . Exemplele adaugă `/openai/v1/` la acesta și folosesc `openai` SDK-ul, astfel încât același endpoint funcționează pentru modelele OpenAI (de ex. `gpt-5-mini`) și pentru alte modele din catalog (de ex. `Llama-3.3-70B-Instruct`).

### Lecția 17: configurarea unui agent fără cheie

[Lecția 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) folosește **endpointul proiectului
endpointul**, nu adresa URL de bază a resursei de mai sus. Necesită Python 3.12+ (sau .NET 8
SDK), o implementare de model și o identitate Entra cu rolul **Foundry User** rolul
(denumit anterior **Azure AI User**) la
nivelul corespunzător. Crearea implementării resursei/necesită permisiuni suplimentare.
Urmați [ghidul de pornire rapidă pentru resurse Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Rulați `az login`, selectați abonamentul, apoi copiați
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) în `.env` din directorul lecției respective:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Instalați cerințele fixate ale lecției în loc să adăugați Agent Framework la mediul
întregului curs. Exemplele folosesc `AzureCliCredential` în Python și
`DefaultAzureCredential` în .NET. Pentru aplicațiile implementate, configurați explicit o identitate gestionată. Nu este necesară nicio cheie API de model sau acreditare GitHub.
identity explicit. Nu este necesară nicio cheie API de model sau acreditare GitHub.

## Offline / Furnizori locali

Dacă preferați să nu folosiți deloc un abonament cloud, puteți rula modele deschise compatibile direct pe propriul dispozitiv:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — runtime-ul Microsoft pentru dispozitive locale. Selectează automat cel mai bun furnizor de execuție (NPU, GPU sau CPU) și oferă un endpoint compatibil cu OpenAI, astfel încât să puteți reutiliza cea mai mare parte a codului din exemplele acestui curs, cu modificări minime. Consultați [documentația Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) pentru a începe sau instalați folosind `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — o alternativă populară pentru rularea locală a modelelor deschise precum Llama, Phi, Mistral și Gemma.

Consultați [Lecția 19: Dezvoltarea cu SLM-uri](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) pentru exemple practice cu ambele opțiuni.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->