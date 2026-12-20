# Tvorba aplikací pro generování obrázků

[![Tvorba aplikací pro generování obrázků](../../../translated_images/cs/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM toho umí víc než jen generovat text. Z textových popisů můžete vytvářet také obrázky. Obrázky jako modalita se hodí v oblasti medicínských technologií, architektury, cestovního ruchu, vývoje her, marketingu a dalších. V této lekci se podíváme na současné **GPT Image** modely a vytvoříme aplikaci pro generování obrázků.

## Úvod

Generování obrázků umožňuje převést zadání v přirozeném jazyce na obrázek. V této lekci budeme pracovat s rodinou modelů **`gpt-image`** od OpenAI – současnou generací obrazových modelů dostupných na **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** a platformě OpenAI. Tyto modely nahrazují starší modely DALL·E (DALL·E 2/3 jsou zastaralé).

V celé lekci budeme pracovat s fiktivním startupem **Edu4All**, , který vytváří vzdělávací nástroje. Tým chce generovat ilustrace pro zadání a studijní materiály.

## Cíle výuky

Na konci této lekce budete umět:

- Vysvětlit, co je generování obrázků a k čemu se hodí.
- Porozumět rodině modelů `gpt-image` a tomu, jak se liší od zastaralých modelů DALL·E.
- Vytvořit aplikaci pro generování obrázků v jazyce Python (a TypeScript / .NET).
- Upravovat obrázky a uplatňovat bezpečnostní omezení pomocí metapromptů.

## Co je generování obrázků?

Modely pro generování obrázků vytvářejí obrázky na základě textového zadání. Moderní modely, například `gpt-image` , využívají techniky transformerů a difuze: během trénování se model učí vztahům mezi textem a obrázky a poté na základě zadání postupně „odšumuje“ náhodný šum a vytváří obrázek odpovídající popisu.

Mezi dvě známé rodiny obrazových modelů patří:

- **`gpt-image` (OpenAI)** – současná generace, kterou používáme v této lekci. Podporuje generování obrázků z textu i úpravu obrázků (vyplňováním oblasti pomocí masky).
- **Midjourney** – oblíbený model třetí strany s vlastní službou a pracovním postupem založeným na Discordu.

> Starší obrazové modely OpenAI – **DALL·E 2** a **DALL·E 3** – jsou zastaralé. DALL·E 3 už není k dispozici pro nová nasazení a funkce jako `create_variation` existovaly pouze v DALL·E 2. Pro nové aplikace používejte modely `gpt-image` .

### Který model `gpt-image` mám použít?

**Přehled životního cyklu, 11. prosince 2026:** Ukázky v jazycích Python a TypeScript nyní používají **`gpt-image-2.5-flare`**, formáty požadavků pro generování a úpravy popsané níže. Flare je rychlá volba pro každodenní generování obrázků; používáme střední kvalitu namísto dražšího nastavení maximální kvality. Tato migrace odstraňuje přímé vyřazení OpenAI `gpt-image-2` , ale nezaručuje, že nedojde k vyřazení před 11. červnem 2027 **nezaručuje, že nedojde k vyřazení před 11. červnem 2027**. Azure a přímá služba OpenAI mají odlišné harmonogramy.

| Model | Poznámky |
| --- | --- |
| **`gpt-image-2.5-flare`** | Nová volba pro ukázky. Obecný harmonogram Azure uvádí verzi `2026-09-09`, obecnou dostupnost a datum vyřazení 9. září 2027; v referenční dokumentaci Images API je uveden snapshot `2026-09-08`. Zkontrolujte přesnou verzi nasazení a SKU a nepovažujte tato data za zaměnitelná. Přímá služba OpenAI používá snapshot `gpt-image-2.5-flare-2026-09-08`, u kterého v kontrolovaném harmonogramu nebylo oznámeno žádné vyřazení; nejde o záruku šesti měsíců. |
| `gpt-image-2` | Předchozí volba pro ukázky. Verze Azure `2026-04-21` bude vyřazena 21. října 2027. Přímá služba OpenAI ji označila jako zastaralou a 10. února 2027 ji vypne. |
| `gpt-image-2.5-sunburst` | Další možnost s obecnou dostupností Azure podle harmonogramu. Pro toto cvičení není potřeba; před přechodem posuďte její cenu a kvalitu. |
| `gpt-image-1.5` | Datum vyřazení Azure 16. června 2027 je pouze pět dní po hraničním datu, a nezaručuje tedy, že k vyřazení nedojde. Přímá služba OpenAI ji vypnula 1. prosince 2026. |
| `gpt-image-1-mini` | Azure ji vyřadí 7. dubna 2027; přímá služba OpenAI ji vypnula 1. prosince 2026. Pro toto období není náhradou. |
| `gpt-image-1` | Nabídka Azure ve verzi Preview byla vyřazena 28. října 2026. Nenasazujte ji. |

Azure dokumentuje Flare na koncovém bodě v1 pro [generování](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) a [úpravy](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Oba přijímají `1024x1024`, `quality="medium"` a `output_format="png"` a vracejí obrazová data ve formátu base64. Neposílejte zastaralý parametr `response_format` . Karta modelu [OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) potvrzuje generování, úpravy a vyplňování oblastí pro snapshot přímé služby OpenAI.

Před zřízením prostředků si projděte [přehled životního cyklu poskytovatele](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), včetně dat vyřazení pro nové zákazníky, dostupnosti v jednotlivých oblastech a ceny. Formáty API byly ověřeny podle dokumentace a offline testů, nikoli při živém nasazení obrazového modelu.

**Živní laboratorní prostředí zůstává pro toto období kontroly zablokováno.** V regionálním katalogu kontrolovaného testovacího prostředku nebyla nalezena žádná položka Flare
a nebyl nasazen žádný obrazový model. Zásady přímé služby OpenAI pro obrázky stanovují minimální tříměsíční lhůtu pro oznámení vyřazení
a nikoli šestiměsíční. Níže uvedené pokyny zachovávají cvičení pro generování a
úpravu obrázků pro samostatně schválené nasazení; ani bajty falešného PNG
ani generování textu pomocí Foundry Local toto laboratorní prostředí pro práci s obrázky neověřují.
ani generování textu pomocí Foundry Local toto laboratorní prostředí pro práci s obrázky neověřují.

> **Důležité:** `gpt-image` modely vracejí vygenerovaný obrázek ve formátu **base64** (`b64_json`), nikoli jako adresu URL. Váš kód dekóduje řetězec base64 na bajty a uloží je – žádná adresa URL obrázku ke stažení neexistuje.

## Nastavení

Ukázky můžete spustit s použitím **Azure OpenAI v Microsoft Foundry** (a `aoai-*` ukázek) nebo **platformy OpenAI** (a `oai-*` ukázek).

### 1. Vytvořte a nasaďte model

V Azure vyberte `gpt-image-2.5-flare` nasazení poté, co výše ověříte přesnou verzi, oblast a životní cyklus. Pokud ještě nemáte kompatibilní prostředek, použijte [průvodce vytvořením prostředku](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) . Pro přímou službu OpenAI potvrďte, že máte přístup k `gpt-image-2.5-flare-2026-09-08`. Požadavky na obrázky jsou zpoplatněné; skript pro přímou službu OpenAI odešle jeden požadavek na generování a jeden na úpravu.

### 2. Nakonfigurujte své `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Tyto hodnoty najdete na stránce **Nasazení** svého prostředku na portálu [Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Nasazení obrazového modelu mějte oddělené od `AZURE_OPENAI_DEPLOYMENT`, které jiné lekce používají pro text. Samostatné skripty Azure a aplikace TypeScript stále přijímají starou proměnnou jako záložní možnost pro stávající nastavení určená pouze pro obrázky.

Pro přímou službu OpenAI nastavte `OPENAI_API_KEY`. Skript ve výchozím nastavení používá datovaný snapshot Flare; hodnotu `OPENAI_IMAGE_MODEL` nastavte pouze tehdy, pokud záměrně vybíráte jiný kompatibilní obrazový model, jehož životní cyklus byl ověřen.

### 3. Nainstalujte knihovny

Vytvořte soubor `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Poté vytvořte a aktivujte virtuální prostředí a nainstalujte:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Vytvoření aplikace

Vytvořte `app.py` s následujícím kódem. Vygeneruje obrázek a uloží ho jako PNG.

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

Spusťte ji pomocí `python app.py`. Vygenerovaný soubor PNG se uloží do `images/`.

> Každé volání `images.generate` vytvoří pro stejné zadání jiný obrázek – obrazové modely nepřijímají parametr `temperature` parametr (který řídí generování textu). Chcete-li získat různorodé výsledky, jednoduše zavolejte API znovu; pokud chcete různorodost omezit, upřesněte zadání.

## Úprava obrázků

`gpt-image` Modely **upravovat** stávající obrázek: zadejte obrázek, volitelně také **masku** (která označuje oblast ke změně)a zadání popisující požadovanou změnu. Stejně jako při generování se upravené obrázky vracejí ve formátu base64. Maska musí být soubor PNG menší než 4 MB, mít stejné rozměry jako vstupní obrázek a pro oblast, kterou chcete změnit, používat průhledné pixely.

Tento příklad spusťte z adresáře lekce, aby použil obrázek obývacího pokoje a odpovídající masku v souboru `images/`. Používá stejného klienta i nasazení jako příklad generování. Použijte `images.edit`, nikoli vyřazenou operaci DALL-E `images.create_variation` .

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
  <img src="../../../translated_images/cs/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/cs/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/cs/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Stanovení hranic pomocí metapromptů

Jakmile umíte generovat obrázky, potřebujete bezpečnostní omezení, která zabrání aplikaci vytvářet nebezpečný obsah nebo obsah neodpovídající značce. Metaprompt **je** text, který připojíte před zadání uživatele, abyste omezili výstup modelu.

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

Každý obrázek se nyní generuje v mezích stanovených metapromptem. Pro důkladnější ochranu to kombinujte s filtry obsahu integrovanými do Microsoft Foundry.

## Zadání – podpořme studenty

Studenti Edu4All potřebují obrázky pro svá hodnocení. Vytvořte aplikaci, která generuje obrázky **památek** (výběr památek je na vás) umístěných do různých kreativních prostředí – například známou památku při západu slunce, na kterou se dívá dítě.

Vyzkoušejte si to sami a pak své řešení porovnejte s ukázkovými řešeními:

- **Python (Azure) řešení:** Porovnejte svou práci se souborem [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Aplikace v jazyce (Python pro Azure) Prozkoumejte úplný příklad generování v souboru:** v souboru [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Aplikace v jazyce Python pro (OpenAI) Prohlédněte si příklad pro přímou službu OpenAI v souboru:** oai-app.py [Aplikace v jazyce TypeScript pro Azure](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) aplikace:** Prozkoumejte [projekt pro generování obrázků](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) notebook:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) stále používá starší cestu SDK. Jeho smlouvu požadavků Flare a běhové prostředí je stále třeba ověřit; při této migraci použijte příklad v1 v jazyce Python nebo TypeScript.

Chcete-li si procvičování projít s průvodcem, pracujte s notebooky ve složce [Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` pro Azure nebo `oai-assignment.ipynb` pro OpenAI.

## Skvělá práce! Pokračujte v učení

Po dokončení této lekce si prohlédněte naši kolekci [Výuka generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozvíjejte své znalosti generativní AI!

Pokračujte v učení lekcí 10.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->