# Crearea aplicațiilor de generare a imaginilor

[![Crearea aplicațiilor de generare a imaginilor](../../../translated_images/ro/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM-urile nu se limitează la generarea de text. De asemenea, puteți genera imagini din descrieri textuale. Ca modalitate, imaginile sunt utile în MedTech, arhitectură, turism, dezvoltarea jocurilor, marketing și nu numai. În această lecție analizăm modelele **GPT Image** de astăzi și construim o aplicație de generare a imaginilor.

## Introducere

Generarea imaginilor vă permite să transformați un prompt în limbaj natural într-o imagine. În această lecție lucrăm cu **`gpt-image`** familia de modele de la OpenAI — generația actuală de modele de imagini disponibilă pe **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** și pe platforma OpenAI. Aceste modele înlocuiesc modelele DALL·E mai vechi (DALL·E 2/și 3 sunt modele vechi).

Pe parcursul lecției folosim un startup fictiv, **Edu4All**, care creează instrumente de învățare. Echipa dorește să genereze ilustrații pentru teme și materiale de studiu.

## Obiective de învățare

La sfârșitul acestei lecții, veți putea:

- Să explicați ce este generarea imaginilor și unde este utilă.
- Să înțelegeți familia de modele `gpt-image` și diferențele față de modelele DALL·E vechi.
- Să creați o aplicație de generare a imaginilor în Python (și TypeScript / .NET).
- Să editați imagini și să aplicați măsuri de protecție cu ajutorul metaprompturilor.

## Ce este generarea imaginilor?

Modelele de generare a imaginilor creează imagini dintr-un prompt text. Modelele moderne, precum `gpt-image` sunt construite folosind tehnici de tip transformer + diffusion: modelul învață relația dintre text și imagini în timpul antrenării, apoi, primind un prompt, „elimină” iterativ zgomotul aleatoriu pentru a crea o imagine care corespunde descrierii.

Două familii cunoscute de modele de imagini sunt:

- **`gpt-image` (OpenAI)** — generația actuală, folosită în această lecție. Acceptă generarea de imagini din text și editarea imaginilor (prin inpainting cu o mască).
- **Midjourney** — un model terț popular, cu propriul serviciu și un flux de lucru bazat pe Discord.

> Modelele de imagini mai vechi de la OpenAI — **DALL·E 2** și **DALL·E 3** — sunt modele vechi. DALL·E 3 nu mai este disponibil pentru implementări noi, iar funcții precum `create_variation` au existat doar în DALL·E 2. Folosiți modelele `gpt-image` pentru aplicații noi.

### Ce model `gpt-image` ar trebui să folosesc?

**Revizuirea ciclului de viață, 11 decembrie 2026:** Exemplele în Python și TypeScript folosesc acum **`gpt-image-2.5-flare`**, cu formatele de solicitare pentru generare și editare descrise mai jos. Flare este opțiunea rapidă, de zi cu zi, pentru imagini; folosim calitatea medie, nu setarea maximă, mai costisitoare. Această migrare elimină închiderea directă de către OpenAI `gpt-image-2` dar nu **garantează lipsa deprecierii până la 11 iunie 2027**. Azure și OpenAI direct au calendare diferite.

| Model | Note |
| --- | --- |
| **`gpt-image-2.5-flare`** | Opțiunea folosită în exemplele noi. Calendarul general Azure indică versiunea `2026-09-09`, GA, cu retragere la 9 septembrie 2027; referința API Images indică instantaneul `2026-09-08`. Verificați versiunea și SKU-ul exact al implementării, în loc să considerați aceste date interschimbabile. OpenAI direct folosește instantaneul `gpt-image-2.5-flare-2026-09-08`, fără o închidere anunțată în calendarul verificat; aceasta nu reprezintă o garanție de șase luni. |
| `gpt-image-2` | Opțiunea folosită anterior în exemple. Versiunea Azure `2026-04-21` va fi retrasă la 21 octombrie 2027. OpenAI direct a depreciat-o și o va închide la 10 februarie 2027. |
| `gpt-image-2.5-sunburst` | O altă opțiune Azure GA din calendar. Nu este necesară pentru acest exercițiu; evaluați costul și calitatea înainte de a schimba opțiunea. |
| `gpt-image-1.5` | Retragerea din Azure la 16 iunie 2027 lasă doar cinci zile până la data-limită și nu reprezintă o garanție că nu va fi depreciată. OpenAI direct a închis-o la 1 decembrie 2026. |
| `gpt-image-1-mini` | Azure o retrage la 7 aprilie 2027; OpenAI direct a închis-o la 1 decembrie 2026. Nu este un înlocuitor pentru această perioadă. |
| `gpt-image-1` | Oferta Azure în versiune preliminară a fost retrasă la 28 octombrie 2026. Nu o implementați. |

Azure documentează Flare la punctul final v1 pentru [generare](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) și la punctul final pentru [editare](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Ambele acceptă `1024x1024`, `quality="medium"` și `output_format="png"` și returnează date de imagine în base64. Nu trimiteți parametrul vechi `response_format` . Fișa modelului [OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) confirmă generarea, editarea și inpainting-ul pentru instantaneul OpenAI direct.

Înainte de a aloca resurse, parcurgeți [revizuirea ciclului de viață a furnizorului](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), inclusiv datele de depreciere pentru clienții noi, disponibilitatea regională și costul. Formatele API au fost verificate în documentație și prin teste offline, nu printr-o implementare live de imagini.

**Laboratorul live rămâne blocat pe durata acestei perioade de revizuire.** Nu a fost găsită nicio intrare Flare
în catalogul regional al resursei de test verificate și nu a fost implementat niciun model de imagini. Politica OpenAI direct pentru imagini prevede un preaviz minim de retragere de trei luni,
nu de șase luni. Instrucțiunile de mai jos păstrează exercițiul de generare și
editare pentru o implementare aprobată separat; nici octeții PNG simulați,
nici generarea de text cu Foundry Local nu validează acest laborator de imagini.
—

> **Important:** `gpt-image` Modelele returnează imaginea generată ca **base64** (`b64_json`), nu ca URL. Codul decodează șirul base64 în octeți și îi salvează — nu există un URL al imaginii de descărcat.

## Configurare

Puteți rula exemplele folosind **Azure OpenAI în Microsoft Foundry** (exemplele pentru `aoai-*` Azure) sau **platforma OpenAI** (exemplele pentru `oai-*` OpenAI).

### 1. Creați și implementați un model

Pentru Azure, selectați o implementare `gpt-image-2.5-flare` după ce verificați versiunea, regiunea și ciclul de viață exacte de mai sus. Folosiți ghidul [de creare a unei resurse](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) dacă nu aveți deja o resursă compatibilă. Pentru OpenAI direct, confirmați că aveți acces la `gpt-image-2.5-flare-2026-09-08`. Solicitările de imagini presupun costuri; scriptul OpenAI direct face o solicitare de generare și una de editare.

### 2. Configurați mediul `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Găsiți aceste valori pe pagina **Implementări** a resursei dvs. din [portalul Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Păstrați implementarea imaginii separată de `AZURE_OPENAI_DEPLOYMENT`, pe care alte lecții o folosesc pentru text. Scripturile Azure independente și aplicația TypeScript acceptă în continuare vechea variabilă ca rezervă pentru configurațiile existente exclusiv pentru imagini.

Pentru OpenAI direct, setați `OPENAI_API_KEY`. Scriptul folosește în mod implicit instantaneul Flare cu dată; setați `OPENAI_IMAGE_MODEL` numai dacă alegeți intenționat un alt model de imagini compatibil, verificat în privința ciclului de viață.

### 3. Instalați bibliotecile

Creați un `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Apoi creați și activați un mediu virtual și instalați:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Construiți aplicația

Creați `app.py` cu următorul cod. Acesta generează o imagine și o salvează ca PNG.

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

Rulați-l cu `python app.py`. Veți obține un fișier PNG salvat în `images/`.

> Fiecare apel către `images.generate` produce o imagine diferită pentru același prompt — modelele de imagini nu acceptă un `temperature` parametru (care controlează generarea de text). Pentru a obține varietate, apelați din nou API-ul; pentru a reduce varietatea, formulați promptul mai specific.

## Editarea imaginilor

`gpt-image` modelele pot **edita** o imagine existentă: furnizați imaginea, o **mască** (care marchează zona de modificat), precum și un prompt care descrie modificarea. La fel ca imaginile generate, cele editate sunt returnate în format base64. Masca trebuie să fie un PNG mai mic de 4 MB, să aibă aceleași dimensiuni ca imaginea de intrare și să folosească pixeli transparenți pentru zona de modificat.

Rulați acest exemplu din directorul lecției pentru a folosi imaginea lounge și masca corespunzătoare din `images/`. Folosește același client și aceeași implementare ca exemplul de generare. Folosiți `images.edit`, nu operația DALL-E retrasă `images.create_variation` a fost retrasă.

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
  <img src="../../../translated_images/ro/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ro/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ro/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Stabilirea limitelor cu ajutorul metaprompturilor

După ce puteți genera imagini, aveți nevoie de reguli de protecție pentru ca aplicația să nu producă conținut nesigur sau care nu se potrivește cu brandul. Un **metaprompt** este un text pe care îl adăugați înaintea promptului utilizatorului pentru a limita rezultatul modelului.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# pass `prompt` to client.images.generate(...)
```

Acum, fiecare imagine este generată în limitele stabilite de metaprompt. Combinați acest lucru cu filtrele de conținut integrate în Microsoft Foundry pentru o apărare pe mai multe niveluri.

## Temă — să le oferim elevilor posibilitatea

Elevii Edu4All au nevoie de imagini pentru evaluările lor. Creați o aplicație care generează imagini cu **monumente** (alegerea monumentelor vă aparține) plasate în contexte diferite și creative — de exemplu, un reper celebru la apus, cu un copil privind.

Încercați singuri, apoi comparați cu soluțiile de referință:

- **Python (Azure) soluție:** Comparați-vă rezultatul cu [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) aplicație:** Explorați exemplul complet de generare în [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) aplicație:** Consultați exemplul OpenAI direct în [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) aplicație:** Explorați [proiectul de generare a imaginilor](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) notebook:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) păstrează calea SDK-ului mai vechi. Contractul solicitării Flare și mediul de execuție trebuie încă validate; pentru această migrare, folosiți exemplul Python sau TypeScript v1.

Pentru exerciții ghidate, parcurgeți notebookurile din [folderul Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` pentru Azure sau `oai-assignment.ipynb` pentru OpenAI.

## Felicitări! Continuați să învățați

După ce terminați această lecție, consultați [colecția de învățare despre IA generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a vă aprofunda în continuare cunoștințele despre IA generativă!

Treceți la lecția 10 pentru a continua să învățați.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->