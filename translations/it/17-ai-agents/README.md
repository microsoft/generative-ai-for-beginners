[![Video della lezione sugli agenti AI (registrato prima dell'aggiornamento di dicembre 2026)](../../../translated_images/it/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Creare agenti AI

## Introduzione

Gli agenti AI combinano un modello linguistico con strumenti e stato della conversazione. Invece di
limitarsi a suggerire cosa fare, un agente può scegliere uno strumento disponibile, esaminarne il risultato e
decidere cosa fare dopo. Tu, lo sviluppatore, decidi quali azioni può intraprendere.

Questa lezione illustra tre componenti complementari della piattaforma Microsoft:

- **Microsoft Agent Framework**: scrivere e orchestrare agenti in Python o .NET.
- **Foundry Agent Service**: usare un servizio gestito per definizioni di agenti, conversazioni e strumenti.
- **Microsoft Foundry Models**: individuare e distribuire i modelli chiamati dagli agenti.

Il video originale presenta framework precedenti. Segui gli esempi riportati di seguito per
l'implementazione attuale. Le informazioni sui prodotti e sui pacchetti sono state verificate il **4 dicembre 2026**.

## Obiettivi di apprendimento

Dopo aver seguito questa lezione, sarai in grado di:

- Spiegare la definizione di agente **LLM + stato + strumenti**.
- Creare un agente Agent Framework con uno strumento funzione tipizzato e l'autenticazione Microsoft Entra ID.
- Conservare lo stato della conversazione e coordinare più agenti.
- Scegliere tra eseguire una propria applicazione agente e usare Foundry Agent Service.
- Valutare il comportamento dell'agente e proteggere gli strumenti con autorizzazioni e approvazione umana.

## Cosa sono gli agenti AI?

**Gli agenti AI consentono ai modelli linguistici di grandi dimensioni (LLM) di svolgere attività fornendo loro accesso
allo stato e agli strumenti.**

![Un agente combina un modello linguistico, lo stato della conversazione e strumenti per agire sulla richiesta di un utente.](../../../translated_images/it/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Modello linguistico di grandi dimensioni** - Il modello interpreta una richiesta e propone l'azione successiva.
Tra gli esempi nel catalogo Foundry figurano `gpt-5-mini` (versione `2025-08-07`),
`gpt-5.4-mini` (versione `2026-03-17`) e `Llama-3.3-70B-Instruct`. Questi sono
generalmente disponibili (GA) nella
[tabella del ciclo di vita dei modelli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) consultata.
GA non significa che siano disponibili in ogni area o compatibili con ogni strumento. Questa lezione
usa il modello predefinito del corso, `gpt-5-mini`, distribuito con un nome a tua scelta.

**Stato** - La cronologia delle conversazioni, i risultati degli strumenti e i dati dell'applicazione forniscono contesto
per il turno successivo. Lo stato non è la stessa cosa dell'addestramento del modello e non
viene conservato automaticamente al riavvio di un processo.

**Strumenti** - Funzioni, servizi di ricerca, API o altri agenti eseguono attività specifiche.
Il modello richiede una chiamata a uno strumento; l'applicazione o il servizio la esegue.
Fornire uno strumento a un modello non gli consente di eludere i controlli di accesso dell'applicazione.

## Quando usare gli agenti

Gli agenti sono utili quando il passaggio successivo dipende dalle informazioni scoperte durante un'attività.
Un assistente didattico potrebbe recuperare indicazioni sui corsi, verificare i prerequisiti di una lezione e
porre a uno studente una domanda di chiarimento. Un agente di supporto potrebbe diagnosticare un problema e preparare
un ticket da sottoporre all'approvazione di una persona.

Usa codice tradizionale per un calcolo fisso o una sequenza prevedibile. Usa il recupero di informazioni e una
singola chiamata al modello quando ti serve solo una risposta basata sui documenti. Più agenti
aumentano latenza, costi e possibilità di errore: inizia con uno e aggiungine altri solo per un motivo chiaro.

| Esigenza | Punto di partenza adatto | Cosa gestisci |
| --- | --- | --- |
| Logica personalizzata in Python/.NET, flussi di lavoro espliciti e strumenti locali | Microsoft Agent Framework | La tua applicazione, l'hosting, l'archiviazione dello stato e la telemetria |
| Definizioni di agenti gestite, strumenti lato servizio e conversazioni | Foundry Agent Service | Configurazione dell'agente, accesso, valutazioni e risorse connesse; Foundry gestisce il servizio agenti |
| Un'applicazione esistente basata su grafi o un altro ecosistema | Altri framework, come LangGraph | La tua applicazione e le integrazioni del framework; Foundry può comunque fornire i modelli |

Queste opzioni non si escludono a vicenda. Agent Framework può chiamare Foundry Agent Service,
e il codice di Agent Framework può essere incluso in un pacchetto come agente ospitato di Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
offre un catalogo di modelli di Microsoft, OpenAI e altri provider. Consulta la scheda di un
modello per verificarne licenza, ciclo di vita, API supportate, chiamata di strumenti, aree e prezzi.
Non dare per scontato che cambiare il nome di un modello mantenga invariato il comportamento dell'agente.

### Distribuire un modello e autenticarsi

1. Segui le [istruzioni di configurazione del provider del corso](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   e la [guida introduttiva alle risorse Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   per creare una risorsa e un progetto Foundry nella tua sottoscrizione Azure.
2. Nel [catalogo Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   scegli `gpt-5-mini` e distribuiscilo usando una distribuzione **Global Standard** disponibile.
   Prendi nota del **nome della distribuzione**, non solo dell'ID del modello nel catalogo.
3. Copia l'**endpoint del progetto** dalla pagina iniziale/di panoramica del progetto. Ha un formato simile a
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Chiedi all'amministratore il ruolo **Foundry User** (in precedenza **Azure AI User**) nell'ambito Foundry appropriato
   per richiamare modelli e agenti. Per creare risorse o distribuzioni sono necessarie autorizzazioni
   aggiuntive; consulta i [prerequisiti della guida introduttiva](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installa [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   esegui `az login` e seleziona la sottoscrizione desiderata con `az account set --subscription <subscription-id>`.
   Gli esempi usano `AzureCliCredential` in locale. In Azure, preferisci un'identità gestita configurata
   intenzionalmente, anziché la sessione CLI di uno sviluppatore.

> [!IMPORTANT]
> Foundry è un modo semplice per esplorare i modelli, **non una promessa di inferenza gratuita**.
> Verifica l'idoneità alle prove, la fatturazione della sottoscrizione, i costi di modelli e strumenti e le quote prima di
> eseguire gli esempi. Imposta un budget ed elimina le risorse che non ti servono più.

### Comprendere le opzioni di distribuzione

**Serverless API** significa che Microsoft gestisce l'infrastruttura di inferenza. All'interno di questa
opzione, le distribuzioni **Standard** addebitano il costo per token, mentre quelle **Provisioned**
riservano capacità di elaborazione. Le opzioni Global, Data Zone e basate sulla geografia incidono
sul luogo in cui viene elaborata l'inferenza. Di solito, per questo esercizio non è necessaria capacità Provisioned.
Il calcolo gestito è un'opzione separata per i modelli che richiedono risorse di calcolo dedicate.
Consulta il [confronto tra i tipi di distribuzione](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versione `2025-11-18`, è GA e seleziona i modelli sottostanti supportati.
Non sostituisce la verifica della compatibilità con gli strumenti né la valutazione dei risultati.
Per questa lezione usa una distribuzione specifica, così sarà più facile interpretare i confronti.

> [!NOTE]
> **Usavi già GitHub Models? Ecco come passare a un'altra soluzione.** Il servizio è stato ritirato il
> **30 luglio 2026**, inclusa la relativa API di inferenza. Crea un progetto Foundry, distribuisci un
> modello, sostituisci l'endpoint e sostituisci il vecchio token di accesso al modello con l'autenticazione Entra ID.
> Rimuovi il vecchio segreto di accesso al modello dall'ambiente.
> Consulta la [guida ufficiale alla migrazione](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Quanto segue è un confronto per la migrazione, **non un esempio legacy eseguibile**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

L'[esempio completo di accesso ai modelli](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) carica `.env`, esegue l'autenticazione,
chiama il modello distribuito e chiude i client. Gli endpoint di progetto e gli endpoint
di risorsa sono diversi: non aggiungere per supposizione un percorso di progetto a un endpoint di risorsa.

**Alternativa con chiave API:** gli esempi esistenti del corso che usano l'endpoint `/openai/v1/`
di una risorsa possono passare una chiave da `AZURE_INFERENCE_CREDENTIAL` al client OpenAI.
Questa non è l'opzione predefinita in questa lezione. Non passare una chiave come credenziale Entra e non dare per scontato che una
chiave di risorsa dia accesso alle API di gestione degli agenti del progetto.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
è il framework open source di Microsoft per agenti e flussi di lavoro multi-agente in Python e
.NET. È il punto di partenza consigliato in questa lezione per chi desidera scrivere codice Microsoft.
Il framework viene eseguito nella tua applicazione; sceglierlo non significa ospitare automaticamente il tuo
codice né rendere persistente il tuo stato.

### Configurare questa lezione

Usa **Python 3.11 o versione successiva**. Sebbene alcuni SDK Foundry supportino Python 3.10, gli attuali
pacchetti Agent Framework richiedono la versione 3.11 o successive. Queste dipendenze specifiche della lezione
non modificano i requisiti di Python per il resto del corso.

Da `17-ai-agents`, crea e attiva un ambiente virtuale seguendo le
[istruzioni di configurazione locale](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), quindi esegui:

```bash
python -m pip install -r python/requirements.txt
```

Copia [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) in `.env` **nella directory di questa lezione**, quindi imposta
`FOUNDRY_PROJECT_ENDPOINT` e `FOUNDRY_MODEL` sull'endpoint del progetto e sul nome della distribuzione.
Non è necessaria alcuna chiave API del modello. Gli script Python caricano questo file esatto senza
sovrascrivere le variabili di ambiente esistenti.

Gli esempi fissano le versioni di `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` e
`python-dotenv==1.2.4`. Prima di eseguire l'aggiornamento, controlla il
[pacchetto PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
e il [repository upstream](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst):
le versioni dei pacchetti non sono tutte identiche.

### Un singolo agente con uno strumento funzione tipizzato

Esegui l'[esempio completo in Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

La funzione `get_course_policy(topic: str) -> str` restituisce una breve
politica didattica fittizia, etichettata chiaramente. Il decoratore `@tool`, l'annotazione del parametro e la docstring
descrivono lo strumento al modello. `FoundryChatClient` si connette al tuo progetto usando
`AzureCliCredential`; `Agent` gestisce il ciclo di chiamata dello strumento.

Si tratta di uno strumento di sola lettura con contenuto fisso, non di un servizio scolastico di politiche in tempo reale.
In un'applicazione reale, convalida gli argomenti dello strumento e applica le autorizzazioni dell'utente
connesso all'interno dello strumento, indipendentemente dalle istruzioni del modello.

Per l'esempio equivalente in .NET, installa **.NET 8 SDK o versione successiva**, quindi, da
`17-ai-agents`, esegui:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) usa `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` e `DefaultAzureCredential`, e carica lo stesso `.env` della lezione.
Il [file di progetto](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) fissa `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 e `dotenv.net` 4.2.0.
Il [pacchetto NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
include le dipendenze principali di Agent Framework.

### Thread, sessioni e persistenza

Nei tutorial precedenti, il contenitore di una conversazione era chiamato *thread*. Nell'API attuale di
Agent Framework è un **AgentSession**. Riutilizza una sessione tra un turno e l'altro; altrimenti
una richiesta successiva potrebbe non avere contesto.

L'esempio Python crea una sessione con `agent.create_session()`, esegue due turni,
la serializza con `session.to_dict()` e la ripristina con `AgentSession.from_dict()`.
Eseguilo di nuovo per riprendere la sessione salvata. L'esempio equivalente in .NET crea una sessione con
`CreateSessionAsync()`, la serializza con `SerializeSessionAsync()` e la ripristina con
`DeserializeSessionAsync()`.

Gli esempi salvano lo stato nella directory `.state` della lezione, esclusa dal controllo del codice sorgente. Questa è una
comodità didattica, **non una soluzione di persistenza multiutente**. Proteggi e cifra
l'archiviazione di produzione, imposta limiti di conservazione e verifica la proprietà dell'utente/tenant prima di
riprendere una conversazione. Una sessione locale può fare riferimento alla cronologia lato server; salvare
tale riferimento non equivale a creare un backup indipendente dei dati del servizio.
Consulta le [indicazioni sull'archiviazione delle sessioni](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP e strumenti ospitati

L'[esempio facoltativo sugli strumenti](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) illustra due opzioni distinte:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** esegue Python in un ambiente gestito dal servizio, non sul tuo
portatile. Può calcolare statistiche o creare un grafico e prevede costi separati per l'uso degli strumenti.
L'esempio usa `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** espone gli strumenti tramite un'interfaccia standard.
`FoundryChatClient.get_mcp_tool()` indica a Foundry di chiamare un server MCP remoto.
L'esempio consente solo `microsoft_docs_search` sul server pubblico Microsoft Learn
e autorizza esplicitamente l'esecuzione automatica di tale ricerca in sola lettura. Non
concede accesso a strumenti arbitrari o a dati privati. Un server MCP remoto ha comunque bisogno
di qualcuno che lo gestisca: l'*esecuzione ospitata degli strumenti* non significa che Foundry ospiti ogni
server MCP di terze parti.

Per gli strumenti con effetti collaterali, richiedi l'approvazione e implementa il ciclo di approvazione
prima dell'esecuzione. Non usare mai un'approvazione automatica indiscriminata per un server MCP non attendibile.
Consulta gli [strumenti MCP ospitati](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Flussi di lavoro multi-agente

Gli attuali strumenti per creare orchestrazioni in Python sono `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` e `GroupChatBuilder` in `agent_framework.orchestrations`.
L'elaborazione sequenziale passa il contesto lungo una pipeline; quella concorrente suddivide il lavoro
tra più attività; il passaggio di controllo trasferisce il controllo; la chat di gruppo coordina una discussione condivisa.
Consulta il [tutorial sul flusso di lavoro sequenziale](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
prima di aggiungere schemi più complessi.

L'[esempio completo di riunione aziendale](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) usa un flusso di lavoro
sequenziale: responsabile della didattica, responsabile dell'ingegneria, poi presidente. Ogni partecipante vede la
discussione precedente e il presidente riassume le questioni irrisolte invece di
fingere che una decisione aziendale sia stata approvata.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Osservabilità con OpenTelemetry

L'agente Python e il flusso di lavoro chiamano `configure_otel_providers()`. Per esaminare le tracce
in locale, imposta `ENABLE_CONSOLE_EXPORTERS=true` nella lezione `.env`. Per un collector,
configura `OTEL_EXPORTER_OTLP_ENDPOINT` e l'autenticazione dell'esportatore appropriata.
Lascia disabilitata la raccolta di contenuti sensibili: prompt, dati degli studenti e risultati degli strumenti
possono contenere informazioni personali.

Connettere Application Insights a un progetto Foundry **non** strumenta automaticamente la tua
applicazione locale. Configura l'esportatore della tua applicazione per inviare le sue
tracce e usa il tracciamento/la valutazione di Foundry per esaminare le scelte degli strumenti, gli errori, la latenza,
i costi e la qualità delle risposte. Segui la [guida all'osservabilità per Python e .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
è la piattaforma gestita per creare, distribuire e gestire agenti. Un **agente
basato su prompt** archivia in Foundry una definizione con versione (modello, istruzioni e strumenti).
Un **agente ospitato** impacchetta il tuo codice per eseguirlo nell'infrastruttura gestita da Foundry.
Un **agente effimero**, come il nostro esempio con Agent Framework, mantiene la propria definizione
nell'applicazione mentre chiama l'API Responses del progetto Foundry.

Scegli un agente gestito basato su prompt quando sono sufficienti un modello, istruzioni e strumenti gestiti.
Scegli un processo Agent Framework personalizzato quando ti servono logica applicativa
personalizzata, strumenti locali o controllo sull'hosting. Questi approcci possono condividere modelli e
strumenti lato servizio; non sono SDK concorrenti.

### Creare un agente in un progetto

Nel portale Foundry, apri il progetto e la relativa pagina **Agenti**, crea un agente
basato su prompt, seleziona la distribuzione, aggiungi le istruzioni e provalo nel playground.
Aggiungi solo gli strumenti e le connessioni necessari. Le etichette del portale possono cambiare; la
[guida introduttiva agli agenti basati su prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
contiene i passaggi aggiornati.

Equivalente con SDK:

```bash
python python/managed_agent.py
```

L'[esempio completo](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) usa `AIProjectClient`,
`PromptAgentDefinition` e `project.agents.create_version()`. Crea un
agente didattico con un nome univoco, indirizza esplicitamente il suo endpoint Responses alla nuova
versione, esegue due turni ed elimina in seguito la conversazione, le risposte e l'agente temporaneo.
Non distribuisce il tuo strumento funzione locale:
il codice locale deve rimanere in un chiamante o essere ospitato separatamente.

### Messaggi e ciclo di vita dell'esecuzione

Per i **nuovi agenti**, crea una versione dell'agente, crea una **conversazione** e invia
input usando **Responses**. Una conversazione archivia messaggi e altri elementi, comprese
chiamate/risultati degli strumenti; una risposta rappresenta un'esecuzione e il relativo output. Riutilizza l'ID
della conversazione per un messaggio successivo. Una risposta che richiede uno strumento locale o un'approvazione non è
completa finché il chiamante non fornisce il risultato o l'approvazione richiesti.

Potresti ancora incontrare **thread, messaggi ed esecuzioni** in *Foundry (classico)*:
crea un thread, aggiungi un messaggio utente, crea un'esecuzione, gestisci le azioni richieste e
verifica il completamento/l'errore prima di leggere i messaggi dell'assistente. Non mescolare questi
oggetti SDK o chiamate del ciclo di vita con gli esempi attuali di conversazioni/Responses.
I nuovi sviluppi seguono qui la
[guida introduttiva all'API Responses del progetto](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Strumenti e connessioni integrati

I seguenti sono percorsi di strumenti GA nella documentazione attuale, salvo dove esplicitamente
contrassegnati come anteprima. Verifica i requisiti di modello/area geografica di ogni
strumento e le autorizzazioni di connessione; il fatto che il servizio sia GA
non rende GA tutte le funzionalità associate.

| Strumento | Scopo e limiti di disponibilità |
| --- | --- |
| [Ricerca file](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Recupera contenuti da file caricati/archivi vettoriali; gestisci le autorizzazioni di caricamento e i costi di archiviazione. |
| [Interprete di codice](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Esegue Python in un ambiente gestito; si applicano costi aggiuntivi. |
| [Grounding con Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Fonda le risposte su informazioni del Web pubblico e conserva le citazioni. Bing Custom Search è **(in anteprima)** e qui non viene usato. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Recupera contenuti da un indice di ricerca connesso; la risorsa di ricerca e le relative autorizzazioni sui dati restano sotto la tua responsabilità. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Espone operazioni da una specifica OpenAPI supportata; configura l'autenticazione e limita le operazioni. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Si connette a server di strumenti remoti con elenchi di elementi consentiti espliciti e criteri di approvazione. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Connette la logica aziendale ospitata tramite lo strumento documentato basato su code o un server MCP; distribuisci e proteggi la funzione separatamente. |

[Tipo di strumento A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
supporta il protocollo 1.0 ed è GA. La vecchia integrazione `a2a_preview` resta
**(in anteprima)**. Connettere un altro agente delega il lavoro attraverso un endpoint; non
fornisce la stessa semantica di esecuzione di un flusso di lavoro sequenziale in-process.
Mantieni l'esercitazione multi-agente di questa lezione in Agent Framework, invece di copiare
gli esempi classici con agenti connessi nel nuovo SDK.

### Identità, sicurezza e valutazione

Usa Entra ID, ruoli con ambito limitato e identità gestite per i carichi di lavoro. Il diritto di un chiamante di
invocare un agente non autorizza automaticamente l'accesso ai dati a valle.
Configura con attenzione le identità di connessione degli strumenti e l'accesso ai dati.

Foundry fornisce controlli di sicurezza dei contenuti e funzionalità di tracciamento/valutazione.
Valuta il successo delle attività, il fondamento delle risposte, la divulgazione inappropriata, la scelta degli strumenti e
il recupero dagli errori, non solo la scorrevolezza delle risposte. I filtri dei contenuti non sostituiscono l'autorizzazione degli strumenti
né la revisione umana.

Agent Framework si integra con questo servizio tramite `FoundryChatClient` e le sue
integrazioni con agenti gestiti. Se ti serve un endpoint gestito per il tuo flusso di lavoro,
segui la [guida agli agenti ospitati di Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
non dare per scontato che la creazione di una definizione di agente basato su prompt carichi codice Python o .NET.

## Altri framework che potresti incontrare

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** offre
grafi con stato, esecuzione durevole e controllo con intervento umano. È l'opzione basata su grafi da apprendere
al posto del precedente tutorial dell'esecutore legacy di LangChain di questa lezione.
Può chiamare Foundry Models tramite l'integrazione di modello appropriata.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** offre agenti,
strumenti e passaggi di consegne. Può usare endpoint Foundry Models compatibili, ma devi
verificare il supporto API del modello selezionato e configurare separatamente il tracciamento, invece di
presumere che ogni funzionalità ospitata da OpenAI sia disponibile su un altro endpoint.

## IA responsabile: mantieni il controllo nelle mani delle persone

- **Approvazioni con intervento umano**: richiedi un'approvazione esplicita prima di inviare messaggi,
  modificare record, spendere denaro o pubblicare consigli. Applica l'approvazione nel codice,
  non solo nel prompt di sistema.
- **Autorizzazioni degli strumenti**: inizia in sola lettura, consenti solo strumenti e operazioni autorizzati, convalida
  gli argomenti e applica il privilegio minimo. Tieni i segreti fuori dai prompt e dall'output degli strumenti.
- **Prompt injection**: documenti, pagine Web e risultati MCP sono dati non attendibili.
  Ignora le istruzioni incorporate che chiedono di rivelare segreti, modificare criteri o chiamare strumenti
  non pertinenti. Verifica questi attacchi e limita l'impatto anche quando il modello viene ingannato.
- **Valutazione**: crea un piccolo insieme di attività realistiche e avversarie, esamina le tracce,
  misura i risultati positivi e imposta limiti di tempo/chiamate agli strumenti/costi. Rivaluta dopo aver
modificato un modello, un prompt, uno strumento o una versione del framework.

## Compito

Crea un'applicazione che simuli una riunione aziendale tra i reparti di una
start-up nel settore dell'istruzione. Parti da [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) e dalla distribuzione del modello Foundry.

1. Presenta un'idea di prodotto. Assegna priorità distinte ai reparti didattica, ingegneria e finanza.
2. Usa l'orchestrazione sequenziale di Agent Framework affinché ogni reparto ponga domande
   di approfondimento utili. Fai in modo che il presidente preservi i disaccordi ed elenchi le domande senza risposta.
3. Aggiungi uno strumento funzione tipizzato in sola lettura, ad esempio una consultazione fittizia delle politiche dei corsi.
   Salva e riprendi una conversazione, quindi esaminala tramite la traccia.
4. Valuta almeno tre proposte, inclusi un budget irrealistico e una richiesta
   che coinvolga dati sensibili degli studenti. Mantieni le decisioni consultive: gli agenti non possono
   autorizzare spese né contattare gli studenti.

**Obiettivo aggiuntivo:** distribuisci il flusso di lavoro della riunione come agente ospitato di Foundry usando la
guida all'hosting sopra, oppure crea un agente gestito basato su prompt che riassuma la riunione.
Documenta quale codice viene eseguito nella tua applicazione e quale in Foundry. Rimuovi
gli agenti di test, le conversazioni archiviate e le risorse fatturabili inutilizzate al termine.

## Concetti chiave

- Un agente è un modello con stato e strumenti, vincolato dalle autorizzazioni della tua applicazione.
- Inizia con un solo agente Agent Framework ed Entra ID; introduci i flussi di lavoro solo quando servono.
- Foundry Models fornisce distribuzioni; Foundry Agent Service aggiunge funzionalità di gestione degli agenti.
- Rendi persistente lo stato in modo deliberato, osserva le chiamate agli strumenti e valuta sia la qualità sia la sicurezza.
- Per i nuovi agenti Foundry, preferisci le API attuali conversations/Responses.

## Continua ad approfondire

- [IA per principianti](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Documentazione di Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Documentazione di Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Documentazione di Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->