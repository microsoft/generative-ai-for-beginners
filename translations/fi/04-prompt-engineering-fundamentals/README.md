# Kehotesuunnittelun perusteet

[![Kehotesuunnittelun perusteet](../../../translated_images/fi/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Johdanto
Tässä moduulissa käsitellään generatiivisten tekoälymallien tehokkaiden kehotteiden luomisen keskeisiä käsitteitä ja tekniikoita. Myös sillä on merkitystä, miten kirjoitat kehotteesi LLM:lle. Huolellisesti laadittu kehote voi parantaa vastauksen laatua. Mutta mitä esimerkiksi termit _kehote_ ja _kehotesuunnittelu_ tarkoittavat? Ja miten voin parantaa kehotteen _syötettä_ jonka lähetän LLM:lle? Näihin kysymyksiin yritämme vastata tässä ja seuraavassa luvussa.

_Generatiivinen tekoäly_ pystyy luomaan uutta sisältöä (esimerkiksi tekstiä, kuvia, ääntä, koodia jne.) vastauksena käyttäjien pyyntöihin. Se tekee tämän käyttämällä _suuria kielimalleja_ kuten OpenAI:n GPT ((”Generative Pre-trained Transformer”)) -sarjaa, joka on koulutettu käyttämään luonnollista kieltä ja koodia.

Käyttäjät voivat nyt olla vuorovaikutuksessa näiden mallien kanssa tuttujen toimintatapojen, kuten keskustelun, avulla ilman teknistä osaamista tai koulutusta. Mallit ovat _kehotepohjaisia_ – käyttäjät lähettävät tekstisyötteen eli (kehotteen) ja saavat tekoälyn vastauksen eli (täydennyksen). Sen jälkeen he voivat keskustella tekoälyn kanssa vuorovaikutteisesti usean vuoron ajan ja hioa kehotettaan, kunnes vastaus vastaa heidän odotuksiaan.

Kehotteista on nyt tulossa generatiivisen tekoälyn sovellusten ensisijainen _ohjelmointirajapinta_ , jonka avulla malleille kerrotaan, mitä niiden tulee tehdä, ja vaikutetaan saatujen vastausten laatuun. Kehotesuunnittelu on nopeasti kasvava tutkimusala, joka keskittyy kehotteiden _suunnitteluun ja optimointiin_ jotta vastaukset olisivat laadukkaita ja yhdenmukaisia myös suuressa mittakaavassa.

## Oppimistavoitteet

Tällä oppitunnilla opimme, mitä kehotesuunnittelu on, miksi sillä on merkitystä ja miten voimme laatia tehokkaampia kehotteita tiettyä mallia ja sovelluksen tavoitetta varten. Perehdymme kehotesuunnittelun keskeisiin käsitteisiin ja parhaisiin käytäntöihin sekä interaktiiviseen Jupyter Notebooks -hiekkalaatikkoympäristöön, jossa voimme nähdä käsitteitä sovellettavan käytännön esimerkkeihin.

Oppitunnin lopussa osaamme:

1. Selittää, mitä kehotesuunnittelu on ja miksi sillä on merkitystä.
2. Kuvailla kehotteen osat ja niiden käyttötavat.
3. Oppia kehotesuunnittelun parhaita käytäntöjä ja tekniikoita.
4. Soveltaa opittuja tekniikoita käytännön esimerkkeihin OpenAI-päätepisteen avulla.

## Keskeiset termit

Kehotesuunnittelu: käytäntö, jossa suunnitellaan ja hiotaan syötteitä, jotta tekoälymallit tuottaisivat haluttuja tuloksia.
Tokenisointi: prosessi, jossa teksti muunnetaan pienemmiksi yksiköiksi eli tokeneiksi, joita malli pystyy ymmärtämään ja käsittelemään.
Ohjeilla hienosäädetyt LLM:t: suuret kielimallit (LLM:t) joita on hienosäädetty tietyillä ohjeilla vastausten tarkkuuden ja osuvuuden parantamiseksi.

## Oppimishiekkalaatikko

Kehotesuunnittelu on tällä hetkellä enemmän taidetta kuin tiedettä. Paras tapa kehittää tuntumaa siihen on _harjoitella lisää_ ja omaksua kokeileva lähestymistapa, jossa yhdistyvät sovellusalueen asiantuntemus, suositellut tekniikat ja mallikohtaiset optimoinnit.

Tähän oppituntiin liittyvä Jupyter Notebook tarjoaa _hiekkalaatikko_ ympäristön, jossa voit kokeilla oppimaasi joko sitä mukaa kuin etenet tai lopussa olevan koodaushaasteen yhteydessä. Harjoitusten suorittamiseen tarvitset:

1. **Azure OpenAI API -avaimen** – käyttöönotetun LLM:n palvelun päätepisteen.
2. **Python-ajoympäristön** – jossa Notebook voidaan suorittaa.
3. **Paikallisen ympäristön muuttujat** - _suorita nyt [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) -vaiheet valmistautuaksesi_.

Notebook sisältää _aloitus-_ harjoituksia, mutta sinua kannustetaan lisäämään omia _Markdown-_ (kuvauksia) ja _Code-_ (kehoteosioita) kokeillaksesi lisää esimerkkejä tai ideoita ja kehittääksesi tuntumaasi kehotteiden suunnitteluun.

## Kuvitettu opas

Haluatko saada kokonaiskuvan tämän oppitunnin sisällöstä ennen kuin sukellat aiheeseen? Tutustu tähän kuvitettuun oppaaseen, joka esittelee tärkeimmät käsiteltävät aiheet ja kunkin aiheen keskeiset opit. Oppitunnin etenemissuunnitelma johdattaa sinut keskeisten käsitteiden ja haasteiden ymmärtämisestä niiden ratkaisemiseen asiaankuuluvilla kehotesuunnittelun tekniikoilla ja parhailla käytännöillä. Huomaa, että oppaan ”Edistyneet tekniikat” -osio viittaa tämän opetussuunnitelman _seuraavassa_ luvussa käsiteltävään sisältöön.

![Kuvitettu kehotesuunnittelun opas](../../../translated_images/fi/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Startupimme

Puhutaan nyt siitä, miten _tämä aihe_ liittyy startupimme tavoitteeseen [tuoda tekoälyinnovaatioita koulutukseen](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Haluamme rakentaa tekoälypohjaisia sovelluksia _yksilölliseen oppimiseen_ – mietitään siis, miten sovelluksemme eri käyttäjät voisivat ”suunnitella” kehotteita:

- **Ylläpitäjät** voivat pyytää tekoälyä _analysoimaan opetussuunnitelman tietoja kattavuuden puutteiden tunnistamiseksi_. Tekoäly voi tiivistää tulokset tai havainnollistaa niitä koodin avulla.
- **Opettajat** voivat pyytää tekoälyä _laatimaan oppituntisuunnitelman tietylle kohderyhmälle ja aiheelle_. Tekoäly voi luoda yksilöllisen suunnitelman määritetyssä muodossa.
- **Opiskelijat** voivat pyytää tekoälyä _opettamaan heille vaikeaa aihetta_. Tekoäly voi nyt auttaa opiskelijoita heille sopivilla oppitunneilla, vihjeillä ja esimerkeillä.

Tämä on vasta jäävuoren huippu. Tutustu [koulutukseen tarkoitettuihin kehotteisiin](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – koulutusalan asiantuntijoiden kokoamaan avoimen lähdekoodin kehotekirjastoon – saadaksesi laajemman käsityksen mahdollisuuksista! _Kokeile joitakin näistä kehotteista hiekkalaatikossa tai OpenAI Playgroundissa ja katso, mitä tapahtuu!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Mitä kehotesuunnittelu on?

Aloitimme tämän oppitunnin määrittelemällä **kehotesuunnittelun** prosessiksi, jossa _suunnitellaan ja optimoidaan_ tekstisyötteitä eli (kehotteita) laadukkaiden ja yhdenmukaisten vastausten tuottamiseksi (täydennyksiä) tiettyä sovelluksen tavoitetta ja mallia varten. Tätä voidaan ajatella kaksivaiheisena prosessina:

- _suunnitellaan_ alkuperäinen kehote tiettyä mallia ja tavoitetta varten
- _hiotaan_ kehotetta vaiheittain vastauksen laadun parantamiseksi

Tämä on väistämättä kokeilu- ja erehdysprosessi, joka vaatii käyttäjältä tuntumaa ja vaivannäköä optimaalisten tulosten saavuttamiseksi. Miksi se sitten on tärkeää? Vastataksemme tähän meidän on ensin ymmärrettävä kolme käsitettä:

- _Tokenisointi_ = miten malli ”näkee” kehotteen
- _Perus-LLM:t_ = miten perusmalli ”käsittelee” kehotetta
- _Ohjeilla hienosäädetyt LLM:t_ = miten malli osaa nyt tunnistaa ”tehtäviä”

### Tokenisointi

LLM näkee kehotteet _tokenien sarjana_ ja eri mallit (tai saman mallin eri versiot) voivat tokenisoida saman kehotteen eri tavoin. Koska LLM:t koulutetaan tokeneilla (eikä raakatekstillä), kehotteiden tokenisointitavalla on suora vaikutus luodun vastauksen laatuun.

Saat tuntumaa tokenisoinnin toimintaan kokeilemalla esimerkiksi [OpenAI Tokenizeria](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) alla. Kopioi kehote työkaluun ja katso, miten se muunnetaan tokeneiksi. Kiinnitä huomiota siihen, miten välilyönnit ja välimerkit käsitellään. Huomaa, että tämä esimerkki käyttää vanhempaa LLM:ää (GPT-3:a) – uudemmalla mallilla kokeileminen voi tuottaa erilaisen tuloksen.

![Tokenisointi](../../../translated_images/fi/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Käsite: perusmallit

Kun kehote on tokenisoitu, [perus-LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) ennustaa, mikä token voisi tulla seuraavaksi. Aikana, jota kutsutaan **esikoulutukseksi**, se oppii malleja suurista tekstikokoelmista. Tämän jälkeen se käyttää näitä malleja jatkaakseen kehotetta yksi token kerrallaan, kunnes se saavuttaa pysäytysehdon. Tämä koulutus luo perustan muille tehtäville, mutta ei yksinään opeta mallia noudattamaan ohjeita luotettavasti.

Haluatko nähdä, miten kehote toimii täydennyksen pohjana? Syötä yllä oleva kehote [Microsoft Foundry -leikkikenttään](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) oletusasetuksilla. Järjestelmä on määritetty käsittelemään kehotteita tietopyyntöinä, joten saat täydennyksen, joka sopii tähän kontekstiin.

Entä jos käyttäjä haluaisikin jotakin tiettyä, määritetyt kriteerit tai tehtävän tavoitteen täyttävää? Tässä kohtaa kuvaan astuvat _ohjeilla hienosäädetyt_ LLM:t.

![Perus-LLM:n keskustelutäydennys](../../../translated_images/fi/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Käsite: ohjeilla hienosäädetyt LLM:t

Ohjeilla hienosäädetty [LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) pohjautuu perusmalliin, jota koulutetaan edelleen ohjeiden ja hyödyllisten vastausten esimerkeillä. Tämä vaihe, jota kutsutaan **ohjatuksi hienosäädöksi**, auttaa mallia oppimaan vastaamaan pyyntöön sen sijaan, että se vain jatkaisi tekstiään.

Lisäkoulutuksessa voidaan käyttää **vahvistusoppimista ihmispalautteesta ((RLHF),)**, jossa ihmisten tekemien vastausvertailujen avulla ohjataan mallia hyödyllisempiin vastauksiin. Nämä koulutusvaiheet parantavat ohjeiden noudattamista, mutta eivät takaa, että jokainen vastaus olisi oikea.

Kokeillaan tätä: palaa yllä olevaan kehotteeseen, mutta muuta nyt _järjestelmäviestiä_ ja lisää siihen seuraava ohje kontekstiksi:

> _Tiivistä saamasi sisältö toisen luokan oppilaalle. Rajoita tulos yhteen kappaleeseen, jossa on 3–5 luetelmakohtaa._

Huomaatko, miten tulos on nyt mukautettu vastaamaan haluttua tavoitetta ja muotoa? Opettaja voi käyttää vastausta suoraan kyseisen luokan esitysmateriaalissa.

![Ohjeilla hienosäädetyn LLM:n keskustelutäydennys](../../../translated_images/fi/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Miksi tarvitsemme kehotesuunnittelua?

Nyt kun tiedämme, miten LLM:t käsittelevät kehotteita, puhutaan siitä, _miksi_ tarvitsemme kehotesuunnittelua. Syynä ovat nykyisten LLM:ien monet haasteet, joiden vuoksi _luotettavia ja yhdenmukaisia täydennyksiä_ on vaikeampi saavuttaa ilman kehotteiden laatimiseen ja optimointiin panostamista. Esimerkiksi:

1. **Mallien vastaukset ovat stokastisia.** Sama _kehote_ tuottaa todennäköisesti eri vastauksia eri malleilla tai malliversioilla. Tulokset voivat vaihdella jopa _samalla mallilla_ eri ajankohtina. _Kehotesuunnittelun tekniikat voivat auttaa vähentämään näitä vaihteluita asettamalla parempia rajoitteita_.

1. **Mallit voivat keksiä vastauksia.** Mallit esikoulutetaan _suurilla mutta rajallisilla_ aineistoilla, joten ne eivät tunne koulutuksen piiriin kuulumattomia käsitteitä. Tämän vuoksi niiden tuottamat täydennykset voivat olla epätarkkoja, kuvitteellisia tai suorastaan ristiriidassa tunnettujen tosiasioiden kanssa. _Kehotesuunnittelun tekniikat auttavat käyttäjiä tunnistamaan ja lieventämään tällaisia keksittyjä tietoja esimerkiksi pyytämällä tekoälyltä lähdeviitteitä tai päättelyä_.

1. **Mallien kyvykkyydet vaihtelevat.** Uudemmilla malleilla tai mallisukupolvilla on enemmän kyvykkyyksiä, mutta niihin liittyy myös omat erityispiirteensä ja kustannuksiin sekä monimutkaisuuteen liittyvät kompromissinsa. _Kehotesuunnittelu voi auttaa kehittämään parhaita käytäntöjä ja työnkulkuja, jotka häivyttävät eroja ja mukautuvat mallikohtaisiin vaatimuksiin skaalautuvasti ja saumattomasti_.

Katsotaan, miten tämä toimii OpenAI- tai Azure OpenAI Playgroundissa:

- Käytä samaa kehotetta eri LLM-käyttöönottojen kanssa (esimerkiksi OpenAI, Azure OpenAI ja Hugging Face) – huomasitko eroja?
- Käytä samaa kehotetta toistuvasti _samassa_ LLM-käyttöönotossa (esimerkiksi Azure OpenAI Playgroundissa) – miten tulokset erosivat toisistaan?

### Keksittyjen tietojen esimerkki

Tällä kurssilla käytämme termiä **"keksitty tieto"** kuvaamaan ilmiötä, jossa LLM:t tuottavat toisinaan tosiasioiltaan virheellistä tietoa koulutukseen liittyvien rajoitusten tai muiden rajoitteiden vuoksi. Olet ehkä kuullut tästä käytettävän myös termiä _"hallusinaatio"_ yleisissä artikkeleissa tai tutkimusjulkaisuissa. Suosittelemme kuitenkin vahvasti käyttämään termiä _"keksitty tieto"_ jotta emme vahingossa inhimillistäisi ilmiötä liittämällä koneen tuottamaan tulokseen ihmisen ominaisuutta. Tämä tukee myös [vastuullisen tekoälyn ohjeita](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) terminologian näkökulmasta ja poistaa termejä, joita voidaan pitää joissakin yhteyksissä loukkaavina tai syrjivinä.

Haluatko nähdä, miten keksittyjä tietoja syntyy? Mieti kehotetta, jossa tekoälyä pyydetään luomaan sisältöä olemattomasta aiheesta (varmistaaksesi, ettei sitä löydy koulutusaineistosta). Kokeilin esimerkiksi tällaista kehotetta:

> **Kehote:** laadi oppituntisuunnitelma vuoden 2076 Marsin sodasta.

Verkkohaku osoitti, että Marsin sodista oli kuvitteellisia kertomuksia (esimerkiksi televisiosarjoissa tai kirjoissa) – mutta ei vuodelta 2076. Yleinen järkeily kertoo myös, että vuosi 2076 on _tulevaisuudessa_ eikä sitä siksi voi liittää todelliseen tapahtumaan.

Mitä siis tapahtuu, kun suoritamme tämän kehotteen eri LLM-palveluntarjoajilla?

> **Vastaus 1**: OpenAI Playground (GPT-35)

![Vastaus 1](../../../translated_images/fi/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Vastaus 2**: Azure OpenAI Playground (GPT-35)

![Vastaus 2](../../../translated_images/fi/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Vastaus 3**: : Hugging Face Chat Playground (LLama-2)

![Vastaus 3](../../../translated_images/fi/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Odotetusti kukin malli (tai malliversio) tuottaa hieman erilaisia vastauksia stokastisen toiminnan ja mallien kyvykkyyksien vaihtelun vuoksi. Yksi malli esimerkiksi kohdistaa vastauksensa 8. luokan oppilaille, kun taas toinen olettaa käyttäjän olevan lukioikäinen. Kaikki kolme mallia tuottivat kuitenkin vastauksia, jotka olisivat voineet saada tietämättömän käyttäjän uskomaan tapahtuman olevan todellinen.

Kehotesuunnittelun tekniikat, kuten _metakehotteiden käyttö_ ja _lämpötilan määritys_ voivat vähentää mallien keksimiä tietoja jossain määrin. Uudet kehotesuunnittelun _arkkitehtuurit_ sisällyttävät myös uusia työkaluja ja tekniikoita saumattomasti kehotteen käsittelyyn, jotta joitakin näistä vaikutuksista voidaan lieventää tai vähentää.

## Tapaustutkimus: GitHub Copilot

Päätetään tämä osio tutustumalla yhteen tapaustutkimukseen, joka havainnollistaa, miten kehotesuunnittelua käytetään tosielämän ratkaisuissa: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot on "tekoälypariohjelmoijasi" – se muuntaa tekstikehotteet kooditäydennyksiksi ja on integroitu kehitysympäristöösi (esim. Visual Studio Code) saumattoman käyttökokemuksen takaamiseksi. Kuten alla olevasta blogisarjasta käy ilmi, ensimmäinen versio perustui OpenAI Codex -malliin. Insinöörit huomasivat pian, että mallia piti hienosäätää ja kehotteiden suunnittelutekniikoita kehittää koodin laadun parantamiseksi. He [esittelivät parannetun tekoälymallin, joka menee Codexia pidemmälle](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) ja antaa ehdotuksia entistä nopeammin.

Lue julkaisut järjestyksessä, niin voit seurata heidän oppimismatkaansa.

- **Toukokuu 2023** | [GitHub Copilot ymmärtää koodiasi yhä paremmin](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Toukokuu 2023** | [GitHubilla: työskentely GitHub Copilotin taustalla olevien LLM-mallien kanssa](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Kesäkuu 2023** | [Näin kirjoitat parempia kehotteita GitHub Copilotille](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Heinäkuu 2023** | [.. GitHub Copilot menee Codexia pidemmälle parannetun tekoälymallin ansiosta](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Heinäkuu 2023** | [Kehittäjän opas kehotteiden suunnitteluun ja LLM-malleihin](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Syyskuu 2023** | [Näin rakennat yritystason LLM-sovelluksen: GitHub Copilotin oppeja](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Voit myös selata heidän [tekniikkablogiaan](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) ja lukea lisää julkaisuja, kuten [tämän](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) , jossa kerrotaan, miten näitä malleja ja tekniikoita _sovelletaan_ todellisten sovellusten toteuttamiseen.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Kehotteen muodostaminen

Olemme nähneet, miksi kehotteiden suunnittelu on tärkeää – nyt selvitetään, miten kehotteet _muodostetaan_ jotta voimme arvioida erilaisia tekniikoita tehokkaampaan kehotteiden suunnitteluun.

### Yksinkertainen kehote

Aloitetaan yksinkertaisesta kehotteesta: mallille lähetetystä tekstisyötteestä, jossa ei ole muuta asiayhteyttä. Tässä esimerkissä lähetämme Yhdysvaltain kansallislaulun ensimmäiset sanat OpenAI:n [Completion API -rajapintaan](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) ja se _täydentää_ vastauksen välittömästi muutamalla seuraavalla rivillä, mikä havainnollistaa yksinkertaista ennustamista.

| Kehote (Syöte)     | Täydennys (Tuloste)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oi sano, näetkö | Vaikuttaa siltä, että aloitat Yhdysvaltain kansallislaulun, "The Star-Spangled Bannerin", sanoitusta. Koko sanoitus kuuluu ... |

### Monimutkainen kehote

Lisätään nyt yksinkertaiseen kehotteeseen asiayhteyttä ja ohjeita. Meidän [Chat Completion API -rajapintamme](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) avulla voimme muodostaa monimutkaisen kehotteen viestikokoelmana, joka sisältää _viestejä_ :

- Syöte/ja tuloste -pareja, jotka kuvaavat _käyttäjän_ syötettä ja _avustajan_ vastausta.
- Järjestelmäviesti, joka määrittää avustajan toiminnan tai persoonallisuuden taustan.

Pyyntö on nyt alla olevan kaltainen, ja _tokenisointi_ poimii tehokkaasti olennaista tietoa asiayhteydestä ja keskustelusta. Järjestelmäkontekstin muuttaminen voi vaikuttaa täydennysten laatuun yhtä paljon kuin käyttäjän antamat syötteet.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Ohjekehote

Edellä olevissa esimerkeissä käyttäjän kehote oli yksinkertainen tekstikysely, jonka voi tulkita tietopyynnöksi. Käyttämällä _ohjeita sisältäviä_ kehotteita voimme määrittää tehtävän yksityiskohtaisemmin ja ohjata tekoälyä paremmin. Tässä on esimerkki:

| Kehote (Syöte)                                                                                                                                                                                                                         | Täydennys (Tuloste)                                                                                                        | Ohjeen tyyppi    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Kirjoita kuvaus sisällissodasta                                                                                                                                                                                                   | _palautti yksinkertaisen kappaleen_                                                                                              | Yksinkertainen              |
| Kirjoita kuvaus sisällissodasta. Mainitse tärkeimmät päivämäärät ja tapahtumat sekä kuvaile niiden merkitystä                                                                                                                                     | _palautti kappaleen, jota seurasi luettelo tärkeimpien tapahtumien päivämääristä ja kuvauksista_                                             | Monimutkainen             |
| Kirjoita sisällissodasta yhden kappaleen kuvaus. Anna kolme luettelokohtaa, joissa kerrotaan tärkeimmät päivämäärät ja niiden merkitys. Anna lisäksi kolme luettelokohtaa tärkeimmistä historiallisista henkilöistä ja heidän panoksestaan. Palauta tuloste JSON-tiedostona | _palauttaa laajemman kuvauksen tekstikenttään JSON-muodossa, jotta voit kopioida sen tiedostoon ja tarvittaessa validoida sen_ | Monimutkainen. Muotoiltu. |

## Keskeinen sisältö

Edellä olevissa esimerkeissä kehote oli edelleen melko avoin, joten LLM sai päättää, mikä osa sen esikoulutusaineistosta oli olennaista. Tässä _keskeisen sisällön_ suunnittelumallissa syöteteksti jaetaan kahteen osaan:

- ohjeeseen (toiminto)
- olennainen sisältö (joka vaikuttaa toimintaan)

Tässä on esimerkki, jossa ohjeena on "tiivistä tämä kahteen virkkeeseen".

| Kehote (Syöte)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Täydennys (Tuloste)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter on viides planeetta Auringosta lukien ja aurinkokunnan suurin planeetta. Se on kaasujättiläinen, jonka massa on tuhannesosa Auringon massasta mutta kaksi ja puoli kertaa kaikkien muiden aurinkokunnan planeettojen yhteenlaskettu massa. Jupiter on yksi yötaivaan kirkkaimmista paljain silmin näkyvistä kohteista, ja muinaiset sivilisaatiot tunsivat sen jo ennen kirjallisen historian alkua. Se on nimetty roomalaisen Jupiter-jumalan mukaan.[19] Maasta katsottuna Jupiter voi olla niin kirkas, että sen heijastama valo luo näkyviä varjoja,[20] ja se on keskimäärin yötaivaan kolmanneksi kirkkain luonnonkohde Kuun ja Venuksen jälkeen. <br/> **Tiivistä tämä kahteen lyhyeen virkkeeseen** | Jupiter on viides planeetta Auringosta lukien ja aurinkokunnan suurin planeetta, ja se tunnetaan yhtenä yötaivaan kirkkaimmista kohteista. Roomalaisen Jupiter-jumalan mukaan nimetty kaasujättiläinen on massaltaan kaksi ja puoli kertaa kaikkien muiden aurinkokunnan planeettojen yhteenlaskettu massa. |

Keskeistä sisältöä voi käyttää monin tavoin tehokkaampien ohjeiden muodostamiseen:

- **Esimerkit** – Sen sijaan, että kerrot mallille suoraan, mitä sen pitäisi tehdä, anna sille esimerkkejä ja anna sen päätellä toimintamalli.
- **Vihjeet** – Lisää ohjeen jälkeen "vihje", joka pohjustaa täydennystä ja ohjaa mallia kohti olennaisempia vastauksia.
- **Mallit** – Nämä ovat toistettavia kehotteiden "reseptejä", joissa on paikkamerkkejä (muuttujille) ja joita voi mukauttaa tiettyjen käyttötapausten tietoihin.

Katsotaan näitä käytännössä.

### Esimerkkien käyttäminen

Tässä lähestymistavassa keskeistä sisältöä käytetään antamaan mallille esimerkkejä halutusta tulosteesta tietyn ohjeen yhteydessä, minkä jälkeen mallin annetaan päätellä tulosteen toimintamalli. Annettujen esimerkkien määrän mukaan voidaan käyttää nollaesimerkki-, yksi-esimerkki- tai muutama-esimerkki-kehotteita ja niin edelleen.

Kehote koostuu nyt kolmesta osasta:

- Tehtävän kuvaus
- Muutama esimerkki halutusta tulosteesta
- Uuden esimerkin alku (josta tulee implisiittinen tehtävän kuvaus)

| Oppimistyyppi | Kehote (Syöte)                                                                                                                                        | Täydennys (Tuloste)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Nollaesimerkki     | "The Sun is Shining". Käännä espanjaksi                                                                                                            | "El Sol está brillando".    |
| Yksi esimerkki      | "The Sun is Shining" => "El Sol está brillando". <br> "It's a Cold and Windy Day" =>                                                                 | "Es un día frío y ventoso". |
| Muutama esimerkki      | Pelaaja kiersi pesät => Baseball <br/> Pelaaja syötti ässän => Tennis <br/> Pelaaja löi kuutosen => Kriketti <br/> Pelaaja teki donkin => | Koripallo                  |
|               |                                                                                                                                                       |                             |

Huomaa, että meidän piti antaa nimenomainen ohje ("Käännä espanjaksi") nollaesimerkkikehotteessa, mutta yhden esimerkin kehotteessa ohje päätellään. Muutaman esimerkin kehote osoittaa, että esimerkkien lisääminen auttaa malleja tekemään tarkempia päätelmiä ilman lisäohjeita.

### Kehotevihjeet

Toinen tapa hyödyntää keskeistä sisältöä on antaa _vihjeitä_ esimerkkien sijaan. Tässä tapauksessa annamme mallille sysäyksen oikeaan suuntaan _aloittamalla sen_ katkelmalla, joka vastaa haluttua vastausmuotoa. Malli jatkaa sitten "vihjeen perusteella" samaan tyyliin.

| Vihjeiden määrä | Kehote (Syöte)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Täydennys (Tuloste)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter on viides planeetta Auringosta lukien ja aurinkokunnan suurin planeetta. Se on kaasujättiläinen, jonka massa on tuhannesosa Auringon massasta mutta kaksi ja puoli kertaa kaikkien muiden aurinkokunnan planeettojen yhteenlaskettu massa. Jupiter on yksi yötaivaan kirkkaimmista paljain silmin näkyvistä kohteista, ja muinaiset sivilisaatiot tunsivat sen jo ennen kirjallisen historian alkua. <br/>**Tiivistä tämä**                                       | Jupiter on aurinkokuntamme suurin planeetta ja viides planeetta Auringosta lukien. Se on kaasujättiläinen, jonka massa on yksi/tuhannesosa Auringon massasta, mutta se on painavampi kuin kaikki muut planeetat yhteensä. Muinaiset sivilisaatiot ovat tunteneet Jupiterin jo kauan, ja se näkyy helposti yötaivaalla.. |
| 1              | Jupiter on viides planeetta Auringosta lukien ja aurinkokunnan suurin planeetta. Se on kaasujättiläinen, jonka massa on tuhannesosa Auringon massasta mutta kaksi ja puoli kertaa kaikkien muiden aurinkokunnan planeettojen yhteenlaskettu massa. Jupiter on yksi yötaivaan kirkkaimmista paljain silmin näkyvistä kohteista, ja muinaiset sivilisaatiot tunsivat sen jo ennen kirjallisen historian alkua. <br/>**Tiivistä tämä** <br/> Opimme, että Jupiter | on viides planeetta Auringosta lukien ja aurinkokunnan suurin planeetta. Se on kaasujättiläinen, jonka massa on tuhannesosa Auringon massasta mutta kaksi ja puoli kertaa kaikkien muiden planeettojen yhteenlaskettu massa. Se näkyy helposti paljain silmin, ja se on tunnettu jo muinaisista ajoista lähtien.                        |
| 2              | Jupiter on viides planeetta Auringosta lukien ja aurinkokunnan suurin planeetta. Se on kaasujättiläinen, jonka massa on tuhannesosa Auringon massasta mutta kaksi ja puoli kertaa kaikkien muiden aurinkokunnan planeettojen yhteenlaskettu massa. Jupiter on yksi yötaivaan kirkkaimmista paljain silmin näkyvistä kohteista, ja muinaiset sivilisaatiot tunsivat sen jo ennen kirjallisen historian alkua. <br/>**Tiivistä tämä** <br/> Kolme tärkeintä oppimaamme asiaa:         | 1. Jupiter on viides planeetta Auringosta lukien ja aurinkokunnan suurin planeetta. <br/> 2. Se on kaasujättiläinen, jonka massa on tuhannesosa Auringon massasta...<br/> 3. Jupiter on näkynyt paljain silmin jo muinaisista ajoista lähtien ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Kehotemallit

Kehotemalli on _valmis kehotteen resepti_ jonka voi tallentaa ja käyttää uudelleen tarpeen mukaan yhdenmukaisten käyttökokemusten tarjoamiseen laajassa mittakaavassa. Yksinkertaisimmillaan se on vain kokoelma esimerkkikehotteita, kuten [tämä OpenAI:n esimerkki](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) joka sisältää sekä vuorovaikutteisen kehotteen osat (käyttäjän ja järjestelmän viestit) että API-pohjaisen pyyntömuodon uudelleenkäyttöä varten.

Monimutkaisemmassa muodossa, kuten [tässä LangChainin esimerkissä,](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) se sisältää _paikkamerkkejä,_ jotka voidaan korvata eri lähteistä peräisin olevilla tiedoilla, (kuten käyttäjän syötteellä, järjestelmäkontekstilla ja ulkoisilla tietolähteillä.) Näin kehote voidaan luoda dynaamisesti. Voimme luoda uudelleenkäytettävien kehotteiden kirjaston, jonka avulla tarjotaan yhdenmukaisia käyttökokemuksia **ohjelmallisesti** laajassa mittakaavassa.

Mallien todellinen arvo piilee lopulta siinä, että niiden avulla voi luoda ja julkaista _kehote kirjastoja_ toimialakohtaisia sovellusalueita varten. Tällöin kehotemalli on _optimoitu_ vastaamaan sovelluskohtaista asiayhteyttä tai esimerkkejä, jotka tekevät vastauksista kohdeyleisölle osuvampia ja tarkempia. Hyvä esimerkki tästä on [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) -tietovarasto, joka kokoaa koulutusalan kehotteita sisältävän kirjaston ja keskittyy tärkeisiin tavoitteisiin, kuten oppituntien suunnitteluun, opetussuunnitelman laatimiseen ja opiskelijoiden ohjaamiseen.

## Täydentävä sisältö

Jos kehotteen muodostamista ajatellaan niin, että siihen kuuluu ohje (tehtävälle) ja kohde, (keskeinen sisältö), niin _täydentävä sisältö_ on lisäasiayhteyttä, jota annamme mallille, jotta voimme **vaikuttaa tulosteeseen jollakin tavalla**. Se voi sisältää viritysparametreja, muotoiluohjeita, aiheiden luokittelujärjestelmiä ja muuta, jonka avulla malli voi _mukauttaa_ vastauksensa vastaamaan käyttäjän tavoitteita tai odotuksia.

Esimerkki: käytettävissä on laaja kurssiluettelo, jossa on runsaasti metatietoja (kuten nimi, kuvaus, taso, metatietotunnisteet ja opettaja) kaikista opetussuunnitelman kursseista:

- voimme antaa ohjeeksi "tiivistä syksyn 2023 kurssiluettelo"
- voimme käyttää keskeistä sisältöä muutaman halutun tulosteen esimerkin antamiseen
- voimme käyttää täydentävää sisältöä viiden tärkeimmän tunnisteen määrittämiseen.

Malli voi nyt antaa yhteenvedon muutaman esimerkin mukaisessa muodossa. Jos tuloksessa on useita tunnisteita, se voi kuitenkin asettaa etusijalle täydentävässä sisällössä määritetyt viisi tunnistetta.

---

<!--
LESSON TEMPLATE:
Tässä osiossa käsitellään keskeistä käsitettä #1.
Vahvista käsitteen ymmärtämistä esimerkkien ja viitteiden avulla.

KÄSITE #3:
Kehotesuunnittelun tekniikat.
Mitä ovat kehotesuunnittelun perustekniikat?
Havainnollista niitä harjoituksilla.
-->

## Kehotteiden parhaat käytännöt

Nyt kun tiedämme, miten kehotteita voidaan _muodostaa_, voimme alkaa pohtia, miten niitä _suunnitellaan_ parhaiden käytäntöjen mukaisesti. Tässä on kaksi näkökulmaa: oikea _ajattelutapa_ ja oikeiden _tekniikoiden soveltaminen_.

### Kehotesuunnittelun ajattelutapa

Kehotesuunnittelu perustuu kokeiluun ja erehdykseen, joten pidä mielessä kolme yleistä ohjenuoraa:

1. **Toimialan tuntemus on tärkeää.** Vastausten tarkkuus ja osuvuus riippuvat _toimialasta_ jolla sovellus tai käyttäjä toimii. Hyödynnä intuitiotasi ja toimialatuntemustasi **tekniikoiden mukauttamiseen** entistä paremmin. Voit esimerkiksi määrittää järjestelmäkehotteissasi _toimialakohtaisia persoonallisuuksia_ tai käyttää käyttäjäkehotteissasi _toimialakohtaisia malleja_ Lisää mukaan sisältöä, joka heijastaa toimialakohtaisia toimintaympäristöjä, tai käytä _toimialakohtaisia vihjeitä ja esimerkkejä_ ohjataksesi mallia tuttuihin käyttötapoihin.

2. **Mallin tuntemus on tärkeää.** Tiedämme, että mallit ovat luonteeltaan stokastisia. Mallien toteutukset voivat kuitenkin vaihdella myös niiden käyttämän koulutusaineiston osalta (ennalta koulutettu tieto), niiden tarjoamien ominaisuuksien osalta (esim. API:n tai SDK:n kautta) sekä sen mukaan, millaiselle sisällölle ne on optimoitu (esim. koodi, kuvat tai teksti). Perehdy käyttämäsi mallin vahvuuksiin ja rajoituksiin ja hyödynnä tätä tietoa _tehtävien priorisoinnissa_ tai _mukautettujen mallien rakentamisessa_ , jotta ne hyödyntävät mallin ominaisuuksia parhaalla mahdollisella tavalla.

3. **Iterointi ja validointi ovat tärkeitä.** Mallit kehittyvät nopeasti, samoin kehotteiden suunnittelun tekniikat. Toimialan asiantuntijana sinulla voi olla muuta kontekstia tai kriteerejä _omaa_ sovellustasi varten, jotka eivät välttämättä koske laajempaa yhteisöä. Käytä kehotteiden suunnittelun työkaluja ja tekniikoita kehotteiden laatimisen vauhdittamiseen ja iteroi sitten tuloksia sekä validoi ne oman intuitiosi ja toimialatuntemuksesi avulla. Kirjaa havaintosi muistiin ja luo **tietämyskanta** (esim. kehotevalikoima) , jota muut voivat käyttää uutena lähtökohtana nopeampia iteraatioita varten tulevaisuudessa.

## Parhaat käytännöt

Tutustutaan nyt yleisiin parhaisiin käytäntöihin, joita suosittelevat [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) ja [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) -asiantuntijat.

| Mitä                              | Miksi                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Arvioi uusimmat mallit.       | Uusissa mallisukupolvissa on todennäköisesti paremmat ominaisuudet ja laatu, mutta ne voivat myös aiheuttaa suurempia kustannuksia. Arvioi niiden vaikutus ja tee sen perusteella päätökset siirtymisestä.                                                                                |
| Erota ohjeet ja konteksti toisistaan   | Tarkista, määritteleekö mallisi/palveluntarjoaja _erottimia_ ohjeiden sekä ensisijaisen ja toissijaisen sisällön erottamiseksi selvemmin. Tämä voi auttaa malleja painottamaan tokeneita tarkemmin.                                                         |
| Ole täsmällinen ja selkeä             | Kuvaile tarkemmin haluttua kontekstia, lopputulosta, pituutta, muotoa, tyyliä jne. Tämä parantaa sekä vastausten laatua että johdonmukaisuutta. Tallenna hyväksi havaitut ohjeet uudelleenkäytettäviin malleihin.                                                          |
| Kuvaile tarkasti ja käytä esimerkkejä      | Mallit saattavat toimia paremmin, kun näytät ja kerrot. Aloita `zero-shot` lähestymistavalla, jossa annat sille ohjeen (mutta et esimerkkejä) ja kokeile sitten `few-shot` tarkennuksena antaa muutamia esimerkkejä halutusta tulosteesta. Käytä vertauksia. |
| Käytä vihjeitä vastausten käynnistämiseen | Ohjaa mallia kohti haluttua lopputulosta antamalla sille sanoja tai ilmauksia, joita se voi käyttää vastauksen aloituksena.                                                                                                               |
| Toista tarvittaessa                       | Joskus ohjeet täytyy toistaa mallille. Anna ohjeet ennen ensisijaista sisältöä ja sen jälkeen, käytä ohjetta ja vihjettä jne. Kokeile ja validoi, mikä toimii.                                                         |
| Järjestyksellä on väliä                     | Tietojen esitysjärjestys voi vaikuttaa mallin tulosteeseen jopa oppimisesimerkeissä viimeaikaisuusvinouman vuoksi. Kokeile eri vaihtoehtoja selvittääksesi, mikä toimii parhaiten.                                                               |
| Anna mallille mahdollisuus kieltäytyä           | Anna mallille _varavaihtoehtoinen_ vastaus, jonka se voi antaa, jos se ei jostain syystä pysty suorittamaan tehtävää. Tämä voi vähentää mallien tuottamien virheellisten tai keksittyjen vastausten todennäköisyyttä.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Kuten kaikkien parhaiden käytäntöjen kohdalla, muista, että _tulokset voivat vaihdella_ mallin, tehtävän ja toimialan mukaan. Käytä näitä lähtökohtana ja kokeile, mikä toimii sinulle parhaiten. Arvioi kehotteiden suunnitteluprosessiasi jatkuvasti uudelleen uusien mallien ja työkalujen tullessa saataville. Kiinnitä huomiota prosessin skaalautuvuuteen ja vastausten laatuun.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Tehtävä

Onnittelut! Olet päässyt oppitunnin loppuun! Nyt on aika kokeilla joitakin näistä käsitteistä ja tekniikoista käytännössä!

Tehtävää varten käytämme Jupyter Notebookia, joka sisältää vuorovaikutteisesti suoritettavia harjoituksia. Voit myös lisätä Notebookiin omia Markdown- ja koodisoluja ideoiden ja tekniikoiden itsenäiseen tutkimiseen.

### Aloita haarukoimalla repositorio ja

- (Suositus) käynnistä GitHub Codespaces
- (Vaihtoehtoisesti) kloonaa repositorio paikalliselle laitteellesi ja käytä sitä Docker Desktopin kanssa
- (Vaihtoehtoisesti) avaa Notebook haluamassasi Notebook-ajoalustassa.

### Määritä seuraavaksi ympäristömuuttujat

- Kopioi `.env.copy` repositorion juurihakemistossa oleva tiedosto kohteeseen `.env` ja täytä `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` - ja `AZURE_OPENAI_DEPLOYMENT` arvot. Palaa [Learning Sandbox -osioon](#learning-sandbox) saadaksesi lisätietoja.

### Avaa seuraavaksi Jupyter Notebook

- Valitse ajonaikainen ydin. Jos käytät vaihtoehtoa 1 tai 2, valitse **Python (GenAI course)**, dev containerin tarjoama Python 3.14.11 -ydin.

Nyt voit suorittaa harjoitukset. Huomaa, ettei tässä ole _oikeita eikä vääriä_ vastauksia – tarkoituksena on vain kokeilla eri vaihtoehtoja yrityksen ja erehdyksen kautta sekä kehittää intuitiota siitä, mikä toimii kullakin mallilla ja sovellusalueella.

_Tästä syystä tässä oppitunnissa ei ole koodiratkaisuja. Sen sijaan Notebookissa on Markdown-soluja, joiden otsikkona on ”My Solution:” ja joissa näytetään yksi esimerkkitulos.._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Tietotesti

Mikä seuraavista on hyvä kehote, jossa noudatetaan kohtuullisia parhaita käytäntöjä?

1. Näytä minulle kuva punaisesta autosta
2. Näytä minulle kuva punaisesta Volvo XC90 -autosta, joka on pysäköity jyrkänteen reunalle auringonlaskun aikaan
3. Näytä minulle kuva punaisesta Volvo XC90 -autosta

Vastaus: 2. Se on paras kehote, sillä siinä annetaan tietoja siitä, ”mitä” halutaan, ja kuvaillaan asia tarkasti (kyseessä ei ole mikä tahansa auto, vaan tietyn merkkinen ja mallinen auto) ja lisäksi siinä kuvataan ympäristö. Vaihtoehto 3 on seuraavaksi paras, sillä siinäkin on paljon kuvailevia yksityiskohtia.

## 🚀 Haaste

Kokeile, osaatko hyödyntää ”vihje”-tekniikkaa kehotteella: Täydennä lause ”Näytä minulle kuva punaisesta Volvo-merkki- ja ”. Mitä se vastaa, ja miten parantaisit kehotetta?

## Hienoa työtä! Jatka oppimista

Haluatko oppia lisää erilaisista kehotteiden suunnittelun käsitteistä? Siirry [jatko-opiskelusivulle](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) löytääksesi muita hyödyllisiä aiheeseen liittyviä resursseja.

Siirry oppitunnille 5, jossa tutustumme [edistyneisiin kehotetekniikoihin](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->