# Johdanto pieniin kielimalleihin generatiivisen tekoälyn aloittelijoille
Generatiivinen tekoäly on kiehtova tekoälyn ala, joka keskittyy sellaisten järjestelmien luomiseen, jotka pystyvät tuottamaan uutta sisältöä. Sisältö voi vaihdella tekstistä ja kuvista musiikkiin ja jopa kokonaisiin virtuaalisiin ympäristöihin. Yksi generatiivisen tekoälyn jännittävimmistä sovelluksista on kielimallien alue.

## Mitä pienet kielimallit ovat?

Pieni kielimalli (SLM) on suurikielimallin pienennetty versio (LLM), jossa hyödynnetään monia LLM-mallien arkkitehtonisia periaatteita ja tekniikoita, mutta laskennalliset resurssivaatimukset ovat huomattavasti pienemmät. 

SLM-mallit ovat kielimallien alaluokka, joka on suunniteltu ihmismäisen tekstin tuottamiseen. Suuremmista vastineistaan, kuten GPT-4:stä, poiketen SLM-mallit ovat kompaktimpia ja tehokkaampia, joten ne sopivat erinomaisesti sovelluksiin, joissa laskentaresurssit ovat rajalliset. Pienemmästä koostaan huolimatta ne pystyvät silti suorittamaan monenlaisia tehtäviä. SLM-mallit rakennetaan yleensä pakkaamalla tai tislaamalla LLM-malleja siten, että alkuperäisen mallin toiminnallisuudesta ja kielellisistä kyvyistä pyritään säilyttämään huomattava osa. Mallin koon pienentäminen vähentää sen yleistä monimutkaisuutta ja tehostaa SLM-mallien käyttöä sekä muistin että laskentavaatimusten kannalta. Näistä optimoinneista huolimatta SLM-mallit pystyvät edelleen suorittamaan monenlaisia luonnollisen kielen käsittelyn (NLP) tehtäviä:

- Tekstin tuottaminen: Johdonmukaisten ja asiayhteyteen sopivien virkkeiden tai kappaleiden luominen.
- Tekstin täydentäminen: Virkkeiden ennustaminen ja täydentäminen annetun kehotteen perusteella.
- Kääntäminen: Tekstin muuntaminen kielestä toiseen.
- Tiivistäminen: Pitkien tekstien tiivistäminen lyhyemmiksi ja helpommin omaksuttaviksi yhteenvedoiksi.

Suurempiin vastineisiin verrattuna suorituskyvyssä tai ymmärryksen syvyydessä voi kuitenkin olla kompromisseja. 

## Miten pienet kielimallit toimivat?
SLM-mallit koulutetaan valtavilla tekstimäärillä. Koulutuksen aikana ne oppivat kielen malleja ja rakenteita, minkä ansiosta ne pystyvät tuottamaan sekä kieliopillisesti oikeaa että asiayhteyteen sopivaa tekstiä. Koulutusprosessi sisältää seuraavat vaiheet:

- Tietojen kerääminen: Suurten, eri lähteistä koottujen tekstiaineistojen kerääminen.
- Esikäsittely: Tietojen puhdistaminen ja järjestäminen koulutukseen soveltuviksi.
- Koulutus: Koneoppimisalgoritmien käyttäminen siihen, että mallille opetetaan tekstin ymmärtämistä ja tuottamista.
- Hienosäätö: Mallin mukauttaminen sen suorituskyvyn parantamiseksi tietyissä tehtävissä.

SLM-mallien kehittäminen vastaa kasvavaan tarpeeseen saada malleja, joita voidaan käyttää resurssirajoitteisissa ympäristöissä, kuten mobiililaitteissa tai reunalaskenta-alustoilla, joissa täysikokoiset LLM-mallit eivät ehkä sovellu käyttöön suurten resurssivaatimustensa vuoksi. Tehokkuuteen keskittymällä SLM-mallit tasapainottavat suorituskyvyn ja saavutettavuuden, mikä mahdollistaa niiden laajemman käytön eri aloilla.

![slm](../../../translated_images/fi/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Oppimistavoitteet

Tässä oppitunnissa tutustumme SLM-malleihin ja opimme Microsoft Phi-3:n avulla erilaisia tekstisisällön, näön ja MoE:n käyttöskenaarioita.

Oppitunnin lopussa sinun pitäisi osata vastata seuraaviin kysymyksiin:

- Mikä on SLM?
- Mitä eroa on SLM- ja LLM-malleilla?
- Mikä on Microsoft Phi-3/3.5 -malliperhe?
- Miten Microsoft Phi-3/3.5 -malliperheen avulla suoritetaan päättelyä?

Valmista? Aloitetaan. Alla olevat Phi-3/3.5-vertailut ovat edelleen oppitunnin
oppimistavoitteita. The [Foundry Localin tekstidiagnostiikka](#foundry-local-text-diagnostic)
tarkistaa erillisen välimuistissa olevan Phi-mallin; se ei suorita näkö- tai
asiantuntijasekoitusharjoituksia.

## Suurten kielimallien (LLM) ja pienten kielimallien (SLM)

erot

## Pienten kielimallien sovellukset

SLM-malleilla on monenlaisia käyttökohteita, kuten:

- Chatbotit: Asiakastuen tarjoaminen ja vuorovaikutus käyttäjien kanssa keskustelumuodossa.
- Sisällöntuotanto: Kirjoittajien avustaminen ideoiden tuottamisessa tai kokonaisten artikkeleiden luonnostelussa.
- Koulutus: Opiskelijoiden auttaminen kirjoitustehtävissä tai uusien kielten oppimisessa.
- Esteettömyys: Apuvälineiden luominen toimintarajoitteisille henkilöille, kuten tekstistä puheeksi -järjestelmät.

**Koko**
  
Yksi keskeinen ero LLM- ja SLM-mallien välillä on niiden koko. LLM-malleissa, kuten ChatGPT:ssä (GPT-4), voi olla arviolta 1,76 biljoonaa parametria, kun taas avoimen lähdekoodin SLM-mallit, kuten Mistral 7B, on suunniteltu huomattavasti pienemmälle parametrimäärälle – noin 7 miljardille. Ero johtuu ennen kaikkea mallien arkkitehtuurien ja koulutusprosessien eroista. Esimerkiksi ChatGPT käyttää itsehuomiointimekanismia enkooderi-dekooderi-kehyksessä, kun taas Mistral 7B käyttää liukuikkunahuomiota, joka mahdollistaa tehokkaamman koulutuksen pelkkään dekooderiin perustuvassa mallissa. Tämä arkkitehtoninen ero vaikuttaa merkittävästi mallien monimutkaisuuteen ja suorituskykyyn.

**Ymmärtäminen**

SLM-mallit optimoidaan yleensä tiettyjen alojen suorituskykyyn, minkä vuoksi ne ovat erittäin erikoistuneita, mutta niiden kyky muodostaa laaja-alaista kontekstuaalista ymmärrystä eri tieteenaloista voi olla rajallinen. LLM-mallit puolestaan pyrkivät jäljittelemään ihmisen kaltaista älykkyyttä kattavammin. Valtavilla ja monipuolisilla aineistoilla koulutetut LLM-mallit on suunniteltu toimimaan hyvin useilla aloilla, joten ne ovat monikäyttöisempiä ja mukautuvampia. Siksi LLM-mallit soveltuvat paremmin laajempaan joukkoon jatkotehtäviä, kuten luonnollisen kielen käsittelyyn ja ohjelmointiin.

**Laskenta**

LLM-mallien kouluttaminen ja käyttöönotto vaativat paljon resursseja ja edellyttävät usein merkittävää laskentainfrastruktuuria, kuten suuria GPU-klustereita. Esimerkiksi ChatGPT:n kaltaisen mallin kouluttaminen alusta alkaen voi vaatia tuhansia GPU-yksiköitä pitkän aikaa. SLM-mallit ovat pienemmän parametrimääränsä ansiosta helpommin käytettävissä laskentaresurssien kannalta. Mistral 7B:n kaltaisia malleja voidaan kouluttaa ja käyttää paikallisilla tietokoneilla, joissa on kohtuullisen tehokas GPU, vaikka koulutus vaatii edelleen useita tunteja useilla GPU-yksiköillä.

**Vinoumat**

Vinoumat ovat tunnettu ongelma LLM-malleissa, mikä johtuu pääasiassa koulutusdatan luonteesta. Nämä mallit perustuvat usein internetistä peräisin olevaan käsittelemättömään, avoimesti saatavilla olevaan dataan, jossa jotkin ryhmät voivat olla aliedustettuina tai esitetty virheellisesti, merkinnät voivat olla virheellisiä ja kielelliset vinoumat voivat heijastaa murre-, maantieteellisiä ja kielioppieroja. Lisäksi LLM-arkkitehtuurien monimutkaisuus voi tahattomasti voimistaa vinoumia, joita ei välttämättä huomata ilman huolellista hienosäätöä. SLM-mallit koulutetaan rajatummilla, alakohtaisilla aineistoilla, joten ne ovat luonnostaan vähemmän alttiita tällaisille vinoumille, mutta eivät täysin immuuneja niille.

**Päättely**

SLM-mallien pienempi koko antaa niille merkittävän edun päättelynopeudessa: ne pystyvät tuottamaan tuloksia tehokkaasti paikallisella laitteistolla ilman laajaa rinnakkaiskäsittelyä. LLM-mallit puolestaan vaativat kokonsa ja monimutkaisuutensa vuoksi usein huomattavia rinnakkaisia laskentaresursseja, jotta päättelyajat olisivat hyväksyttäviä. Useat samanaikaiset käyttäjät hidastavat LLM-mallien vastausaikoja entisestään, varsinkin laajassa käytössä.

Yhteenvetona voidaan todeta, että vaikka LLM- ja SLM-mallit perustuvat samaan koneoppimisen perustaan, ne eroavat merkittävästi mallin koon, resurssivaatimusten, kontekstuaalisen ymmärryksen, vinouma-alttiuden ja päättelynopeuden suhteen. Erot vaikuttavat siihen, millaisiin käyttötarkoituksiin mallit soveltuvat: LLM-mallit ovat monikäyttöisempiä mutta vaativat paljon resursseja, kun taas SLM-mallit tarjoavat tehokkuutta tietyillä aloilla pienemmillä laskentavaatimuksilla.

***Huomautus: Tässä oppitunnissa esittelemme SLM-mallit Microsoft Phi-3:n avulla / 3.5 esimerkkinä.***

## Phi-3:n esittely / Phi-3.5-malliperhe

Phi-3 / 3.5-malliperhe on suunnattu pääasiassa teksti-, näkö- ja Agent (MoE) -käyttöskenaarioihin:

### Phi-3 / 3.5 Instruct

Pääasiassa tekstin tuottamiseen, keskustelujen täydentämiseen ja sisällön tietojen poimintaan jne.

**Phi-3-mini**

3,8 miljardin parametrin kielimalli oli saatavilla Microsoft Foundryssa, ja sitä jaettiin Hugging Facen ja Ollaman kautta. Microsoftin isännöimä tarjous on nyt päättynyt; ladattavat painot ja paikalliset suoritusympäristöt on tarkistettava erikseen. Phi-3-mallit ylittävät keskeisissä vertailutesteissä huomattavasti samankokoisten ja suurempien kielimallien suorituskyvyn (katso alla olevat vertailutulokset; suuremmat luvut ovat parempia). Phi-3-mini päihittää kaksi kertaa itseään suuremmat mallit, ja Phi-3-small sekä Phi-3-medium päihittävät suurempia malleja, kuten GPT-3.5:n.

**Phi-3-small ja medium**

Vain 7 miljardilla parametrilla Phi-3-small päihittää GPT-3.5T:n useissa kielen, päättelyn, koodauksen ja matematiikan vertailutesteissä.

14 miljardin parametrin Phi-3-medium jatkaa samaa kehitystä ja päihittää Gemini 1.0 Pron.

**Phi-3.5-mini**

Sitä voi ajatella Phi-3-minin päivityksenä. Parametrimäärä pysyy samana, mutta kykyä tukea useita kieliä on parannettu (tukee yli 20 kieltä: arabia, kiina, tšekki, tanska, hollanti, englanti, suomi, ranska, saksa, heprea, unkari, italia, japani, korea, norja, puola, portugali, venäjä, espanja, ruotsi, thai, turkki ja ukraina) ja pitkän kontekstin tukea on vahvistettu.

3,8 miljardin parametrin Phi-3.5-mini päihittää samankokoiset kielimallit ja yltää kaksi kertaa itseään suurempien mallien tasolle.

### Phi-3 / 3.5 Vision

Phi-3/3.5:n Instruct-mallin voi ajatella edustavan Phin kykyä ymmärtää; Vision puolestaan antaa Phille silmät maailman ymmärtämiseen.


**Phi-3-Vision**

Vain 4,2 miljardin parametrin Phi-3-vision jatkaa samaa kehitystä ja päihittää suurempia malleja, kuten Claude-3 Haikun ja Gemini 1.0 Pro V:n, yleisissä visuaalisen päättelyn tehtävissä, tekstintunnistuksessa sekä taulukoiden ja kaavioiden ymmärtämisessä.


**Phi-3.5-Vision**

Phi-3.5-Vision on myös Phi-3-Visionin päivitys, johon on lisätty useiden kuvien tuki. Sitä voi ajatella näkökyvyn parannuksena: kuvia voi tarkastella videoiden lisäksi.

Phi-3.5-vision päihittää suurempia malleja, kuten Claude-3.5 Sonnetin ja Gemini 1.5 Flashin, tekstintunnistuksessa sekä taulukoiden ja kaavioiden ymmärtämistehtävissä. Yleisten visuaalisen tiedon päättelytehtävissä sen suorituskyky on samaa tasoa. Tukee useista ruuduista koostuvaa syötettä eli päättelyä useiden syötekuvien perusteella.


### Phi-3.5-MoE

***Asiantuntijasekoitus(MoE)*** mahdollistaa mallien esikoulutuksen huomattavasti pienemmällä laskentateholla, mikä tarkoittaa, että mallin tai aineiston kokoa voidaan kasvattaa merkittävästi samalla laskentabudjetilla kuin tiheässä mallissa. Erityisesti MoE-mallin pitäisi saavuttaa tiheän vastineensa laatutaso esikoulutuksessa paljon nopeammin.

Phi-3.5-MoE sisältää 16 3,8 miljardin parametrin asiantuntijamoduulia. Vain 6,6 miljardilla aktiivisella parametrilla Phi-3.5-MoE saavuttaa paljon suurempien mallien kaltaisen päättely-, kielenymmärrys- ja matematiikkasuorituskyvyn.

Voimme käyttää Phi-3/3.5-malliperheen mallia eri käyttöskenaarioihin. Toisin kuin LLM-mallit, Phi-3/3.5-mini- tai Phi-3/3.5-Vision-mallin voi ottaa käyttöön reunalaitteissa.


## Phi-3:n käyttäminen/3.5-malliperheen mallit

Haluamme käyttää Phi-3/3.5:tä eri käyttöskenaarioissa. Seuraavaksi käytämme Phi-3/3.5:tä eri käyttöskenaarioiden mukaisesti.

![phi3](../../../translated_images/fi/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Päättely pilvi-APIen kautta

**Microsoft Foundry -mallit**

> **Huomautus:** GitHub Models poistui käytöstä heinäkuun 2026 lopussa. [Microsoft Foundry -mallit](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) on suora korvaava palvelu.

> **Elinkaaren este (tarkistettu 11. joulukuuta 2026):** Phi-3/3.5:n isännöidyt tarjoukset poistettiin Microsoft Foundrysta. Isännöityjen Phi-4-seuraajamallien käyttö päättyy **17. tammikuuta 2027**, joten ne eivät täytä kurssin **11. kesäkuuta 2027** tarkistusrajaa. Älä ota niitä käyttöön kuuden kuukauden korvaavina ratkaisuina. Katso [palveluntarjoajan elinkaaren tarkistus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Alla olevissa vertailuissa esitellään alkuperäisiä opetuskäyttöskenaarioita, ei ajantasaista
käyttöönottosuositusta. Ladattavilla painoilla, paikallisilla suoritusympäristöillä ja kolmannen osapuolen
isännöintipalveluilla on erilliset lisenssit ja tukikäytännöt; mikään niistä ei ole Microsoftin isännöidyn tarjouksen
päättymispäivän sertifioima.

- Demo: Phi-3-minin ja Phi-3.5-minin vaikutusten vertailu kiinankielisissä skenaarioissa

![phi3](../../../translated_images/fi/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/fi/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Pilvipohjaiset teksti-, näkö- ja MoE-harjoitukset pysyvät estettyinä, kunnes tuettu Phi-mallin
isännöintitapa on vahvistettu vaaditulle oppimisjaksolle. Pelkkään tekstiin perustuva malli
ei voi korvata näkömallia, eikä tiheän mallin päättely osoita
MoE-toiminnallisuutta. The [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
sisältää taustatietoa toteutuksesta, mutta sen esimerkitkin edellyttävät yllä kuvattuja elinkaari-
ja ominaisuustarkistuksia.


**NVIDIA NIM**

Microsoft Foundry -malliluettelon lisäksi voit käyttää myös [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) aiheeseen liittyvien kutsujen tekemiseen. NVIDIA NIMin avulla voit tehdä Phi-3/3.5-malliperheen API-kutsuja. NVIDIA NIM (NVIDIA Inference Microservices) on nopeutettujen päättelymikropalveluiden kokonaisuus, joka auttaa kehittäjiä ottamaan tekoälymalleja tehokkaasti käyttöön erilaisissa ympäristöissä, kuten pilvipalveluissa, datakeskuksissa ja työasemissa.

Tässä on NVIDIA NIMin keskeisiä ominaisuuksia:

- **Käyttöönoton helppous:** NIM mahdollistaa tekoälymallien käyttöönoton yhdellä komennolla, joten niiden integrointi olemassa oleviin työnkulkuihin on helppoa.
- **Optimoitu suorituskyky:** Se hyödyntää NVIDIA:n valmiiksi optimoituja päättelymoottoreita, kuten TensorRT:tä ja TensorRT-LLM:ää, varmistaakseen pienen viiveen ja suuren läpimenon.
- **Skaalautuvuus:** NIM tukee automaattista skaalausta Kubernetesissa, joten se pystyy käsittelemään tehokkaasti vaihtelevia työkuormia.
- **Tietoturva ja hallinta:** Organisaatiot voivat säilyttää tietojensa ja sovellustensa hallinnan isännöimällä NIM-mikropalveluita itse omassa hallinnoimassaan infrastruktuurissaan.
- **Alan standardien mukaiset API:t:** NIM tarjoaa alan standardien mukaisia API-rajapintoja, joiden avulla on helppo rakentaa ja integroida tekoälysovelluksia, kuten chatbotteja, tekoälyavustajia ja muita.

NIM on osa NVIDIA AI Enterprisea, jonka tavoitteena on yksinkertaistaa tekoälymallien käyttöönottoa ja operatiivista hallintaa sekä varmistaa, että ne toimivat tehokkaasti NVIDIA-grafiikkasuorittimilla.

- Demo: Phi-3.5-Vision-API:n kutsuminen NVIDIA NIMin avulla  [[Napsauta tätä linkkiä](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Phi-3:n suorittaminen/3.5 paikallisesti
Phi-3:n tai minkä tahansa GPT-3:n kaltaisen kielimallin päättelyllä tarkoitetaan prosessia, jossa luodaan vastauksia tai ennusteita saadun syötteen perusteella. Kun annat Phi-3:lle kehotteen tai kysymyksen, se käyttää koulutettua neuroverkkoaan päätelläkseen todennäköisimmän ja olennaisimman vastauksen analysoimalla koulutusdatansa kuvioita ja suhteita.

**Hugging Face Transformers**
Hugging Face Transformers on tehokas kirjasto, joka on suunniteltu luonnollisen kielen käsittelyyn (NLP) ja muihin koneoppimistehtäviin. Tässä on muutamia keskeisiä asioita siitä:

1. **Esikoulutetut mallit**: Se tarjoaa tuhansia esikoulutettuja malleja, joita voidaan käyttää monenlaisiin tehtäviin, kuten tekstin luokitteluun, nimettyjen entiteettien tunnistamiseen, kysymyksiin vastaamiseen, tiivistämiseen, kääntämiseen ja tekstin tuottamiseen.

2. **Yhteensopivuus eri kehysten kanssa**: Kirjasto tukee useita syväoppimiskehyksiä, kuten PyTorchia, TensorFlow'ta ja JAXia. Näin voit kouluttaa mallin yhdellä kehyksellä ja käyttää sitä toisessa.

3. **Monimodaaliset ominaisuudet**: NLP:n lisäksi Hugging Face Transformers tukee myös tietokonenäön tehtäviä (esim. kuvien luokittelu ja kohteiden tunnistus) sekä äänen käsittelyä (esim. puheentunnistus ja äänen luokittelu).

4. **Helppokäyttöisyys**: Kirjasto tarjoaa API-rajapintoja ja työkaluja, joiden avulla mallit on helppo ladata ja hienosäätää. Siksi se sopii sekä aloittelijoille että asiantuntijoille.

5. **Yhteisö ja resurssit**: Hugging Facella on aktiivinen yhteisö ja kattava dokumentaatio, tutoriaaleja ja oppaita, jotka auttavat käyttäjiä pääsemään alkuun ja hyödyntämään kirjastoa parhaalla mahdollisella tavalla.
[virallinen dokumentaatio](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) tai heidän [GitHub-tietovarastonsa](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Tämä on yleisimmin käytetty menetelmä, mutta se vaatii myös GPU-kiihdytystä. Esimerkiksi Vision- ja MoE-skenaariot vaativat paljon laskentaa, joten niiden suorittaminen CPU:lla on hyvin hidasta, jos malleja ei kvantisoida.


- Demo: Phi-3.5-Instructin kutsuminen Transformerin avulla [Napsauta tätä linkkiä](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Phi-3.5-Visionin kutsuminen Transformerin avulla [Napsauta tätä linkkiä](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Phi-3.5-MoE:n kutsuminen Transformerin avulla [Napsauta tätä linkkiä](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) on alusta, jonka tarkoituksena on helpottaa suurten kielimallien suorittamista (LLM-mallien) paikallisesti tietokoneellasi. Se tukee useita malleja, kuten Llama 3.1:tä, Phi 3:a, Mistralia ja Gemma 2:ta. Alusta yksinkertaistaa prosessia kokoamalla mallipainot, määritykset ja datan yhteen pakettiin, jolloin käyttäjien on helpompi mukauttaa malleja ja luoda omia. Ollama on saatavilla macOS:lle, Linuxille ja Windowsille. Se on kätevä työkalu, jos haluat kokeilla LLM-malleja tai ottaa niitä käyttöön turvautumatta pilvipalveluihin. Ollama on suoraviivaisin tapa: sinun tarvitsee vain suorittaa seuraava komento.


```bash

ollama run phi3.5

```

### Foundry Localin tekstidiagnostiikka

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) suorittaa
päättelyn omalla laitteistollasi ilman pilvitilausta tai mallin API-avainta.
Ensimmäinen asennus, mallien lataaminen ja suoritusympäristöjen lataaminen vaativat
verkkoyhteyden ja riittävästi levytilaa. Suoritusympäristö **suoritusympäristö** on
ajonaikainen komponentti, joka suorittaa mallin CPU:lla, GPU:lla tai NPU:lla.

Tämä valinnainen diagnostiikka tarkistettiin CLI:llä **0.14.0** ja välimuistissa olevalla CPU:n
versiolla **`Phi-4-mini-instruct-generic-cpu:5`**. Sekä CLI:n että OpenAI SDK:n pyynnöt
palauttivat tekstiä. Sekä [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
että [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
ovat esikatseluvaiheessa: niiden dokumentaatiossa sallitaan yhteensopivuutta rikkovat muutokset ilman ennakkoilmoitusta.
**Kuuden kuukauden tukiaikaa ei ole varmistettu.** Käsittele tätä ajantasaisena tekstimuotoisena
diagnostiikkana, älä tämän oppitunnin suorittamisena tai pilviharjoitusten korvaajana.

Asenna ajonaikainen ympäristö [Foundry Localin asennusoppaan](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
avulla. Suorita seuraavat vaiheet omalla laitteellasi, älä Codespacesissa tai kehityssäilössä. Tarkastele CLI:n versiossa 0.14.0 olemassa olevaa palvelinta ja valittua mallia:
Tarkastele CLI:n versiossa 0.14.0 olemassa olevaa palvelinta ja valittua mallia:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Jos palvelin ei ole käynnissä, käynnistä se komennolla `foundry server start`. Jos valittua
mallia ei ole välimuistissa, tarkista ensin sen käyttöoikeus, latauskoko ja tuettu
laitteisto. Lataaminen on erillinen, nimenomainen toiminto:

```shell
foundry model download phi-4-mini
```

Kun malli on välimuistissa, kokeile yhtä lyhyttä pyyntöä. Tämä tarkistaa tekstin generoinnin, ei
mallin tarkkuutta tai tukiaikaa:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Käytä seuraavaksi kurssin Python-ympäristöä, johon on asennettu `openai` paketti.
Suorita tietovaraston juuresta [Python-diagnostiikka](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Skripti lukee palvelimen nykyisen loopback-osoitteen ja CLI:n valitseman
todellisen mallin tunnisteen. Se ei lataa mallia, käynnistä palvelinta eikä käytä pilven
tunnistetietoja. Portti voi vaihtua suorituskertojen välillä, joten älä kopioi vanhaa osoitetta.
Jos valittu malli ei ole välimuistissa tai palvelin ei ole valmis, skripti pysähtyy ja antaa
selityksen.

Foundry Local käyttää tässä `/v1/chat/completions` paikallista, ei pilvipohjaista
`/openai/v1/responses` reittiä. Paikkamerkkiavain tarvitaan vain OpenAI-
asiakasrajapintaa varten; se ei ole Azuren salaisuus. Pelkkä päätepisteen vaihtaminen
ei mahdollista kurssin Responses-historiaa, upotuksia, kuvia, isännöityjä agentteja eikä
hienosäätöharjoituksia. Tässä diagnostiikassa ei vahvistettu paikallisia Vision-, MoE- tai työkalujen
suorittamisharjoituksia.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) on eri alustoilla toimiva koneoppimisen päättely- ja koulutuskiihdytin. ONNX Runtime for Generative AI (GENAI) on tehokas työkalu, jonka avulla generatiivisia tekoälymalleja voi suorittaa tehokkaasti eri alustoilla. 

## Mikä ONNX Runtime on?
ONNX Runtime on avoimen lähdekoodin projekti, joka mahdollistaa koneoppimismallien tehokkaan päättelyn. Se tukee Open Neural Network Exchangen (ONNX) muodossa olevia malleja. Se on koneoppimismallien esittämisen standardi. ONNX Runtimen päättely voi nopeuttaa asiakaskokemuksia ja alentaa kustannuksia. Se tukee syväoppimiskehysten, kuten PyTorchin ja TensorFlow'n, malleja/Kerasin lisäksi myös perinteisten koneoppimiskirjastojen, kuten scikit-learnin, LightGBM:n ja XGBoostin malleja. ONNX Runtime on yhteensopiva erilaisten laitteistojen, ohjainten ja käyttöjärjestelmien kanssa, ja se tarjoaa optimaalisen suorituskyvyn hyödyntämällä mahdollisuuksien mukaan laitteistokiihdyttimiä sekä graafien optimointeja ja muunnoksia.

## Mitä generatiivinen tekoäly on?
Generatiivisella tekoälyllä tarkoitetaan tekoälyjärjestelmiä, jotka voivat luoda uutta sisältöä, kuten tekstiä, kuvia tai musiikkia, koulutusdatansa perusteella. Esimerkkejä ovat GPT-3:n kaltaiset kielimallit ja Stable Diffusionin kaltaiset kuvagenerointimallit. ONNX Runtime for GenAI -kirjasto tarjoaa generatiivisen tekoälyn silmukan ONNX-malleille. Siihen kuuluvat päättely ONNX Runtimen avulla, logits-arvojen käsittely, haku ja näytteistys sekä KV-välimuistin hallinta.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI laajentaa ONNX Runtimen ominaisuuksia generatiivisten tekoälymallien tukemiseksi. Tässä on joitakin keskeisiä ominaisuuksia:

- **Laaja alustatuki:** Se toimii useilla alustoilla, kuten Windowsissa, Linuxissa, macOS:ssä, Androidissa ja iOS:ssä.
- **Mallien tuki:** Se tukee monia suosittuja generatiivisia tekoälymalleja, kuten LLaMAa, GPT-Neoa ja BLOOMia.
- **Suorituskyvyn optimointi:** Se sisältää optimointeja erilaisille laitteistokiihdyttimille, kuten NVIDIA:n ja AMD:n grafiikkasuorittimille sekä muille2.
- **Helppokäyttöisyys:** Se tarjoaa API-rajapintoja, joiden avulla se on helppo integroida sovelluksiin. Niiden avulla voit tuottaa tekstiä, kuvia ja muuta sisältöä vähäisellä koodimäärällä.
- Käyttäjät voivat kutsua korkean tason generate() -metodia tai suorittaa mallin jokaisen iteraation silmukassa, jolloin tuotetaan yksi token kerrallaan ja päivitetään haluttaessa generoinnin parametreja silmukan sisällä.
- ONNX Runtime tukee myös ahnetta/hakua sekä TopP- ja TopK-näytteistystä tokenjonojen luomiseen ja sisäänrakennettua logits-arvojen käsittelyä, kuten toiston rangaistuksia. Voit myös helposti lisätä mukautetun pisteytyksen.

## Näin pääset alkuun
Pääset alkuun ONNX Runtime for GENAI -kirjaston kanssa seuraavasti:

### Asenna ONNX Runtime:
```Python
pip install onnxruntime
```
### Asenna Generative AI -laajennukset:
```Python
pip install onnxruntime-genai
```

### Suorita malli: Tässä on yksinkertainen esimerkki Pythonilla:
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### Demo: Phi-3.5-Visionin kutsuminen ONNX Runtime GenAI:n avulla


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Muut**

ONNX Runtimen, Ollaman ja Foundry Localin viitemenetelmien lisäksi voimme toteuttaa kvantisoitujen mallien viitekäytön myös eri valmistajien tarjoamien malliviitemenetelmien avulla. Esimerkkejä ovat Applen MLX-kehys Apple Metalilla, Qualcommin QNN NPU:lla ja Intel OpenVINO CPU:lla/ja GPU:lla jne. Lisää sisältöä löydät myös [Phi-3 Cookbookista](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Lisää

Olemme oppineet Phi-3:n perusteet/3.5-perhe, mutta SLM-malleista oppiminen vaatii lisää tietoa. Löydät vastauksia Phi-3 Cookbookista. Jos haluat oppia lisää, tutustu [Phi-3 Cookbookiin](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->