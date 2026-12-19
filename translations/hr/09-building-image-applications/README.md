# Izrada aplikacija za generiranje slika

[![Izrada aplikacija za generiranje slika](../../../translated_images/hr/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM-ovi ne služe samo za generiranje teksta. Možete generirati i slike na temelju tekstualnih opisa. Slike kao modalitet korisne su u medicinskoj tehnologiji, arhitekturi, turizmu, razvoju igara, marketingu i drugim područjima. U ovoj lekciji razmatramo današnje **GPT Image** modele i izrađujemo aplikaciju za generiranje slika.

## Uvod

Generiranje slika omogućuje pretvaranje upita na prirodnom jeziku u sliku. U ovoj lekciji radimo s **`gpt-image`** obitelji modela tvrtke OpenAI — trenutačnom generacijom modela za slike dostupnih na platformi **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** i platformi OpenAI. Ti modeli zamjenjuju starije modele DALL·E (DALL·E 2/i 3 zastarjeli su).

Tijekom lekcije koristimo izmišljeni startup **Edu4All**, koji izrađuje alate za učenje. Tim želi generirati ilustracije za zadatke i nastavni materijal.

## Ciljevi učenja

Na kraju ove lekcije moći ćete:

- Objasniti što je generiranje slika i gdje je korisno.
- Razumjeti obitelj modela `gpt-image` i po čemu se razlikuje od zastarjelih modela DALL·E.
- Izraditi aplikaciju za generiranje slika u Pythonu (i TypeScriptu / .NET-u).
- Uređivati slike i primjenjivati zaštitne mjere pomoću metauputa.

## Što je generiranje slika?

Modeli za generiranje slika stvaraju slike na temelju tekstualnog upita. Suvremeni modeli kao što su `gpt-image` temelje se na tehnikama transformatora i difuzije: model tijekom treniranja uči odnos između teksta i slika, a zatim, nakon što primi upit, postupno „uklanja šum” iz nasumičnog šuma kako bi stvorio sliku koja odgovara opisu.

Dvije poznate obitelji modela za generiranje slika su:

- **`gpt-image` (OpenAI)** — trenutačna generacija koju koristimo u ovoj lekciji. Podržava generiranje slika iz teksta i uređivanje slika (popunjavanjem područja označenog maskom).
- **Midjourney** — popularan model treće strane s vlastitom uslugom i načinom rada koji se temelji na Discordu.

> Stariji modeli za slike tvrtke OpenAI — **DALL·E 2** i **DALL·E 3** — zastarjeli su. DALL·E 3 više nije dostupan za nove implementacije, a značajke poput `create_variation` postojale su samo u modelu DALL·E 2. Za nove aplikacije koristite modele `gpt-image` .

### Koji `gpt-image` model trebam koristiti?

**Pregled životnog ciklusa, 11. prosinca 2026.:** U primjerima za Python i TypeScript sada se koristi **`gpt-image-2.5-flare`**, s formatima zahtjeva za generiranje i uređivanje opisanima u nastavku. Flare je brz, svakodnevni model za slike; koristimo srednju kvalitetu umjesto skuplje maksimalne postavke. Ova migracija uklanja izravno gašenje usluge OpenAI, ali `gpt-image-2` ne jamči da neće biti obustave podrške do 11. lipnja 2027. **Azure i OpenAI izravno imaju različite rasporede.**. Rasporedi servisa Azure i OpenAI razlikuju se.

| Model | Napomene |
| --- | --- |
| **`gpt-image-2.5-flare`** | Novi izbor za primjer. Opći raspored servisa Azure navodi verziju `2026-09-09`, opću dostupnost i datum prestanka podrške 9. rujna 2027.; u referenci Images API-ja naveden je snimak `2026-09-08`. Provjerite točnu verziju i SKU implementacije umjesto da te datume smatrate zamjenjivima. OpenAI izravno koristi snimak `gpt-image-2.5-flare-2026-09-08`, za koji prema provjerenom rasporedu nije najavljen prestanak podrške; to ne znači da je zajamčeno još šest mjeseci. |
| `gpt-image-2` | Prethodni izbor za primjer. Podrška za verziju `2026-04-21` u Azureu prestaje 21. listopada 2027. OpenAI je izravno zastario taj model i isključit će ga 10. veljače 2027. |
| `gpt-image-2.5-sunburst` | Još jedna opcija s općom dostupnošću u rasporedu servisa Azure. Nije potrebna za ovu vježbu; prije prelaska procijenite trošak i kvalitetu. |
| `gpt-image-1.5` | Prestanak podrške za Azure 16. lipnja 2027. samo je pet dana nakon krajnjeg datuma i ne jamči izostanak obustave podrške. OpenAI ga je izravno isključio 1. prosinca 2026. |
| `gpt-image-1-mini` | Azure će prestati podržavati ovaj model 7. travnja 2027.; OpenAI ga je izravno isključio 1. prosinca 2026. Nije zamjena za ovo razdoblje. |
| `gpt-image-1` | Pretpregledna ponuda Azurea povučena je 28. listopada 2026. Nemojte je implementirati. |

Azure dokumentira Flare na krajnjoj točki za generiranje v1 [za generiranje](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) i [krajnjoj točki za uređivanje](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Obje prihvaćaju `1024x1024`, `quality="medium"` i `output_format="png"` i vraćaju podatke slike u base64 formatu. Nemojte slati zastarjeli parametar `response_format` . Kartica modela [OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) potvrđuje generiranje, uređivanje i popunjavanje područja za izravni snimak OpenAI-ja.

Prije dodjele resursa dovršite [pregled životnog ciklusa davatelja usluge](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), uključujući datume prestanka podrške za nove korisnike, regionalnu dostupnost i trošak. Formati API-ja provjereni su prema dokumentaciji i izvanmrežnim testovima, a ne na aktivnoj implementaciji modela za slike.

**Aktivni laboratorij i dalje je blokiran tijekom ovog razdoblja pregleda.** U provjerenom regionalnom katalogu testnog resursa nije bilo unosa za Flare, a nijedan model za slike nije
implementiran. Pravila za slike OpenAI-ja izravno predviđaju najmanje tri mjeseca unaprijedne obavijesti o prestanku podrške, a ne šest. Upute u nastavku čuvaju vježbu generiranja i
uređivanja za zasebno odobrenu implementaciju; ni lažni PNG bajtovi
ni generiranje teksta u usluzi Foundry Local ne potvrđuju rad ovog laboratorija za slike.
Upute u nastavku čuvaju vježbu generiranja i uređivanja za zasebno odobrenu implementaciju; ni lažni PNG bajtovi
ni generiranje teksta u usluzi Foundry Local ne potvrđuju rad ovog laboratorija za slike.

> **Važno:** `gpt-image` modeli vraćaju generiranu sliku u obliku niza **base64** (`b64_json`), a ne kao URL. Vaš kod dekodira niz base64 u bajtove i sprema ih — ne postoji URL slike za preuzimanje.

## Postavljanje

Primjere možete pokrenuti pomoću **usluge Azure OpenAI u Microsoft Foundryju** (i `aoai-*` primjera) ili **platforme OpenAI** (i `oai-*` primjera).

### 1. Stvorite i implementirajte model

Za Azure odaberite `gpt-image-2.5-flare` implementaciju nakon što provjerite točnu verziju, regiju i gore navedene pojedinosti životnog ciklusa. Ako još nemate kompatibilan resurs, poslužite se vodičem za [stvaranje resursa](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) . Za OpenAI izravno provjerite imate li pristup `gpt-image-2.5-flare-2026-09-08`. Zahtjevi za slike naplaćuju se; skripta za OpenAI izravno upućuje jedan zahtjev za generiranje i jedan za uređivanje.

### 2. Konfigurirajte svoj `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Te vrijednosti pronađite na stranici **Implementacije** resursa na portalu [Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Implementaciju za slike držite odvojeno od `AZURE_OPENAI_DEPLOYMENT`, koji druge lekcije upotrebljavaju za tekst. Samostalne skripte za Azure i aplikacija TypeScript i dalje prihvaćaju staru varijablu kao zamjensku vrijednost za postojeće postavke namijenjene samo slikama.

Za OpenAI izravno postavite `OPENAI_API_KEY`. Skripta prema zadanim postavkama koristi datirani snimak Flarea; postavite `OPENAI_IMAGE_MODEL` samo ako namjerno odabirete drugi kompatibilan model za slike kojemu je pregledan životni ciklus.

### 3. Instalirajte biblioteke

Stvorite `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Zatim stvorite i aktivirajte virtualno okruženje te instalirajte:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Izrada aplikacije

Stvorite `app.py` pomoću sljedećeg koda. Generira sliku i sprema je kao PNG.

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

Pokrenite je naredbom `python app.py`. PNG će biti spremljen u `images/`.

> Svaki poziv `images.generate` stvara drukčiju sliku za isti upit — modeli za slike ne prihvaćaju parametar `temperature` temperature (koji upravlja generiranjem teksta). Da biste dobili raznolikije rezultate, jednostavno ponovno pozovite API; da biste smanjili raznolikost, preciznije opišite što želite.

## Uređivanje slika

`gpt-image` modeli mogu **uređivati** postojeću sliku: navedite sliku, neobaveznu **masku** (koja označava područje koje treba promijeniti)i upit koji opisuje promjenu. Kao i pri generiranju, uređene slike vraćaju se u obliku base64. Maska mora biti PNG manji od 4 MB, imati iste dimenzije kao ulazna slika i koristiti prozirne piksele za područje koje treba promijeniti.

Pokrenite ovaj primjer iz direktorija lekcije da biste upotrijebili sliku dnevnog boravka i odgovarajuću masku u `images/`. Koristi isti klijent i implementaciju kao primjer generiranja. Koristite `images.edit`, a ne zastarjelu operaciju DALL-E za `images.create_variation` .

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
  <img src="../../../translated_images/hr/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/hr/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/hr/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Postavljanje granica metauputama

Kad naučite generirati slike, potrebne su vam zaštitne mjere kako aplikacija ne bi stvarala nesiguran sadržaj ili sadržaj koji nije u skladu s vašim brendom. Metauputa **je** tekst koji dodajete ispred korisnikova upita da biste ograničili izlaz modela.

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

Svaka se slika sada generira unutar granica postavljenih metauputom. Kombinirajte to s filtrima sadržaja ugrađenima u Microsoft Foundry radi višeslojne zaštite.

## Zadatak — omogućimo učenicima

Učenicima Edu4All potrebne su slike za njihove provjere znanja. Izradite aplikaciju koja generira slike **spomenika** (sami odaberite spomenike) smještenih u različite, kreativne kontekste — primjerice, poznate znamenitosti pri zalasku sunca dok ih dijete promatra.

Pokušajte sami, a zatim usporedite svoj rad s referentnim rješenjima:

- **Python (Azure) rješenje:** Usporedite svoj rad s datotekom [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) aplikacija:** Pogledajte cijeli primjer generiranja u datoteci [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) aplikacija:** Pogledajte primjer za OpenAI izravno u datoteci [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) aplikacija:** Istražite [projekt za generiranje slika](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **..NET (Azure) bilježnica:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) zadržava stariji put SDK-a. Ugovor zahtjeva za Flare i okruženje izvođenja još treba provjeriti; za ovu migraciju upotrijebite primjer v1 za Python ili TypeScript.

Za vođenu vježbu prođite kroz bilježnice u [mapi Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` za Azure ili `oai-assignment.ipynb` za OpenAI.

## Odlično!! Nastavite učiti

Nakon završetka ove lekcije pogledajte našu zbirku [materijala za učenje generativne umjetne inteligencije](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili širiti svoje znanje o generativnoj umjetnoj inteligenciji!

Prijeđite na 10. lekciju i nastavite učiti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->