# Gradnja aplikacij za generiranje slik

[![Gradnja aplikacij za generiranje slik](../../../translated_images/sl/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM-ji niso namenjeni le generiranju besedila. Iz besednih opisov lahko ustvarjate tudi slike. Slike kot modalnost so uporabne v medicinski tehnologiji, arhitekturi, turizmu, razvoju iger, trženju in še kje. V tej lekciji si ogledamo današnje **GPT Image** modele in izdelamo aplikacijo za generiranje slik.

## Uvod

Generiranje slik omogoča pretvorbo poziva v naravnem jeziku v sliko. V tej lekciji bomo delali z **`gpt-image`** družino modelov OpenAI – trenutno generacijo slikovnih modelov, ki je na voljo v **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** in na platformi OpenAI. Ti modeli nadomeščajo starejše modele DALL·E (DALL·E 2/in 3 sta zastarela).

V celotni lekciji uporabljamo izmišljeno zagonsko podjetje, **Edu4All**, ki razvija učna orodja. Ekipa želi ustvarjati ilustracije za naloge in učno gradivo.

## Cilji učenja

Ob koncu te lekcije boste znali:

- Razložiti, kaj je generiranje slik in kje je uporabno.
- Razumeti `gpt-image` družino modelov in njene razlike v primerjavi z zastarelimi modeli DALL·E.
- Izdelati aplikacijo za generiranje slik v Pythonu (in TypeScriptu / .NET).
- Urejati slike in uporabljati varnostne omejitve z metapozivi.

## Kaj je generiranje slik?

Modeli za generiranje slik ustvarjajo slike iz besedilnega poziva. Sodobni modeli, kot je `gpt-image` temeljijo na tehnikah transformatorjev in difuzije: model se med učenjem nauči povezave med besedilom in slikami, nato pa glede na poziv postopoma »odstranjuje šum« iz naključnega šuma in tako ustvari sliko, ki ustreza opisu.

Dve dobro znani družini slikovnih modelov sta:

- **`gpt-image` (OpenAI)** – trenutna generacija, ki jo uporabljamo v tej lekciji. Podpira generiranje slik iz besedila in urejanje slik (z vrisovanjem z masko).
- **Midjourney** – priljubljen model drugega ponudnika z lastno storitvijo in potekom dela, ki temelji na Discordu.

> Starejši slikovni modeli OpenAI – **DALL·E 2** in **DALL·E 3** – so zastareli. DALL·E 3 ni več na voljo za nove uvedbe, funkcije, kot je `create_variation` pa so obstajale samo v DALL·E 2. Za nove aplikacije uporabite modele `gpt-image` .

### Kateri `gpt-image` model naj uporabim?

**Pregled življenjskega cikla, 11. december 2026:** Primeri v Pythonu in TypeScriptu zdaj uporabljajo **`gpt-image-2.5-flare`**, z oblikama zahtev za generiranje in urejanje, opisanima spodaj. Flare je hitra možnost za vsakodnevno ustvarjanje slik; uporabljamo srednjo kakovost namesto dražje najvišje nastavitve. Ta migracija odpravi neposredno zaustavitev OpenAI, vendar `gpt-image-2` ne zagotavlja, da model ne bo zastarel do 11. junija 2027 **— Azure in neposredni OpenAI imata različna časovna načrta.**. .

| Model | Opombe |
| --- | --- |
| **`gpt-image-2.5-flare`** | Izbira za nove primere. Splošni časovni načrt Azure navaja različico `2026-09-09`, splošno razpoložljivo, z datumom upokojitve 9. septembra 2027; referenca za Images API navaja posnetek `2026-09-08`. Preverite točno različico uvedbe in SKU, namesto da bi ta datuma obravnavali kot enakovredna. Neposredni OpenAI uporablja posnetek `gpt-image-2.5-flare-2026-09-08`, za katerega po preverjenem časovnem načrtu zaustavitev ni bila napovedana; to ne zagotavlja šestih mesecev. |
| `gpt-image-2` | Prejšnja izbira za primere. Različica Azure `2026-04-21` bo upokojena 21. oktobra 2027. Neposredni OpenAI jo je opustil in jo bo zaustavil 10. februarja 2027. |
| `gpt-image-2.5-sunburst` | Še ena splošno razpoložljiva možnost Azure v časovnem načrtu. Za to vajo ni potrebna; pred prehodom ocenite njene stroške in kakovost. |
| `gpt-image-1.5` | Upokojitev v Azure 16. junija 2027 je le pet dni po mejniku, zato ne zagotavlja, da model ne bo zastarel. Neposredni OpenAI ga je zaustavil 1. decembra 2026. |
| `gpt-image-1-mini` | Azure ga bo upokojil 7. aprila 2027; neposredni OpenAI ga je zaustavil 1. decembra 2026. Ni nadomestilo za to obdobje. |
| `gpt-image-1` | Predogledna ponudba Azure je bila upokojena 28. oktobra 2026. Ne uvedite je. |

Azure dokumentira Flare na končni točki v1 za [generiranje](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) in [urejanje](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Obe sprejemata `1024x1024`, `quality="medium"` in `output_format="png"` vrneta slikovne podatke v base64. Ne pošiljajte zastarelega parametra `response_format` . Kartica modela [OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) potrjuje generiranje, urejanje in vrisovanje za posnetek neposrednega OpenAI.

Pred zagotavljanjem virov opravite [pregled življenjskega cikla ponudnika](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), vključno z datumi opustitve za nove stranke, regionalno razpoložljivostjo in stroški. Oblike API-jev so bile preverjene glede na dokumentacijo in preskuse brez povezave, ne pa z uvedbo delujočega slikovnega modela.

**Delujoči laboratorij je v tem obdobju pregleda še vedno blokiran.** V preverjenem regionalnem katalogu preskusnega vira ni bilo vnosa za Flare,
noben slikovni model pa ni bil uveden. Pravilnik za slike neposrednega OpenAI zagotavlja najmanj trimesečno obvestilo o upokojitvi,
ne pa šestmesečnega. Spodnja navodila ohranjajo vajo generiranja in
urejanja za uvedbo, ki je ločeno odobrena; niti ponarejeni bajti PNG
niti generiranje besedila v Foundry Local ne potrjujejo delovanja tega slikovnega laboratorija.
.

> **Pomembno:** `gpt-image` modeli vrnejo ustvarjeno sliko v obliki **base64** (`b64_json`), ne kot URL. Vaša koda dekodira niz base64 v bajte in jih shrani – URL-ja slike ni, ki bi ga bilo mogoče prenesti.

## Nastavitev

Primere lahko izvajate z **Azure OpenAI v Microsoft Foundry** (primeri za `aoai-*` Azure) ali s **platformo OpenAI** (primeri za `oai-*` OpenAI).

### 1. Ustvarite in uvedite model

Za Azure izberite uvedbo `gpt-image-2.5-flare` po preverjanju točne različice, regije in zgoraj opisanega življenjskega cikla. Če še nimate združljivega vira, uporabite vodnik za [ustvarjanje vira](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) . Za neposredni OpenAI preverite, ali imate dostop do `gpt-image-2.5-flare-2026-09-08`. Zahteve za slike so plačljive; skript za neposredni OpenAI pošlje eno zahtevo za generiranje in eno za urejanje.

### 2. Konfigurirajte svoj `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Te vrednosti poiščite na strani **Uvedbe** svojega vira na portalu [Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Uvedbo za slike hranite ločeno od `AZURE_OPENAI_DEPLOYMENT`, ki jo druge lekcije uporabljajo za besedilo. Samostojni skripti za Azure in aplikacija TypeScript še vedno sprejemajo staro spremenljivko kot nadomestno možnost za obstoječe nastavitve, namenjene samo slikam.

Za neposredni OpenAI nastavite `OPENAI_API_KEY`. Skript privzeto uporablja datirani posnetek Flare; nastavite `OPENAI_IMAGE_MODEL` samo, če namerno izberete drug združljiv slikovni model, katerega življenjski cikel ste preverili.

### 3. Namestite knjižnice

Ustvarite `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Nato ustvarite in aktivirajte navidezno okolje ter namestite:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Izdelava aplikacije

Ustvarite `app.py` z naslednjo kodo. Ustvari sliko in jo shrani kot PNG.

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

Zaženite jo z `python app.py`. Datoteka PNG bo shranjena v `images/`.

> Vsak klic `images.generate` ustvari drugačno sliko za isti poziv – slikovni modeli ne sprejemajo parametra `temperature` , (ki nadzira generiranje besedila). Če želite več raznolikosti, znova pokličite API; če želite manj, natančneje določite poziv.

## Urejanje slik

`gpt-image` modeli lahko **urejajo** obstoječo sliko: posredujte sliko, neobvezno **masko** (, ki označuje območje za spremembo)in poziv, ki opisuje spremembo. Tako kot pri generiranju so tudi urejene slike vrnjene v obliki base64. Maska mora biti datoteka PNG, manjša od 4 MB, imeti enake mere kot vhodna slika in za območje, ki ga želite spremeniti, uporabljati prosojne slikovne pike.

Ta primer zaženite iz imenika lekcije, da uporabite sliko dnevne sobe in ustrezno masko v `images/`. Uporablja istega odjemalca in uvedbo kot primer za generiranje. Uporabite `images.edit`, ne zastarele operacije DALL-E `images.create_variation` .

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
  <img src="../../../translated_images/sl/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/sl/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/sl/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Določanje omejitev z metapozivi

Ko lahko ustvarjate slike, potrebujete varovalke, da vaša aplikacija ne bo ustvarjala nevarne vsebine ali vsebine, ki ni skladna z blagovno znamko. **Metapoziv** je besedilo, ki ga dodate pred uporabnikov poziv, da omejite izhod modela.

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

Vsaka slika je zdaj ustvarjena znotraj omejitev, določenih z metapozivom. Za večplastno zaščito to združite s filtri vsebine, vgrajenimi v Microsoft Foundry.

## Naloga – omogočimo učencem

Učenci Edu4All potrebujejo slike za ocenjevanje. Izdelajte aplikacijo, ki ustvarja slike **spomenikov** (izbira spomenikov je vaša) v različnih ustvarjalnih kontekstih – na primer znane znamenitosti ob sončnem zahodu, ki jih opazuje otrok.

Preizkusite sami, nato pa svoje delo primerjajte z referenčnimi rešitvami:

- **Python (Azure) rešitev:** Svoje delo primerjajte z datoteko [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) aplikacija:** Oglejte si celoten primer generiranja v datoteki [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) aplikacija:** Oglejte si primer za neposredni OpenAI v datoteki [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) aplikacija:** Oglejte si [projekt za generiranje slik](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **..NET (Azure) zvezek:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) ohranja starejšo pot SDK-ja. Pogodbo zahtev Flare in izvajalno okolje je treba še preveriti; za to migracijo uporabite primer v1 za Python ali TypeScript.

Za vodeno vajo predelajte zvezke v [mapi Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` za Azure ali `oai-assignment.ipynb` za OpenAI.

## Odlično delo! Nadaljujte z učenjem

Po zaključku te lekcije si oglejte našo zbirko [učenja generativne umetne inteligence](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še izboljšajte svoje znanje generativne umetne inteligence!

Nadaljujte z učenjem pri 10. lekciji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->