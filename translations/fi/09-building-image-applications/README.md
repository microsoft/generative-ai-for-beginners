# Kuvageneraattorisovellusten rakentaminen

[![Kuvageneraattorisovellusten rakentaminen](../../../translated_images/fi/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM-mallien mahdollisuudet eivät rajoitu pelkkään tekstintuotantoon. Voit myös luoda kuvia tekstikuvausten pohjalta. Kuvien käyttö medteknologiassa, arkkitehtuurissa, matkailussa, pelikehityksessä, markkinoinnissa ja monilla muilla aloilla on hyödyllistä. Tässä oppitunnissa tutustumme tämän päivän **GPT Image** -malleihin ja rakennamme kuvageneraattorisovelluksen.

## Johdanto

Kuvagenerointi mahdollistaa luonnollisen kielen kehotteen muuttamisen kuvaksi. Tässä oppitunnissa työskentelemme OpenAI:n **`gpt-image`** -malliperheen kanssa – nykyisen sukupolven kuvamallit, jotka ovat saatavilla **[Microsoft Foundryssä](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** ja OpenAI-alustalla. Nämä mallit korvaavat vanhemmat DALL·E-mallit (DALL·E 2/3 ovat vanhentuneita).

Oppitunnin aikana käytämme kuvitteellista startup-yritystä, **Edu4All**, joka kehittää oppimisvälineitä. Tiimi haluaa luoda kuvituksia tehtäviin ja opiskelumateriaaleihin.

## Oppimistavoitteet

Oppitunnin lopussa pystyt:

- Selittämään, mitä kuvagenerointi on ja missä sitä voi hyödyntää.
- Ymmärtämään `gpt-image` -malliperheen ja sen erot vanhoihin DALL·E-malleihin verrattuna.
- Rakentamaan kuvageneraattorisovelluksen Pythonilla (ja TypeScriptillä / .NETillä).
- Muokkaamaan kuvia ja käyttämään turvarajauksia metakehotteiden avulla.

## Mikä on kuvagenerointi?

Kuvagenerointimallit luovat kuvia tekstikehotteesta. Nykyaikaiset mallit, kuten `gpt-image`, perustuvat muunnin- ja diffuusiotekniikoihin: malli oppii tekstin ja kuvien välisen suhteen harjoitteluvaiheessa, minkä jälkeen se annettua kehotetta käyttäen iteratiivisesti "poistaa kohinaa" satunnaisesta melusta luodakseen kuvan, joka vastaa kuvausta.

Kaksi tunnettuja kuvamalliperhettä ovat:

- **`gpt-image` (OpenAI)** – nykyinen sukupolvi, jota käytämme tässä oppitunnissa. Tukee tekstistä kuvaan -generaatiota ja kuvien muokkausta (maalausta maskin avulla).
- **Midjourney** – suosittu kolmannen osapuolen malli omalla palvelullaan ja Discord-pohjaisella työnkululla.

> Vanhemmat OpenAI:n kuvamallit - **DALL·E 2** ja **DALL·E 3** - ovat vanhentuneita. DALL·E 3 ei ole enää saatavilla uusiin käyttöönottoihin, ja ominaisuudet kuten `create_variation` löytyivät vain DALL·E 2:sta. Käytä `gpt-image` -malleja uusissa sovelluksissa.

### Minkä `gpt-image` -mallin pitäisi valita?

**Elinkaarikatsaus, 11. joulukuuta 2026:** Python- ja TypeScript-esimerkeissä käytetään nyt **`gpt-image-2.5-flare`**, käyttäen alla kuvattuja luonti- ja muokkauspyyntöjen muotoja. Flare on nopea, jokapäiväinen kuvavaihtoehto; käytämme keskitasoista laatua kalliimman enimmäisasetuksen sijaan. Tämä siirtymä poistaa suoran OpenAI `gpt-image-2` sulkemisen, mutta se ei takaa **sitä, ettei käytöstä poistamista tapahdu 11. kesäkuuta 2027 mennessä**. Azurella ja suoralla OpenAI-palvelulla on eri aikataulut.

| Malli | Huomautukset |
| --- | --- |
| **`gpt-image-2.5-flare`** | Uusi esimerkkivalinta. Azuren yleisessä aikataulussa mainitaan versio `2026-09-09`, GA ja käytöstäpoisto 9. syyskuuta 2027; sen Images API -viitteessä mainitaan snapshot `2026-09-08`. Tarkista tarkka käyttöönoton versio ja SKU sen sijaan, että pitäisit näitä päivämääriä keskenään vaihtokelpoisina. Direct OpenAI käyttää snapshotia `gpt-image-2.5-flare-2026-09-08`, eikä tarkistetussa aikataulussa ole ilmoitettu sen sulkemisesta; tämä ei ole kuuden kuukauden takuu. |
| `gpt-image-2` | Aiempi esimerkkivalinta. Azure-versio `2026-04-21` poistuu käytöstä 21. lokakuuta 2027. Direct OpenAI on merkinnyt sen vanhentuneeksi ja sulkee sen 10. helmikuuta 2027. |
| `gpt-image-2.5-sunburst` | Toinen aikataulussa mainittu Azuren GA-vaihtoehto. Tätä ei tarvita tässä harjoituksessa; arvioi sen kustannukset ja laatu ennen vaihtamista. |
| `gpt-image-1.5` | Azuren käytöstäpoisto 16. kesäkuuta 2027 jättää määräajan jälkeen vain viisi päivää, eikä takaa, ettei mallia merkitä vanhentuneeksi. Direct OpenAI sulki sen 1. joulukuuta 2026. |
| `gpt-image-1-mini` | Azure poistaa sen käytöstä 7. huhtikuuta 2027; Direct OpenAI sulki sen 1. joulukuuta 2026. Se ei korvaa tämän aikavälin vaihtoehtoa. |
| `gpt-image-1` | Azuren esikatselutarjous poistui käytöstä 28. lokakuuta 2026. Älä ota sitä käyttöön. |

Azure dokumentoi Flarea v1:n [generointipäätepisteessä](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) ja [muokkauspäätepisteessä](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Molemmat hyväksyvät `1024x1024`, `quality="medium"` ja `output_format="png"` ja palauttavat base64-muotoista kuvadataa. Älä lähetä vanhaa `response_format` parametria. [OpenAI-mallikortti](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) vahvistaa suoran OpenAI-tilannevedoksen generoinnin, muokkauksen ja inpainting-toiminnon.

Suorita ennen käyttöönottoa [palveluntarjoajan elinkaaren arviointi](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), mukaan lukien uusille asiakkaille asetetut käytöstäpoistopäivät, alueellinen saatavuus ja kustannukset. API-muodot tarkistettiin dokumentaation ja offline-testien avulla, ei live-ympäristöön tehtävän levykuvan käyttöönoton yhteydessä.

**Live-labra pysyy estettynä tämän tarkasteluikkunan ajan.** Yhtään Flare-merkintää ei
palautettu tarkistetun testiresurssin alueellisesta luettelosta, eikä kuvamallia ollut
otettu käyttöön. OpenAI:n kuvakäytännössä edellytetään vähintään kolmen kuukauden käytöstäpoistoilmoitusta
ei kuutta kuukautta. Alla olevat ohjeet säilyttävät generointi- ja
muokkausharjoituksen erikseen hyväksyttyä käyttöönottoa varten; eivät keinotekoiset PNG-tavut
eivätkä Foundry Localin tekstintuotanto varmista tämän kuvantamislaboratorion toimivuutta.

> **Tärkeää:** `gpt-image` -mallit palauttavat luodun kuvan **base64-muodossa** (`b64_json`), eivät URL-osoitteena. Koodisi dekoodaa base64-merkkijonon tavuiksi ja tallentaa sen – latauslinkkiä kuvalle ei ole.

## Ympäristön valmistelu

Voit suorittaa esimerkit sekä **Azure OpenAI:n Microsoft Foundryssä** ( `aoai-*` -esimerkit) että **OpenAI-alustalla** ( `oai-*` -esimerkit).

### 1. Luo ja ota käyttöön malli

Valitse Azuressa `gpt-image-2.5-flare` käyttöönotto tarkistettuasi ensin yllä mainitun tarkan version, alueen ja elinkaaren. Käytä [resurssin luomisopasta](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) jos sinulla ei vielä ole yhteensopivaa resurssia. Suoraa OpenAIta käytettäessä varmista, että sinulla on käyttöoikeus kohteeseen `gpt-image-2.5-flare-2026-09-08`. Kuvapyynnöistä veloitetaan; suoran OpenAI:n komentosarja tekee yhden generointipyynnön ja yhden muokkauspyynnön.

### 2. Määritä `.env`-tiedostosi

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Löydät nämä arvot resurssisi **Käyttöönotot** -sivulta [Foundry-portaalissa](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Pidä kuvamallin käyttöönotto erillään muuttujasta `AZURE_OPENAI_DEPLOYMENT`, jota muut oppitunnit käyttävät tekstin käsittelyyn. Itsenäiset Azure-komentosarjat ja TypeScript-sovellus hyväksyvät edelleen vanhan muuttujan varalla olemassa olevissa vain kuvien käyttöönottoihin tarkoitetuissa kokoonpanoissa.

Jos käytät suoraan OpenAI:ta, aseta `OPENAI_API_KEY`. Skripti käyttää oletuksena päivättyä Flare-tilannevedosta; aseta `OPENAI_IMAGE_MODEL` vain, kun valitset tarkoituksella toisen yhteensopivan, elinkaaren osalta tarkistetun kuvamallin.

### 3. Asenna kirjastot

Luo `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Sitten luo ja aktivoi virtuaaliympäristö ja asenna:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Rakenna sovellus

Luo `app.py` seuraavalla koodilla. Se luo kuvan ja tallentaa sen PNG-muodossa.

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

Suorita komennolla `python app.py`. Saat PNG-kuvan tallennettuna kansioon `images/`.

> Jokainen kutsu `images.generate` tuottaa eri kuvan samalla kyselyllä – kuvamalleilla ei ole `temperature`-parametria (se on tekstigeneraation ohjaus). Monipuolisuuden saamiseksi kutsu API uudelleen; monipuolisuuden vähentämiseksi tee kehotteestasi tarkempi.

## Kuvien muokkaus

`gpt-image` mallit voivat **muokata** olemassa olevaa kuvaa: anna kuva ja valinnainen **maski** (joka merkitsee muutettavan alueen), ja kehote, jossa kuvataan muutos. Kuten generoinnissa, muokkaukset palautetaan base64-muodossa. Maskin on oltava alle 4 Mt:n PNG-tiedosto, sen mittojen on vastattava syötekuvan mittoja, ja muutettavalla alueella on käytettävä läpinäkyviä pikseleitä.

Suorita tämä esimerkki oppitunnin hakemistosta, jotta voit käyttää lounge-kuvaa ja siihen sopivaa maskia kohdassa `images/`. Se käyttää samaa asiakasta ja käyttöönottoa kuin generointiesimerkki. Käytä `images.edit`, älä käytöstä poistettua DALL-E `images.create_variation` operaatiota.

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
  <img src="../../../translated_images/fi/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/fi/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/fi/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Rajojen asettaminen metakehotteilla

Kun osaat generoida kuvia, tarvitset turvarajat, jotta sovelluksesi ei tuota epäasiallista tai brändistä poikkeavaa sisältöä. **Metakehotteessa** on tekstiä, jonka lisäät käyttäjän kehotteen eteen rajoittaaksesi mallin tuloksia.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# välitä `prompt` client.images.generate(...) -metodille
```

Jokainen kuva generoidaan nyt metakehotteen asettamien rajojen sisällä. Yhdistä tämä Microsoft Foundryn sisältösuodattimiin syväsuojaa varten.

## Tehtävä – anna apua opiskelijoille

Edu4Allin opiskelijat tarvitsevat kuvia arviointeihinsa. Rakenna sovellus, joka generoi kuvia **muistomerkeistä** (mitkä muistomerkit valitset, on sinun päätettävissä) eri luovissa tilanteissa – esimerkiksi tunnettu maamerkki auringonlaskussa lapsen katsellessa.

Kokeile itse ja vertaa referenssiratkaisuihin:

- **Python (Azure) ratkaisu:** Vertaa työtäsi tiedostoon [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) sovellus:** Tutustu koko generointiesimerkkiin tiedostossa [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) sovellus:** Katso suora OpenAI-esimerkki tiedostossa [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) sovellus:** Tutustu [kuvien luontiprojektiin](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) muistikirja:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) säilyttää vanhemman SDK-polun. Sen Flare-pyyntösopimus ja ajonaikainen ympäristö on vielä validoitava; käytä tässä migraatiossa Pythonin tai TypeScriptin v1-esimerkkiä.

Ohjattua harjoittelua varten käy läpi muistikirjat [Python-kansiosta](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Azurea varten tai `oai-assignment.ipynb` OpenAI:ta varten.

## Hienoa työtä! Jatka oppimista

Kun olet suorittanut tämän oppitunnin, tutustu [Generative AI Learning -kokoelmaamme](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ja jatka generatiivisen tekoälyn osaamisesi kehittämistä!

Siirry oppitunnille 10 jatkaaksesi oppimista.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->