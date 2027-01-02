# Alegerea și configurarea unui furnizor LLM 🔑

Temele **pot** fi configurate și pentru a funcționa cu una sau mai multe implementări de modele lingvistice mari (LLM) prin intermediul unui furnizor de servicii acceptat, precum OpenAI, Azure sau Hugging Face. Acestea oferă un _endpoint găzduit_ (API) pe care îl putem accesa programatic cu acreditările corespunzătoare (cheie API sau token). În acest curs, discutăm despre următorii furnizori:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) cu modele diverse, inclusiv seria GPT de bază.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) pentru modele OpenAI, cu accent pe utilizarea în mediul enterprise
 - [Modele Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pentru modele de la OpenAI, Meta, Mistral, Cohere, Microsoft și alții, cu autentificare prin Microsoft Entra ID sau prin cheia API a resursei, în funcție de endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) pentru modele open-source și servere de inferență
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) sau [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) pentru inferență pe dispozitiv după descărcările inițiale, cu verificări separate ale suportului pentru/mediul de execuție al modelului

**Va trebui să folosiți propriile conturi pentru aceste exerciții**. Temele sunt opționale, așa că puteți configura unul, toți sau niciunul dintre furnizori, în funcție de interesele voastre. Câteva indicații pentru înscriere:

| Înscriere | Cost | Cheie API | Spațiu de testare | Comentarii |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Prețuri](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Pe bază de proiect](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Fără cod, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Sunt disponibile mai multe modele |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Prețuri](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Ghid de pornire rapidă pentru SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Ghid de pornire rapidă pentru Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Trebuie să solicitați accesul din timp](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Prețuri](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Configurarea proiectului](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Spațiu de testare Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Este necesar un abonament Azure; verificați costurile pentru/instrumente, eligibilitatea pentru perioada de probă și cotele |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Prețuri](https://huggingface.co/pricing) | [Tokenuri de acces](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat oferă un număr limitat de modele](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Rulează pe dispozitivul dvs.; necesită/spațiu de stocare | Nu este necesar | [CLI local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Versiune preliminară; inferență offline după descărcări, fără echivalență cu API-ul cloud |
| | | | | |

Urmați instrucțiunile de mai jos pentru a _configura_ acest depozit pentru a fi utilizat cu diferiți furnizori. Temele care necesită un anumit furnizor vor avea în numele fișierului una dintre aceste etichete:

- `aoai` - requires Azure OpenAI endpoint, key
- `oai` - requires OpenAI endpoint, key
- `hf` - requires Hugging Face token
- `githubmodels` - prefix de nume de fișier vechi; aceste exemple folosesc Modele Microsoft Foundry. Majoritatea necesită o cheie; scriptul autonom cu rețeta Python din Lecția 06 acceptă și Entra ID.

Puteți configura unul, niciunul sau toți furnizorii. Temele asociate vor genera pur și simplu o eroare dacă lipsesc acreditările.

## Revizuirea ciclului de viață al modelelor

Înainte de implementare, verificați dacă modelul ales va rămâne disponibil pe durata de care aveți nevoie. **Deprecierea** poate împiedica cursanții noi să implementeze un model, chiar dacă implementările existente încă funcționează; **retragerea** oprește inferența. Această revizuire a fost verificată la **11 decembrie 2026** pentru o perioadă de învățare care se încheie la **11 iunie 2027**.

Opțiunile de mai jos se bazează pe informațiile publicate în prezent, nu pe promisiunea că furnizorii nu vor face alte anunțuri. Azure și OpenAI direct au calendare diferite. Verificați exact **versiunea**, serviciul de găzduire, regiunea și tipul de implementare (modul în care Azure găzduiește și facturează modelul), în loc să vă bazați doar pe numele modelului.

| Scenariu exemplificativ | Opțiune sau limitare existentă | Rezultatul revizuirii |
| --- | --- | --- |
| Azure/Foundry text, Responses API | `gpt-6-luna`, versiunea `2026-09-22` | **Perioada de ciclu de viață prevăzută de politica standard este susținută; verificările limitate de text în timp real au reușit.** Lansarea sa GA confirmată la data de **22 septembrie 2026** împreună cu politica Azure de douăsprezece luni oferă o **limită de depreciere derivată din politică, la 22 septembrie 2027**. Separat, retragerea programată este la **11 martie 2028**, confirmată de calendar și de Models API. Ambele date sunt ulterioare datei-limită a revizuirii; datele ciclului de viață nu validează un laborator întreg. Consultați mai jos domeniul verificării rapide. |
| Exerciții despre temperatură, lecțiile 04/06 | `gpt-6-luna` prin Chat Completions | Setați `reasoning_effort="none"` și folosiți `max_completion_tokens`. Controalele de eșantionare rămân parte a exercițiului; aceasta nu este o regulă generală pentru toate modelele de raționament. |
| Text direct OpenAI, Responses API | `gpt-6-luna` | Activ, fără oprire anunțată în calendarul verificat; acest lucru, de unul singur, **nu certifică șase luni fără depreciere**. OpenAI direct `gpt-5-mini` se închide la data de **11 decembrie 2026**, spre deosebire de calendarul Azure. |
| Embedding-uri Azure, inclusiv lecția 20 | `text-embedding-3-small`, versiunea `1` | În prezent GA; retragerea programată la **9 februarie 2028** susține perioada de inferență pentru abonamentele care implementează modelul cât timp sunt eligibile. **Disponibilitatea pentru abonamente noi pe întreaga perioadă de învățare nu este verificată.** O dată de retragere extinsă nu prelungește accesul clienților noi. Folosiți o singură implementare și dimensiuni identice pentru documente și interogări; reconstruiți fiecare vector și index stocat atunci când schimbați modelul. |
| Generarea imaginilor, lecția 09 | Python/TypeScript: `gpt-image-2.5-flare` prin API-ul Images v1 | **Blocat pentru perioada strictă a ciclului de viață; este posibilă doar migrarea offline.** Calendarul Azure listează versiunea `2026-09-09` iar retragerea este la data de **9 septembrie 2027**, în timp ce referința API listează instantaneul `2026-09-08`; acestea nu sunt interschimbabile. În catalogul regional al resursei verificate nu a fost găsită nicio intrare Flare. OpenAI direct listează instantaneul `gpt-image-2.5-flare-2026-09-08` fără o oprire anunțată, însă modelele de imagini au o notificare minimă de retragere de doar trei luni. Calea SDK-ului .NET rămâne nevalidată. |
| Antrenarea SFT, lecția 18 | existent `gpt-4.1-mini` exercițiu | **Blocat.** Antrenarea finetuning cu autoservire OpenAI direct se închide la data de **15 decembrie 2026**. Azure indică retragerea antrenării nu mai devreme de **14 aprilie 2027** (pentru clienții existenți) iar retragerea implementărilor finetuned la data de **14 octombrie 2027**; acestea sunt garanții diferite. Un model destinat doar inferenței nu înlocuiește un model SFT. |
| Generare Mistral, lecția 20 | Exerciții existente cu Mistral Small/Large | **Blocat.** `mistral-small-2503` este depreciat și se retrage la data de **15 februarie 2027**. `Mistral-Large-3` este în versiune preliminară, fără o dată de retragere publicată. Înlocuitorul Small sugerat folosește resurse de calcul gestionate și nu este un înlocuitor direct verificat. |
| Inferență găzduită Meta, lecția 21 | Oferte existente pentru Llama 3.3/4 | **Blocat.** Aceste oferte găzduite se retrag la data de **3 februarie 2027**. Înlocuirea Meta cu un alt editor ar schimba obiectivul lecției. |
| Alte exemple din catalogul de modele găzduite | Familia Phi-4; embedding-uri Cohere v3 | **Nu sunt alternative pentru această perioadă.** Ofertele găzduite Phi-4 se retrag la data de **17 ianuarie 2027**; Ofertele de embedding Cohere v3 se retrag la data de **15 februarie 2027**. Aceste date nu se aplică ponderilor descărcate local. |
| Modele descărcate/tokenizatoare, lecția 19 și componente locale ale lecției 20/21 | Ponderile locale și fișierele tokenizer | Retragerea unei oferte găzduite nu **retrage** aceste descărcări. Verificați separat licența, hardware-ul și mediul local de execuție; disponibilitatea continuă a descărcărilor nu este certificată aici. |
| Diagnostic Foundry Local, lecția 19 | CLI `0.14.0`, memorat în cache `Phi-4-mini-instruct-generic-cpu:5` | Solicitările text prin CLI și OpenAI SDK au returnat răspunsuri nevidate. **Aprobarea pentru suport pe șase luni rămâne blocată:** CLI-ul/REST API este în versiune preliminară, iar documentația permite modificări incompatibile fără notificare. Aceasta este o dovadă a funcționării de astăzi a căii text, nu o promisiune privind ciclul de viață și nici o validare a întregii lecții. |

Pentru comparație, Azure `gpt-5-mini` versiunea `2025-08-07` este în prezent GA, cu
retragerea inferenței programată la **13 iulie 2027**. Această dată este ulterioară datei-limită,
dar nu stabilește când începe deprecierea pentru clienții noi. OpenAI direct a
anunțat deprecierea pentru `gpt-5-mini` / `gpt-5-mini-2025-08-07` la data de **11 iunie 2026**
și indică oprirea la data de **11 decembrie 2026**. Niciunul dintre calendare nu îl poate înlocui
pe celălalt. Modelele active de uz general ale OpenAI au o notificare minimă de retragere de șase luni, sub rezerva unor excepții privind
conformitatea cu cerințele de siguranță; aceasta nu este o promisiune/că nu va fi anunțată nicio depreciere.
Verificarea inițială, doar în citire, nu a găsit nicio implementare de model. După o aprobare separată,

7 solicitări text și 4 solicitări de embedding au trecut
**în verificări limitate în timp real, folosind implementări temporare** Azure
și `gpt-6-luna` Implementările temporare au fost șterse după testare. `text-embedding-3-small` O **verificare rapidă** este o
testare redusă, limitată în timp, a unor comportamente selectate, nu o rulare completă a lecției. Ambele
implementări temporare au fost șterse după testare.

Aceste verificări au testat rețeta fără cheie din Lecția 06, anumite
funcții auxiliare, comparația embedding-urilor din Lecția 08 și mici teste ale API-ului/pentru funcții de chat.
Ele **nu** validează toate căile dintr-un exemplu, caiete întregi, exemplele TypeScript
sau întregul curs. Verificările funcțiilor auxiliare din notebook au folosit un client Entra ID
furnizat de runnerul de teste, nu celulele de configurare bazate pe chei. Configurările
bazate pe chei rămân incompatibile cu resursele în care cheile API sunt dezactivate, cu excepția cazului în care sunt adaptate separat.
Păstrați confidențiale detaliile reale ale contului, resursei și endpointului atunci când distribuiți
rezultatele.

Folosiți împreună [calendarul de retragere Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [politica privind ciclul de viață](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst), precum și [deprecierile OpenAI direct](https://developers.openai.com/api/docs/deprecations) . Politica standard Azure începe deprecierea după 12 luni și retragerea după 18 luni, cu excepții specifice editorului. Nu calculați o dată exactă a deprecierii pe baza șirului versiunii unui model și nu presupuneți că o dată de retragere extinsă prelungește accesul clienților noi.

Pentru Azure Luna, [anunțul oficial privind lansarea GA](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) confirmă **22 septembrie 2026** independent de șirul versiunii. Adăugând cele douăsprezece luni prevăzute de politică, rezultă **22 septembrie 2027**. Aceasta este o limită derivată din politică, nu o dată de depreciere a modelului publicată separat. Păstrați separat data de retragere programată, **11 martie 2028** și nu o recalculați. Angajamentele prevăzute de politica standard oferă suficiente dovezi pentru planificarea acestei revizuiri; ele nu elimină limitele de capacitate regională sau retragerile excepționale din motive de securitate.

Azure definește un client existent la nivelul **abonamentului și al versiunii exacte a modelului** : acel abonament trebuie să fi implementat versiunea anterior. Un abonament nou din același tenant nu moștenește accesul. Acest lucru este important pentru embedding-uri: implementarea versiunii eligibile în prezent susține utilizarea continuă până la retragerea programată, dar nu stabilește când va putea un cursant nou să implementeze versiunea într-un abonament nou.

• **Verificați implementarea**: Inspectați `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` și fiecare SKU în `deprecationDate` din [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). [Maparea API din politica completă privind ciclul de viață](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) definește explicit `GenerallyAvailable` ca GA, `Deprecating` ca depreciat, dar încă disponibil pentru clienții existenți, iar `Deprecated` ca retras. Interpretați împreună starea și datele: `deprecation.inference` este limita retragerii inferenței, nu începutul deprecierii pentru clienții noi. Comparați cu calendarul actual și distingeți între datele publicate, limitele derivate din politică și datele nerezolvate.
• **Verificați solicitarea**: Confirmați compatibilitatea [cu Responses](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [parametrii de raționament și eșantionare](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)și consultați [ghidul de migrare GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). Exemplele noastre scurte, cu limită de tokenuri, dezactivează raționamentul pentru ca bugetul redus să poată produce text vizibil. Nu înlocuiți `max_tokens` cu `max_output_tokens`.
• **Încercați un exemplu simplu**: Verificați solicitări reprezentative, apeluri de funcții, embedding-uri și rezultate de imagini în propria implementare înainte de a rula o lecție întreagă. Testele de sintaxă locală sau cele cu solicitări simulate nu pot demonstra disponibilitatea serviciului, calitatea răspunsurilor sau costul. Fișa modelului [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) îl descrie drept o opțiune eficientă din punct de vedere al costurilor; verificați prețurile și cotele reale ale furnizorului.
• **Păstrați configurația confidențială**: Introduceți cheile și endpointurile reale numai în fișierul ignorat `.env`. Folosiți substituenți în codul sursă, capturi de ecran și rezultate din notebook. Verificați din nou datele ciclului de viață înainte de fiecare rulare a cursului și urmăriți anunțurile furnizorilor.

## Creați `.env` fișier

Presupunem că ați citit deja îndrumările de mai sus, v-ați înscris la furnizorul relevant și ați obținut datele de autentificare necesare (API_KEY sau tokenul). În cazul Azure OpenAI, presupunem că aveți și o implementare validă a unui Azure OpenAI Service (punct final) cu cel puțin un model GPT implementat pentru completarea conversațiilor.

Următorul pas este să configurați **variabilele de mediu locale** după cum urmează:

1. Căutați în folderul rădăcină un `.env.copy` fișier care ar trebui să aibă un conținut similar cu acesta:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Copiați acel fișier în `.env` folosind comanda de mai jos. Acest fișier este _ignorat de git_, pentru a păstra secretele în siguranță.

   ```bash
   cp .env.copy .env
   ```

3. Completați valorile (înlocuind substituenții din partea dreaptă a `=`) după cum este descris în secțiunea următoare.

4. (Opțiunea) Dacă utilizați GitHub Codespaces, puteți salva variabilele de mediu ca _secrete Codespaces_ asociate cu acest depozit. În acest caz, nu va trebui să configurați un fișier .env local. **Rețineți, totuși, că această opțiune funcționează numai dacă utilizați GitHub Codespaces.** Va trebui în continuare să configurați fișierul .env dacă utilizați Docker Desktop.

## Completați fișierul `.env` fișier

Să aruncăm o privire rapidă asupra numelor variabilelor pentru a înțelege ce reprezintă:

| Variabilă  | Descriere  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Acesta este tokenul de acces al utilizatorului pe care l-ați configurat în profilul dvs. |
| OPENAI_API_KEY | Aceasta este cheia de autorizare pentru utilizarea serviciului pentru puncte finale care nu sunt Azure OpenAI |
| OPENAI_IMAGE_MODEL | Suprascriere opțională a instantaneului imaginii pentru scriptul OpenAI direct; analizați separat ciclul său de viață față de Azure |
| AZURE_OPENAI_API_KEY | Aceasta este cheia de autorizare pentru utilizarea serviciului respectiv |
| AZURE_OPENAI_ENDPOINT | Acesta este punctul final implementat pentru o resursă Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Acesta este _de generare a textului_ punctul final al implementării modelului |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Acesta este _de încorporare a textului_ punctul final al implementării modelului |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Acesta este numele separat al implementării pentru _generarea de imagini_ folosit de lecția 09 |
| AZURE_INFERENCE_ENDPOINT | Acesta este punctul final de bază al resursei Microsoft Foundry (de exemplu, `https://<resource-name>.services.ai.azure.com`), utilizat pentru Microsoft Foundry Models. Exemplele adaugă `/openai/v1/` la acesta |
| AZURE_INFERENCE_CREDENTIAL | Cheie API a resursei pentru exemplele Microsoft Foundry bazate pe cheie, numai acolo unde este permis |
| AZURE_INFERENCE_AUTH | Numai exemplul Python independent din Lecția 06 citește această opțiune opțională: `key` (implicit) sau `entra`. Nu modifică alte notebookuri sau aplicații. |
| AZURE_INFERENCE_CHAT_MODEL | Numele implementării pentru exercițiile de temperatură și scriptul de rețetă independent din Lecția 06, care utilizează `gpt-6-luna` cu raționamentul dezactivat |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Numele implementării pentru încorporările din lecția 20; utilizați același model pentru documente și interogări |
| | |

Notă: Variabilele de implementare Azure OpenAI păstrează separate modelele de text, de încorporări și de imagini. Urmați instrucțiunile privind modelul și ciclul de viață pentru fiecare sarcină atunci când le configurați; o implementare text nu poate genera imagini.

## Configurarea Azure OpenAI: din portal

> **Notă:** Azure OpenAI Service face acum parte din [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resursele și implementările sunt încă afișate în Azure Portal, dar gestionarea zilnică a modelelor (implementările, mediul de testare, monitorizarea) are loc acum în portalul Foundry, nu în vechiul „Azure OpenAI Studio” autonom.

Puteți găsi valorile punctului final și ale cheii Azure OpenAI în [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) așadar să începem de acolo.

1. Accesați [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Faceți clic pe opțiunea **Keys and Endpoint** din bara laterală (din meniul din stânga).
1. Faceți clic pe **Show Keys** — ar trebui să vedeți următoarele: KEY 1, KEY 2 și Endpoint.
1. Utilizați valoarea KEY 1 pentru AZURE_OPENAI_API_KEY
1. Utilizați valoarea Endpoint pentru AZURE_OPENAI_ENDPOINT

În continuare, avem nevoie de punctele finale pentru modelele specifice pe care le-am implementat.

1. Faceți clic pe opțiunea **Model deployments** din bara laterală (din meniul din stânga) pentru resursa Azure OpenAI.
1. În pagina de destinație, faceți clic pe **Go to Microsoft Foundry portal** (sau **Manage Deployments**, în funcție de tipul resursei)

Aceasta vă va duce la portalul Microsoft Foundry, unde vom găsi celelalte valori, conform descrierii de mai jos.

## Configurarea Azure OpenAI: din portalul Microsoft Foundry

1. Navigați la [portalul Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **din resursa dvs.** conform descrierii de mai sus.
1. Faceți clic pe fila **Deployments** din (bara laterală din stânga) pentru a vedea modelele implementate în prezent.
1. Dacă modelul dorit nu este implementat, utilizați **Deploy model** pentru a-l implementa din [catalogul de modele](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Veți avea nevoie de un model de _generare a textului_ — utilizați **gpt-6-luna**, versiunea **2026-09-22**, după efectuarea verificărilor ciclului de viață de mai sus.
1. Veți avea nevoie de un model de _încorporare a textului_ — recomandăm **text-embedding-3-small**

Acum actualizați variabilele de mediu pentru a reflecta _numele implementării_ utilizate. Acesta va fi, de obicei, același cu numele modelului, dacă nu l-ați schimbat explicit. De exemplu, ați putea avea:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Nu uitați să salvați fișierul .env după ce ați terminat**. Acum puteți închide fișierul și reveni la instrucțiunile de rulare a notebookului.

## Configurarea OpenAI: din profil

Puteți găsi cheia API OpenAI în [contul OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Dacă nu aveți unul, vă puteți crea un cont și genera o cheie API. După ce aveți cheia, o puteți folosi pentru a completa variabila `OPENAI_API_KEY` din fișierul `.env` .

## Configurarea Hugging Face: din profil

Puteți găsi tokenul Hugging Face în profilul dvs., la [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Nu publicați și nu distribuiți aceste informații. În schimb, creați un token nou pentru acest proiect și copiați-l în fișierul `.env` la variabila `HUGGING_FACE_API_KEY` . _Notă:_ Tehnic vorbind, aceasta nu este o cheie API, ci este folosită pentru autentificare, așa că păstrăm această convenție de denumire pentru consecvență.

## Configurarea Microsoft Foundry Models: din portal

> **Notă:** Microsoft Foundry Models oferă un catalog de modele multi-furnizor. Utilizarea nu este neapărat gratuită: verificați facturarea abonamentului, prețurile modelelor și cotele. Exemplele existente din curs utilizează SDK-ul OpenAI standard prin punctul final al unei resurse `/openai/v1/` .

1. Accesați [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) și creați (sau deschideți) un proiect Foundry.
1. Răsfoiți [catalogul de modele](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) și implementați `gpt-6-luna` versiunea `2026-09-22` într-o regiune și cu un tip de implementare acceptate.
1. Copiați **adresa URL de bază a resursei** pentru `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, fără `/models` sau `/api/projects/...`.
1. Pentru un exemplu bazat pe cheie, obțineți cheia resursei numai dacă organizația dvs. permite autentificarea locală cu/cheie și setați `AZURE_INFERENCE_CREDENTIAL`. Dacă cheile sunt dezactivate, utilizați mai jos exemplul fără cheie, în loc să modificați setările de securitate ale resursei. Exemplele adaugă `/openai/v1/`; fiecare model are în continuare nevoie de propria implementare și de verificarea compatibilității.

### Lecția 06: generarea textului fără cheie

Exemplul de rețetă [independent](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
acceptă **Microsoft Entra ID**, care utilizează identitatea cu care v-ați autentificat în locul unei chei de model
stocate. Astfel, exercițiul de rețetă poate fi realizat și pe o resursă unde cheile
sunt dezactivate. Celelalte `githubmodels-*` exemple necesită în continuare cheile specificate în documentația lor;
această opțiune nu le migrează automat.

Utilizați o identitate cu permisiunea de a invoca modelul, cum ar fi rolul **Cognitive Services
OpenAI User** la nivelul adecvat al resursei și urmați
[exemplul de solicitare fără cheie](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Autentificați-vă cu `az login` dacă este necesar și selectați abonamentul. Un administrator
trebuie să acorde accesul lipsă; acest exemplu nu creează roluri, resurse sau
implementări.

În fișierul ignorat din depozit `.env`, setați:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Prima valoare selectează metoda de autentificare. A doua este adresa resursei, nu
adresa proiectului. A treia este numele unei implementări **existente**, care poate fi diferit
de numele modelului din catalog. `AZURE_INFERENCE_CREDENTIAL` este ignorată în modul Entra.

Creați mediul Python separat pentru Lecția 06, descris în ghidul de configurare locală
apoi executați aceste comenzi din directorul rădăcină al depozitului:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Exemplul utilizează `AzureCliCredential` și un furnizor de tokenuri reînnoibile pentru
`https://cognitiveservices.azure.com/.default` scop. Trimite o singură solicitare Responses facturabilă
cu un buget de ieșire limitat. Păstrați valoarea implicită bazată pe cheie dacă
utilizați o configurație existentă cu cheie permisă. Opțiunile de autentificare nevalide eșuează
explicit, fără a reveni la o altă identitate.

### Lecția 17: configurarea agentului fără cheie

[Lecția 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) utilizează punctul final al **proiectului
și nu URL-ul de bază al resursei de mai sus. Necesită Python 3.12+**, sau .NET 8 (SDK
, o implementare de model și o identitate Entra cu rolul)Foundry User **rol** atribuită
(anterior **Azure AI User**) la
nivelul corespunzător. Crearea resurselor și a/implementărilor necesită permisiuni suplimentare.
Urmați [ghidul de pornire rapidă pentru resurse Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Executați `az login`, selectați abonamentul, apoi copiați valoarea Lesson 17 pentru
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) în `.env` directorul lecției respective:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Instalați cerințele fixate ale lecției în loc să adăugați Agent Framework în mediul
întregului curs. Exemplele utilizează `AzureCliCredential` în Python și
`DefaultAzureCredential` în .NET. Pentru aplicațiile implementate, configurați explicit o identitate
gestionată. Nu este necesară nicio cheie API de model sau acreditare GitHub.

## Offline / Furnizori locali

Inferența pe dispozitiv înseamnă că modelul procesează solicitarea pe computerul dvs., în loc
să o trimită către o resursă cloud. Acest lucru poate fi util pentru explorarea modelelor
lingvistice mici, dar instalarea unui mediu de execuție local nu face ca fiecare sarcină
din curs să fie compatibilă cu acesta.

Începeți cu [diagnosticul de text din Lecția 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
pe computerul dvs. local. Foundry Local necesită acces la internet pentru descărcarea inițială a modelelor și
a furnizorilor de execuție. Interfața sa [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
și [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
sunt încă în previzualizare; nu a fost stabilită o perioadă de asistență de șase luni.

| Obiectivul cursului | Starea Foundry Local în această evaluare |
| --- | --- |
| Generare de text de bază și o solicitare simplă | Diagnosticul de text Phi din memoria cache a trecut prin CLI și OpenAI Chat Completions; doar o cale opțională de previzualizare. |
| Comparații ale temperaturii în lecțiile 04/06 | Un singur răspuns local nu constituie un exercițiu de comparație sau o validare a calității modelului. Calea de eșantionare GPT-6 din cloud rămâne separată. |
| Încorporări și RAG în lecțiile 07/08/15/20 | Nu a fost validat local. Verificați un model real de încorporare și regenerați toți vectorii stocați; suportul pentru generarea textului nu este suficient. |
| Generarea de imagini/și editarea în lecția 09 | Nu a fost validat niciun laborator local echivalent de generare a imaginilor. Introducerea unei imagini într-un model de viziune nu înseamnă generarea unei imagini. |
| Instrumente de funcții și agenți găzduiți în lecțiile 11/17 | Nu a fost validat local. Un indicator din catalog `supportsToolCalling` nu demonstrează că apelurile de instrumente funcționează. În această evaluare, `mistral-nemo-12b-instruct-generic-cpu:1` avea acel indicator, dar Foundry Local a returnat o eroare de server când solicitarea includea un instrument funcție. Nu a trecut niciun test local al buclei de instrumente, al serviciului găzduit sau al gestionării stării. |
| SFT în lecția 18 | Nu este furnizat de diagnosticul local de text; nu înlocuiți antrenarea cu inferența. |
| Generarea Mistral în lecția 20 | Varianta descărcată `mistral-nemo-12b-instruct-generic-cpu:1` variantă (de aproximativ 7 GB) a răspuns la o solicitare scurtă și la o traducere în spaniolă. Solicitarea de utilizare a instrumentului funcție a eșuat. Aceste verificări nu pot certifica exercițiul de comparație Small sau exercițiul RAG pentru Large/Small. |
| Instrumente Meta/și viziune în lecția 21 | Nicio intrare Meta/Llama nu a fost returnată de catalogul local verificat. Nu se afirmă că Foundry Local este un înlocuitor. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) este un mediu local separat de
execuție, discutat în Lecția 19. Suportul modelelor și ciclul său de viață necesită propriile
verificări; nu este o alternativă aprobată automat pentru laboratoarele Foundry blocate.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->