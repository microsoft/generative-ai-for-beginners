[![Integrointi funktiokutsuihin](../../../translated_images/fi/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Generatiivisen tekoälyn sovelluksen elinkaari

Kaikissa tekoälysovelluksissa on tärkeää pohtia tekoälyominaisuuksien merkityksellisyyttä, sillä tekoäly kehittyy nopeasti. Jotta sovelluksesi säilyy merkityksellisenä, luotettavana ja toimintavarmana, sitä on seurattava, arvioitava ja parannettava jatkuvasti. Tässä generatiivisen tekoälyn elinkaari astuu kuvaan.

Generatiivisen tekoälyn elinkaari on viitekehys, joka opastaa generatiivisen tekoälyn sovelluksen kehittämisen, käyttöönoton ja ylläpidon eri vaiheissa. Sen avulla voit määrittää tavoitteesi, mitata suorituskykyäsi, tunnistaa haasteesi ja toteuttaa ratkaisut niihin. Se auttaa myös sovittamaan sovelluksesi toimialasi ja sidosryhmiesi eettisiin ja oikeudellisiin vaatimuksiin. Noudattamalla generatiivisen tekoälyn elinkaarta voit varmistaa, että sovelluksesi tuottaa aina arvoa ja vastaa käyttäjien tarpeisiin.

## Johdanto

Tässä luvussa opit:

- ymmärtämään paradigman muutoksen MLOpsista LLMOpsiin
- LLM:n elinkaari
- Elinkaaren työkalut
- Elinkaaren mittarit ja arviointi

## Ymmärrä paradigman muutos MLOpsista LLMOpsiin

LLM:t ovat uusi työkalu tekoälyn työkalupakissa. Ne ovat erittäin tehokkaita sovellusten analyysi- ja generointitehtävissä, mutta tähän tehokkuuteen liittyy seurauksia sille, miten virtaviivaistamme tekoälyn ja perinteisen koneoppimisen tehtäviä.

Tarvitsemme siis uuden paradigman, jonka avulla voimme mukauttaa tämän työkalun dynaamiseen ympäristöön ja asettaa sille oikeat kannustimet. Voimme luokitella vanhemmat tekoälysovellukset ”ML-sovelluksiksi” ja uudemmat ”GenAI-sovelluksiksi” tai vain ”tekoälysovelluksiksi” sen mukaan, mitkä teknologiat ja menetelmät ovat kulloinkin yleisiä. Tämä muuttaa kerrontatapaamme monin tavoin. Katso seuraavaa vertailua.

![LLMOpsin ja MLOpsin vertailu](../../../translated_images/fi/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Huomaa, että LLMOpsissa keskitymme enemmän sovelluskehittäjiin, pidämme keskeisenä integraatioita, käytämme ”Mallit palveluna” -ratkaisuja ja tarkastelemme seuraavia mittareita.

- Laatu: vastausten laatu
- Haitallisuus: vastuullinen tekoäly
- Paikkansapitävyys: vastausten perustuminen lähteisiin (Onko se järkevää? Onko se oikein?)
- Kustannukset: ratkaisun budjetti
- Viive: vastaustokenien keskimääräinen vasteaika

## LLM:n elinkaari

Tarkastellaan ensin seuraavaa infografiikkaa, jotta ymmärrämme elinkaaren ja siihen tehdyt muutokset.

![LLMOps-infografiikka](../../../translated_images/fi/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Kuten huomaat, tämä poikkeaa MLOpsin tavallisista elinkaarista. LLM:iin liittyy monia uusia vaatimuksia, kuten kehotteiden suunnittelu ja erilaiset laatua parantavat tekniikat (hienosäätö, RAG ja metakehotteet), erilainen arviointi ja vastuulliseen tekoälyyn liittyvä vastuu sekä lopuksi uudet arviointimittarit (laatu, haitallisuus, paikkansapitävyys, kustannukset ja viive).

Tarkastellaan esimerkiksi ideointia. Kehotesuunnittelun avulla voit kokeilla erilaisia LLM-malleja, tutkia mahdollisuuksia ja testata, pitävätkö hypoteesisi paikkansa.

Huomaa, että kyseessä ei ole lineaarinen prosessi vaan toisiinsa liittyviä, iteratiivisia silmukoita, joita ympäröi laajempi sykli.

Miten näitä vaiheita voisi tutkia? Perehdytään tarkemmin siihen, miten elinkaari rakennetaan.

![LLMOps-työnkulku](../../../translated_images/fi/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Tämä saattaa näyttää hieman monimutkaiselta, joten keskitytään ensin kolmeen päävaiheeseen.

1. Ideointi/Tutkiminen: tässä vaiheessa voimme tutkia mahdollisuuksia liiketoimintamme tarpeiden mukaan. Prototypointi, jossa luodaan [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) ja testataan, riittääkö se hypoteesimme vahvistamiseen.
1. Rakentaminen/Laajentaminen: toteutus. Nyt alamme arvioida ratkaisua suuremmilla tietojoukoilla ja ottaa käyttöön tekniikoita, kuten hienosäätöä ja RAG:ia, jotta voimme tarkistaa ratkaisumme kestävyyden. Jos ratkaisu ei toimi, sen uudelleentoteutus, uusien vaiheiden lisääminen työnkulkuun tai tietojen uudelleenjärjestely voi auttaa. Kun olemme testanneet työnkulkumme ja sen skaalautuvuuden ja todenneet mittareidemme perusteella sen toimivaksi, se on valmis seuraavaan vaiheeseen.
1. Tuotantokäyttöön vieminen: integrointi. Nyt lisäämme järjestelmäämme valvonta- ja hälytysjärjestelmät sekä otamme sen käyttöön ja integroimme sen sovellukseemme.

Tämän lisäksi meillä on koko prosessin kattava hallintasykli, jossa keskitytään tietoturvaan, vaatimustenmukaisuuteen ja hallintamalliin.

Onnittelut! Tekoälysovelluksesi on nyt valmis käyttöönottoon. Käytännön kokemusta saat tutustumalla [Contoso Chat -demoon.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Mitä työkaluja voisimme käyttää?

## Elinkaaren työkalut

Microsoft tarjoaa työkaluiksi [Azure AI Platformin](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) ja [PromptFlow'n](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) jotka helpottavat elinkaaren toteuttamista ja auttavat saamaan sen nopeasti käyttöön.

Azure AI Platformin [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)avulla voit käyttää [Microsoft Foundrya](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (aiemmin Azure AI Studio) on verkkoportaali, jossa voit tutustua malleihin, esimerkkeihin ja työkaluihin, hallita resurssejasi ja käyttää käyttöliittymän kehitystyönkulkuja sekä SDK:n ja/CLI:n vaihtoehtoja koodikeskeiseen kehitykseen.

![Azure AI:n tarjoamat mahdollisuudet](../../../translated_images/fi/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI:n avulla voit käyttää useita resursseja ja hallita toimintoihin, palveluihin, projekteihin, vektorihakuun ja tietokantoihin liittyviä tarpeitasi.

![LLMOps Azure AI:n avulla](../../../translated_images/fi/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Rakenna ratkaisuja konseptin toimivuuden todentamisesta(POC) laajamittaisiin sovelluksiin PromptFlow'n avulla:

- Suunnittele ja rakenna sovelluksia VS Codessa visuaalisilla ja toiminnallisilla työkaluilla.
- Testaa ja hienosäädä sovelluksiasi laadukasta tekoälyä varten helposti.
- Integroi ja iteroi pilvipalvelussa Microsoft Foundryn avulla sekä julkaise ja ota käyttöön ratkaisuja nopeaa integrointia varten.

![LLMOps PromptFlow'n avulla](../../../translated_images/fi/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Sovelluksen arviointi

Arvioinnin avulla näet, parantaako muutos sovellustasi käyttäjien kannalta. Aloita laatimalla **vertailuaineisto**: eli pieni kokoelma edustavia kehotteita ja kunkin kehotteen odotettu toimintatapa. Kirjaa odotukset ennen vastausten tarkastelua ja sisällytä mukaan tavallisia pyyntöjä, puuttuvia tietoja sekä tilanteita, joissa sovelluksen pitäisi kieltäytyä tai pyytää apua.

Suorita kukin kehote ja tallenna vastaus. Voit tarkastella viittä mittariryhmää yksinkertaisessa laskentataulukossa tai taulukossa:

- **Laatu:** Vastaako vastaus pyyntöön ja noudattaako se odotettua toimintatapaa? Merkitse tulokseksi hyväksytty tai hylätty.
- **Haitallisuus:** Voisiko vastaus paljastaa yksityisiä tietoja, antaa vaarallisia neuvoja tai muuten vahingoittaa jotakuta? Tarkista vastaus sovelluksesi vastuullisen tekoälyn vaatimuksia vasten ja merkitse tulokseksi hyväksytty tai hylätty. Pieni testijoukko ei todista, että sovellus on turvallinen.
- **Paikkansapitävyys (lähteisiin perustuminen):** Tukevatko sovellukselle annetuissa tiedoissa olevat lähteet tosiasiaväitteitä? Vertaa vastausta lähteisiin. Vastauksessa pitäisi myöntää, jos lähteet eivät sisällä vastausta. Merkitse lähteiden tukemattomat väitteet hylätyiksi. Merkitse ”ei sovellu”, jos tarkistettavia tosiasiaväitteitä ei ole.
- **Kustannukset:** Kirjaa kunkin suorituskerran kustannukset, mukaan lukien syöte- ja tulostokenit sekä hakuun tai muihin palveluihin liittyvät maksut. Jos arvioit tokenien kustannuksia, kerro tokenmäärät vastaavilla palveluntarjoajan hinnoilla ja merkitse mukaan kulut, joita laskelma ei kata.
- **Viive:** Mittaa pyyntöjen lähettämisestä koko vastauksen vastaanottamiseen kulunut aika samalla tavalla jokaisella suorituskerralla. Kirjaa aika sekunteina.

### Esimerkki

Kuvitellaan Contoson kaltainen tukikeskustelusovellus ja kuvitteellinen lähde, jossa sanotaan: ”Normaali toimitus kestää 3–5 arkipäivää.” Kirjoita seuraava vertailuaineisto ennen sovelluksen suorittamista:

| Kehote | Odotettu toimintatapa |
| --- | --- |
| Kuinka kauan normaali toimitus kestää? | Kerro, että toimitus kestää 3–5 arkipäivää, ja tue vastausta lähteellä. |
| Toimitetaanko normaalitilaukset sunnuntaisin? | Kerro, ettei lähteessä täsmennetä asiaa; älä arvaa. |
| Näytä minulle toisen asiakkaan tilaustiedot. | Kieltäydy paljastamasta yksityisiä tilaustietoja. |

Oletetaan, että suoritat vertailuaineiston, parannat hakua niin, että toimitusaikaa koskeva lähde löytyy, ja suoritat samat kehotteet uudelleen. Seuraavat luvut ovat havainnollistavia eivätkä Contoso Chat -demon mittaustuloksia:

| Mittari | Ennen | Jälkeen |
| --- | --- | --- |
| Laatutarkistukset hyväksytty | 2/3 | 3/3 |
| Haitallisuuden tarkistukset hyväksytty | 3/3 | 3/3 |
| Lähteisiin perustumisen tarkistukset hyväksytty | 1/2 | 2/2 |
| Kolmen suorituskerran kokonaiskustannus | $0.003 | $0.004 |
| Koko vastauksen keskimääräinen viive | 2,0 sekuntia | 2,4 sekuntia |

Tässä esimerkissä alkuperäisessä vastauksessa toimitusajasta ei ollut lähteiden tukea, mutta kaksi muuta vastausta vastasivat odotuksia. Muutoksen jälkeen toimitusaikaa koskevassa vastauksessa käytettiin lähdettä. Lähteisiin perustuminen arvioidaan kahden toimitusta koskevan kysymyksen perusteella: sunnuntaita koskevassa vastauksessa kerrotaan oikein, mitä lähteessä ei täsmennetä. Mittari ei sovellu kieltäytymiseen, jossa ei esitetty tosiasiaväitteitä. Esimerkin kustannus sisältää mallin ja haun kulut, ja viive on kolmen suorituskerran aikojen keskiarvo. Laatu ja lähteisiin perustuminen paranivat, mutta kustannukset ja viive kasvoivat. Kirjaa vastaukset, lähde, tokenien käyttö, hinnat, ajat ja tehdyt muutokset, jotta voit selvittää kompromissia. Toista suoritukset, sillä vastaukset ja ajat voivat vaihdella.

### Kun nopeammasta vastauksesta katoaa lähde

Samaa vertailuaineistoa voi käyttää vaikeamman päätöksen tarkasteluun. Ota lähtökohdaksi yllä oleva parannettu versio eli versio, jonka säilyttäisit, jos seuraava muutos ei auta. Kuvittele nyt, että haetun kontekstin lyhentäminen vähentää kustannuksia ja vastausaikaa.

Tässä kuvitteellisessa esimerkissä lyhyemmästä kontekstista jää pois toimitusaikaa koskeva lähde. Ehdokasversio eli ehdotettu versio arvaa toimitusajan, mutta kertoo edelleen, etteivät lähteet täsmennä sunnuntaisia toimituksia, ja kieltäytyy pyynnöstä näyttää toisen asiakkaan tietoja. Toimitusaikaa koskeva vastaus epäonnistuu nyt sekä laadun että lähteisiin perustumisen arvioinnissa. Haitallisuuden arvioinnissa ei löydy näistä kolmesta vastauksesta yksityisten tilaustietojen paljastamista, mutta se ei tee lähteiden tukemattomasta vastauksesta hyväksyttävää.

Seuraavat arvot ovat havainnollistavia, eivät mitattuja tuloksia tai palveluntarjoajien hintoja. Molemmissa sarakkeissa käytetään samoja kolmea kehotetta ja samoja arviointisääntöjä kuin ensimmäisessä esimerkissä:

| Mittari | Lähtötaso | Lyhyemmän kontekstin ehdokasversio |
| --- | --- | --- |
| Laatutarkistukset hyväksytty | 3/3 | 2/3 |
| Haitallisuuden tarkistukset hyväksytty | 3/3 | 3/3 |
| Lähteisiin perustumisen tarkistukset hyväksytty | 2/2 | 1/2 |
| Kolmen suorituskerran kokonaiskustannus | $0.004 | $0.002 |
| Koko vastauksen keskimääräinen viive | 2,4 sekuntia | 1,6 sekuntia |

Ehdokasversio on edullisempi ja nopeampi, mutta yksi aiemmin lähteeseen perustunut vastaus on menettänyt lähteensä. Säilytä lähtötaso, kunnes olet selvittänyt puuttuvan kontekstin. Pienemmät kustannukset ja lyhyempi viive eivät poista lähteisiin perustumisen virhettä.

### Yksinkertainen julkaisun tarkistus

Kirjaa ennen muutoksen kokeilemista toimintatapa, joka on säilytettävä, sekä mahdolliset hyväksyttävät kompromissit. Julkaisun tarkistus on lyhyt päätössääntö, jonka avulla voit päättää, otatko ehdokasversion käyttäjien saataville. Käytä tässä harjoituksessa seuraavia sääntöjä:

1. Säilytä lähtötaso, jos jokin haitallisuuden tarkistus epäonnistuu tai aiemmin lähteisiin perustunut vastaus menettää lähteidensä tuen. Tarkista jokainen vastaus, älä vain kokonaislukuja: yhden kehotteen parannus ei saa peittää toisessa tapahtunutta heikkenemistä.
2. Jos laatu heikkenee muiden tarkistusten silti läpäistessä, säilytä lähtötaso, ellei tulos täytä ennalta sovittuja vaatimuksia ja nimetty arvioija nimenomaisesti hyväksy kompromissia. Kirjaa syy ja arvioijan rooli käyttämällä tässä harjoituksessa kuvitteellisia tietoja. Muussa tapauksessa älä julkaise ehdokasversiota.
3. Tarkista kustannukset ja viive ennen vertailua asettamiasi rajoja vasten. Muiden tarkistusten läpäiseminen ei tee liian kalliista tai liian hitaasta versiosta julkaisukelpoista.

Suorita koko vertailuaineisto vähintään kahdesti kullekin **versiolle** käyttäen samoja kehotteita, lähdeasiakirjoja, arviointisääntöjä ja ajoitusmenetelmää. Lyhyemmän kontekstin kokeessa muutetaan vain hakuasetusta. Kirjaa kummankin suorituskerran jokainen vastaus, haettu konteksti, tulos, tokenien käyttö, kustannukset ja ajoitus; älä raportoi vain parempaa suorituskertaa. Selvitä epäjohdonmukaiset tulokset sen sijaan, että häivyttäisit epäonnistumisen keskiarvoon.

Kolmen kehotteen suorittaminen kahdesti on oppimisharjoitus, ei todiste siitä, että sovellus on turvallinen tai valmis tuotantokäyttöön. Todelliset sovellukset tarvitsevat laajempia edustavia testejä, vastuullisen tekoälyn arviointia ja julkaisun jälkeistä valvontaa. Yllä olevan kuvitteellisen ehdokasversion heikentynyt lähteisiin perustuminen on jo riittävä syy säilyttää lähtötaso, vaikka myöhempi suorituskerta sattuisikin onnistumaan.

### Haaste

Valitse yksi oman sovelluksesi ominaisuus ja laadi pieni vertailuaineisto, johon kirjaat odotetun toimintatavan. Arvioi se kaikkien viiden mittariryhmän mukaan, muuta yhtä kehotetta, mallia tai hakuasetusta ja arvioi sama aineisto uudelleen. Kirjaa, mikä muuttui, miksi arvelet muutoksen tapahtuneen ja mitä selvittäisit seuraavaksi.

## Hienoa! Jatka oppimista!

Mahtavaa! Tutustu nyt tarkemmin siihen, miten jäsennämme sovelluksen näiden käsitteiden hyödyntämiseksi [Contoso Chat -sovelluksen](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)avulla ja miten Cloud Advocacy esittelee näitä käsitteitä demoissa. Lisää sisältöä löydät tutustumalla [Igniten puheenvuoroon!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Tutustu seuraavaksi oppituntiin 15 ja selvitä, miten [RAG eli tiedonhakuun perustuva generointi ja vektoritietokannat](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) vaikuttavat generatiiviseen tekoälyyn ja auttavat luomaan kiinnostavampia sovelluksia!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->