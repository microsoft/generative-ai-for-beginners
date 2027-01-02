# LLM-palveluntarjoajan valinta ja määritys 🔑

Tehtävät **voidaan** myös määrittää käyttämään yhtä tai useampaa suurta kielimallia (LLM) tuettuja palveluntarjoajia, kuten OpenAIta, Azurea tai Hugging Facea, kautta. Ne tarjoavat _ylläpidetyn päätepisteen_ (API) johon pääsemme ohjelmallisesti oikeilla tunnistetiedoilla (API-avaimella tai tunnuksella). Tällä kurssilla käsittelemme seuraavia palveluntarjoajia:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) monipuolisine malleineen, mukaan lukien keskeinen GPT-sarja.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) OpenAI-malleille, joissa painotetaan yrityskäyttövalmiutta
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI-, Meta-, Mistral-, Cohere- ja Microsoft-malleille sekä muille malleille; tunnistautuminen Microsoft Entra ID:llä tai resurssin API-avaimella sen mukaan, mitä päätepiste tukee
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) avoimen lähdekoodin malleille ja päättelypalvelimelle
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) tai [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) paikallista päättelyä varten alkuperäisten latausten jälkeen, erillisillä mallin/suoritustuen tarkistuksilla

**Näitä harjoituksia varten tarvitset omat tilisi**. Tehtävät ovat valinnaisia, joten voit valita kiinnostuksesi mukaan yhden, kaikki tai ei yhtäkään palveluntarjoajaa. Rekisteröitymiseen liittyviä ohjeita:

| Rekisteröityminen | Hinta | API-avain | Leikkikenttä | Huomautukset |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Hinnoittelu](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projektikohtainen](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Ei koodia, verkko](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Saatavilla useita malleja |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Hinnoittelu](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK:n pika-aloitus](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studion pika-aloitus](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Käyttöoikeutta on haettava etukäteen](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Hinnoittelu](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projektin määritys](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry-leikkikenttä](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-tilaus vaaditaan; tarkista mallin/työkalumaksut, kokeilukelpoisuus ja kiintiöt |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Hinnoittelu](https://huggingface.co/pricing) | [Käyttöoikeustunnukset](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chatissa on rajallinen määrä malleja](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Suoritetaan laitteellasi; laitteistoa ja/tallennustilaa tarvitaan | Ei vaadita | [Paikallinen CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Esiversio; offline-päättely latausten jälkeen, ei vastaa pilvi-APIa |
| | | | | |

Määritä tämä tietovarasto alla olevien ohjeiden mukaan _eri palveluntarjoajien_ kanssa käytettäväksi. Tiettyä palveluntarjoajaa vaativien tehtävien tiedostonimessä on jokin seuraavista tunnisteista:

- `aoai` - vaatii Azure OpenAI -päätepisteen ja avaimen
- `oai` - vaatii OpenAI-päätepisteen ja avaimen
- `hf` - vaatii Hugging Face -tunnuksen
- `githubmodels` - vanha tiedostonimen etuliite; nämä esimerkit käyttävät Microsoft Foundry Models -palvelua. Useimmat vaativat avaimen; erillinen Lesson 06:n Python-reseptiskripti tukee myös Entra ID:tä.

Voit määrittää yhden, ei yhtäkään tai kaikki palveluntarjoajat. Niihin liittyvät tehtävät antavat virheilmoituksen vain, jos tunnistetiedot puuttuvat.

## Mallien elinkaaren tarkastelu

Tarkista ennen käyttöönottoa, että valitsemasi malli on saatavilla niin kauan kuin tarvitset sitä. **Käytöstä poistaminen** voi estää uusia oppijoita ottamasta mallia käyttöön, vaikka olemassa olevat käyttöönotot toimisivat edelleen; **käytöstä poistaminen kokonaan** lopettaa päättelyn. Tämä tarkastelu tehtiin **11. joulukuuta 2026** oppimisjaksoa varten, joka päättyy **11. kesäkuuta 2027**.

Alla olevat valinnat perustuvat tällä hetkellä julkaistuihin tietoihin, eivät lupaukseen siitä, etteivät palveluntarjoajat julkaisisi uusia ilmoituksia. Azuren ja suoran OpenAI-palvelun aikataulut eroavat toisistaan. Tarkista tarkka mallin **versio**, isännöintipalvelu, alue ja käyttöönoton tyyppi (tapa, jolla Azure tarjoaa mallisi ja laskuttaa siitä), sen sijaan että luottaisit pelkkään mallin nimeen.

| Esimerkkipolku | Valinta tai olemassa oleva rajoitus | Tarkastelun tulos |
| --- | --- | --- |
| Azure/Foundry-teksti, Responses API | `gpt-6-luna`, versio `2026-09-22` | **Normaalikäytännön mukainen elinkaaren aikaraja täyttyy; rajatut reaaliaikaiset tekstitarkistukset läpäistiin.** Sen varmennettu yleisen saatavuuden julkaisu **22. syyskuuta 2026** sekä Azuren 12 kuukauden käytäntö antavat **käytännöstä johdetuksi käytöstäpoistorajaksi 22. syyskuuta 2027**. Erikseen aikataulun mukainen käytöstäpoisto on **11. maaliskuuta 2028**, minkä aikataulu ja Models API vahvistavat. Molemmat ajankohdat ovat tarkastelun katkaisupäivän jälkeen; elinkaaripäivät eivät kuitenkaan vahvista koko harjoituskokonaisuutta. Katso alla oleva savutestin laajuus. |
| Lämpötilaharjoitukset, oppitunnit 04/06 | `gpt-6-luna` Chat Completionsin kautta | Aseta `reasoning_effort="none"` ja käytä `max_completion_tokens`. Otannan säätimet ovat edelleen osa harjoitusta; tämä ei ole yleispätevä sääntö kaikille päättelymalleille. |
| Suora OpenAI-teksti, Responses API | `gpt-6-luna` | Aktiivinen, eikä tarkistetussa aikataulussa ole ilmoitettu käytöstäpoistosta; tämä ei yksinään **takaa kuuden kuukauden käyttöä ilman käytöstäpoistoa**. Suora OpenAI `gpt-5-mini` poistuu käytöstä **11. joulukuuta 2026**, toisin kuin Azuren aikataulussa. |
| Azuren upotukset, mukaan lukien oppitunti 20 | `text-embedding-3-small`, versio `1` | Tällä hetkellä yleisesti saatavilla; aikataulun mukainen käytöstäpoisto **9. helmikuuta 2028** tukee päättelyjaksoa tilaajille, jotka ottavat mallin käyttöön käyttöoikeuden ollessa voimassa. **Saatavuutta uusille tilauksille koko oppimisjakson ajan ei ole vahvistettu.** Myöhempi käytöstäpoistopäivä ei pidennä uusien asiakkaiden käyttöoikeutta. Käytä asiakirjoissa ja kyselyissä yhtä käyttöönottoa ja sitä vastaavia ulottuvuuksia; rakenna kaikki tallennetut vektorit ja indeksit uudelleen, kun vaihdat mallia. |
| Kuvien luonti, oppitunti 09 | Python/TypeScript: `gpt-image-2.5-flare` v1 Images API:n kautta | **Estetty tiukan elinkaarivaatimuksen takia; vain offline-siirto on mahdollinen.** Azuren aikataulussa on versio `2026-09-09` ja käytöstäpoisto **9. syyskuuta 2027**, kun taas API-viitteessä on tilannevedos `2026-09-08`; nämä eivät ole keskenään vaihdettavissa. Tarkistetun resurssin alueellisessa luettelossa ei ollut Flare-merkintää. Suorassa OpenAI-palvelussa on tilannevedos `gpt-image-2.5-flare-2026-09-08` ilman ilmoitettua käytöstäpoistoa, mutta kuvamalleille taataan vain kolmen kuukauden vähimmäisilmoitusaika ennen käytöstäpoistoa. .NET SDK -polkua ei ole vielä validoitu. |
| SFT-koulutus, oppitunti 18 | Olemassa oleva `gpt-4.1-mini` harjoitus | **Estetty.** Suoran OpenAI-palvelun itsepalveluna tehtävän hienosäädön tarjonta päättyy **15. joulukuuta 2026**. Azure ilmoittaa koulutuksen käytöstäpoiston tapahtuvan aikaisintaan **14. huhtikuuta 2027** (nykyisille asiakkaille) ja hienosäädettyjen käyttöönottojen käytöstäpoiston **14. lokakuuta 2027**; nämä ovat eri lupauksia. Pelkkään päättelyyn tarkoitettu malli ei korvaa SFT-mallia. |
| Mistral-tekstin luonti, oppitunti 20 | Olemassa olevat Mistral Small- ja/Large-harjoitukset | **Estetty.** `mistral-small-2503` on vanhentunut, ja sen käytöstäpoisto tapahtuu **15. helmikuuta 2027**. `Mistral-Large-3` on esiversio, jolle ei ole julkaistu käytöstäpoistopäivää. Suositeltu Small-korvaaja käyttää hallittua laskentaa, eikä sen ole vahvistettu olevan suoraan korvaava vaihtoehto. |
| Metan isännöity päättely, oppitunti 21 | Olemassa olevat Llama 3.3/4 -tarjousta | **Estetty.** Näiden isännöityjen tarjousten käytöstäpoisto tapahtuu **3. helmikuuta 2027**. Metan korvaaminen toisen julkaisijan mallilla muuttaisi oppitunnin tavoitetta. |
| Muut isännöidyt luettelon esimerkit | Phi-4-perhe; Cohere v3 -upotukset | **Eivät ole vaihtoehtoja tälle aikajaksolle.** Isännöityjen Phi-4-tarjousten käytöstäpoisto tapahtuu **17. tammikuuta 2027**; Cohere v3 -upotustarjousten käytöstäpoisto tapahtuu **15. helmikuuta 2027**. Nämä päivät eivät koske paikallisesti ladattuja painoja. |
| Ladatut mallit/tokenisaattorit, oppitunti 19 ja oppitunnin 20 paikalliset osat/21 | Paikalliset painot ja tokenisaattoritiedostot | Isännöidyn tarjouksen käytöstäpoisto ei **poista käytöstä** näitä latauksia. Tarkista lisenssi, laitteisto ja paikallinen suoritusaika erikseen; tässä ei taata, että lataukset pysyvät saatavilla. |
| Foundry Local, oppitunnin 19 diagnostiikka | CLI `0.14.0`, välimuistiin tallennetut `Phi-4-mini-instruct-generic-cpu:5` | CLI- ja OpenAI SDK -tekstipyynnöt palauttivat ei-tyhjiä vastauksia. **Kuuden kuukauden tukihyväksyntä on edelleen estetty:** CLI:n/REST API on esiversio, ja sen dokumentaatio sallii rikkovat muutokset ilman ennakkoilmoitusta. Tämä on näyttöä tämänhetkisestä tekstipolusta, ei lupaus elinkaaresta eikä koko oppitunnin validointi. |

Vertailun vuoksi Azuren `gpt-5-mini` versio `2025-08-07` on tällä hetkellä yleisesti saatavilla, ja sen
aikataulun mukainen päättelyn käytöstäpoisto on **13. heinäkuuta 2027**. Päivä on tarkastelun katkaisupäivän jälkeen,
mutta se ei kerro, milloin käytöstäpoisto alkaa uusille asiakkaille. Suora OpenAI-palvelu
ilmoitti käytöstä poistamisesta `gpt-5-mini` / `gpt-5-mini-2025-08-07` päivänä **11. kesäkuuta 2026**
ja ilmoittaa käytöstäpoistopäiväksi **11. joulukuuta 2026**. Kumpaakaan aikataulua ei voi korvata
toisella. OpenAI:n aktiivisille yleiskäyttöisille malleille taataan vähintään kuuden kuukauden
käytöstäpoistoilmoitus turvallisuuteen ja/vaatimustenmukaisuuteen liittyviä poikkeuksia lukuun ottamatta; tämä ei ole lupaus siitä,
ettei käytöstäpoistosta ilmoiteta.

Alkuperäinen vain luku -tarkistus ei löytänyt mallien käyttöönottoja. Erillisen hyväksynnän jälkeen
**rajatuissa reaaliaikaisissa tarkistuksissa läpäistiin 7 teksti- ja 4 upotuspyyntöä** väliaikaisia käyttämällä
Azure- `gpt-6-luna` ja `text-embedding-3-small` käyttöönottoja. Kyseessä oli **savutesti** eli
pieni, ajallisesti rajattu testi valituista toiminnoista, ei koko oppitunnin suoritus. Molemmat
väliaikaiset käyttöönotot poistettiin testauksen jälkeen.

Tarkistuksissa testattiin avaimetonta Lesson 06 -reseptiä, valittuja Lesson 04
apufunktioita, Lesson 08:n upotusvertailua sekä pieniä keskustelun/funktio-API-koetestejä.
Ne eivät **validoi** kaikkia esimerkin toimintopolkuja, kokonaisia muistikirjoja, TypeScript-
esimerkkejä tai koko kurssia. Muistikirjan apufunktiot tarkistettiin testaajan toimittamalla Entra ID -asiakasohjelmalla
eikä niiden avainpohjaisilla määrityssoluilla. Avaimeen perustuvat määritykset
eivät ole yhteensopivia resurssien kanssa, joissa API-avaimet on poistettu käytöstä, ellei niitä erikseen
mukauteta. Pidä oikean tilin, resurssin ja päätepisteen tiedot yksityisinä, kun jaat
tuloksia.

Käytä yhdessä [Foundryn käytöstäpoistoaikataulua](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [elinkaarikäytäntöä](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst), ja [OpenAI-palvelun suoria käytöstäpoistoilmoituksia](https://developers.openai.com/api/docs/deprecations) . Azuren vakiokäytännössä käytöstäpoisto alkaa 12 kuukauden kuluttua ja käytöstä poistaminen tapahtuu 18 kuukauden kuluttua, julkaisijakohtaisin poikkeuksin. Älä laske tarkkaa käytöstäpoistopäivää malliversion merkkijonosta äläkä oleta, että myöhempi käytöstäpoistopäivä pidentää uusien asiakkaiden käyttöoikeutta.

Azuren Luna-mallin osalta [virallinen yleisen saatavuuden julkaisu ilmoittaa](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) ajankohdaksi **22. syyskuuta 2026** riippumatta version merkkijonosta. Kun käytännön 12 kuukautta lisätään tähän päivään, saadaan **22. syyskuuta 2027**. Tämä on käytännöstä johdettu raja, ei erikseen julkaistu mallikohtainen käytöstäpoistopäivä. Pidä aikataulun mukainen käytöstäpoistopäivä **11. maaliskuuta 2028** erillään äläkä laske sitä uudelleen. Normaalikäytännön mukaiset sitoumukset riittävät tämän tarkastelun suunnittelun pohjaksi; ne eivät poista alueellisia kapasiteettirajoituksia tai poikkeuksellisia tietoturvasyistä tehtäviä käytöstäpoistoja.

Azure määrittelee nykyisen asiakkaan **tilauksen ja tarkan malliversion** perusteella: tilauksen on täytynyt ottaa versio käyttöön aiemmin. Uusi tilaus samassa vuokraajassa ei peri käyttöoikeutta. Tämä on tärkeää upotusten kannalta: tällä hetkellä käyttöoikeuden piirissä olevan version käyttöönotto tukee sen jatkuvaa käyttöä aikataulun mukaiseen käytöstäpoistoon asti, mutta ei kerro, milloin tuleva oppija voi ottaa sen käyttöön uudessa tilauksessaan.

• **Tarkista käyttöönotto**: Tarkista `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` ja kunkin SKU:n tila `deprecationDate` Models APIssa [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). [Elinkaarikäytännön täydellinen API-kuvaus](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) määrittelee nimenomaisesti `GenerallyAvailable` yleisesti saatavilla olevaksi, `Deprecating` vanhentuneeksi mutta edelleen nykyisille asiakkaille toimivaksi ja `Deprecated` käytöstä poistetuksi. Tarkastele tilaa ja päivämääriä yhdessä: `deprecation.inference` on päättelyn käytöstäpoistoraja, ei uusien asiakkaiden käytöstäpoiston alkamispäivä. Vertaa nykyiseen aikatauluun ja erottele julkaistut päivämäärät, käytännöstä johdetut rajat ja vielä selvittämättömät päivämäärät.
• **Tarkista pyyntö**: Varmista [Responses-tuki](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [päättely- ja otantaparametreille](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst), sekä [GPT-6:n siirto-ohjeet](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). Lyhyissä, token-määrältään rajoitetuissa esimerkeissämme päättely poistetaan käytöstä, jotta pieni budjetti tuottaa näkyvää tekstiä. Älä korvaa `max_tokens` arvolla `max_output_tokens`.
• **Kokeile pientä esimerkkiä**: Tarkista omassa käyttöönotossasi edustavat kehotteet, funktiokutsut, upotukset ja kuvatuotokset ennen kuin suoritat kokonaisen oppitunnin. Paikalliset syntaksi- tai valetun pyynnön testit eivät todista palvelun saatavuutta, vastausten laatua tai kustannuksia. Mallikortissa [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) kuvataan kustannustehokkaaksi vaihtoehdoksi; tarkista palveluntarjoajasi todelliset hinnat ja kiintiöt.
• **Pidä määritykset yksityisinä**: Lisää oikeat avaimet ja päätepisteet vain sivuutettavaan `.env`tiedostoon. Käytä lähdekoodissa, kuvakaappauksissa ja muistikirjan tulosteissa paikkamerkkejä. Tarkista elinkaaripäivät uudelleen ennen jokaista kurssin suoritusta ja seuraa palveluntarjoajan ilmoituksia.

## Luo `.env` tiedosto

Oletamme, että olet jo lukenut yllä olevat ohjeet, rekisteröitynyt sopivan palveluntarjoajan käyttäjäksi ja hankkinut tarvittavat todennustunnistetiedot (API_KEY tai tunnisteen). Azure OpenAI -palvelun tapauksessa oletamme, että sinulla on myös käyttökelpoinen Azure OpenAI Service -käyttöönotto (päätepiste) ja vähintään yksi GPT-malli käyttöönotettuna keskustelujen täydentämistä varten.

Seuraavaksi määritetään **paikalliset ympäristömuuttujat** seuraavasti:

1. Etsi juurikansiosta `.env.copy` tiedosto, jonka sisältö on suunnilleen seuraavanlainen:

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

2. Kopioi tämä tiedosto kohteeseen `.env` alla olevalla komennolla. Tämä tiedosto on _gitignore-listattu_, salaisuuksien suojaamiseksi.

   ```bash
   cp .env.copy .env
   ```

3. Täytä arvot (korvaa oikealla puolella olevat paikkamerkit `=`) kuten seuraavassa osiossa kuvataan.

4. (Vaihtoehto) Jos käytät GitHub Codespacesia, voit tallentaa ympäristömuuttujat _Codespaces-salaisuuksina_ jotka liittyvät tähän tietovarastoon. Tällöin sinun ei tarvitse määrittää paikallista .env-tiedostoa. **Huomaa kuitenkin, että tämä vaihtoehto toimii vain, jos käytät GitHub Codespacesia.** Jos käytät sen sijaan Docker Desktopia, sinun on silti määritettävä .env-tiedosto.

## Täytä `.env` tiedosto

Katsotaanpa nopeasti muuttujien nimiä, jotta ymmärrämme, mitä ne tarkoittavat:

| Muuttuja  | Kuvaus  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Tämä on käyttäjän käyttöoikeustunniste, jonka määritit profiilissasi |
| OPENAI_API_KEY | Tämä on valtuutusavain palvelun käyttämiseen muissa kuin Azure OpenAI -päätepisteissä |
| OPENAI_IMAGE_MODEL | Valinnainen kuvakaappauksen ohitus suoraa OpenAI-komentosarjaa varten; tarkista sen elinkaari erikseen Azuren elinkaaresta |
| AZURE_OPENAI_API_KEY | Tämä on kyseisen palvelun käyttämiseen tarvittava valtuutusavain |
| AZURE_OPENAI_ENDPOINT | Tämä on Azure OpenAI -resurssin käyttöönotettu päätepiste |
| AZURE_OPENAI_DEPLOYMENT | Tämä on _tekstin generoinnin_ mallin käyttöönoton päätepiste |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Tämä on _tekstin upotusten_ mallin käyttöönoton päätepiste |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Tämä on erillinen _kuvien generoinnin_ käyttöönoton nimi, jota oppitunnissa 09 käytetään |
| AZURE_INFERENCE_ENDPOINT | Tämä on Microsoft Foundry -resurssisi peruspäätepiste (esim. `https://<resource-name>.services.ai.azure.com`), jota käytetään Microsoft Foundry -malleissa. Esimerkeissä siihen lisätään `/openai/v1/` sen perään |
| AZURE_INFERENCE_CREDENTIAL | Resurssin API-avain avainpohjaisiin Microsoft Foundry -esimerkkeihin, vain jos se on sallittua |
| AZURE_INFERENCE_AUTH | Vain itsenäinen oppitunnin 06 Python-esimerkki lukee tämän valinnaisen valitsimen: `key` (oletus) tai `entra`. Se ei muuta muita muistikirjoja tai sovelluksia. |
| AZURE_INFERENCE_CHAT_MODEL | Käyttöönoton nimi lämpötilaharjoituksia ja itsenäistä oppitunnin 06 reseptikomentosarjaa varten, jossa käytetään `gpt-6-luna` päättely poistettuna käytöstä |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Käyttöönoton nimi oppitunnin 20 upotuksille; käytä samaa mallia asiakirjoille ja kyselyille |
| | |

Huomautus: Azure OpenAI -käyttöönoton muuttujat pitävät teksti-, upotus- ja kuvamallit erillään. Noudata kunkin määrityksen yhteydessä mallia ja sen elinkaarta koskevia ohjeita; tekstikäyttöönotolla ei voi luoda kuvia.

## Azure OpenAI -palvelun määrittäminen: portaalista

> **Huomautus:** Azure OpenAI Service on nyt osa palvelua [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resurssit ja käyttöönotot näkyvät edelleen Azure-portaalissa, mutta mallien päivittäinen hallinta (käyttöönotot, leikkikenttä ja valvonta) tapahtuu nyt Foundry-portaalissa vanhan erillisen ”Azure OpenAI Studion” sijaan.

Azure OpenAI -päätepisteen ja avaimen arvot löytyvät [Azure-portaalista](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) joten aloitetaan sieltä.

1. Siirry [Azure-portaaliin](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Valitse **Avaimet ja päätepiste** vasemmalla olevasta sivupalkista (valikosta).
1. Napsauta **Näytä avaimet** – näet seuraavat arvot: KEY 1, KEY 2 ja Endpoint.
1. Käytä KEY 1 -arvoa muuttujassa AZURE_OPENAI_API_KEY
1. Käytä Endpoint-arvoa muuttujassa AZURE_OPENAI_ENDPOINT

Seuraavaksi tarvitsemme niiden käyttöönottamiemme mallien päätepisteet.

1. Napsauta **Mallien käyttöönotot** vasemmalla olevan sivupalkin (valikkokohtaa) Azure OpenAI -resurssin kohdalla.
1. Napsauta kohdesivulla **Siirry Microsoft Foundry -portaaliin** (tai **Hallitse käyttöönottoja**, resurssityypistäsi riippuen)

Tämä vie sinut Microsoft Foundry -portaaliin, josta löydämme alla kuvatut muut arvot.

## Azure OpenAI -palvelun määrittäminen: Microsoft Foundry -portaalista

1. Siirry [Microsoft Foundry -portaaliin](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **resurssisi kautta** yllä kuvatulla tavalla.
1. Napsauta **Käyttöönotot** välilehteä (vasemman reunan) sivupalkista, niin näet käyttöön otetut mallit.
1. Jos haluamaasi mallia ei ole otettu käyttöön, valitse **Ota malli käyttöön** ottaaksesi sen käyttöön [malliluettelosta](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Tarvitset _tekstin generointiin tarkoitetun_ mallin – käytä **gpt-6-luna**, versiota **2026-09-22**, kun olet tehnyt yllä kuvatut elinkaaritarkistukset.
1. Tarvitset _tekstin upotuksiin tarkoitetun_ mallin – suosittelemme mallia **text-embedding-3-small**

Päivitä nyt ympäristömuuttujat vastaamaan käytettyä _käyttöönoton nimeä_ . Nimi on yleensä sama kuin mallin nimi, ellet ole muuttanut sitä erikseen. Esimerkiksi arvosi saattavat olla seuraavat:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Muista tallentaa .env-tiedosto, kun olet valmis**. Voit nyt sulkea tiedoston ja palata muistikirjan suorittamista koskeviin ohjeisiin.

## OpenAI-palvelun määrittäminen: profiilista

OpenAI API -avaimesi löytyy [OpenAI-tililtäsi](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Jos sinulla ei ole tiliä, voit rekisteröityä ja luoda API-avaimen. Kun sinulla on avain, voit lisätä sen `OPENAI_API_KEY` muuttujaan `.env` tiedostossa.

## Hugging Face -palvelun määrittäminen: profiilista

Hugging Face -tunnuksesi löytyy profiilisi osiosta [Käyttöoikeustunnukset](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Älä julkaise tai jaa näitä julkisesti. Luo sen sijaan uusi tunniste tätä projektia varten ja kopioi se `.env` tiedoston `HUGGING_FACE_API_KEY` muuttujaan. _Huomautus:_ Teknisesti kyseessä ei ole API-avain, mutta sitä käytetään todennukseen, joten käytämme yhdenmukaisuuden vuoksi samaa nimeämiskäytäntöä.

## Microsoft Foundry -mallien määrittäminen: portaalista

> **Huomautus:** Microsoft Foundry Models tarjoaa usean palveluntarjoajan malliluettelon. Käyttö ei välttämättä ole ilmaista: tarkista tilauksen laskutus, mallien hinnoittelu ja kiintiöt. Kurssin nykyisissä esimerkeissä käytetään tavallista OpenAI SDK:ta resurssin `/openai/v1/` päätepisteen kautta.

1. Siirry [Microsoft Foundryyn](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ja luo (tai avaa) Foundry-projekti.
1. Selaa [malliluetteloa](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ja ota käyttöön `gpt-6-luna` versio `2026-09-22` tuetulla alueella ja käyttöönottotyypillä.
1. Kopioi **resurssin perus-URL-osoite** kohteelle `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, ilman osaa `/models` tai `/api/projects/...`.
1. Hanki avainpohjaista esimerkkiä varten resurssin avain vain, jos organisaatiosi sallii paikallisen/avainpohjaisen todennuksen, ja aseta `AZURE_INFERENCE_CREDENTIAL`. Jos avaimet on poistettu käytöstä, käytä alla olevaa avaimetonta esimerkkiä sen sijaan, että muuttaisit resurssin suojausasetuksia. Esimerkeissä siihen lisätään `/openai/v1/`; jokainen malli tarvitsee silti oman käyttöönoton ja yhteensopivuuden tarkistuksen.

### Oppitunti 06: avaimeton tekstin generointi

Itsenäinen [reseptiesimerkki](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
tukee **Microsoft Entra ID:tä**, , joka käyttää kirjautunutta käyttäjätunnustasi tallennetun mallikohtaisen avaimen sijaan. Näin reseptiharjoitus toimii myös resurssissa, jossa avaimet
on poistettu käytöstä. Muut
esimerkit edellyttävät edelleen niissä dokumentoituja avaimia; `githubmodels-*` tämä valitsin ei siirrä niitä huomaamatta käyttämään muuta todennustapaa.
Käytä käyttäjätunnusta, jolla on oikeus kutsua mallia, esimerkiksi

roolilla **Cognitive Services
OpenAI User** sopivalla resurssin laajuudella, ja noudata
[avaimetonta pyyntöesimerkkiä](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Kirjaudu sisään komennolla `az login` tarvittaessa ja valitse tilauksesi. Järjestelmänvalvojan
on huolehdittava puuttuvista käyttöoikeuksista; tämä esimerkki ei luo rooleja, resursseja tai
käyttöönottoja.

Tietovaraston ohitettuun `.env`tiedostoon asetetaan:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Ensimmäinen arvo valitsee todennustavan. Toinen on resurssin osoite, ei
projektin osoite. Kolmas on **olemassa olevan käyttöönoton nimi**, joka voi olla eri
kuin luettelossa olevan mallin nimi. `AZURE_INFERENCE_CREDENTIAL` ohitetaan Entra-tilassa.

Luo paikallisen asennusoppaan mukainen erillinen oppitunnin 06 Python-ympäristö
ja suorita sitten nämä komennot tietovaraston juuresta:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Esimerkissä käytetään `AzureCliCredential` ja päivitettävää tunnistepalvelua seuraavalle
`https://cognitiveservices.azure.com/.default` laajuudelle. Se tekee yhden laskutettavan
Responses-pyynnön, jonka tulostebudjetti on rajattu. Säilytä avainpohjainen oletusasetus, jos
käytät olemassa olevaa sallittua avainmääritystä. Virheelliset todennusvalinnat ilmoitetaan
selvästi sen sijaan, että siirryttäisiin käyttämään muuta tunnistetta.

### Oppitunti 17: avaimeton agentin määritys

[Oppitunnissa 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) käytetään **projektin
päätepistettä**, eikä yllä kuvattua resurssin perus-URL-osoitetta. Se edellyttää Python 3.12+:aa (tai .NET 8:n
SDK:ta), mallin käyttöönottoa ja Entra-tunnistetta, jolla on rooli **Foundry User** aiemmin
(nimeltään **Azure AI User**) sopivalla
laajuudella. Resurssin/käyttöönoton luominen edellyttää lisäoikeuksia.
Noudata [Foundry-resurssin pika-aloitusopasta](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Suorita `az login`, valitse tilauksesi ja kopioi sitten oppitunnin 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) seuraavaan tiedostoon `.env` kyseisessä oppituntikansiossa:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Asenna oppitunnin lukitut riippuvuudet sen sijaan, että lisäisit Agent Frameworkin
koko kurssin ympäristöön. Esimerkeissä käytetään Pythonissa `AzureCliCredential` ja .NETissä
`DefaultAzureCredential` . Ota hallittu tunniste käyttöön erikseen tuotantosovelluksia varten. Mallin API-avainta tai GitHub-tunnistetietoja ei tarvita.
Malli-API-avainta tai GitHub-tunnistetietoja ei tarvita.

## Offline-tilassa / paikalliset palveluntarjoajat

Laitteessa tehtävä päättely tarkoittaa, että malli käsittelee kehotteen tietokoneellasi
sen sijaan, että se lähettäisi sen pilviresurssiin. Tästä voi olla hyötyä pienten
kielimallien kokeilemisessa, mutta paikallisen suoritusympäristön asentaminen ei tee kaikista kurssin
tehtävistä yhteensopivia sen kanssa.

Aloita suorittamalla [oppitunnin 19 tekstidiagnostiikka](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
omalla laitteellasi. Foundry Local tarvitsee internetyhteyden mallien ja
suorituspalveluntarjoajien lataamiseen ensimmäisellä käyttökerralla. Sen [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
ja [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
ovat edelleen esikatselussa; kuuden kuukauden tukijaksoa ei ole vahvistettu.

| Kurssin tavoite | Foundry Localin tila tässä tarkastelussa |
| --- | --- |
| Perustason tekstin generointi ja yksinkertainen kehote | Välimuistissa olevaa Phi-tekstidiagnostiikkaa kokeiltiin onnistuneesti CLI:n ja OpenAI Chat Completionsin kautta; valinnainen esikatselupolku בלבד. |
| Lämpötilavertailut oppitunneilla 04/06 | Yksittäinen paikallinen vastaus ei ole vertailuharjoitus eikä mallin laadun validointi. Pilvipohjainen GPT-6-näytteenottopolku pysyy erillisenä. |
| Upotukset ja RAG oppitunneilla 07/08/15/20 | Ei validoitu paikallisesti. Tarkista todellinen upotusmalli ja luo kaikki tallennetut vektorit uudelleen; tekstin generoinnin tuki ei riitä. |
| Kuvien generointi/ja muokkaus oppitunnilla 09 | Vastaavaa paikallista kuvien generointiharjoitusta ei ole validoitu. Kuvasyöte näkömallille ei tarkoita kuvien tulostamista. |
| Funktiotyökalut ja isännöidyt agentit oppitunneilla 11/17 | Ei validoitu paikallisesti. Luettelon `supportsToolCalling` merkintä ei osoita, että työkalukutsut toimivat. Tässä tarkastelussa `mistral-nemo-12b-instruct-generic-cpu:1` oli kyseinen merkintä, mutta Foundry Local palautti palvelinvirheen, kun pyyntö sisälsi funktiotyökalun. Paikallisen työkalusilmukan, isännöidyn palvelun tai tilanhallinnan testiä ei saatu onnistuneesti läpi. |
| SFT oppitunnilla 18 | Paikallinen tekstidiagnostiikka ei tarjoa tätä; älä korvaa koulutusta päättelyllä. |
| Mistralin generointi oppitunnilla 20 | Ladattu `mistral-nemo-12b-instruct-generic-cpu:1` versio (noin 7 Gt) vastasi yhteen lyhyeen kehotteeseen ja yhteen espanjankieliseen käännöspyyntöön. Sen funktiotyökalupyyntö epäonnistui. Näillä tarkistuksilla ei voi varmentaa Large- ja/Small-mallien vertailua tai RAG-harjoitusta. |
| Metan työkalut/ja näkö oppitunnilla 21 | Paikallisesta luettelosta ei löytynyt Meta/Llama-merkintää tarkistetussa luettelossa. Foundry Localille ei väitetä olevan korvaavaa vaihtoehtoa. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) on erillinen paikallinen
suoritusympäristö, jota käsitellään oppitunnilla 19. Sen mallituen ja elinkaaren
tarkistukset on tehtävä erikseen; se ei ole automaattisesti hyväksytty varavaihtoehto estetyille Foundry-laboratorioille.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->