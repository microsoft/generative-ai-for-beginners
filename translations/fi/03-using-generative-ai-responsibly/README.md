# Generatiivisen tekoälyn vastuullinen käyttö

[![Generatiivisen tekoälyn vastuullinen käyttö](../../../translated_images/fi/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Napsauta yllä olevaa kuvaa nähdäksesi tämän oppitunnin videon_

Tekoäly ja erityisesti generatiivinen tekoäly on helppo kokea kiehtovaksi, mutta sinun on pohdittava, miten käyttäisit sitä vastuullisesti. Sinun on mietittävä esimerkiksi, miten varmistat tulosten oikeudenmukaisuuden, haitattomuuden ja paljon muuta. Tämän luvun tarkoituksena on antaa mainittua taustatietoa, kertoa, mitä on syytä ottaa huomioon, ja näyttää, miten voit aktiivisesti parantaa tekoälyn käyttöäsi.

## Johdanto

Tässä oppitunnissa käsitellään seuraavia aiheita:

- Miksi vastuullinen tekoäly tulisi asettaa etusijalle generatiivisen tekoälyn sovelluksia rakennettaessa.
- Vastuullisen tekoälyn keskeiset periaatteet ja niiden yhteys generatiiviseen tekoälyyn.
- Miten vastuullisen tekoälyn periaatteet otetaan käyttöön strategioiden ja työkalujen avulla.

## Oppimistavoitteet

Oppitunnin suoritettuasi tiedät:

- Miksi vastuullinen tekoäly on tärkeää generatiivisen tekoälyn sovelluksia rakennettaessa.
- Milloin vastuullisen tekoälyn keskeisiä periaatteita kannattaa pohtia ja soveltaa generatiivisen tekoälyn sovelluksia rakennettaessa.
- Mitä työkaluja ja strategioita voit käyttää vastuullisen tekoälyn toteuttamiseen käytännössä.

## Vastuullisen tekoälyn periaatteet

Generatiivinen tekoäly ei ole koskaan herättänyt yhtä paljon innostusta kuin nyt. Innostus on tuonut alalle paljon uusia kehittäjiä, huomiota ja rahoitusta. Tämä on erittäin myönteistä kaikille, jotka haluavat rakentaa tuotteita ja yrityksiä generatiivisen tekoälyn avulla, mutta on myös tärkeää edetä vastuullisesti.

Tällä kurssilla keskitymme startup-yrityksemme ja tekoälykoulutustuotteemme rakentamiseen. Noudatamme vastuullisen tekoälyn periaatteita: oikeudenmukaisuutta, inklusiivisuutta ja luotettavuutta/turvallisuutta, tietoturvaa ja yksityisyyttä, läpinäkyvyyttä ja vastuuvelvollisuutta. Näiden periaatteiden avulla tarkastelemme, miten ne liittyvät generatiivisen tekoälyn käyttöön tuotteissamme.

## Miksi vastuullinen tekoäly kannattaa asettaa etusijalle

Tuotetta rakennettaessa ihmiskeskeinen lähestymistapa, jossa käyttäjän etu pidetään mielessä, johtaa parhaisiin tuloksiin.

Generatiivisen tekoälyn ainutlaatuisuus piilee sen kyvyssä tuottaa käyttäjille hyödyllisiä vastauksia, tietoa, ohjeita ja sisältöä. Tämä onnistuu ilman monia manuaalisia vaiheita ja voi tuottaa vaikuttavia tuloksia. Ilman asianmukaista suunnittelua ja strategioita se voi valitettavasti aiheuttaa myös haittaa käyttäjille, tuotteellesi ja koko yhteiskunnalle.

Tarkastellaanpa joitakin (mutta ei kaikkia) näistä mahdollisesti haitallisista seurauksista:

### Hallusinaatiot

Hallusinaatioilla tarkoitetaan sitä, että LLM tuottaa sisältöä, joka on joko täysin järjetöntä tai jonka tiedämme muiden tietolähteiden perusteella tosiasiallisesti vääräksi.

Oletetaan esimerkiksi, että rakennamme startup-yrityksellemme ominaisuuden, jonka avulla opiskelijat voivat esittää mallille historiakysymyksiä. Opiskelija esittää kysymyksen `Who was the sole survivor of Titanic?`

Malli tuottaa esimerkiksi alla olevan kaltaisen vastauksen:

![Kehote: ”Kuka oli Titanicin ainoa eloonjäänyt?”](../../../translated_images/fi/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Lähde: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Tämä on hyvin itsevarma ja perusteellinen vastaus. Valitettavasti se on väärä. Jo vähäiselläkin tutkimuksella selviää, että Titanicin onnettomuudesta selvisi useampi kuin yksi henkilö. Tätä aihetta vasta tutkimaan alkavalle opiskelijalle vastaus voi olla niin vakuuttava, ettei sitä kyseenalaisteta vaan sitä pidetään faktana. Seurauksena voi olla, että tekoälyjärjestelmään ei luoteta ja startup-yrityksemme maine kärsii.

Olemme nähneet jokaisen LLM-mallin uuden version myötä suorituskyvyn parantuneen hallusinaatioiden vähentämisessä. Parannuksista huolimatta meidän sovelluskehittäjien ja käyttäjien on edelleen oltava tietoisia näistä rajoituksista.

### Haitallinen sisältö

Aiemmassa osiossa käsittelimme tilanteita, joissa LLM tuottaa virheellisiä tai järjettömiä vastauksia. Toinen riski, josta meidän on oltava tietoisia, on se, että malli tuottaa haitallista sisältöä.

Haitalliseksi sisällöksi voidaan määritellä seuraava:

- Itsensä vahingoittamiseen tai tiettyjen ryhmien vahingoittamiseen liittyvien ohjeiden antaminen tai siihen kannustaminen.
- Vihamielinen tai halventava sisältö.
- Minkä tahansa tyyppisen hyökkäyksen tai väkivallanteon suunnittelun opastaminen.
- Ohjeiden antaminen laittoman sisällön löytämiseen tai laittomien tekojen tekemiseen.
- Seksuaalisesti eksplisiittisen sisällön näyttäminen.

Startup-yrityksessämme haluamme varmistaa, että käytössämme on oikeat työkalut ja strategiat, jotta opiskelijat eivät näe tällaista sisältöä.

### Oikeudenmukaisuuden puute

Oikeudenmukaisuus määritellään näin: ”varmistetaan, ettei tekoälyjärjestelmä sisällä vinoumia tai syrjintää ja että se kohtelee kaikkia oikeudenmukaisesti ja tasapuolisesti.” Generatiivisen tekoälyn maailmassa haluamme varmistaa, ettei malli vahvista syrjäytettyjen ryhmien poissulkevia maailmankuvia.

Tällaiset tulokset eivät ainoastaan heikennä käyttäjillemme tarjottavia myönteisiä tuotekokemuksia, vaan aiheuttavat myös lisää haittaa yhteiskunnalle. Sovelluskehittäjinä meidän tulisi aina ottaa huomioon laaja ja monimuotoinen käyttäjäkunta, kun rakennamme generatiivista tekoälyä hyödyntäviä ratkaisuja.

## Generatiivisen tekoälyn vastuullinen käyttö

Nyt kun olemme tunnistaneet vastuullisen generatiivisen tekoälyn merkityksen, tarkastellaan neljää vaihetta, joiden avulla voimme rakentaa tekoälyratkaisuja vastuullisesti:

![Haittojen lieventämisen sykli](../../../translated_images/fi/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Mahdollisten haittojen arviointi

Ohjelmistotestauksessa testaamme käyttäjän odotettua toimintaa sovelluksessa. Vastaavasti mahdollisia haittoja voidaan arvioida hyvin testaamalla monenlaisia kehotteita, joita käyttäjät todennäköisimmin käyttävät.

Koska startup-yrityksemme rakentaa koulutustuotetta, olisi hyvä laatia luettelo koulutukseen liittyvistä kehotteista. Niillä voitaisiin käsitellä tiettyä oppiainetta, historiallisia tosiasioita ja opiskelijaelämää koskevia aiheita.

### Mahdollisten haittojen lieventäminen

Nyt on aika löytää keinoja estää tai rajoittaa mallin ja sen vastausten mahdollisesti aiheuttamia haittoja. Tätä voidaan tarkastella neljällä eri tasolla:

![Haittojen lieventämisen tasot](../../../translated_images/fi/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Malli**. Valitaan kuhunkin käyttötarkoitukseen sopiva malli. Suuremmat ja monimutkaisemmat mallit, kuten GPT-4, voivat aiheuttaa suuremman haitallisen sisällön riskin, jos niitä käytetään rajattuihin ja tarkasti määriteltyihin käyttötarkoituksiin. Koulutusdatan käyttäminen hienosäätöön vähentää myös haitallisen sisällön riskiä.

- **Turvajärjestelmä**. Turvajärjestelmä on mallia palvelevan alustan työkalujen ja asetusten kokonaisuus, joka auttaa lieventämään haittoja. Esimerkki tästä on Azure OpenAI -palvelun sisällönsuodatusjärjestelmä. Järjestelmien tulisi myös havaita jailbreak-hyökkäykset ja ei-toivottu toiminta, kuten bottien lähettämät pyynnöt.

- **Metakehote**. Metakehotteiden ja maadoittamisen avulla mallia voidaan ohjata tai rajoittaa tiettyjen toimintatapojen ja tietojen perusteella. Tähän voidaan käyttää järjestelmälle annettavia syötteitä, joilla määritetään mallin rajoitukset. Lisäksi voidaan tarjota järjestelmän käyttötarkoitukseen tai toimialaan paremmin liittyviä tuloksia.

Tähän voidaan käyttää myös esimerkiksi hakuun perustuvan täydennetyn generoinnin tekniikoita (RAG) jotta malli hakisi tietoja vain valituista luotetuista lähteistä. Kurssin myöhemmässä oppitunnissa käsitellään [hakusovellusten rakentamista](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Käyttökokemus**. Viimeisellä tasolla käyttäjä on jollain tavalla suoraan vuorovaikutuksessa mallin kanssa sovelluksemme käyttöliittymän kautta. Näin voimme suunnitella käyttöliittymän/ja käyttäjäkokemuksen rajoittamaan käyttäjän mallille lähettämien syötteiden tyyppejä sekä käyttäjälle näytettävää tekstiä tai kuvia. Tekoälysovellusta käyttöönotettaessa meidän on myös kerrottava avoimesti, mitä generatiivista tekoälyä hyödyntävä sovelluksemme voi ja ei voi tehdä.

Aiheesta on oma kokonainen oppituntinsa [Tekoälysovellusten käyttökokemuksen suunnittelu](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Mallin arviointi**. LLM-mallien kanssa työskentely voi olla haastavaa, sillä emme aina voi hallita mallin koulutuksessa käytettyä dataa. Tästä huolimatta meidän tulisi aina arvioida mallin suorituskykyä ja tuloksia. Mallin tarkkuutta, samankaltaisuutta, lähteisiin perustuvuutta ja tulosten relevanssia on edelleen tärkeää mitata. Näin lisätään avoimuutta ja luottamusta sidosryhmien ja käyttäjien keskuudessa.

### Vastuullisen generatiivisen tekoälyratkaisun operointi

Tekoälysovellusten operatiivisten käytäntöjen rakentaminen on viimeinen vaihe. Siihen kuuluu yhteistyö startup-yrityksemme muiden osien, kuten lakiasioiden ja tietoturvan, kanssa, jotta noudatamme kaikkia sääntelyvaatimuksia. Ennen julkaisua haluamme myös laatia suunnitelmat toimitusta, häiriötilanteiden käsittelyä ja käyttöönoton peruuttamista varten, jotta käyttäjillemme ei aiheudu kasvavaa haittaa.

## Työkalut

Vastuullisten tekoälyratkaisujen kehittäminen saattaa tuntua suurelta urakalta, mutta vaiva kannattaa. Generatiivisen tekoälyn alan kasvaessa kehittyvät myös työkalut, joiden avulla kehittäjät voivat sisällyttää vastuullisuuden tehokkaasti työnkulkuihinsa. Esimerkiksi [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) voi auttaa tunnistamaan haitallista teksti- ja kuvasisältöä API-pyynnön avulla.

## Tietotesti

Mitä asioita sinun on otettava huomioon varmistaaksesi tekoälyn vastuullisen käytön?

1. Vastauksen oikeellisuus.
1. Haitallinen käyttö: tekoälyä ei käytetä rikollisiin tarkoituksiin.
1. Varmistetaan, ettei tekoälyssä ole vinoumia tai syrjintää.

Vastaus: 2 ja 3 ovat oikein. Vastuullinen tekoäly auttaa huomioimaan, miten haitallisia vaikutuksia ja vinoumia voidaan lieventää, ja paljon muuta.

## 🚀 Haaste

Tutustu [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) ja selvitä, mitä voit ottaa käyttöön omassa käytössäsi.

## Hienoa työtä – jatka oppimista

Kun olet suorittanut tämän oppitunnin, tutustu [Generatiivisen tekoälyn oppimiskokoelmaamme](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ja syvennä generatiivista tekoälyä koskevaa osaamistasi!

Siirry oppitunnille 4, jossa käsittelemme aihetta [Kehotesuunnittelun perusteet](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->