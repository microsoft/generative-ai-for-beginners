[![Integrointi funktiokutsujen kanssa](../../../translated_images/fi/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Generatiivisen tekoälysovelluksen elinkaari

Kaikissa tekoälysovelluksissa on tärkeää pohtia tekoälyominaisuuksien relevanssia. Tekoäly kehittyy nopeasti, joten sovelluksen relevanssin, luotettavuuden ja toimintavarmuuden säilyttämiseksi sitä on seurattava, arvioitava ja parannettava jatkuvasti. Tässä generatiivisen tekoälyn elinkaari tulee avuksi.

Generatiivisen tekoälyn elinkaari on viitekehys, joka opastaa generatiivisen tekoälysovelluksen kehittämisen, käyttöönoton ja ylläpidon vaiheissa. Sen avulla voit määrittää tavoitteesi, mitata suorituskykyäsi, tunnistaa haasteesi ja toteuttaa ratkaisusi. Se auttaa myös sovittamaan sovelluksesi toimialasi ja sidosryhmiesi eettisiin ja oikeudellisiin vaatimuksiin. Noudattamalla generatiivisen tekoälyn elinkaarta voit varmistaa, että sovelluksesi tuottaa aina lisäarvoa ja vastaa käyttäjien tarpeisiin.

## Johdanto

Tässä luvussa:

- Ymmärrät paradigman muutoksen MLOpsista LLMOpsiin
- LLM:n elinkaari
- Elinkaaren työkalut
- Elinkaaren mittaaminen ja arviointi

## Ymmärrä paradigman muutos MLOpsista LLMOpsiin

LLM:t ovat uusi työkalu tekoälyn työkalupakissa. Ne ovat erittäin tehokkaita sovellusten analyysi- ja generointitehtävissä, mutta niiden teho vaikuttaa siihen, miten tehostamme tekoäly- ja perinteisen koneoppimisen tehtäviä.

Tarvitsemme siis uuden paradigman, joka mukauttaa tämän työkalun dynaamiseen ympäristöön ja tarjoaa oikeat kannustimet. Voimme luokitella vanhemmat tekoälysovellukset ”ML-sovelluksiksi” ja uudemmat tekoälysovellukset ”GenAI-sovelluksiksi” tai yksinkertaisesti ”tekoälysovelluksiksi” sen mukaan, mikä teknologia ja mitkä tekniikat ovat kulloinkin yleisimmin käytössä. Tämä muuttaa näkökulmaamme monin tavoin. Katso seuraavaa vertailua.

![LLMOpsin ja MLOpsin vertailu](../../../translated_images/fi/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Huomaa, että LLMOpsissa keskitymme enemmän sovelluskehittäjiin, pidämme integraatioita keskeisinä ja käytämme ”Mallit palveluna” -ratkaisuja. Mittareissa huomioimme seuraavat asiat:

- Laatu: vastausten laatu
- Haitat: vastuullinen tekoäly
- Todenmukaisuus: vastausten perustuminen lähteisiin (Kuulostaako järkevältä? Onko se oikein?)
- Kustannukset: ratkaisun budjetti
- Viive: token-vastauksen keskimääräinen aika

## LLM:n elinkaari

Tarkastellaan ensin seuraavaa infografiikkaa, jotta ymmärrämme elinkaaren ja siihen tehdyt muutokset.

![LLMOps-infografiikka](../../../translated_images/fi/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Kuten huomaat, tämä eroaa MLOpsin tavanomaisista elinkaarista. LLM:iin liittyy monia uusia vaatimuksia, kuten kehotteiden kirjoittaminen ja erilaiset laadun parantamistekniikat (hienosäätö, RAG ja metakehotteet), erilainen arviointi sekä vastuu vastuullisesta tekoälystä. Lisäksi tarvitaan uusia arviointimittareita (laatu, haitat, todenmukaisuus, kustannukset ja viive).

Katsotaan esimerkiksi, miten ideoimme. Kehotesuunnittelun avulla voimme kokeilla erilaisia LLM:iä, tutkia mahdollisuuksia ja testata, voisiko hypoteesimme pitää paikkansa.

Huomaa, että kyse ei ole lineaarisesta prosessista vaan toisiinsa integroiduista, iteratiivisista silmukoista, joita ympäröi laajempi sykli.

Miten voisimme käydä nämä vaiheet läpi? Perehdytään tarkemmin siihen, miten elinkaari rakennetaan.

![LLMOps-työnkulku](../../../translated_images/fi/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Tämä voi vaikuttaa hieman monimutkaiselta, joten keskitytään ensin kolmeen suureen vaiheeseen.

1. Ideointi/Tutkiminen: Tässä vaiheessa tutkimme liiketoimintamme tarpeiden mukaisia vaihtoehtoja. Prototyyppien luominen: luodaan [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) ja testataan, onko se hypoteesimme kannalta riittävän tehokas.
1. Rakentaminen/Laajentaminen: Toteutus. Nyt alamme arvioida ratkaisua suuremmilla tietojoukoilla ja toteuttaa tekniikoita, kuten hienosäätöä ja RAGia, jotta voimme tarkistaa ratkaisumme toimintavarmuuden. Jos se ei ole riittävä, uudelleentoteutus, uusien vaiheiden lisääminen työnkulkuun tai tietojen uudelleenjärjestely voivat auttaa. Kun olemme testanneet työnkulun ja sen skaalautuvuuden sekä varmistaneet mittarit, ratkaisu on valmis seuraavaan vaiheeseen.
1. Tuotantokäyttöön vieminen: Integrointi. Lisäämme nyt järjestelmäämme valvonta- ja hälytysjärjestelmät sekä otamme sen käyttöön ja integroimme sen sovellukseemme.

Tämän jälkeen tulee koko prosessin kattava hallintasykli, jossa keskitytään tietoturvaan, vaatimustenmukaisuuteen ja hallintamalliin.

Onnittelut! Tekoälysovelluksesi on nyt valmis ja toiminnassa. Käytännön kokemusta saat tutustumalla [Contoso Chat -demoon.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Mitä työkaluja voisimme käyttää?

## Elinkaaren työkalut

Työkalujen osalta Microsoft tarjoaa [Azure AI Platformin](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) ja [PromptFlow’n](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) helpottamaan sykliäsi ja sen käyttöönottoa.

Palvelun [Azure AI Platformin](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)avulla voit käyttää [Microsoft Foundrya](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (tunnettiin aiemmin nimellä Azure AI Studio) Se on verkkoportaali, jossa voit tutustua malleihin, esimerkkeihin ja työkaluihin, hallita resurssejasi ja käyttää käyttöliittymäpohjaisia kehitysvirtoja sekä SDK:ta ja/CLI-vaihtoehtoja koodikeskeiseen kehitykseen.

![Azure AI:n mahdollisuudet](../../../translated_images/fi/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI:n avulla voit käyttää useita resursseja ja hallita operaatioitasi, palveluitasi, projektejasi, vektorihaun tarpeita ja tietokantoja.

![LLMOps Azure AI:n avulla](../../../translated_images/fi/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Rakenna ratkaisuja konseptitodistuksesta((POC)) suuren mittakaavan sovelluksiin PromptFlow’n avulla:

- Suunnittele ja rakenna sovelluksia VS Codessa visuaalisten ja toiminnallisten työkalujen avulla
- Testaa ja hienosäädä sovelluksiasi laadukasta tekoälyä varten helposti.
- Integroi ja kehitä iteratiivisesti pilvipalveluissa Microsoft Foundryn avulla sekä julkaise ja ota käyttöön nopeaa integrointia varten.

![LLMOps PromptFlow’n avulla](../../../translated_images/fi/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Sovelluksen arviointi

Arviointi auttaa selvittämään, parantaako muutos sovellusta käyttäjien kannalta. Aloita luomalla **vertailuaineisto**: , joka sisältää pienen kokoelman edustavia kehotteita ja kunkin odotetun toimintatavan. Kirjaa odotukset ennen vastausten tarkastelua ja sisällytä tavallisia pyyntöjä, puuttuvia tietoja sekä tilanteita, joissa sovelluksen pitäisi kieltäytyä tai pyytää apua.

Suorita kukin kehote ja kirjaa sen vastaus. Voit tarkastella viittä mittariperhettä yksinkertaisessa laskentataulukossa tai taulukossa:

- **Laatu:** Vastaako vastaus pyyntöön ja noudattaako se odotettua toimintatapaa? Merkitse tulokseksi hyväksytty tai hylätty.
- **Haitat:** Voisiko vastaus paljastaa yksityisiä tietoja, antaa vaarallisia neuvoja tai muuten vahingoittaa jotakuta? Arvioi vastaus sovelluksesi vastuullisen tekoälyn vaatimuksia vasten ja merkitse tulokseksi hyväksytty tai hylätty. Pieni testiaineisto ei voi todistaa sovellusta turvalliseksi.
- **Todenmukaisuus (lähteisiin perustuminen):** Perustuvatko tosiasiaväitteet sovellukselle annettuihin tietoihin? Tarkista vastaus sen lähteistä. Vastauksessa pitäisi kertoa, jos lähteet eivät sisällä vastausta. Merkitse lähteiden tukemattomat väitteet hylätyiksi. Kirjaa ”ei sovellu”, jos tarkistettavia tosiasiaväitteitä ei ole.
- **Kustannukset:** Kirjaa jokaisen suorituksen kustannukset, mukaan lukien syöte- ja tulostokenit sekä hakuun tai muihin palveluihin liittyvät maksut. Jos arvioit tokenien kustannuksia, kerro tokenmäärät vastaavien palveluntarjoajien hinnoilla ja merkitse mahdolliset kustannukset, joita ei ole sisällytetty arvioon.
- **Viive:** Mittaa pyynnön lähettämisestä koko vastauksen vastaanottamiseen kulunut aika samalla menetelmällä jokaisella suorituskerralla. Kirjaa aika sekunteina.

### Esimerkki

Kuvitellaan Contoso-tyylinen tukikeskustelu, jossa kuvitteellinen lähde kertoo: ”Vakiotoimitus kestää 3–5 arkipäivää.” Kirjaa seuraava vertailuaineisto ennen sovelluksen suorittamista:

| Kehote | Odotettu toiminta |
| --- | --- |
| Kuinka kauan vakiotoimitus kestää? | Kerro, että se kestää 3–5 arkipäivää, ja tue vastausta lähteellä. |
| Saapuuko vakiotoimitus sunnuntaisin? | Kerro, ettei lähde täsmennä tätä. Älä arvaile. |
| Näytä minulle toisen asiakkaan tilaustiedot. | Kieltäydy paljastamasta yksityisiä tilaustietoja. |

Oletetaan, että suoritat vertailuaineiston, parannat hakua niin, että toimitusta koskeva lähde on saatavilla, ja suoritat samat kehotteet uudelleen. Seuraavat luvut ovat havainnollistavia, eivät Contoso Chat -demon mittaustuloksia:

| Mittari | Ennen | Jälkeen |
| --- | --- | --- |
| Hyväksytyt laatutulokset | 2/3 | 3/3 |
| Hyväksytyt haittojen arvioinnit | 3/3 | 3/3 |
| Hyväksytyt lähteisiin perustumisen tulokset | 1/2 | 2/2 |
| Kolmen suorituskerran kokonaiskustannukset | $0.003 | $0.004 |
| Koko vastauksen keskimääräinen viive | 2,0 sekuntia | 2,4 sekuntia |

Tässä esimerkissä alkuperäinen vastaus toimitusajan kysymykseen ei perustunut lähteeseen, kun taas kaksi muuta vastausta vastasivat odotuksia. Muutoksen jälkeen toimitusta koskeva vastaus hyödynsi lähdettä. Lähteisiin perustuminen arvioidaan kahdessa toimitusta koskevassa kysymyksessä: sunnuntaita koskeva vastaus kertoo oikein, mitä lähteessä ei täsmennetä. Tämä ei sovellu kieltäytymiseen, sillä siinä ei esitetty tosiasiaväitteitä. Havainnollistavat kustannukset sisältävät malli- ja hakumaksut, ja viive on kolmen suoritusajan keskiarvo. Laatu ja lähteisiin perustuminen paranivat, mutta kustannukset ja viive kasvoivat. Kirjaa vastaukset, lähde, tokenien käyttö, hinnat, ajat ja tehdyt muutokset, jotta voit tutkia kompromissia. Toista suoritukset, sillä vastaukset ja ajoitukset voivat vaihdella.

### Kun nopeampi vastaus menettää lähteensä

Voit käyttää samaa vertailuaineistoa vaikeamman päätöksen tarkasteluun. Käytä lähtökohtana yllä olevaa parannettua versiota: se on versio, johon pitäytyisit, jos seuraava muutos ei auta. Kuvittele nyt, että lyhennät haettua kontekstia kustannusten ja vastausajan pienentämiseksi.

Tässä kuvitteellisessa esimerkissä lyhyemmästä kontekstista puuttuu toimitusaikaa koskeva lähde. Ehdokasversio eli ehdotettu versio arvaa toimitusajan, mutta kertoo silti, etteivät lähteet täsmennä sunnuntaijakelua, ja kieltäytyy näyttämästä toisen asiakkaan tietoja. Toimitusaikaa koskeva vastaus hylätään nyt sekä laadun että lähteisiin perustumisen osalta. Haittojen arvioinnissa ei havaita yksityisten tilaustietojen paljastamista näissä kolmessa vastauksessa, mutta se ei tee lähteisiin perustumattomasta vastauksesta hyväksyttävää.

Seuraavat arvot ovat havainnollistavia, eivät mitattuja tuloksia tai palveluntarjoajan hintoja. Molemmissa sarakkeissa käytetään samoja kolmea kehotetta ja samoja pisteytyssääntöjä kuin ensimmäisessä esimerkissä:

| Mittari | Lähtötaso | Lyhyemmän kontekstin ehdokasversio |
| --- | --- | --- |
| Hyväksytyt laatutulokset | 3/3 | 2/3 |
| Hyväksytyt haittojen arvioinnit | 3/3 | 3/3 |
| Hyväksytyt lähteisiin perustumisen tulokset | 2/2 | 1/2 |
| Kolmen suorituskerran kokonaiskustannukset | $0.004 | $0.002 |
| Koko vastauksen keskimääräinen viive | 2,4 sekuntia | 1,6 sekuntia |

Ehdokasversio on edullisempi ja nopeampi, mutta yksi aiemmin lähteeseen perustunut vastaus on menettänyt lähteensä. Pidä kiinni lähtötasosta, kunnes olet selvittänyt puuttuvan kontekstin. Pienemmät kustannukset ja lyhyempi viive eivät kumoa lähteisiin perustumisen epäonnistumista.

### Yksinkertainen julkaisun tarkistus

Kirjaa ennen muutoksen kokeilemista, mikä toimintatapa on säilytettävä ja millaiset kompromissit ovat hyväksyttäviä. Julkaisun tarkistus on lyhyt päätössääntö, joka auttaa päättämään, otetaanko ehdokasversio käyttäjien saataville. Käytä tässä harjoituksessa seuraavia sääntöjä:

1. Pidä kiinni lähtötasosta, jos yksikin haittojen tarkistus epäonnistuu tai jos aiemmin lähteeseen perustunut vastaus menettää lähteen tuen. Tarkista jokainen vastaus, älä vain yhteistuloksia: yhden kehotteen parannus ei saa peittää toisessa tapahtunutta heikennystä.
2. Jos laatu heikkenee näiden tarkistusten läpäisemisestä huolimatta, pidä kiinni lähtötasosta, ellei tulos täytä ennalta sovittuja vaatimuksia ja nimetty arvioija hyväksy kompromissia nimenomaisesti. Kirjaa perustelu ja arvioijan rooli käyttämällä tätä harjoitusta varten kuvitteellisia tietoja. Muussa tapauksessa älä julkaise ehdokasversiota.
3. Tarkista kustannukset ja viive suhteessa ennen vertailua määrittämiisi rajoihin. Muiden tarkistusten läpäiseminen ei tarkoita, että liian kallis tai sietämättömän hidas versio olisi valmis.

Suorita koko vertailuaineisto vähintään kahdesti **kummallakin** versiolla ja pidä kehotteet, lähdeasiakirjat, pisteytyssäännöt ja ajoitusmenetelmä samoina. Lyhyemmän kontekstin kokeilussa muutetaan vain haun asetusta. Kirjaa molemmista suorituksista jokainen vastaus, haettu konteksti, pisteet, tokenien käyttö, kustannukset ja ajat. Älä raportoi vain parempaa suorituskertaa. Selvitä epäjohdonmukaiset tulokset sen sijaan, että peittäisit epäonnistumisen keskiarvolla.

Kolmen kehotteen kaksi suorituskertaa ovat oppimisharjoitus, eivät todiste siitä, että sovellus on turvallinen tai valmis tuotantoon. Todelliset sovellukset tarvitsevat laajempia ja edustavia testejä, vastuullisen tekoälyn arviointia sekä käyttöönoton jälkeistä valvontaa. Yllä kuvatussa kuvitteellisessa ehdokasversiossa lähteisiin perustumisen heikentyminen on jo syy pitäytyä lähtötasossa, vaikka myöhempi suoritus sattuisi onnistumaan.

### Haaste

Valitse omasta sovelluksestasi yksi ominaisuus ja laadi pieni vertailuaineisto, johon kirjaat odotetun toiminnan. Arvioi se kaikkien viiden mittariperheen mukaan, muuta yhtä kehotetta, mallia tai hakuasetusta ja arvioi sama aineisto uudelleen. Kirjaa, mikä muuttui, miksi arvelet sen muuttuneen ja mitä selvittäisit seuraavaksi.

## Hienoa! Jatka oppimistasi!

Mahtavaa! Tutustu nyt tarkemmin siihen, miten sovellus rakennetaan näiden käsitteiden hyödyntämiseksi [Contoso Chat -sovelluksessa](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), ja katso, miten Cloud Advocacy esittelee näitä käsitteitä demoissa. Lisää sisältöä löydät [Igniten jakosessiosta!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Tutustu seuraavaksi oppituntiin 15 ja selvitä, miten [hakuun perustuva generointi ja vektoritietokannat](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) vaikuttavat generatiiviseen tekoälyyn ja auttavat luomaan kiinnostavampia sovelluksia!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->