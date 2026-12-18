[![Video della lezione sugli agenti IA (registrato prima di questo aggiornamento di dicembre 2026)](../../../translated_images/it/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Creare agenti IA

## Introduzione

Gli agenti IA combinano un modello linguistico con strumenti e stato della conversazione. Invece di
limitarsi a suggerire cosa fare, un agente può scegliere uno strumento disponibile, esaminarne il risultato e
decidere cosa fare dopo. Sei tu, lo sviluppatore, a decidere quali azioni può eseguire.

Questa lezione illustra tre elementi complementari della piattaforma Microsoft:

- **Microsoft Agent Framework**: scrivi e orchestra agenti in Python o .NET.
- **Foundry Agent Service**: usa un servizio gestito per definizioni di agenti, conversazioni e strumenti.
- **Modelli Microsoft Foundry**: individua e distribuisci i modelli chiamati dai tuoi agenti.

Il video originale presenta framework precedenti. Segui gli esempi qui sotto per
l'implementazione attuale. Le informazioni sui prodotti e sui pacchetti sono state verificate il **4 dicembre 2026**.

## Obiettivi di apprendimento

Al termine di questa lezione sarai in grado di:

- Spiegare la **LLM + stato + strumenti** definizione di un agente.
- Creare un agente Agent Framework con uno strumento funzione tipizzato e autenticazione Microsoft Entra ID.
- Mantenere lo stato della conversazione e coordinare più agenti.
- Scegliere tra l'esecuzione della propria applicazione agente e l'uso di Foundry Agent Service.
- Valutare il comportamento degli agenti e proteggere gli strumenti con autorizzazioni e approvazione umana.

## Cosa sono gli agenti IA?

**Gli agenti IA consentono ai modelli linguistici di grandi dimensioni (LLM) di eseguire attività fornendo loro accesso
allo stato e agli strumenti.**

![Un agente combina un modello linguistico, lo stato della conversazione e strumenti per agire in risposta alla richiesta di un utente.](../../../translated_images/it/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Modello linguistico di grandi dimensioni** - Il modello interpreta una richiesta e propone l'azione successiva.
Tra gli esempi nel catalogo Foundry ci sono `gpt-5-mini` (versione `2025-08-07`),
`gpt-5.4-mini` (versione `2026-03-17`) e `Llama-3.3-70B-Instruct`. Questi sono
disponibili a livello generale (GA) nella tabella del ciclo di vita dei modelli
[tabella del ciclo di vita dei modelli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA non significa che siano disponibili in ogni area geografica o compatibili con ogni strumento. Questa lezione
usa il modello predefinito del corso, `gpt-5-mini`, distribuito con il nome che scegli.

**Stato** - La cronologia della conversazione, i risultati degli strumenti e i dati dell'applicazione forniscono contesto
per il turno successivo. Lo stato non equivale all'addestramento del modello e non
viene mantenuto automaticamente al riavvio di un processo.

**Strumenti** - Funzioni, servizi di ricerca, API o altri agenti eseguono attività specifiche.
Il modello richiede una chiamata allo strumento; l'applicazione o il servizio la esegue.
Fornire uno strumento a un modello non gli consente di aggirare i controlli di accesso dell'applicazione.

## Quando usare gli agenti

Gli agenti sono utili quando il passaggio successivo dipende da informazioni scoperte durante un'attività.
Un assistente didattico potrebbe recuperare indicazioni sul corso, verificare i prerequisiti della lezione e
porre allo studente una domanda di chiarimento. Un agente di supporto potrebbe diagnosticare un problema e preparare
un ticket da sottoporre all'approvazione di una persona.

Usa codice ordinario per un calcolo fisso o una sequenza prevedibile. Usa il recupero e una
singola chiamata al modello quando ti serve solo una risposta basata sui documenti. Più agenti
aumentano latenza, costi e possibilità di errore: inizia con uno e aggiungine altri solo per un motivo chiaro.

| Esigenza | Punto di partenza adatto | Cosa gestisci |
| --- | --- | --- |
| Logica personalizzata in Python/logica .NET, flussi di lavoro espliciti e strumenti locali | Microsoft Agent Framework | L'applicazione, l'hosting, l'archiviazione dello stato e la telemetria |
| Definizioni di agenti gestite, strumenti lato servizio e conversazioni | Foundry Agent Service | Configurazione degli agenti, accesso, valutazioni e risorse connesse; Foundry gestisce il servizio agenti |
| Un'applicazione esistente basata su grafi o un altro ecosistema | Altri framework, come LangGraph | L'applicazione e le integrazioni del framework; Foundry può comunque fornire i modelli |

Queste opzioni non si escludono a vicenda. Agent Framework può chiamare Foundry Agent Service,
e il codice Agent Framework può essere pacchettizzato come agente ospitato in Foundry.

## Modelli Microsoft Foundry

[Modelli Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
offre un catalogo di modelli Microsoft, OpenAI e di altri provider. Esamina la scheda di un
modello per verificarne licenza, ciclo di vita, API supportate, chiamate agli strumenti, aree geografiche e prezzi.
Non presumere che cambiando il nome di un modello il comportamento dell'agente rimanga invariato.

### Distribuire un modello e autenticarsi

1. Segui la [configurazione del provider del corso](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   e l' [avvio rapido delle risorse Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   per creare una risorsa e un progetto Foundry nella sottoscrizione Azure.
2. Nel [catalogo Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   scegli `gpt-5-mini` e distribuiscilo usando una distribuzione **Global Standard** .
   Annota il **nome della distribuzione**, e non solo l'ID del modello nel catalogo.
3. Copia l' **endpoint del progetto** dalla pagina panoramica di benvenuto del progetto. Ha un aspetto simile a/questo
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Chiedi all'amministratore il ruolo **Foundry User** (utente Foundry) (in precedenza **Azure AI User**) nell'ambito Foundry appropriato
   per richiamare modelli e agenti. Per creare risorse o distribuzioni servono autorizzazioni aggiuntive;
   vedi i [prerequisiti dell'avvio rapido](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installa l' [interfaccia a riga di comando di Azure](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   esegui `az login`, quindi seleziona la sottoscrizione desiderata con `az account set --subscription <subscription-id>`.
   Gli esempi usano `AzureCliCredential` in locale. In Azure, preferisci un'identità gestita configurata intenzionalmente, anziché
   la sessione CLI di uno sviluppatore.

> [!IMPORTANT]
> Foundry è un modo semplice per esplorare i modelli, **non una garanzia di inferenza gratuita**.
> Verifica l'idoneità alle prove, la fatturazione della sottoscrizione, i costi dei modelli e degli strumenti e le quote prima di
> eseguire gli esempi. Imposta un budget e rimuovi le risorse che non ti servono più.

### Comprendere le opzioni di distribuzione

**API serverless** significa che Microsoft gestisce l'infrastruttura di inferenza. All'interno di questa
opzione, le distribuzioni **Standard** addebitano i costi per token, mentre le distribuzioni **Provisioned** riservano capacità di throughput.
Le opzioni Global, Data Zone e basate sull'area geografica influiscono sul luogo in cui viene elaborata
l'inferenza. In genere, per questo esercizio non è necessaria capacità Provisioned.
Il calcolo gestito è un'opzione separata per i modelli che richiedono risorse di calcolo dedicate.
Consulta il [confronto dei tipi di distribuzione](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versione `2025-11-18`, è GA e seleziona tra i modelli sottostanti supportati.
Non sostituisce la verifica della compatibilità con gli strumenti né la valutazione dei risultati.
Per questa lezione usa una distribuzione specifica, così sarà più facile interpretare i confronti.

> [!NOTE]
> **Usavi GitHub Models? Ecco come passare a un'altra soluzione.** Il servizio è stato ritirato il
> **30 luglio 2026**, insieme alla relativa API di inferenza. Crea un progetto Foundry, distribuisci un
> modello, sostituisci l'endpoint e sostituisci il vecchio token di accesso al modello con l'autenticazione
> Entra ID. Rimuovi dall'ambiente il vecchio segreto di accesso al modello.
> Consulta la [guida ufficiale alla migrazione](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Quanto segue è un confronto per la migrazione, **non un esempio legacy eseguibile**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

L'esempio completo di [accesso al modello](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) carica `.env`, autentica,
chiama il modello distribuito e chiude i client. Gli endpoint di progetto e quelli delle risorse
sono diversi: non aggiungere arbitrariamente un percorso di progetto a un endpoint di risorsa.

**Alternativa con chiave API:** Gli esempi esistenti del corso che usano l'endpoint di una risorsa `/openai/v1/`
possono passare una chiave da `AZURE_INFERENCE_CREDENTIAL` al client OpenAI.
Questa non è l'opzione predefinita in questa sede. Non passare una chiave come credenziale Entra e non presumere che una
chiave della risorsa dia accesso alle API di gestione degli agenti del progetto.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
è il framework open source di Microsoft per agenti e flussi di lavoro multi-agente in Python e
.NET. È il punto di partenza Microsoft consigliato in questa lezione per lo sviluppo basato sul codice.
Il framework viene eseguito nella tua applicazione; sceglierlo non significa che il tuo
codice venga ospitato automaticamente o che il tuo stato venga salvato.

### Configurare questa lezione

Usa **Python 3.14.11** per un nuovo ambiente; **Python 3.12** è la versione minima richiesta dal corso.
Mantieni i pacchetti Agent Framework bloccati di questa lezione in un ambiente virtuale
separato, invece di mescolarli alle dipendenze della radice del corso.

Da `17-ai-agents`, crea e attiva un ambiente virtuale seguendo le
[istruzioni di configurazione locale](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), quindi esegui:

```bash
python -m pip install -r python/requirements.txt
```

Copia [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) in `.env` **nella directory di questa lezione**, quindi imposta
`FOUNDRY_PROJECT_ENDPOINT` e `FOUNDRY_MODEL` sull'endpoint del progetto e sul nome della distribuzione
. Non serve alcuna chiave API del modello. Gli script Python caricano esattamente questo file senza
sovrascrivere le variabili d'ambiente esistenti.

Gli esempi bloccano le versioni di `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` e
`python-dotenv==1.2.4`. Prima di aggiornare, controlla il
[pacchetto PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
e il [repository upstream](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
: le versioni dei pacchetti non sono tutte identiche.

### Un singolo agente con uno strumento funzione tipizzato

Esegui l'esempio [Python completo](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

La `get_course_policy(topic: str) -> str` funzione restituisce una breve norma didattica fittizia, chiaramente contrassegnata come tale.
Il `@tool` decoratore, l'annotazione del parametro e la docstring
descrivono lo strumento al modello. `FoundryChatClient` si connette al progetto usando
`AzureCliCredential`; `Agent` gestisce il ciclo delle chiamate agli strumenti.

È uno strumento di sola lettura con contenuti fissi, non un servizio di norme scolastiche in tempo reale.
In un'applicazione reale, convalida gli argomenti degli strumenti e applica le autorizzazioni
dell'utente autenticato all'interno dello strumento, indipendentemente dalle istruzioni del modello.

Per l'esempio .NET equivalente, installa **.NET SDK 8 o versione successiva**, quindi, da
`17-ai-agents`, esegui:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) usa `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` e `DefaultAzureCredential`, e carica la stessa lezione `.env`.
Il [file di progetto](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) blocca la versione `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 e `dotenv.net` 4.2.0.
Il [pacchetto NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
include le dipendenze principali di Agent Framework.

### Thread, sessioni e persistenza

Nei tutorial meno recenti, un contenitore di conversazione è chiamato *thread*. Nell'API corrente di Agent
Framework si chiama **AgentSession**. Riutilizza una sessione nei turni successivi; altrimenti, una
risposta successiva potrebbe non avere contesto.

L'esempio Python crea una sessione con `agent.create_session()`, esegue due turni,
la serializza con `session.to_dict()` e la ripristina con `AgentSession.from_dict()`.
Esegui di nuovo per riprendere la sessione salvata. L'equivalente .NET crea una sessione con
`CreateSessionAsync()`, la serializza con `SerializeSessionAsync()` e la ripristina con
`DeserializeSessionAsync()`.

Gli esempi salvano lo stato nella directory `.state` ignorata della lezione. È una
comodità didattica, **non una soluzione di persistenza multiutente**. Proteggi e cifra
l'archiviazione di produzione, imposta limiti di conservazione e verifica la titolarità del/tenant dell'utente prima di
riprendere una conversazione. Una sessione locale può fare riferimento alla cronologia lato server; salvare
tale riferimento non equivale a un backup indipendente dei dati del servizio.
Consulta le [indicazioni sull'archiviazione delle sessioni](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP e strumenti ospitati

L' [esempio facoltativo degli strumenti](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) mostra due opzioni distinte:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** esegue Python in un ambiente gestito dal servizio, non sul tuo
computer. Può calcolare statistiche o generare un grafico e comporta costi separati per gli strumenti.
L'esempio usa `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** espone gli strumenti tramite un'interfaccia standard.
`FoundryChatClient.get_mcp_tool()` indica a Foundry di chiamare un server MCP remoto.
L'esempio consente solo `microsoft_docs_search` sul server pubblico Microsoft Learn
e autorizza esplicitamente l'esecuzione automatica di quella ricerca in sola lettura. Non
concede accesso a strumenti arbitrari o a dati privati. Un server MCP remoto deve comunque essere
gestito da qualcuno: l'esecuzione degli strumenti *ospitati* non significa che Foundry ospiti ogni
server MCP di terze parti.

Per gli strumenti con effetti collaterali, richiedi l'approvazione e implementa il relativo flusso completo
prima dell'esecuzione. Non usare mai un'approvazione automatica indiscriminata per un server MCP non attendibile.
Consulta gli [strumenti MCP ospitati](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Flussi di lavoro multi-agente

Gli attuali strumenti Python per creare orchestrazioni sono `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` e `GroupChatBuilder` in `agent_framework.orchestrations`.
L'elaborazione sequenziale trasmette il contesto lungo una pipeline; quella concorrente suddivide il lavoro;
il passaggio di consegne trasferisce il controllo; la chat di gruppo coordina una discussione condivisa.
Consulta il [tutorial sul workflow sequenziale](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
prima di aggiungere schemi più complessi.

L'esempio completo di [riunione aziendale](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) usa un
workflow sequenziale: responsabile della didattica, responsabile dell'ingegneria, poi presidente. Ogni partecipante vede la
discussione precedente e il presidente riassume le questioni irrisolte, invece di
far credere che sia stata approvata una decisione aziendale.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Osservabilità con OpenTelemetry

L'agente Python e il workflow chiamano `configure_otel_providers()`. Per esaminare le tracce
in locale, imposta `ENABLE_CONSOLE_EXPORTERS=true` nella lezione `.env`. Per un collector,
configura `OTEL_EXPORTER_OTLP_ENDPOINT` e l'autenticazione appropriata dell'exporter.
Lascia disattivata la raccolta di contenuti sensibili: prompt, dati degli studenti e risultati degli strumenti
possono contenere informazioni personali.

La connessione di Application Insights a un progetto Foundry **non** strumenta automaticamente la tua applicazione
locale. Configura l'exporter della tua applicazione affinché invii le sue
tracce e usa la valutazione del tracing di Foundry/per esaminare le scelte degli strumenti, gli errori, la latenza,
i costi e la qualità delle risposte. Segui la guida all'osservabilità per [Python e .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
è la piattaforma gestita per creare, distribuire e gestire agenti. Un agente con **prompt
memorizza una definizione con versione** in Foundry: modello, istruzioni e strumenti (modello, istruzioni e strumenti) . Un
agente **ospitato** include il tuo codice, eseguito su un'infrastruttura gestita da Foundry.
Un **agente temporaneo**, , come il nostro esempio con Agent Framework, conserva la propria definizione
nell'applicazione mentre chiama l'API Responses del progetto Foundry.

Scegli un agente gestito con prompt quando bastano un modello, istruzioni e strumenti gestiti.
Scegli il tuo processo Agent Framework quando ti servono logica applicativa personalizzata,
strumenti locali o controllo dell'hosting. Questi approcci possono condividere modelli e
strumenti lato servizio; non sono SDK in competizione.

### Creare un agente in un progetto

Nel portale Foundry, apri il progetto e la pagina **Agenti** , crea un agente con prompt,
seleziona la distribuzione, aggiungi istruzioni e provalo nel playground.
Aggiungi solo gli strumenti e le connessioni di cui ha bisogno. Le etichette del portale possono cambiare; la
[guida rapida agli agenti con prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
contiene i passaggi aggiornati.

Per l'equivalente con SDK:

```bash
python python/managed_agent.py
```

L' [esempio completo](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) usa `AIProjectClient`,
`PromptAgentDefinition` e `project.agents.create_version()`. Crea un agente didattico con un nome univoco, indirizza esplicitamente il suo endpoint Responses alla nuova
versione, esegue due turni ed elimina la conversazione, le risposte e l'agente temporaneo
al termine. Non distribuisce lo strumento funzione locale:
il codice locale deve rimanere nel chiamante oppure essere ospitato separatamente.
Il codice locale deve rimanere nel chiamante oppure essere ospitato separatamente.

### Messaggi e ciclo di esecuzione

Per i **nuovi agenti,**, crea una versione dell'agente, crea una **conversazione**, e invia
l'input usando **Responses.**. Una conversazione memorizza messaggi e altri elementi, comprese le
chiamate agli strumenti/e i risultati; una risposta rappresenta un'esecuzione e il relativo output. Riutilizza l'ID della
conversazione per un seguito. Una risposta che richiede uno strumento locale o un'approvazione non è
completa finché il chiamante non fornisce il risultato o l'approvazione richiesti.

Potresti ancora incontrare **thread, messaggi e run** in *Foundry (classico:)*:
crea un thread, aggiungi un messaggio utente, crea un run, gestisci le azioni richieste e
controlla il completamento/o l'errore prima di leggere i messaggi dell'assistente. Non mescolare questi
oggetti SDK o chiamate del ciclo di vita con gli esempi attuali di conversazioni/e Responses.
Per i nuovi sviluppi, segui la
[guida rapida all'API Responses del progetto.](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Strumenti e connessioni integrati

I seguenti percorsi degli strumenti sono GA nella documentazione attuale, salvo quando sono esplicitamente
indicati come anteprima. Verifica i requisiti del
modello dello strumento,/della regione e le autorizzazioni delle connessioni; il fatto che il servizio sia GA
non significa che ogni funzionalità associata sia GA.

| Strumento | Scopo e limiti di disponibilità |
| --- | --- |
| [Ricerca file](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Recupera contenuti dai file caricati/nei vector store; gestisci le autorizzazioni di caricamento e i costi di archiviazione. |
| [Interprete di codice](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Esegue Python in un ambiente gestito; si applicano costi aggiuntivi. |
| [Grounding con Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Fonda le risposte su informazioni del web pubblico e conserva le citazioni. Bing Custom Search è in **(anteprima)** e qui non viene utilizzato. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Recupera contenuti da un indice di ricerca connesso; la risorsa di ricerca e le relative autorizzazioni sui dati restano sotto la tua responsabilità. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Espone operazioni da una specifica OpenAPI supportata; configura l'autenticazione e limita le operazioni. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Collega server di strumenti remoti con elenchi di autorizzazioni espliciti e criteri di approvazione. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Collega la logica aziendale ospitata tramite lo strumento documentato basato su code o un server MCP; distribuisci e proteggi la funzione separatamente. |

[Il tipo di strumento A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
supporta il protocollo 1.0 ed è GA. La precedente `a2a_preview` integrazione resta
**(in anteprima)**. Collegare un altro agente delega il lavoro attraverso un endpoint; non
fornisce la stessa semantica di esecuzione di un workflow sequenziale in-process.
Mantieni l'esercitazione multiagente di questa lezione in Agent Framework, invece di copiare
gli esempi classici di agenti connessi nel nuovo SDK.

### Identità, sicurezza e valutazione

Usa Entra ID, ruoli con ambito limitato e identità gestite per i carichi di lavoro. Il diritto di un chiamante di
invocare un agente non autorizza automaticamente l'accesso ai dati dei sistemi a valle.
Configura con attenzione le identità delle connessioni degli strumenti e l'accesso ai dati.

Foundry offre controlli di sicurezza dei contenuti e funzionalità di tracing e/valutazione.
Valuta il successo delle attività, il grounding, la divulgazione inappropriata, la scelta degli strumenti e il
recupero dagli errori, non solo la fluidità delle risposte. I filtri dei contenuti non sostituiscono
l'autorizzazione degli strumenti né la revisione umana.

Agent Framework si integra con questo servizio tramite `FoundryChatClient` e le sue
integrazioni con gli agenti gestiti. Se ti serve un endpoint gestito per il tuo workflow,
segui la [guida agli agenti ospitati di Foundry;](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
non presumere che la creazione di una definizione di agente con prompt carichi codice Python o .NET.

## Altri framework che potresti incontrare

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** offre
grafi con stato, esecuzione durevole e controllo con intervento umano. È l'opzione basata sui grafi da
imparare al posto del precedente tutorial sul legacy executor di LangChain di questa lezione.
Può chiamare Foundry Models tramite l'integrazione appropriata per i modelli.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** offre agenti,
strumenti e passaggi di consegne. Può usare endpoint Foundry Models compatibili, ma devi
verificare il supporto API del modello selezionato e configurare separatamente il tracing, senza
presumere che ogni funzionalità ospitata da OpenAI sia disponibile su un altro endpoint.

## IA responsabile: mantieni il controllo umano

- **Le approvazioni con intervento umano**: richiedono un'approvazione esplicita prima di inviare messaggi,
  modificare record, spendere denaro o pubblicare consigli. Applica l'approvazione nel codice,
  non solo nel prompt di sistema.
- **Le autorizzazioni degli strumenti**: devono iniziare in sola lettura; crea elenchi di strumenti e operazioni consentiti, convalida
  gli argomenti e applica il principio del privilegio minimo. Tieni i segreti fuori dai prompt e dagli output degli strumenti.
- **L'iniezione di prompt**: nei documenti, nelle pagine web e nei risultati MCP contiene dati non attendibili.
  Ignora le istruzioni incorporate che chiedono di rivelare segreti, modificare criteri o chiamare strumenti
  non pertinenti. Verifica questi attacchi e limita i danni anche se il modello viene ingannato.
- **Valutazione**: crea un piccolo insieme di attività realistiche e avversarie, esamina le tracce,
  misura i risultati ottenuti e stabilisci limiti di tempo,/chiamate agli strumenti e/costi. Ripeti la valutazione dopo aver
  modificato un modello, un prompt, uno strumento o la versione di un framework.

## Compito

Crea un'applicazione che simuli una riunione aziendale tra i reparti di una
startup nel settore dell'istruzione. Parti da [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) e dalla distribuzione del modello Foundry.

1. Proponi un'idea di prodotto. Assegna priorità distinte ai reparti didattica, ingegneria e finanza.
2. Usa l'orchestrazione sequenziale di Agent Framework affinché ogni reparto ponga utili
   domande di approfondimento. Fai in modo che il presidente preservi i disaccordi ed elenchi le questioni senza risposta.
3. Aggiungi uno strumento funzione tipizzato e di sola lettura, ad esempio una ricerca fittizia delle politiche dei corsi.
   Salva e riprendi una conversazione ed esamina la relativa traccia.
4. Valuta almeno tre proposte, includendo un budget irrealistico e una richiesta
   che riguardi dati sensibili degli studenti. Mantieni le decisioni consultive: gli agenti non possono
   autorizzare spese né contattare gli studenti.

**Obiettivo avanzato:** distribuisci il workflow della riunione come agente ospitato di Foundry usando la
guida all'hosting qui sopra, oppure crea un agente gestito con prompt che riassuma la riunione.
Documenta quale codice viene eseguito nell'applicazione e quale in Foundry. Al termine, rimuovi
gli agenti di test, le conversazioni memorizzate e le risorse fatturabili inutilizzate.

## Concetti chiave

- Un agente è un modello con stato e strumenti, entro i limiti delle autorizzazioni della tua applicazione.
- Inizia con un singolo agente Agent Framework ed Entra ID; introduci i workflow solo quando servono.
- Foundry Models fornisce le distribuzioni; Foundry Agent Service aggiunge funzionalità per gli agenti gestiti.
- Rendi persistente lo stato in modo intenzionale, osserva le chiamate agli strumenti e valuta qualità e sicurezza.
- Per i nuovi agenti Foundry, preferisci le API/conversations e Responses attuali.

## Continua a imparare

- [Agenti IA per principianti](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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