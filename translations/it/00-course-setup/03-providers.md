# Scelta e configurazione di un provider LLM 🔑

Gli **esercizi** possono anche essere configurati per funzionare con una o più distribuzioni di modelli linguistici di grandi dimensioni (LLM) tramite un provider di servizi supportato, come OpenAI, Azure o Hugging Face. Questi forniscono un _endpoint ospitato_ (API) a cui possiamo accedere a livello di programmazione con le credenziali appropriate (chiave API o token). In questo corso parleremo di questi provider:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) con diversi modelli, inclusa la serie GPT principale.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) per i modelli OpenAI, con particolare attenzione alla preparazione per l'uso aziendale
 - [Modelli Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) per i modelli di OpenAI, Meta, Mistral, Cohere, Microsoft e altri, con autenticazione tramite Microsoft Entra ID o chiave API della risorsa, a seconda di quanto supportato dall'endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) per modelli open source e server di inferenza
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) o [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) se preferisci eseguire i modelli completamente offline sul tuo dispositivo, senza bisogno di un abbonamento cloud

**Per questi esercizi dovrai utilizzare i tuoi account**. Gli esercizi sono facoltativi, quindi puoi scegliere di configurare uno, tutti o nessuno dei provider, in base ai tuoi interessi. Ecco alcune indicazioni per la registrazione:

| Registrazione | Costo | Chiave API | Ambiente di prova | Commenti |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Prezzi](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Basata su progetto](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Senza codice, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Disponibili più modelli |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Prezzi](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Guida rapida SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Guida rapida di Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [È necessario richiedere l'accesso in anticipo](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Prezzi](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Configurazione del progetto](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Ambiente di prova Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | È necessario un abbonamento Azure; verifica i costi dei modelli e degli strumenti, l'idoneità alla prova e le quote |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Prezzi](https://huggingface.co/pricing) | [Token di accesso](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat offre un numero limitato di modelli](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Gratis (funziona sul tuo dispositivo) | Non necessario | [CLI/SDK locale](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Completamente offline, endpoint compatibile con OpenAI |
| | | | | |

Segui le istruzioni riportate di seguito per _configurare_ questo repository affinché funzioni con provider diversi. Gli esercizi che richiedono un provider specifico avranno uno di questi tag nel nome del file:

- `aoai` - richiede endpoint e chiave Azure OpenAI
- `oai` - richiede endpoint e chiave OpenAI
- `hf` - richiede un token Hugging Face
- `githubmodels` - prefisso del nome file precedente; questi esempi migrati richiedono un endpoint e una chiave Microsoft Foundry Models

Puoi configurare uno, nessuno o tutti i provider. Gli esercizi correlati genereranno semplicemente un errore se mancano le credenziali.

## Creare il file `.env`

Supponiamo che tu abbia già letto le indicazioni riportate sopra, ti sia registrato presso il provider pertinente e abbia ottenuto le credenziali di autenticazione necessarie (API_KEY o token). Nel caso di Azure OpenAI, supponiamo inoltre che tu disponga di una distribuzione valida di Azure OpenAI Service (endpoint) con almeno un modello GPT distribuito per il completamento delle chat.

Il passaggio successivo consiste nel configurare le **variabili d'ambiente locali** come segue:

1. Cerca nella cartella principale un file `.env.copy` che dovrebbe contenere quanto segue:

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

2. Copia il file in `.env` usando il comando seguente. Questo file è _inserito in gitignore_, così da mantenere al sicuro i segreti.

   ```bash
   cp .env.copy .env
   ```

3. Inserisci i valori (sostituisci i segnaposto sul lato destro di `=`) come descritto nella sezione successiva.

4. (Facoltativo) Se usi GitHub Codespaces, puoi salvare le variabili d'ambiente come _segreti di Codespaces_ associati a questo repository. In tal caso, non dovrai configurare un file .env locale. **Tieni però presente che questa opzione funziona solo se usi GitHub Codespaces.** Dovrai comunque configurare il file .env se invece usi Docker Desktop.

## Compilare il file `.env`

Diamo una rapida occhiata ai nomi delle variabili per capire a cosa si riferiscono:

| Variabile  | Descrizione  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | È il token di accesso utente che hai configurato nel tuo profilo |
| OPENAI_API_KEY | È la chiave di autorizzazione per usare il servizio con endpoint OpenAI non Azure |
| AZURE_OPENAI_API_KEY | È la chiave di autorizzazione per usare il servizio |
| AZURE_OPENAI_ENDPOINT | È l'endpoint distribuito per una risorsa Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | È l'endpoint di distribuzione del modello di _generazione del testo_ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | È l'endpoint di distribuzione del modello di _embedding del testo_ |
| AZURE_INFERENCE_ENDPOINT | È l'endpoint di base della tua risorsa Microsoft Foundry (ad es. `https://<resource-name>.services.ai.azure.com`), usato per Microsoft Foundry Models. Gli esempi vi aggiungono `/openai/v1/` |
| AZURE_INFERENCE_CREDENTIAL | È la chiave API del tuo progetto Microsoft Foundry |
| | |

Nota: le ultime due variabili Azure OpenAI rappresentano rispettivamente un modello predefinito per il completamento delle chat (generazione del testo) e per la ricerca vettoriale (embedding). Le istruzioni per impostarle saranno indicate negli esercizi pertinenti.

## Configurare Azure OpenAI: dal portale

> **Nota:** Azure OpenAI Service fa ora parte di [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Le risorse e le distribuzioni sono ancora visibili nel portale Azure, ma la gestione quotidiana dei modelli (distribuzioni, ambiente di prova, monitoraggio) avviene ora nel portale Foundry anziché nel vecchio "Azure OpenAI Studio" autonomo.

I valori dell'endpoint e della chiave di Azure OpenAI si trovano nel [portale Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), quindi iniziamo da lì.

1. Vai al [portale Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Fai clic sull'opzione **Chiavi ed endpoint** nella barra laterale (menu a sinistra).
1. Fai clic su **Mostra chiavi**: dovresti vedere quanto segue: CHIAVE 1, CHIAVE 2 ed Endpoint.
1. Usa il valore CHIAVE 1 per AZURE_OPENAI_API_KEY
1. Usa il valore Endpoint per AZURE_OPENAI_ENDPOINT

Ora ci servono gli endpoint per i modelli specifici che abbiamo distribuito.

1. Fai clic sull'opzione **Distribuzioni di modelli** nella barra laterale (menu a sinistra) della risorsa Azure OpenAI.
1. Nella pagina di destinazione, fai clic su **Vai al portale Microsoft Foundry** (oppure **Gestisci distribuzioni**, a seconda del tipo di risorsa)

Verrai reindirizzato al portale Microsoft Foundry, dove troveremo gli altri valori descritti di seguito.

## Configurare Azure OpenAI: dal portale Microsoft Foundry

1. Accedi al [portale Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **dalla tua risorsa**, come descritto sopra.
1. Fai clic sulla scheda **Distribuzioni** (barra laterale a sinistra) per visualizzare i modelli attualmente distribuiti.
1. Se il modello desiderato non è distribuito, usa **Distribuisci modello** per distribuirlo dal [catalogo dei modelli](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Ti servirà un modello di _generazione del testo_: consigliamo **gpt-5-mini**
1. Ti servirà un modello di _embedding del testo_: consigliamo **text-embedding-3-small**

Ora aggiorna le variabili d'ambiente in modo che riflettano il _Nome distribuzione_ utilizzato. In genere corrisponde al nome del modello, a meno che tu non l'abbia modificato esplicitamente. Ad esempio, potresti avere:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Non dimenticare di salvare il file .env al termine**. Ora puoi chiudere il file e tornare alle istruzioni per eseguire il notebook.

## Configurare OpenAI: dal profilo

Puoi trovare la tua chiave API OpenAI nel tuo [account OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Se non ne hai una, puoi registrarti e creare una chiave API. Una volta ottenuta la chiave, puoi usarla per compilare la variabile `OPENAI_API_KEY` nel file `.env`.

## Configurare Hugging Face: dal profilo

Puoi trovare il tuo token Hugging Face nel profilo, alla voce [Token di accesso](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Non pubblicare né condividere questi token. Crea invece un nuovo token da usare per questo progetto e copialo nel file `.env`, nella variabile `HUGGING_FACE_API_KEY`. _Nota:_ tecnicamente non si tratta di una chiave API, ma viene usato per l'autenticazione; per coerenza manteniamo questa convenzione di denominazione.

## Configurare Microsoft Foundry Models: dal portale

> **Nota:** Microsoft Foundry Models offre un catalogo di modelli multi-provider. L'uso non è necessariamente gratuito: verifica la fatturazione dell'abbonamento, i prezzi dei modelli e le quote. Gli esempi esistenti del corso usano l'SDK OpenAI standard tramite l'endpoint `/openai/v1/` di una risorsa.

1. Vai a [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) e crea (o apri) un progetto Foundry.
1. Esplora il [catalogo dei modelli](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) e distribuisci un modello, ad esempio `gpt-5-mini`.
1. Nella pagina **Panoramica** del progetto, copia l'**endpoint** e la **chiave API**.
1. Usa il valore della chiave per `AZURE_INFERENCE_CREDENTIAL` e l'URL di base della risorsa per `AZURE_INFERENCE_ENDPOINT` nel file `.env`: solo `https://<resource-name>.services.ai.azure.com`, senza suffissi `/models` o `/api/projects/...`. Gli esempi vi aggiungono `/openai/v1/` e usano l'SDK `openai`, quindi lo stesso endpoint funziona con i modelli OpenAI (ad es. `gpt-5-mini`) e con altri modelli del catalogo (ad es. `Llama-3.3-70B-Instruct`).

### Lezione 17: configurazione di un agente senza chiavi

[La lezione 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) usa l'**endpoint del
progetto**, non l'URL di base della risorsa indicato sopra. Richiede Python 3.11+ (o l'SDK
.NET 8), una distribuzione del modello e un'identità Entra con il ruolo **Utente
Foundry** (in precedenza **Utente di Azure AI**) assegnato all'ambito
appropriato. La creazione di risorse e distribuzioni richiede autorizzazioni aggiuntive.
Segui la [guida rapida alle risorse Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Esegui `az login`, seleziona la tua sottoscrizione, quindi copia il file
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) della Lezione 17 in `.env` nella directory di quella lezione:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Installa i requisiti specifici della lezione, fissati a versioni specifiche, invece di aggiungere Agent Framework all'ambiente
dell'intero corso. Gli esempi usano `AzureCliCredential` in Python e
`DefaultAzureCredential` in .NET. Per le applicazioni distribuite, configura esplicitamente un'identità
gestita. Non servono chiavi API del modello né credenziali GitHub.

## Provider offline/locali

Se preferisci non usare affatto un abbonamento cloud, puoi eseguire modelli aperti compatibili direttamente sul tuo dispositivo:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - il runtime Microsoft eseguito sul dispositivo. Seleziona automaticamente il provider di esecuzione migliore (NPU, GPU o CPU) ed espone un endpoint compatibile con OpenAI, consentendoti di riutilizzare gran parte del codice di esempio di questo corso con modifiche minime. Consulta la [documentazione di Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) per iniziare oppure installalo con `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - una popolare alternativa per eseguire localmente modelli aperti come Llama, Phi, Mistral e Gemma.

Consulta [Lezione 19: Creare con gli SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) per esempi pratici che utilizzano entrambe le opzioni.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->