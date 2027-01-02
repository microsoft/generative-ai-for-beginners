# Scegliere e configurare un provider LLM 🔑

Gli **possono** anche essere configurati per funzionare con una o più distribuzioni di Large Language Model (LLM) tramite un provider di servizi supportato, come OpenAI, Azure o Hugging Face. Questi forniscono un _endpoint ospitato_ (API) a cui possiamo accedere a livello programmatico con le credenziali appropriate (chiave API o token). In questo corso parliamo dei seguenti provider:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) con diversi modelli, inclusa la serie GPT principale.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) per i modelli OpenAI, con particolare attenzione alle esigenze aziendali
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) per i modelli di OpenAI, Meta, Mistral, Cohere, Microsoft e altri, con autenticazione tramite Microsoft Entra ID o chiave API della risorsa, se supportata dall'endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) per modelli open source e server di inferenza
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) oppure [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) per l'inferenza sul dispositivo dopo il download iniziale, con verifiche separate del supporto del/runtime del modello

**Per questi esercizi dovrai utilizzare i tuoi account**. Gli esercizi sono facoltativi, quindi puoi configurare uno, tutti o nessuno dei provider, in base ai tuoi interessi. Ecco alcune indicazioni per la registrazione:

| Registrazione | Costo | Chiave API | Playground | Commenti |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Prezzi](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Basato su progetti](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Senza codice, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Disponibili più modelli |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Prezzi](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Guida introduttiva all'SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Guida introduttiva a Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [È necessario richiedere l'accesso in anticipo](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Prezzi](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Configurazione del progetto](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | È richiesto un abbonamento Azure; verifica i costi degli/strumenti per i modelli, l'idoneità alla prova e le quote |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Prezzi](https://huggingface.co/pricing) | [Token di accesso](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat offre un numero limitato di modelli](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Esecuzione sul dispositivo; sono necessari spazio di archiviazione e/hardware | Non richiesto | [CLI locale](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Anteprima; inferenza offline dopo il download, non equivalente all'API cloud |
| | | | | |

Segui le indicazioni riportate di seguito per _configurare_ questo repository per l'uso con provider diversi. Gli esercizi che richiedono un provider specifico avranno nel nome del file uno di questi tag:

- `aoai` - richiede un endpoint e una chiave Azure OpenAI
- `oai` - richiede un endpoint e una chiave OpenAI
- `hf` - richiede un token Hugging Face
- `githubmodels` - prefisso del nome file legacy; questi esempi utilizzano Microsoft Foundry Models. La maggior parte richiede una chiave; anche lo script autonomo della ricetta Python della lezione 06 supporta Entra ID.

Puoi configurare uno, nessuno o tutti i provider. Gli esercizi correlati genereranno semplicemente un errore se mancano le credenziali.

## Verifica del ciclo di vita dei modelli

Prima della distribuzione, verifica che il modello scelto rimanga disponibile per il periodo necessario. **La deprecazione** può impedire ai nuovi utenti di distribuire un modello anche mentre le distribuzioni esistenti continuano a funzionare; il **ritiro** interrompe l'inferenza. Questa verifica è stata eseguita il **11 dicembre 2026** per un periodo di apprendimento che termina il **11 giugno 2027**.

Le scelte riportate di seguito si basano sulle informazioni pubblicate attualmente e non costituiscono una garanzia che i provider non faranno nuovi annunci. Azure e OpenAI diretto seguono calendari diversi. Verifica l'esatta **versione**, del servizio di hosting, la regione e il tipo di distribuzione (il modo in cui Azure ospita e fattura il modello), anziché basarti soltanto sul nome del modello.

| Percorso di esempio | Scelta o limitazione esistente | Esito della verifica |
| --- | --- | --- |
| Azure/Foundry testo, Responses API | `gpt-6-luna`, versione `2026-09-22` | **La finestra del ciclo di vita prevista dalla policy standard è supportata; i controlli dal vivo circoscritti sono stati superati.** Il lancio GA verificato, avvenuto il **22 settembre 2026** insieme alla policy Azure di dodici mesi, determina un **limite di deprecazione derivato dalla policy del 22 settembre 2027**. Separatamente, il ritiro programmato è fissato all' **11 marzo 2028**, ed è confermato dal calendario e dall'API Models. Entrambe le date sono successive alla data limite della verifica; le date del ciclo di vita non convalidano un intero laboratorio. Vedi l'ambito dei controlli preliminari riportato di seguito. |
| Esercizi sulla temperatura, lezioni 04/06 | `gpt-6-luna` tramite Chat Completions | Imposta `reasoning_effort="none"` e usa `max_completion_tokens`. I controlli di campionamento restano parte dell'esercizio; non si tratta di una regola generale per tutti i modelli di ragionamento. |
| Testo OpenAI diretto, Responses API | `gpt-6-luna` | Attivo, senza arresti annunciati nel calendario verificato; questo, da solo, **non certifica sei mesi senza deprecazione**. OpenAI diretto `gpt-5-mini` viene disattivato il **11 dicembre 2026**, a differenza del calendario Azure. |
| Embedding Azure, inclusa la lezione 20 | `text-embedding-3-small`, versione `1` | Attualmente GA; ritiro programmato il **9 febbraio 2028** supporta la finestra di inferenza per gli abbonamenti che effettuano la distribuzione mentre sono idonei. **La disponibilità per i nuovi abbonamenti per tutta la durata del periodo di apprendimento non è stata verificata.** Una data di ritiro posticipata non estende l'accesso ai nuovi clienti. Usa una distribuzione e dimensioni corrispondenti per documenti e query; ricrea ogni vettore e indice archiviato quando cambi modello. |
| Generazione di immagini, lezione 09 | Python/TypeScript: `gpt-image-2.5-flare` tramite l'API Images v1 | **Bloccato per la finestra del ciclo di vita rigorosa; solo migrazione offline.** Il calendario Azure indica la versione `2026-09-09` e il ritiro il **9 settembre 2027**, mentre il riferimento API indica lo snapshot `2026-09-08`; non sono intercambiabili. Nel catalogo regionale della risorsa verificata non è stata trovata alcuna voce Flare. OpenAI diretto indica lo snapshot `gpt-image-2.5-flare-2026-09-08` senza arresto annunciato, ma i modelli di immagini prevedono un preavviso minimo di ritiro di soli tre mesi. Il percorso .NET SDK non è stato convalidato. |
| Addestramento SFT, lezione 18 | L'esercizio `gpt-4.1-mini` esistente | **Bloccato.** La procedura self-service di fine-tuning di OpenAI diretto termina il **15 dicembre 2026**. Azure indica che il ritiro dell'addestramento non avverrà prima del **14 aprile 2027** (per i clienti esistenti) e il ritiro delle distribuzioni fine-tuned il **14 ottobre 2027**; si tratta di garanzie diverse. Un modello di sola inferenza non sostituisce un modello SFT. |
| Generazione Mistral, lezione 20 | Gli esercizi esistenti su Mistral Small/e Large | **Bloccato.** `mistral-small-2503` è deprecato e verrà ritirato il **15 febbraio 2027**. `Mistral-Large-3` è in anteprima, senza una data di ritiro pubblicata. Il sostituto Small suggerito usa il calcolo gestito e non è un sostituto diretto verificato. |
| Inferenza ospitata Meta, lezione 21 | Le offerte esistenti Llama 3.3/e 4 | **Bloccato.** Queste offerte ospitate verranno ritirate il **3 febbraio 2027**. Sostituire Meta con un altro editore modificherebbe l'obiettivo della lezione. |
| Altri esempi del catalogo di modelli ospitati | Famiglia Phi-4; embedding Cohere v3 | **Non sono alternative valide per questo periodo.** Le offerte Phi-4 ospitate verranno ritirate il **17 gennaio 2027**; Le offerte di embedding Cohere v3 verranno ritirate il **15 febbraio 2027**. Queste date non si applicano ai pesi scaricati localmente. |
| Modelli scaricati/tokenizer, lezione 19 e parti locali della 20/21 | Pesi dei modelli e file tokenizer locali | Il ritiro di un'offerta ospitata non **ritira** questi download. Verifica separatamente la licenza, l'hardware e il runtime locale; qui non viene certificata la disponibilità continuativa dei download. |
| Diagnostica Foundry Local, lezione 19 | CLI `0.14.0`, memorizzati nella cache `Phi-4-mini-instruct-generic-cpu:5` | Le richieste di testo tramite CLI e OpenAI SDK hanno restituito risposte non vuote. **Approvazione del supporto per sei mesi ancora bloccata:** La CLI/REST API è in anteprima e la relativa documentazione consente modifiche incompatibili senza preavviso. Si tratta di una prova del percorso testuale odierno, non di una garanzia sul ciclo di vita né di una convalida dell'intera lezione. |

Per confronto, Azure `gpt-5-mini` versione `2025-08-07` è attualmente GA, con
ritiro dell'inferenza programmato per il **13 luglio 2027**. Questa data è successiva alla data limite,
ma non stabilisce quando inizi la deprecazione per i nuovi clienti. OpenAI diretto ha
annunciato la deprecazione di `gpt-5-mini` / `gpt-5-mini-2025-08-07` il **11 giugno 2026**
e indica l'arresto il **11 dicembre 2026**. I due calendari non sono intercambiabili
. I modelli general purpose attivi di OpenAI prevedono un preavviso minimo di ritiro di sei mesi, fatti salvi i casi di eccezione per la
conformità in materia di sicurezza; ciò non costituisce una promessa/che non verrà annunciata alcuna deprecazione.
La verifica iniziale in sola lettura non ha rilevato distribuzioni di modelli. Dopo un'approvazione separata,

7 richieste di testo e 4 richieste di embedding sono state superate
**in controlli dal vivo circoscritti, utilizzando distribuzioni temporanee** Azure
e `gpt-6-luna` per `text-embedding-3-small` Le distribuzioni temporanee sono state eliminate dopo i test. **Un controllo preliminare** è un
test ridotto e limitato nel tempo di comportamenti selezionati, non l'esecuzione completa di una lezione. Entrambe
le distribuzioni temporanee sono state eliminate al termine dei test.

Questi controlli hanno eseguito la ricetta della lezione 06 senza chiave, alcuni helper della lezione 04
e il confronto sugli embedding della lezione 08, oltre a piccole/sonde dell'API delle funzioni di chat.
Non **convalidano** tutti i percorsi di un esempio, interi notebook, esempi TypeScript
o l'intero corso. I controlli dell'helper del notebook hanno utilizzato un client Entra ID
fornito dal runner dei test, non le celle di configurazione basate su chiave. Le configurazioni basate su chiave
restano incompatibili con le risorse in cui le chiavi API sono disabilitate, a meno che non vengano adattate separatamente. Quando condividi
i risultati, mantieni riservati i dati reali dell'account, della risorsa e dell'endpoint.
Usa insieme il

calendario dei ritiri Foundry [la policy del ciclo di vita](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [, e le](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)deprecazioni di OpenAI diretto [. La policy standard di Azure avvia la deprecazione dopo 12 mesi e il ritiro dopo 18 mesi, con eccezioni specifiche per editore. Non calcolare una data esatta di deprecazione a partire dalla stringa della versione del modello e non presumere che una data di ritiro posticipata estenda l'accesso ai nuovi clienti.](https://developers.openai.com/api/docs/deprecations) Per Azure Luna, l'

annuncio ufficiale del lancio GA [stabilisce il](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) 22 settembre 2026 **indipendentemente dalla stringa della versione. Aggiungendo i dodici mesi previsti dalla policy si ottiene il** 22 settembre 2027 **. Questo è un limite derivato dalla policy, non una data di deprecazione specifica del modello pubblicata separatamente. Mantieni distinta la data di ritiro programmata del**. 11 marzo 2028 **, senza ricalcolarla. Gli impegni previsti dalla policy standard sono prove sufficienti per la pianificazione di questa verifica; non eliminano i limiti di capacità regionali né i ritiri eccezionali dovuti alla sicurezza.** Azure definisce un cliente esistente a livello di

abbonamento e versione esatta del modello **: l'abbonamento deve aver distribuito la versione in precedenza. Un nuovo abbonamento nello stesso tenant non eredita l'accesso. Questo è importante per gli embedding: distribuire la versione attualmente idonea consente di continuare a usarla fino al ritiro programmato, ma non stabilisce quando un nuovo abbonamento di un futuro partecipante al corso potrà distribuirla per la prima volta.** Verifica la tua distribuzione

• **Controlla**: e lo SKU di ciascun modello tramite l'API `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` nell'API `deprecationDate` Models [. La mappatura API della](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)policy completa del ciclo di vita [definisce esplicitamente](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) come GA, `GenerallyAvailable` come deprecato ma ancora disponibile per i clienti esistenti, e `Deprecating` come ritirato. Leggi insieme lo stato e le date: `Deprecated` è il limite per il ritiro dell'inferenza, non l'inizio della deprecazione per i nuovi clienti. Confronta i dati con il calendario attuale e distingui le date pubblicate, i limiti derivati dalla policy e le date non ancora definite. `deprecation.inference` Verifica la richiesta
• **Conferma il supporto di Responses per i parametri**: di ragionamento e campionamento [e consulta le](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [indicazioni per la migrazione a GPT-6](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst). I nostri brevi esempi, con un limite di token, disabilitano il ragionamento affinché il budget ridotto produca testo visibile. Non sostituire [con](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)Prova un piccolo esempio `max_tokens` Verifica prompt rappresentativi, chiamate di funzioni, embedding e risultati delle immagini nella tua distribuzione prima di eseguire un'intera lezione. I test della sintassi locale o delle richieste simulate non possono dimostrare la disponibilità del servizio, la qualità delle risposte o i costi. La `max_output_tokens`.
• **scheda del modello GPT-6 Luna**: lo descrive come un'opzione efficiente in termini di costi; verifica i prezzi e le quote effettivi del tuo provider. [Mantieni private le configurazioni](https://developers.openai.com/api/docs/models/gpt-6-luna) Inserisci le chiavi e gli endpoint reali solo nel tuo
• **file ignorato da Git**: . Usa segnaposto nel codice sorgente, negli screenshot e nell'output dei notebook. Ricontrolla le date del ciclo di vita prima di ogni esecuzione del corso e segui gli avvisi dei provider. `.env`Crea il

## file `.env` .

Presumiamo che tu abbia già letto le indicazioni sopra, ti sia registrato presso il provider pertinente e abbia ottenuto le credenziali di autenticazione richieste (API_KEY o il token). Nel caso di Azure OpenAI, presumiamo inoltre che tu abbia una distribuzione valida di Azure OpenAI Service (endpoint) con almeno un modello GPT distribuito per il completamento delle chat.

Il passaggio successivo consiste nel configurare le **variabili d'ambiente locali** come segue:

1. Cerca nella cartella principale un file `.env.copy` che dovrebbe contenere qualcosa di simile a questo:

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

2. Copia quel file in `.env` usando il comando qui sotto. Questo file è _escluso da git_, per proteggere le credenziali.

   ```bash
   cp .env.copy .env
   ```

3. Inserisci i valori (sostituendo i segnaposto sul lato destro di `=`) come descritto nella sezione successiva.

4. (Opzione) Se usi GitHub Codespaces, puoi salvare le variabili d'ambiente come _segreti di Codespaces_ associati a questo repository. In tal caso, non dovrai configurare un file .env locale. **Tieni però presente che questa opzione funziona solo se usi GitHub Codespaces.** Se invece usi Docker Desktop, dovrai comunque configurare il file .env.

## Compila il `.env` file

Diamo una rapida occhiata ai nomi delle variabili per capire a cosa corrispondono:

| Variabile  | Descrizione  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | È il token di accesso utente che hai configurato nel tuo profilo |
| OPENAI_API_KEY | È la chiave di autorizzazione per usare il servizio con endpoint OpenAI non Azure |
| OPENAI_IMAGE_MODEL | Override facoltativo dell'immagine di anteprima per lo script OpenAI diretto; esamina il relativo ciclo di vita separatamente da Azure |
| AZURE_OPENAI_API_KEY | È la chiave di autorizzazione per usare il servizio |
| AZURE_OPENAI_ENDPOINT | È l'endpoint distribuito per una risorsa Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | È la distribuzione del modello di _generazione del testo_ endpoint |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | È la distribuzione del modello di _embedding di testo_ endpoint |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | È il nome separato della distribuzione per la _generazione di immagini_ usato dalla lezione 09 |
| AZURE_INFERENCE_ENDPOINT | È l'endpoint di base della tua risorsa Microsoft Foundry (ad es. `https://<resource-name>.services.ai.azure.com`), usato per Microsoft Foundry Models. Gli esempi aggiungono `/openai/v1/` ad esso |
| AZURE_INFERENCE_CREDENTIAL | Chiave API della risorsa per gli esempi Microsoft Foundry basati su chiave, solo dove consentito |
| AZURE_INFERENCE_AUTH | Solo l'esempio Python autonomo della lezione 06 legge questo parametro facoltativo: `key` (predefinito) oppure `entra`. Non modifica gli altri notebook o le altre app. |
| AZURE_INFERENCE_CHAT_MODEL | Nome della distribuzione per gli esercizi sulla temperatura e per lo script autonomo della lezione 06, che usa `gpt-6-luna` con il ragionamento disattivato |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Nome della distribuzione per gli embedding della lezione 20; usa lo stesso modello per i documenti e le query |
| | |

Nota: le variabili di distribuzione Azure OpenAI tengono separati i modelli di testo, embedding e immagini. Quando le imposti, segui le indicazioni sul modello e sul ciclo di vita specifiche di ciascuna; una distribuzione di testo non può generare immagini.

## Configurare Azure OpenAI: dal portale

> **Nota:** Azure OpenAI Service fa ora parte di [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Le risorse e le distribuzioni sono ancora visibili nel portale di Azure, ma la gestione quotidiana dei modelli (distribuzioni, playground e monitoraggio) avviene ora nel portale Foundry anziché nel vecchio "Azure OpenAI Studio" autonomo.

I valori dell'endpoint e della chiave di Azure OpenAI si trovano nel [portale di Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) quindi iniziamo da lì.

1. Vai al [portale di Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Fai clic sull'opzione **Chiavi ed endpoint** nella barra laterale (del menu a sinistra).
1. Fai clic su **Mostra chiavi** : dovresti vedere quanto segue: KEY 1, KEY 2 ed Endpoint.
1. Usa il valore KEY 1 per AZURE_OPENAI_API_KEY
1. Usa il valore Endpoint per AZURE_OPENAI_ENDPOINT

Ora ci servono gli endpoint per i modelli specifici che abbiamo distribuito.

1. Fai clic sull'opzione **Distribuzioni di modelli** nella barra laterale (del menu a sinistra) della risorsa Azure OpenAI.
1. Nella pagina di destinazione, fai clic su **Vai al portale Microsoft Foundry** (oppure **Gestisci distribuzioni**, a seconda del tipo di risorsa)

Verrai portato al portale Microsoft Foundry, dove troveremo gli altri valori descritti qui sotto.

## Configurare Azure OpenAI: dal portale Microsoft Foundry

1. Vai al [portale Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **dalla tua risorsa** come descritto sopra.
1. Fai clic sulla scheda **Distribuzioni** nella barra (laterale a sinistra) per visualizzare i modelli attualmente distribuiti.
1. Se il modello desiderato non è distribuito, usa **Distribuisci modello** per distribuirlo dal [catalogo dei modelli](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Ti servirà un modello di _generazione del testo_ : usa **gpt-6-luna**, versione **2026-09-22**, dopo aver completato i controlli del ciclo di vita descritti sopra.
1. Ti servirà un modello di _embedding di testo_ : consigliamo **text-embedding-3-small**

Ora aggiorna le variabili d'ambiente in modo che riportino il _nome della distribuzione_ usato. In genere coincide con il nome del modello, a meno che non l'abbia modificato esplicitamente. Ad esempio, potresti avere:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Non dimenticare di salvare il file .env al termine**. Ora puoi chiudere il file e tornare alle istruzioni per eseguire il notebook.

## Configurare OpenAI: dal profilo

La tua chiave API OpenAI si trova nel tuo [account OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Se non ne hai uno, puoi creare un account e generare una chiave API. Una volta ottenuta, puoi usarla per compilare la `OPENAI_API_KEY` variabile nel `.env` file.

## Configurare Hugging Face: dal profilo

Il tuo token Hugging Face si trova nel profilo, nella sezione [Token di accesso](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Non pubblicarli né condividerli. Crea invece un nuovo token per questo progetto e copialo nel `.env` file, nella `HUGGING_FACE_API_KEY` variabile. _Nota:_ Tecnicamente non è una chiave API, ma viene usato per l'autenticazione; per coerenza manteniamo questa convenzione di denominazione.

## Configurare Microsoft Foundry Models: dal portale

> **Nota:** Microsoft Foundry Models offre un catalogo di modelli multi-provider. L'uso non è necessariamente gratuito: controlla la fatturazione dell'abbonamento, i prezzi dei modelli e le quote. Gli esempi esistenti del corso usano l'SDK OpenAI standard tramite l'endpoint di una risorsa `/openai/v1/` .

1. Vai a [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) e crea (oppure apri) un progetto Foundry.
1. Esplora il [catalogo dei modelli](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) e distribuisci `gpt-6-luna` la versione `2026-09-22` in un'area e con un tipo di distribuzione supportati.
1. Copia **l'URL di base della risorsa** per `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, senza `/models` oppure `/api/projects/...`.
1. Per un esempio basato su chiave, ottieni la chiave della risorsa solo se la tua organizzazione consente l'autenticazione locale/con chiave e imposta `AZURE_INFERENCE_CREDENTIAL`. Se le chiavi sono disabilitate, usa l'esempio senza chiave qui sotto anziché modificare le impostazioni di sicurezza della risorsa. Gli esempi aggiungono `/openai/v1/`; ogni modello richiede comunque una propria distribuzione e una verifica di compatibilità.

### Lezione 06: generazione di testo senza chiave

L'esempio [autonomo della ricetta](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
supporta **Microsoft Entra ID**, che usa la tua identità con cui hai effettuato l'accesso anziché una
chiave del modello memorizzata. In questo modo l'esercizio sulla ricetta funziona anche su una risorsa in cui le chiavi
sono disabilitate. Gli altri `githubmodels-*` esempi richiedono comunque le chiavi documentate;
questo parametro non li migra automaticamente.

Usa un'identità autorizzata a richiamare il modello, ad esempio **Cognitive Services
OpenAI User** nell'ambito appropriato della risorsa, e segui
[l'esempio di richiesta senza chiave](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Accedi con `az login` se necessario e seleziona la tua sottoscrizione. Un amministratore
deve gestire eventuali autorizzazioni mancanti; questo esempio non crea ruoli, risorse o
distribuzioni.

Nel file del repository escluso da Git `.env`, imposta:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Il primo valore seleziona il metodo di autenticazione. Il secondo è l'indirizzo della risorsa, non
l'indirizzo del progetto. Il terzo è il nome di una **distribuzione esistente**, che può differire
dal nome del modello nel catalogo. `AZURE_INFERENCE_CREDENTIAL` viene ignorato in modalità Entra.

Crea l'ambiente Python separato della lezione 06 descritto nella guida
alla configurazione locale, poi esegui questi comandi dalla cartella principale del repository:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

L'esempio usa `AzureCliCredential` e un provider di token rinnovabile per l'ambito
`https://cognitiveservices.azure.com/.default` . Effettua una richiesta Responses a pagamento, con un limite massimo di output. Mantieni l'impostazione predefinita basata su chiave se
usi una configurazione esistente con chiave autorizzata. Le scelte di autenticazione non valide generano un errore esplicito
anziché ricorrere a un'altra identità.
Lezione 17: configurazione di agenti senza chiave

### Lezione 17

[usa l'endpoint del](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) progetto **e non l'URL di base della risorsa indicato sopra. Richiede Python 3.12+
o l'SDK .NET 8**, , una distribuzione del modello e un'identità Entra con il ruolo (Foundry User
precedentemente)Azure AI User **nell'ambito appropriato. La creazione di risorse e distribuzioni** richiede autorizzazioni aggiuntive.
(Segui la **guida rapida alle risorse Foundry**) Esegui
, seleziona la tua sottoscrizione, quindi copia l'endpoint della lezione 17/in
nella directory della lezione: [Installa i requisiti bloccati della lezione invece di aggiungere Agent Framework all'ambiente](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

generale del corso. Gli esempi usano `az login`in Python e
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) in .NET. Per le applicazioni distribuite, configura esplicitamente un'identità `.env` gestita. Non servono chiavi API del modello né credenziali GitHub.

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Offline
Provider locali `AzureCliCredential` L'inferenza sul dispositivo significa che il modello elabora il prompt sul tuo computer anziché inviarlo a una risorsa cloud. Può essere utile per esplorare modelli linguistici di piccole dimensioni, ma installare un runtime locale non rende compatibile con esso ogni
`DefaultAzureCredential` attività del corso.
Inizia con la

## diagnostica di testo della lezione 19 / sul tuo computer. Foundry Local richiede l'accesso a Internet per scaricare inizialmente i modelli e i provider di esecuzione. La sua

CLI
e l'
API REST
sono ancora in anteprima; non è stato stabilito un periodo di supporto di sei mesi.

Obiettivo del corso [Stato di Foundry Local in questa revisione](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
Generazione di testo di base e un prompt semplice
La diagnostica di testo Phi memorizzata nella cache è stata superata tramite CLI e OpenAI Chat Completions; solo percorso facoltativo in anteprima. [Confronti della temperatura nelle lezioni 04](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
Una singola risposta locale non è un esercizio di confronto né una convalida della qualità del modello. Il percorso di campionamento cloud GPT-6 resta separato. [Embedding e RAG nelle lezioni 07](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
Non convalidati localmente. Verifica un modello di embedding effettivo e rigenera tutti i vettori memorizzati; il supporto alla generazione di testo non è sufficiente.

| Generazione di immagini | editing nella lezione 09 |
| --- | --- |
| Non è stato convalidato alcun laboratorio locale equivalente per la generazione di immagini. L'input di immagini su un modello con visione non equivale alla generazione di immagini. | Strumenti funzione e agenti ospitati nelle lezioni 11 |
| Non convalidati localmente. Un flag del catalogo/06 | non dimostra che le chiamate agli strumenti funzionino. In questa revisione, |
| aveva quel flag, ma Foundry Local ha restituito un errore del server quando la richiesta includeva uno strumento funzione. Non è stato superato alcun test di ciclo locale degli strumenti, servizio ospitato o gestione dello stato./08/15/20 | SFT nella lezione 18 |
| Non fornita dalla diagnostica di testo locale; non sostituire l'addestramento con l'inferenza./Generazione Mistral nella lezione 20 | La variante |
| scaricata/17 | di circa 7 GB `supportsToolCalling` ha risposto a un breve prompt e a una traduzione in spagnolo. La richiesta con strumenti funzione non è riuscita. Queste verifiche non certificano il confronto Large `mistral-nemo-12b-instruct-generic-cpu:1` Small né l'esercizio RAG. |
| Strumenti Meta | visione nella lezione 21 |
| Nessuna voce Meta | Llama è stata restituita dal catalogo locale verificato. Non si dichiara alcuna alternativa Foundry Local. `mistral-nemo-12b-instruct-generic-cpu:1` Ollama (è un runtime locale distinto) descritto nella lezione 19. Il supporto dei modelli e il ciclo di vita richiedono verifiche specifiche/; non è un'alternativa automaticamente approvata per i laboratori Foundry bloccati. |
| Verifica che la generazione di testo di base e un prompt semplice funzionino nel runtime locale./Lezione 19 | Controlla la documentazione del runtime e i requisiti del modello prima dell'uso./La compatibilità varia a seconda del modello e dell'hardware. |

[Nessuna sostituzione automatica per i servizi cloud.](https://ollama.com/?WT.mc_id=academic-105485-koreyst) Indicazioni
Per ogni attività, verifica separatamente funzionalità, costi e supporto.
Non considerare approvato un percorso locale solo perché il runtime è installato.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->