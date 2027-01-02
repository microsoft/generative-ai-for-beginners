# Tvorba aplikácií na generovanie obrázkov

[![Tvorba aplikácií na generovanie obrázkov](../../../translated_images/sk/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM dokážu viac než len generovať text. Môžu tiež vytvárať obrázky na základe textových opisov. Obrázky ako modalita sú užitočné v zdravotníckej technike, architektúre, cestovnom ruchu, vývoji hier, marketingu a ďalších oblastiach. V tejto lekcii sa pozrieme na dnešné modely **GPT Image** a vytvoríme aplikáciu na generovanie obrázkov.

## Úvod

Generovanie obrázkov umožňuje premeniť výzvu v prirodzenom jazyku na obrázok. V tejto lekcii budeme pracovať s rodinou modelov **`gpt-image`** od OpenAI – súčasnou generáciou obrazových modelov dostupných v službách **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** a na platforme OpenAI. Tieto modely nahrádzajú staršie modely DALL·E (DALL·E 2/a 3 sú zastarané).

V celej lekcii budeme pracovať s fiktívnym startupom s názvom **Edu4All**, ktorý vytvára vzdelávacie nástroje. Tím chce generovať ilustrácie k zadaniam a študijným materiálom.

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Vysvetliť, čo je generovanie obrázkov a kde sa dá využiť.
- Porozumieť rodine modelov `gpt-image` a tomu, čím sa líši od zastaraných modelov DALL·E.
- Vytvoriť aplikáciu na generovanie obrázkov v jazykoch Python (a TypeScript / .NET).
- Upravovať obrázky a uplatňovať bezpečnostné obmedzenia pomocou metapromptov.

## Čo je generovanie obrázkov?

Modely na generovanie obrázkov vytvárajú obrázky na základe textovej výzvy. Moderné modely, ako napríklad `gpt-image` sú založené na technikách transformerov a difúzie: model sa počas trénovania učí vzťah medzi textom a obrázkami a potom na základe výzvy iteratívne „odšumuje“ náhodný šum na obrázok zodpovedajúci opisu.

Dve známe rodiny obrazových modelov sú:

- **`gpt-image` (OpenAI)** – súčasná generácia používaná v tejto lekcii. Podporuje generovanie obrázkov z textu aj úpravu obrázkov (doplnenie oblasti pomocou masky).
- **Midjourney** – obľúbený model tretej strany s vlastnou službou a pracovným postupom založeným na Discorde.

> Staršie obrazové modely OpenAI – **DALL·E 2** a **DALL·E 3** – sú zastarané. DALL·E 3 už nie je dostupný pre nové nasadenia a funkcie ako `create_variation` existovali iba v DALL·E 2. Pre nové aplikácie používajte modely `gpt-image` .

### Ktorý model `gpt-image` mám použiť?

**Kontrola životného cyklu, 11. decembra 2026:** Ukážky v Pythone a TypeScripte teraz používajú **`gpt-image-2.5-flare`**, formáty požiadaviek na generovanie a úpravu opísané nižšie. Flare je rýchla voľba na každodenné generovanie obrázkov; používame strednú kvalitu namiesto drahšieho maximálneho nastavenia. Táto migrácia odstraňuje priame vypnutie OpenAI `gpt-image-2` no nezaručuje, že nedôjde k ukončeniu podpory do **11. júna 2027**. Azure a priama služba OpenAI majú odlišné harmonogramy.

| Model | Poznámky |
| --- | --- |
| **`gpt-image-2.5-flare`** | Nová voľba v ukážkach. Všeobecný harmonogram Azure uvádza verziu `2026-09-09`, všeobecne dostupnú; ukončenie podpory je naplánované na 9. septembra 2027. Referencia Images API uvádza snímku `2026-09-08`. Skontrolujte presnú verziu nasadenia a SKU a nepovažujte tieto dátumy za zameniteľné. Priama služba OpenAI používa snímku `gpt-image-2.5-flare-2026-09-08`, pri ktorej v kontrolovanom harmonograme nebolo oznámené ukončenie podpory; nejde o záruku šiestich mesiacov. |
| `gpt-image-2` | Predchádzajúca voľba v ukážkach. Podpora verzie Azure `2026-04-21` sa končí 21. októbra 2027. Priama služba OpenAI ju označila za zastaranú a vypne ju 10. februára 2027. |
| `gpt-image-2.5-sunburst` | Ďalšia všeobecne dostupná možnosť Azure uvedená v harmonograme. Na toto cvičenie ju nepotrebujete; pred prechodom posúďte jej cenu a kvalitu. |
| `gpt-image-1.5` | Ukončenie podpory v Azure 16. júna 2027 je iba päť dní po hraničnom dátume, nejde teda o záruku, že podpora nebude ukončená. Priama služba OpenAI ju vypla 1. decembra 2026. |
| `gpt-image-1-mini` | Azure ukončí podporu 7. apríla 2027; priama služba OpenAI ju vypla 1. decembra 2026. Nie je náhradou pre toto časové obdobie. |
| `gpt-image-1` | Ukážková ponuka Azure bola ukončená 28. októbra 2026. Nenasadzujte ju. |

Azure dokumentuje Flare na koncovom bode v1 na [generovanie](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) a na koncovom bode na [úpravu](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Oba prijímajú `1024x1024`, `quality="medium"` a `output_format="png"` a vracajú obrazové dáta vo formáte base64. Neposielajte zastaraný parameter `response_format` . Karta modelu [OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) potvrdzuje generovanie, úpravu a dopĺňanie oblastí pre priamu snímku OpenAI.

Pred zriadením dokončite [kontrolu životného cyklu poskytovateľa](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), ktorá zahŕňa dátumy ukončenia podpory pre nových zákazníkov, regionálnu dostupnosť a cenu. Formáty API sme overili podľa dokumentácie a offline testov, nie prostredníctvom živého nasadenia obrazového modelu.

**Živé laboratórne cvičenie zostáva počas tohto obdobia kontroly zablokované.** V kontrolovanom regionálnom katalógu testovacieho prostriedku sa nenašla položka Flare
a nenasadil sa žiadny obrazový model. Zásady pre obrázky priamej služby OpenAI stanovujú minimálne trojmesačné oznámenie o ukončení podpory
nie šesťmesačné. Pokyny nižšie zachovávajú cvičenie generovania a
úpravy pre samostatne schválené nasadenie; ani falošné PNG bajty
ani generovanie textu pomocou Foundry Local neoverujú toto obrazové laboratórne cvičenie.
a neoveruje toto obrazové laboratórne cvičenie.

> **Dôležité:** `gpt-image` modely vracajú vygenerovaný obrázok vo formáte **base64** (`b64_json`), nie ako URL. Váš kód dekóduje reťazec base64 na bajty a uloží ich – neexistuje žiadna URL obrázka na stiahnutie.

## Nastavenie

Ukážky môžete spustiť pomocou **Azure OpenAI v Microsoft Foundry** (a `aoai-*` ukážok) alebo pomocou **platformy OpenAI** (a `oai-*` ukážok).

### 1. Vytvorte a nasaďte model

V Azure vyberte nasadenie `gpt-image-2.5-flare` po overení presnej verzie, oblasti a životného cyklu uvedených vyššie. Ak ešte nemáte kompatibilný prostriedok, použite [príručku na vytvorenie prostriedku](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) . Pri priamej službe OpenAI si overte prístup k `gpt-image-2.5-flare-2026-09-08`. Požiadavky na obrázky sú spoplatnené; skript priamej služby OpenAI vykoná jednu požiadavku na generovanie a jednu na úpravu.

### 2. Nakonfigurujte svoj `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Tieto hodnoty nájdete na stránke **Nasadenia** vášho prostriedku v [portáli Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Nasadenie obrázkového modelu ponechajte oddelené od `AZURE_OPENAI_DEPLOYMENT`, ktorý používajú iné lekcie na prácu s textom. Samostatné skripty Azure a aplikácia TypeScript stále prijímajú starú premennú ako záložnú možnosť pre existujúce nastavenia určené iba na prácu s obrázkami.

Pri priamej službe OpenAI nastavte `OPENAI_API_KEY`. Skript predvolene používa datovanú snímku Flare; nastavte `OPENAI_IMAGE_MODEL` iba vtedy, ak zámerne vyberáte iný kompatibilný obrazový model, ktorého životný cyklus ste overili.

### 3. Nainštalujte knižnice

Vytvorte súbor `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Potom vytvorte a aktivujte virtuálne prostredie a nainštalujte:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Vytvorenie aplikácie

Vytvorte súbor `app.py` s nasledujúcim kódom. Vygeneruje obrázok a uloží ho ako PNG.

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

Spustite ho pomocou `python app.py`. Súbor PNG sa uloží do priečinka `images/`.

> Každé volanie `images.generate` vytvorí pre rovnakú výzvu iný obrázok – obrazové modely nemajú parameter `temperature` ( (ide o ovládací parameter generovania textu)). Ak chcete dosiahnuť rôznorodosť, jednoducho znova zavolajte API; ak ju chcete obmedziť, spresnite výzvu.

## Úprava obrázkov

`gpt-image` Modely **dokážu upravovať** existujúci obrázok: poskytnite obrázok, voliteľnú **masku** (označujúcu oblasť, ktorú chcete zmeniť)a výzvu opisujúcu požadovanú zmenu. Rovnako ako pri generovaní sa upravené obrázky vracajú vo formáte base64. Maska musí byť súbor PNG menší ako 4 MB, musí mať rovnaké rozmery ako vstupný obrázok a pre oblasť, ktorú chcete zmeniť, musí používať priehľadné pixely.

Tento príklad spustite z priečinka lekcie; použije obrázok salónika a zodpovedajúcu masku v súbore `images/`. Používa rovnakého klienta a nasadenie ako príklad generovania. Použite `images.edit`, nie zastaranú operáciu DALL-E `images.create_variation` .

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
  <img src="../../../translated_images/sk/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/sk/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/sk/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Nastavenie hraníc pomocou metapromptov

Keď už viete generovať obrázky, potrebujete bezpečnostné obmedzenia, aby aplikácia nevytvárala nebezpečný obsah alebo obsah, ktorý nezodpovedá značke. Metaprompt **je** text, ktorý pridáte pred výzvu používateľa, aby obmedzil výstup modelu.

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

Každý obrázok sa teraz vytvára v rámci hraníc určených metapromptom. Pre viacvrstvovú ochranu to skombinujte s filtrami obsahu zabudovanými v Microsoft Foundry.

## Zadanie – potešme študentov

Študenti Edu4All potrebujú obrázky na svoje hodnotenia. Vytvorte aplikáciu, ktorá generuje obrázky **pamiatok** (výber pamiatok je na vás) zasadených do rôznych, kreatívnych prostredí – napríklad známej pamiatky pri západe slnka, ktorú obdivuje dieťa.

Vyskúšajte si to a potom porovnajte výsledok s referenčnými riešeniami:

- **Riešenie v jazyku Python (pre Azure) riešenie:** Porovnajte svoju prácu so súborom [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Aplikácia v jazyku Python (pre Azure) aplikácia:** Pozrite si kompletný príklad generovania v súbore [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Aplikácia v jazyku Python (pre OpenAI) aplikácia:** Pozrite si príklad pre priamu službu OpenAI v súbore [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **Aplikácia v TypeScripte (pre Azure) aplikácia:** Pozrite si [projekt na generovanie obrázkov](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **..NET (pre Azure) poznámkový blok:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) naďalej používa staršiu cestu SDK. Kontrakt požiadaviek Flare a jeho behové prostredie je ešte potrebné overiť; pri tejto migrácii použite príklad v1 v Pythone alebo TypeScripte.

Ak si chcete precvičiť postup s návodom, prejdite si poznámkové bloky v priečinku [Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` pre Azure alebo `oai-assignment.ipynb` pre OpenAI.

## Výborne! Pokračujte v učení

Po dokončení tejto lekcie si pozrite našu [kolekciu vzdelávacích materiálov o generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a ďalej si rozširujte znalosti generatívnej AI!

Pokračujte v učení v lekcii 10.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->