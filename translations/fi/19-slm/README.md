# Johdanto generatiivisen tekoälyn pieniin kielimalleihin aloittelijoille
Generatiivinen tekoäly on kiehtova tekoälyn ala, joka keskittyy luomaan järjestelmiä, jotka pystyvät tuottamaan uutta sisältöä. Sisältö voi vaihdella tekstistä ja kuvista musiikkiin ja jopa kokonaisiin virtuaaliympäristöihin. Yksi generatiivisen tekoälyn jännittävimmistä sovelluksista on kielimallien käyttö.

## Mitä pienet kielimallit ovat?

Pieni kielimalli (SLM) on laajan kielimallin (LLM) pienennetty versio, jossa hyödynnetään monia LLM-mallien arkkitehtonisia periaatteita ja tekniikoita, mutta jonka laskentatarve on huomattavasti pienempi. 

SLM-mallit ovat kielimallien alaryhmä, joka on suunniteltu tuottamaan ihmismäistä tekstiä. Toisin kuin suuremmat vastineensa, kuten GPT-4, SLM-mallit ovat kompaktimpia ja tehokkaampia, joten ne sopivat erinomaisesti sovelluksiin, joissa laskentaresurssit ovat rajalliset. Pienemmästä koostaan huolimatta ne pystyvät suorittamaan monenlaisia tehtäviä. SLM-mallit luodaan tyypillisesti pakkaamalla tai tislaamalla LLM-malleja, ja tavoitteena on säilyttää huomattava osa alkuperäisen mallin toiminnoista ja kielellisistä kyvyistä. Mallin koon pienentäminen vähentää sen yleistä monimutkaisuutta, mikä tehostaa SLM-malleja sekä muistin käytön että laskentavaatimusten osalta. Näistä optimoinneista huolimatta SLM-mallit pystyvät edelleen suorittamaan monenlaisia luonnollisen kielen käsittelyn (NLP) tehtäviä:

- Tekstin tuottaminen: Johdonmukaisten ja asiayhteyteen sopivien lauseiden tai kappaleiden luominen.
- Tekstin täydentäminen: Lauseiden ennustaminen ja täydentäminen annetun kehotteen perusteella.
- Kääntäminen: Tekstin muuntaminen kielestä toiseen.
- Tiivistäminen: Pitkien tekstien tiivistäminen lyhyemmiksi, helpommin omaksuttaviksi yhteenvedoiksi.

Niiden suorituskyky tai ymmärryksen syvyys voi kuitenkin olla jonkin verran heikompi kuin suuremmilla vastineillaan. 

## Miten pienet kielimallit toimivat?
SLM-mallit koulutetaan valtavilla tekstimäärillä. Koulutuksen aikana ne oppivat kielen rakenteita ja malleja, minkä ansiosta ne pystyvät tuottamaan tekstiä, joka on sekä kieliopillisesti oikein että asiayhteyteen sopivaa. Koulutusprosessi sisältää seuraavat vaiheet:

- Tiedonkeruu: Suurten tekstiaineistojen kerääminen eri lähteistä.
- Esikäsittely: Tietojen puhdistaminen ja järjestäminen koulutukseen sopiviksi.
- Koulutus: Koneoppimisalgoritmien käyttäminen mallin opettamiseen, jotta se oppii ymmärtämään ja tuottamaan tekstiä.
- Hienosäätö: Mallin säätäminen sen suorituskyvyn parantamiseksi tietyissä tehtävissä.

SLM-mallien kehittäminen vastaa kasvavaan tarpeeseen ottaa käyttöön malleja rajallisten resurssien ympäristöissä, kuten mobiililaitteissa tai reunalaskenta-alustoilla, joissa täysikokoiset LLM-mallit voivat olla epäkäytännöllisiä suurten resurssivaatimustensa vuoksi. Tehokkuuteen keskittymällä SLM-mallit tasapainottavat suorituskyvyn ja saatavuuden, mikä mahdollistaa niiden laajemman käytön eri aloilla.

![slm](../../../translated_images/fi/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Oppimistavoitteet

Tällä oppitunnilla haluamme esitellä SLM-mallien perusteet ja yhdistää ne Microsoft Phi-3:een, jotta opimme erilaisista tekstisisältöön, näkökykyyn ja MoE-malleihin liittyvistä käyttötapauksista.

Oppitunnin päätteeksi sinun pitäisi osata vastata seuraaviin kysymyksiin:

- Mikä on SLM?
- Mitä eroa on SLM- ja LLM-malleilla?
- Mikä on Microsoft Phi-3/3.5 -malliperhe?
- Miten Microsoft Phi-3/3.5 -malliperheellä suoritetaan päättelyä?

Valmis? Aloitetaan.

## Suurten kielimallien (LLM) ja pienten kielimallien (SLM) erot

Sekä LLM- että SLM-mallit perustuvat todennäköisyyksiin pohjautuvan koneoppimisen perusperiaatteisiin, ja niiden arkkitehtuurisuunnittelussa, koulutusmenetelmissä, tiedon generointiprosesseissa ja mallien arviointitekniikoissa noudatetaan samankaltaisia lähestymistapoja. Näiden kahden mallityypin välillä on kuitenkin useita keskeisiä eroja.

## Pienten kielimallien sovellukset

SLM-malleilla on monenlaisia käyttökohteita, kuten:

- Keskustelubotit: Asiakastuen tarjoaminen ja vuorovaikutus käyttäjien kanssa keskustelumuodossa.
- Sisällöntuotanto: Kirjoittajien avustaminen tuottamalla ideoita tai jopa luonnostelemalla kokonaisia artikkeleita.
- Koulutus: Opiskelijoiden auttaminen kirjoitustehtävissä tai uusien kielten oppimisessa.
- Esteettömyys: Työkalujen luominen vammaisille henkilöille, kuten tekstistä puheeksi -järjestelmät.

**Koko**
  
LLM- ja SLM-mallien keskeinen ero liittyy niiden kokoon. LLM-malleissa, kuten ChatGPT:ssä (GPT-4), voi olla arviolta 1,76 biljoonaa parametria, kun taas avoimen lähdekoodin SLM-mallit, kuten Mistral 7B, on suunniteltu huomattavasti pienemmällä parametrimäärällä — noin 7 miljardilla parametrilla. Tämä ero johtuu pääasiassa mallien arkkitehtuurin ja koulutusprosessien eroista. ChatGPT käyttää esimerkiksi itsehuomiointimekanismia kooderi-dekooderi-kehyksessä, kun taas Mistral 7B käyttää liukuikkunahuomiota, joka mahdollistaa tehokkaamman koulutuksen vain dekooderia käyttävässä mallissa. Tämä arkkitehtuurien ero vaikuttaa merkittävästi mallien monimutkaisuuteen ja suorituskykyyn.

**Ymmärtäminen**

SLM-mallit optimoidaan yleensä tiettyjen alojen suorituskykyä varten, joten ne ovat hyvin erikoistuneita, mutta niiden kyky tarjota laaja-alaista kontekstuaalista ymmärrystä eri tieteenaloilta voi olla rajallinen. LLM-mallit sen sijaan pyrkivät jäljittelemään ihmismäistä älykkyyttä kattavammalla tasolla. Laajoilla ja monipuolisilla aineistoilla koulutetut LLM-mallit on suunniteltu toimimaan hyvin monilla eri aloilla, joten ne ovat monipuolisempia ja mukautuvampia. Siksi LLM-mallit sopivat paremmin monenlaisiin jatkotehtäviin, kuten luonnollisen kielen käsittelyyn ja ohjelmointiin.

**Laskenta**

LLM-mallien koulutus ja käyttöönotto vaativat paljon resursseja, ja niihin tarvitaan usein merkittävää laskentainfrastruktuuria, kuten suuria GPU-klustereita. Esimerkiksi ChatGPT:n kaltaisen mallin kouluttaminen alusta alkaen voi vaatia tuhansia GPU:ita pitkiksi ajoiksi. Pienemmän parametrimäärän ansiosta SLM-mallit ovat laskentaresurssien kannalta helpommin saatavilla. Mistral 7B:n kaltaisia malleja voidaan kouluttaa ja käyttää paikallisissa tietokoneissa, joissa on keskitasoiset GPU-ominaisuudet, vaikka koulutus vaatii silti useita tunteja useilla GPU:illa.

**Vinoumat**

Vinoumat ovat tunnettu ongelma LLM-malleissa, mikä johtuu pääasiassa koulutusdatan luonteesta. Nämä mallit käyttävät usein internetistä peräisin olevaa raakadataa, joka voi kuvata joitakin ryhmiä liian vähän tai virheellisesti, sisältää virheellisiä luokitteluja tai heijastaa murteiden, maantieteellisten erojen ja kielioppisääntöjen vaikutuksesta syntyneitä kielellisiä vinoumia. Lisäksi LLM-arkkitehtuurien monimutkaisuus voi tahattomasti pahentaa vinoumia, jotka saattavat jäädä huomaamatta ilman huolellista hienosäätöä. SLM-mallit puolestaan koulutetaan rajatummilla, tiettyihin aloihin keskittyvillä aineistoilla, joten ne ovat lähtökohtaisesti vähemmän alttiita tällaisille vinoumille, mutta eivät kuitenkaan immuuneja niille.

**Päättely**

SLM-mallien pienempi koko antaa niille merkittävän edun päättelynopeudessa, sillä ne pystyvät tuottamaan tuloksia tehokkaasti paikallisella laitteistolla ilman laajaa rinnakkaislaskentaa. LLM-mallit taas vaativat kokonsa ja monimutkaisuutensa vuoksi usein huomattavia rinnakkaislaskentaresursseja, jotta päättelyajat olisivat hyväksyttäviä. Useat samanaikaiset käyttäjät hidastavat LLM-mallien vastausaikoja entisestään, etenkin laajassa käyttöönotossa.

Yhteenvetona voidaan todeta, että vaikka LLM- ja SLM-mallit perustuvat molemmat koneoppimisen perusperiaatteisiin, ne eroavat toisistaan merkittävästi mallin koon, resurssivaatimusten, kontekstuaalisen ymmärryksen, vinouma-alttiuden ja päättelynopeuden osalta. Nämä erot vaikuttavat siihen, mihin käyttötarkoituksiin ne sopivat: LLM-mallit ovat monipuolisempia mutta vaativat paljon resursseja, kun taas SLM-mallit tarjoavat tehokkuutta tietyillä aloilla ja vaativat vähemmän laskentaresursseja.

***Huomautus: Tällä oppitunnilla esittelemme SLM-mallit Microsoft Phi-3 / 3.5 -malliperheen avulla.***

## Esittelyssä Phi-3 / Phi-3.5 -malliperhe

Phi-3 / 3.5 -malliperhe on suunnattu pääasiassa teksti-, näkökyky- ja agenttisovelluksiin (MoE):

### Phi-3 / 3.5 Instruct

Tarkoitettu pääasiassa tekstin tuottamiseen, keskustelujen täydentämiseen ja sisältötietojen poimimiseen jne.

**Phi-3-mini**

3,8 miljardin parametrin kielimalli on saatavilla Microsoft Foundryssa, Hugging Facessa ja Ollamassa. Phi-3-mallit päihittävät samankokoiset ja suuremmat kielimallit merkittävästi keskeisissä vertailutesteissä (katso alla olevat vertailutulokset; suuremmat luvut ovat parempia). Phi-3-mini päihittää kooltaan kaksinkertaiset mallit, kun taas Phi-3-small ja Phi-3-medium päihittävät suurempia malleja, mukaan lukien GPT-3.5:n.

**Phi-3-small & medium**

Vain 7 miljardin parametrin Phi-3-small päihittää GPT-3.5T:n useissa kielen, päättelyn, koodauksen ja matematiikan vertailutesteissä.

14 miljardin parametrin Phi-3-medium jatkaa tätä kehitystä ja päihittää Gemini 1.0 Pron.

**Phi-3.5-mini**

Sitä voi ajatella Phi-3-minin päivityksenä. Parametrimäärä pysyy samana, mutta malli tukee entistä paremmin useita kieliä (yli 20 kieltä: arabia, kiina, tšekki, tanska, hollanti, englanti, suomi, ranska, saksa, heprea, unkari, italia, japani, korea, norja, puola, portugali, venäjä, espanja, ruotsi, thai, turkki ja ukraina) ​​ja tarjoaa vahvemman tuen pitkälle kontekstille.

3,8 miljardin parametrin Phi-3.5-mini päihittää samankokoiset kielimallit ja yltää kooltaan kaksinkertaisten mallien tasolle.

### Phi-3 / 3.5 Vision

Phi-3/3.5:n Instruct-mallin voi ajatella antavan Phille ymmärryskyvyn, ja Vision puolestaan antaa sille silmät maailman ymmärtämiseen.


**Phi-3-Vision**

Vain 4,2 miljardin parametrin Phi-3-vision jatkaa tätä kehitystä ja päihittää suurempia malleja, kuten Claude-3 Haikun ja Gemini 1.0 Pro V:n, yleisissä visuaalisen päättelyn, OCR:n sekä taulukoiden ja kaavioiden ymmärtämisen tehtävissä.


**Phi-3.5-Vision**

Phi-3.5-Vision on myös Phi-3-Visionin päivitys, johon on lisätty useiden kuvien tuki. Sitä voi ajatella näkökyvyn parannuksena: se ei ainoastaan näe kuvia, vaan myös videoita.

Phi-3.5-vision päihittää suuremmat mallit, kuten Claude-3.5 Sonnetin ja Gemini 1.5 Flashin, OCR:n sekä taulukoiden ja kaavioiden ymmärtämisen tehtävissä ja yltää niiden tasolle yleisissä visuaalisen tiedon päättelytehtävissä. Se tukee useiden ruutujen syötettä eli päättelyä useista syötekuvista


### Phi-3.5-MoE

***Asiantuntijaseos (MoE)*** mahdollistaa mallien esikoulutuksen huomattavasti pienemmällä laskentateholla, mikä tarkoittaa, että mallin tai aineiston kokoa voidaan kasvattaa merkittävästi samalla laskentabudjetilla kuin tiheässä mallissa. Erityisesti MoE-mallin pitäisi saavuttaa sama laatutaso kuin tiheän vastineensa huomattavasti nopeammin esikoulutuksen aikana.

Phi-3.5-MoE koostuu 16:sta 3,8 miljardin parametrin asiantuntijamoduulista. Vain 6,6 miljardin aktiivisen parametrin Phi-3.5-MoE saavuttaa päättelyssä, kielen ymmärtämisessä ja matematiikassa samankaltaisen tason kuin paljon suuremmat mallit

Phi-3/3.5-malliperheestä voi valita käyttötapaukseen sopivan mallin. Toisin kuin LLM-mallit, Phi-3/3.5-mini- tai Phi-3/3.5-Vision-mallit voidaan ottaa käyttöön reunalaitteissa.


## Phi-3/3.5-malliperheen mallien käyttö

Haluamme käyttää Phi-3/3.5-malleja erilaisissa käyttötapauksissa. Seuraavaksi käytämme Phi-3/3.5-malleja eri tilanteisiin.

![phi3](../../../translated_images/fi/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Päättely pilvipalveluiden rajapintojen kautta

**Microsoft Foundry -mallit**

> **Huomautus:** GitHub Models poistettiin käytöstä heinäkuun 2026 lopussa. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) on sen suora korvaaja.

> **Huomautus:** Koko Phi-3/3.5-malliperhe (Instruct-, Vision- ja MoE-versiot) poistettiin Microsoft Foundry Models -luettelosta 2025-08-30. Käytä sen sijaan siellä malleja `Phi-4` (Instruct) tai `Phi-4-mini-instruct` — alla olevat Phi-3/3.5-esimerkit toimivat edelleen Hugging Facen, Ollaman, ONNX Runtimen ja NVIDIA NIM:n kautta.

Microsoft Foundry Models tarjoaa nyt Phi-4-seuraajamallit. Käytä poistettujen Phi-3/3.5-mallien sijaan malleja `Phi-4` tai `Phi-4-mini-instruct`, kun seuraat pilvipalveluiden rajapintaesimerkkejä.

- Esittely: Phi-3-minin ja Phi-3.5-minin vaikutusten vertailu kiinankielisissä käyttötapauksissa

![phi3](../../../translated_images/fi/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/fi/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Jos haluat käyttää pilvessä näkökykymalleja (monimodaalisia malleja), käytä tällä hetkellä saatavilla olevaa mallia `Phi-4-multimodal-instruct` Microsoft Foundryn kautta poistettujen Phi-3/3.5 Vision -mallien sijaan. Tekstitehtäviin voit käyttää mallia `Phi-4` tai `Phi-4-mini-instruct`. Phi-3.5 MoE -malli on poistettu Microsoft Foundrysta, joten käytä muita tällä oppitunnilla kuvattuja vaihtoehtoja (esimerkiksi Hugging Facea), jos haluat kokeilla sitä. Jos olet kiinnostunut, voit lukea Phi Cookbookista, miten Phi-malleja kutsutaan Microsoft Foundryn kautta [Napsauta tätä linkkiä](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Pilvipohjaisen Microsoft Foundry Models -luettelon lisäksi voit käyttää myös [NVIDIA NIM:iä](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) vastaavien kutsujen tekemiseen. NVIDIA NIM:n avulla voit tehdä Phi-3/3.5-malliperheen rajapintakutsuja. NVIDIA NIM (NVIDIA Inference Microservices) on joukko nopeutettuja päättelymikropalveluita, jotka auttavat kehittäjiä ottamaan tekoälymalleja tehokkaasti käyttöön erilaisissa ympäristöissä, kuten pilvissä, datakeskuksissa ja työasemissa.

Tässä on joitakin NVIDIA NIM:n keskeisiä ominaisuuksia:

- **Käyttöönoton helppous:** NIM mahdollistaa tekoälymallien käyttöönoton yhdellä komennolla, joten niiden integrointi olemassa oleviin työnkulkuihin on yksinkertaista.
- **Optimoitu suorituskyky:** Se hyödyntää NVIDIAn valmiiksi optimoituja päättelymoottoreita, kuten TensorRT:tä ja TensorRT-LLM:ää, varmistaen pienen viiveen ja suuren läpimenon.
- **Skaalautuvuus:** NIM tukee automaattista skaalausta Kubernetesissa, minkä ansiosta se pystyy käsittelemään tehokkaasti vaihtelevia työkuormia.
- **Tietoturva ja hallinta:** Organisaatiot voivat säilyttää tietojensa ja sovellustensa hallinnan isännöimällä NIM-mikropalveluita itse omassa hallinnoimassaan infrastruktuurissa.
- **Standardoidut API:t:** NIM tarjoaa alan standardien mukaisia API-rajapintoja, joiden ansiosta tekoälysovelluksia, kuten chatbotteja ja tekoälyavustajia, on helppo rakentaa ja integroida.

NIM on osa NVIDIA AI Enterprisea, jonka tavoitteena on yksinkertaistaa tekoälymallien käyttöönottoa ja operatiivista hallintaa sekä varmistaa, että ne toimivat tehokkaasti NVIDIA-grafiikkasuorittimilla.

- Demo: Phi-3.5-Vision-API:n kutsuminen NVIDIA NIMillä  [[Napsauta tätä linkkiä](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Phi-3/3.5:n suorittaminen paikallisesti
Päättely Phi-3:n tai minkä tahansa GPT-3:n kaltaisen kielimallin yhteydessä tarkoittaa vastausten tai ennusteiden tuottamista sille annetun syötteen perusteella. Kun annat Phi-3:lle kehotteen tai kysymyksen, se käyttää koulutettua neuroverkkoaan päätelläkseen todennäköisimmän ja olennaisimman vastauksen analysoimalla koulutusdatansa kaavoja ja suhteita.

**Hugging Face Transformer**
Hugging Face Transformers on tehokas kirjasto, joka on suunniteltu luonnollisen kielen käsittelyyn (NLP) ja muihin koneoppimistehtäviin. Tässä on muutamia keskeisiä tietoja siitä:

1. **Esikoulutetut mallit**: Se tarjoaa tuhansia esikoulutettuja malleja, joita voidaan käyttää erilaisiin tehtäviin, kuten tekstin luokitteluun, nimettyjen entiteettien tunnistukseen, kysymyksiin vastaamiseen, tiivistämiseen, kääntämiseen ja tekstin tuottamiseen.

2. **Kehysten yhteentoimivuus**: Kirjasto tukee useita syväoppimiskehyksiä, kuten PyTorchia, TensorFlow'ta ja JAXia. Näin voit kouluttaa mallin yhdessä kehyksessä ja käyttää sitä toisessa.

3. **Multimodaaliset ominaisuudet**: NLP:n lisäksi Hugging Face Transformers tukee myös tietokonenäkötehtäviä (esim. kuvien luokittelua ja kohteiden tunnistusta) sekä äänen käsittelyä (esim. puheentunnistusta ja äänen luokittelua).

4. **Helppokäyttöisyys**: Kirjasto tarjoaa API-rajapintoja ja työkaluja mallien helppoon lataamiseen ja hienosäätämiseen, joten se sopii sekä aloittelijoille että asiantuntijoille.

5. **Yhteisö ja resurssit**: Hugging Facella on aktiivinen yhteisö sekä kattava dokumentaatio, opetusohjelmia ja oppaita, joiden avulla käyttäjät pääsevät alkuun ja saavat kirjastosta kaiken hyödyn irti.
[virallinen dokumentaatio](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) tai sen [GitHub-tietovarasto](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Tämä on yleisimmin käytetty menetelmä, mutta se edellyttää myös GPU-kiihdytystä. Esimerkiksi Visionin ja MoE:n kaltaiset skenaariot vaativat paljon laskentaa, joka on suorittimella hyvin hidasta, jos malleja ei kvantisoida.


- Demo: Phi-3.5-Instructin kutsuminen Transformerilla [Napsauta tätä linkkiä](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Phi-3.5-Visionin kutsuminen Transformerilla [Napsauta tätä linkkiä](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Phi-3.5-MoE:n kutsuminen Transformerilla [Napsauta tätä linkkiä](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) on alusta, jonka tarkoituksena on helpottaa suurten kielimallien (LLM) suorittamista paikallisesti omalla tietokoneellasi. Se tukee muun muassa useita malleja, kuten Llama 3.1:tä, Phi 3:a, Mistralia ja Gemma 2:ta. Alusta yksinkertaistaa prosessia kokoamalla mallien painot, kokoonpanon ja datan yhteen pakettiin, mikä helpottaa käyttäjien omien mallien mukauttamista ja luomista. Ollama on saatavilla macOS:lle, Linuxille ja Windowsille. Se on erinomainen työkalu, jos haluat kokeilla LLM-malleja tai ottaa niitä käyttöön ilman pilvipalveluita. Ollama on suoraviivaisin tapa: sinun tarvitsee vain suorittaa seuraava komento.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) on Microsoftin offline-tilassa toimiva laitteessa käytettävä suoritusympäristö, jolla voit suorittaa esimerkiksi Phi-malleja kokonaan omalla laitteistollasi – et tarvitse Azure-tilausta, API-avainta tai verkkoyhteyttä. Se valitsee automaattisesti parhaan saatavilla olevan suorituspalvelun (NPU, GPU tai CPU) ja tarjoaa OpenAI-yhteensopivan päätepisteen, joten olemassa oleva `openai`/Azure AI Inference SDK -koodi voidaan ottaa käyttöön sen kanssa vähäisin muutoksin. Aloita tutustumalla [Foundry Localin dokumentaatioon](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Tai käytä SDK:ta suoraan Pythonissa:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) on eri alustoilla toimiva päättely- ja koulutuskiihdytin koneoppimiseen. ONNX Runtime for Generative AI (GENAI) on tehokas työkalu, jonka avulla generatiivisen tekoälyn malleja voidaan suorittaa tehokkaasti eri alustoilla.

## Mikä ONNX Runtime on?
ONNX Runtime on avoimen lähdekoodin projekti, joka mahdollistaa koneoppimismallien tehokkaan päättelyn. Se tukee Open Neural Network Exchange (ONNX) -muodossa olevia malleja. ONNX on koneoppimismallien esittämisen standardi. ONNX Runtimen päättelyn avulla voidaan nopeuttaa asiakaskokemusta ja alentaa kustannuksia. Se tukee syväoppimiskehysten, kuten PyTorchin ja TensorFlow'n/Kerasin, malleja sekä perinteisten koneoppimiskirjastojen, kuten scikit-learnin, LightGBM:n ja XGBoostin, malleja. ONNX Runtime on yhteensopiva erilaisten laitteistojen, ajureiden ja käyttöjärjestelmien kanssa, ja se tarjoaa optimaalisen suorituskyvyn hyödyntämällä laitteistokiihdyttimiä soveltuvissa tilanteissa sekä graafien optimointeja ja muunnoksia.

## Mitä generatiivinen tekoäly on?
Generatiivisella tekoälyllä tarkoitetaan tekoälyjärjestelmiä, jotka pystyvät tuottamaan uutta sisältöä, kuten tekstiä, kuvia tai musiikkia, niillä koulutetun datan perusteella. Esimerkkejä ovat GPT-3:n kaltaiset kielimallit ja Stable Diffusionin kaltaiset kuvien generointimallit. ONNX Runtime for GenAI -kirjasto tarjoaa generatiivisen tekoälyn silmukan ONNX-malleille. Se sisältää päättelyn ONNX Runtimella, logittien käsittelyn, haun ja näytteenoton sekä KV-välimuistin hallinnan.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI laajentaa ONNX Runtimen ominaisuuksia siten, että se tukee generatiivisen tekoälyn malleja. Tässä on joitakin sen keskeisiä ominaisuuksia:

- **Laaja alustatuki:** Se toimii useilla alustoilla, kuten Windowsissa, Linuxissa, macOS:ssä, Androidissa ja iOS:ssä.
- **Mallien tuki:** Se tukee monia suosittuja generatiivisen tekoälyn malleja, kuten LLaMAa, GPT-Neoa ja BLOOMia.
- **Suorituskyvyn optimointi:** Se sisältää optimointeja eri laitteistokiihdyttimille, kuten NVIDIAn ja AMD:n grafiikkasuorittimille ja muille2.
- **Helppokäyttöisyys:** Se tarjoaa API-rajapintoja, joiden avulla sovelluksiin integrointi on helppoa ja tekstin, kuvien sekä muun sisällön tuottaminen onnistuu vähäisellä koodimäärällä
- Käyttäjät voivat kutsua korkean tason generate()-metodia tai suorittaa mallin jokaisen iteraation silmukassa, jolloin malli tuottaa yhden tokenin kerrallaan. Halutessaan käyttäjät voivat myös päivittää generoinnin parametreja silmukan sisällä.
- ONNX Runtime tukee myös ahnetta hakua, keilihakua sekä TopP- ja TopK-näytteenottoa tokenjaksojen tuottamiseen. Siinä on myös sisäänrakennettu logittien käsittely, kuten toistojen rangaistukset. Mukautetun pisteytyksen lisääminen on myös helppoa.

## Aloittaminen
Voit aloittaa ONNX Runtime for GENAI:n käytön seuraavasti:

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
### Demo: Phi-3.5-Visionin kutsuminen ONNX Runtime GenAI:lla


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

ONNX Runtimen, Ollaman ja Foundry Localin viitemenetelmien lisäksi voimme myös toteuttaa kvantisoitujen mallien viitteistämisen eri valmistajien tarjoamilla mallien viitemenetelmillä. Esimerkkejä ovat Applen Metalilla toimiva Apple MLX -kehys, NPU:ta hyödyntävä Qualcomm QNN sekä suorittimella tai grafiikkasuorittimella toimiva Intel OpenVINO. Lisää sisältöä löydät myös [Phi-3 Cookbookista](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Lisää

Olemme tutustuneet Phi-3/3.5-perheen perusteisiin, mutta SLM-malleista oppiminen edellyttää lisää tietoa. Löydät vastauksia Phi-3 Cookbookista. Jos haluat oppia lisää, käy [Phi-3 Cookbookissa](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->