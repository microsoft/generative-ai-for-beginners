# Creazione di Applicazioni per la Generazione di Immagini

[![Creazione di Applicazioni per la Generazione di Immagini](../../../translated_images/it/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

Gli LLM non servono solo per la generazione di testo. Puoi anche generare immagini da descrizioni testuali. Le immagini come modalità sono utili in MedTech, architettura, turismo, sviluppo di giochi, marketing e altro ancora. In questa lezione esaminiamo i modelli **GPT Image** odierni e costruiamo un'app di generazione di immagini.

## Introduzione

La generazione di immagini ti permette di trasformare un prompt in linguaggio naturale in un'immagine. In questa lezione lavoriamo con la famiglia di modelli **`gpt-image`** di OpenAI - la generazione attuale di modelli di immagini disponibili su **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** e sulla piattaforma OpenAI. Questi modelli sostituiscono i vecchi modelli DALL·E (DALL·E 2/3 sono legacy).

Durante tutta la lezione usiamo una startup fittizia, **Edu4All**, che sviluppa strumenti di apprendimento. Il team vuole generare illustrazioni per compiti e materiali di studio.

## Obiettivi di apprendimento

Al termine di questa lezione sarai in grado di:

- Spiegare cos'è la generazione di immagini e dove è utile.
- Comprendere la famiglia di modelli `gpt-image` e come differisce dai modelli legacy DALL·E.
- Creare un'app per la generazione di immagini in Python (e TypeScript / .NET).
- Modificare immagini e applicare barriere di sicurezza con metaprompt.

## Cos'è la generazione di immagini?

I modelli di generazione di immagini creano immagini da un prompt testuale. I modelli moderni come `gpt-image` sono costruiti su tecniche di trasformatori + diffusione: il modello apprende la relazione tra testo e immagini durante l'addestramento, poi, dato un prompt, "denoising" iterativamente un rumore casuale in un'immagine che corrisponde alla descrizione.

Due famiglie ben conosciute di modelli di immagini sono:

- **`gpt-image` (OpenAI)** - la generazione attuale, utilizzata in questa lezione. Supporta la generazione da testo a immagine e la modifica dell'immagine (inpainting con maschera).
- **Midjourney** - un modello di terze parti popolare con servizio proprio e flusso di lavoro basato su Discord.

> I vecchi modelli di immagini OpenAI - **DALL·E 2** e **DALL·E 3** - sono legacy. DALL·E 3 non è più disponibile per nuove distribuzioni e funzionalità come `create_variation` esistevano solo in DALL·E 2. Usa i modelli `gpt-image` per nuove applicazioni.

### Quale modello `gpt-image` dovrei usare?

**Revisione del ciclo di vita, 11 dicembre 2026:** Gli esempi Python e TypeScript ora usano **`gpt-image-2.5-flare`**, con i formati di richiesta per la generazione e la modifica descritti di seguito. Flare è l'opzione rapida per l'uso quotidiano delle immagini; usiamo una qualità media anziché l'impostazione massima, più costosa. Questa migrazione elimina la dismissione diretta di OpenAI `gpt-image-2` , ma non garantisce **l'assenza di deprecazioni fino all'11 giugno 2027**. Azure e OpenAI diretto seguono calendari diversi.

| Modello | Note |
| --- | --- |
| **`gpt-image-2.5-flare`** | Nuova scelta di esempio. La pianificazione generale di Azure indica la versione `2026-09-09`, GA, con ritiro il 9 settembre 2027; il riferimento dell'API Images indica lo snapshot `2026-09-08`. Controlla la versione di distribuzione e lo SKU esatti, invece di considerare intercambiabili queste date. OpenAI diretto usa lo snapshot `gpt-image-2.5-flare-2026-09-08`, senza alcuna chiusura annunciata nella pianificazione consultata; questo non costituisce una garanzia di sei mesi. |
| `gpt-image-2` | Scelta di esempio precedente. La versione Azure `2026-04-21` va in pensione il 21 ottobre 2027. OpenAI diretto l'ha dichiarata obsoleta e la dismetterà il 10 febbraio 2027. |
| `gpt-image-2.5-sunburst` | Un'altra opzione Azure GA nella pianificazione. Non è necessaria per questo esercizio; valuta costi e qualità prima di passare a questa opzione. |
| `gpt-image-1.5` | Il ritiro da parte di Azure il 16 giugno 2027 lascia solo cinque giorni oltre la data limite, e non garantisce che non venga dichiarata obsoleta. OpenAI diretto l'ha dismessa il 1º dicembre 2026. |
| `gpt-image-1-mini` | Azure la ritira il 7 aprile 2027; OpenAI diretto l'ha dismessa il 1º dicembre 2026. Non è un sostituto adatto per questo intervallo. |
| `gpt-image-1` | L'offerta Azure in anteprima è stata ritirata il 28 ottobre 2026. Non distribuirla. |

Azure documenta Flare sull'endpoint v1 [di generazione](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) e [di modifica](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Entrambi accettano `1024x1024`, `quality="medium"` e `output_format="png"` e restituiscono dati immagine in base64. Non inviare il parametro legacy `response_format` parametro. La [scheda del modello OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) conferma la generazione, la modifica e l'inpainting per lo snapshot OpenAI diretto.

Prima del provisioning, completa la [revisione del ciclo di vita del provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), incluse le date di deprecazione per i nuovi clienti, la disponibilità regionale e i costi. I formati API sono stati verificati sulla base della documentazione e di test offline, non tramite un deployment live di immagini.

**Il laboratorio live rimane bloccato per questa finestra di revisione.** Non è stata
restituita alcuna voce Flare nel catalogo regionale della risorsa di test verificata e non è stato
distribuito alcun modello di immagini. La policy sulle immagini di OpenAI Direct prevede un preavviso minimo di tre mesi per il ritiro,
non di sei mesi. Le istruzioni seguenti mantengono l'esercizio di generazione e
modifica per una distribuzione approvata separatamente; né i byte di un PNG simulato
né la generazione di testo con Foundry Local verificano questo laboratorio di immagini.

> **Importante:** i modelli `gpt-image` restituiscono l'immagine generata in **base64** (`b64_json`), non come URL. Il tuo codice decodifica la stringa base64 in byte e la salva - non c'è un URL dell'immagine da scaricare.

## Impostazione

Puoi eseguire gli esempi contro **Azure OpenAI in Microsoft Foundry** (gli esempi `aoai-*`) o la **piattaforma OpenAI** (gli esempi `oai-*`).

### 1. Crea e distribuisci un modello

Per Azure, seleziona un `gpt-image-2.5-flare` deployment dopo aver verificato la versione esatta, l'area geografica e il ciclo di vita riportati sopra. Usa la [guida alla creazione di una risorsa](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) se non disponi già di una risorsa compatibile. Per OpenAI diretto, verifica di avere accesso a `gpt-image-2.5-flare-2026-09-08`. Le richieste di immagini comportano dei costi; lo script OpenAI diretto effettua una richiesta di generazione e una richiesta di modifica.

### 2. Configura il tuo `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Trova questi valori nella pagina **Distribuzioni** della risorsa nel [portale Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Mantieni la distribuzione dell'immagine separata da `AZURE_OPENAI_DEPLOYMENT`, che le altre lezioni usano per il testo. Gli script Azure autonomi e l'app TypeScript accettano ancora la vecchia variabile come fallback per le configurazioni esistenti che utilizzano solo immagini.

Per usare direttamente OpenAI, imposta `OPENAI_API_KEY`. Per impostazione predefinita, lo script utilizza lo snapshot Flare datato; imposta `OPENAI_IMAGE_MODEL` solo quando scegli intenzionalmente un altro modello di immagini compatibile e sottoposto a revisione del ciclo di vita.

### 3. Installa le librerie

Crea un `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Poi crea e attiva un ambiente virtuale e installa:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Costruisci l'app

Crea `app.py` con il codice seguente. Genera un'immagine e la salva in PNG.

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

Eseguila con `python app.py`. Otterrai un PNG salvato in `images/`.

> Ogni chiamata a `images.generate` produce un'immagine diversa per lo stesso prompt - i modelli di immagini non hanno un parametro `temperature` (è un controllo per la generazione di testo). Per variazioni, ripeti la chiamata API; per meno variazioni, rendi il prompt più specifico.

## Modifica immagini

`gpt-image` i modelli possono **modificare** un'immagine esistente: fornisci l'immagine, un'eventuale **maschera** (che indica l'area da modificare), e un prompt che descrive la modifica. Come per la generazione, le modifiche vengono restituite in base64. Una maschera deve essere un PNG di dimensioni inferiori a 4 MB, avere le stesse dimensioni dell'immagine di input e usare pixel trasparenti per l'area da modificare.

Esegui questo esempio dalla directory della lezione per usare l'immagine della lounge e la maschera corrispondente in `images/`. Usa lo stesso client e deployment dell'esempio di generazione. Usa `images.edit`, non l'ormai ritirata funzionalità DALL-E `images.create_variation` operazione.

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/it/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/it/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/it/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Impostare limiti con metaprompt

Una volta che puoi generare immagini, hai bisogno di barriere per impedire che la tua app produca contenuti non sicuri o fuori brand. Un **metaprompt** è un testo che anteponi al prompt dell'utente per limitare l'output del modello.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# passa `prompt` a client.images.generate(...)
```

Ogni immagine viene ora generata entro i limiti stabiliti dal metaprompt. Combina questo con i filtri dei contenuti integrati in Microsoft Foundry per una difesa profonda.

## Compito - abilitiamo gli studenti

Gli studenti di Edu4All hanno bisogno di immagini per le loro valutazioni. Costruisci un'app che generi immagini di **monumenti** (quali monumenti dipende da te) inseriti in contesti diversi e creativi - per esempio, un famoso punto di riferimento al tramonto con un bambino che osserva.

Provalo tu stesso, poi confronta con le soluzioni di riferimento:

- **Python (Azure) soluzione:** Confronta il tuo lavoro con [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) app:** Esplora l'esempio completo di generazione in [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) app:** Consulta l'esempio diretto di OpenAI in [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) app:** Esplora [il progetto di generazione di immagini](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) notebook:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) mantiene il percorso SDK precedente. Il contratto di richiesta Flare e il runtime devono ancora essere convalidati; per questa migrazione, usa l'esempio v1 per Python o TypeScript.

Per esercitarti con una guida, segui i notebook nella [cartella Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` per Azure o `oai-assignment.ipynb` per OpenAI.

## Ottimo lavoro! Continua ad apprendere

Dopo aver completato questa lezione, dai un'occhiata alla nostra [collezione di apprendimento sul Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) per migliorare sempre di più le tue conoscenze di Generative AI!

Vai alla lezione 10 per continuare a imparare.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->