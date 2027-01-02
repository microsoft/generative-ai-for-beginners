# Neuroverkkojen kehykset

Kuten olemme jo oppineet, neuroverkkojen tehokas kouluttaminen edellyttää kahta asiaa:

* Tensoreilla suoritettavia operaatioita, kuten kertomista, yhteenlaskua ja funktioiden, kuten sigmoidin tai softmaxin, laskemista
* Kaikkien lausekkeiden gradienttien laskemista gradienttilaskennan optimointia varten



Vaikka `numpy` -kirjasto pystyy tekemään ensimmäisen osan, tarvitsemme jonkin mekanismin gradienttien laskemiseen. Edellisessä osiossa kehittämässämme kehyksessä meidän piti ohjelmoida kaikki derivaattafunktiot manuaalisesti `backward` -metodin sisään. Metodi suorittaa virheen takaisinviennin. Ihannetapauksessa kehys tarjoaa meille mahdollisuuden laskea gradientit *mille tahansa lausekkeelle* , jonka voimme määritellä.

Toinen tärkeä asia on pystyä suorittamaan laskutoimituksia GPU:lla tai muilla erikoistuneilla laskentayksiköillä, kuten TPU:lla. Syvien neuroverkkojen kouluttaminen vaatii *paljon* laskutoimituksia, ja niiden rinnakkaistaminen GPU:illa on erittäin tärkeää.

> ✅ Termi ”rinnakkaistaa” tarkoittaa laskutoimitusten jakamista useille laitteille.

Tällä hetkellä kaksi suosituinta neuroverkkoihin tarkoitettua kehystä ovat TensorFlow ja PyTorch. Molemmat tarjoavat matalan tason API:n, jolla tensoreita voi käsitellä sekä suorittimella että GPU:lla. Matalan tason API:n lisäksi niissä on myös korkeamman tason API:t, nimiltään Keras ja PyTorch Lightning.

Matalan tason API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
Korkean tason API| Keras| Pytorch

**Matalan tason API:t** molemmissa kehyksissä mahdollistavat niin sanottujen **laskentagraafien**. rakentamisen. Graafi määrittää, miten tulos lasketaan (yleensä häviöfunktio) annetuilla syöteparametreilla, ja se voidaan suorittaa GPU:lla, jos sellainen on käytettävissä. Laskentagraafin derivointiin ja gradienttien laskemiseen on olemassa funktioita, joita voidaan sitten käyttää mallin parametrien optimointiin.

**Korkean tason API:t** käsittelevät neuroverkkoja pitkälti **kerrosten sarjana**, ja helpottavat useimpien neuroverkkojen rakentamista huomattavasti. Mallin kouluttaminen edellyttää yleensä datan valmistelua ja sen jälkeen `fit` funktion kutsumista työn suorittamiseksi.

Korkean tason API:n avulla voit rakentaa tyypillisiä neuroverkkoja hyvin nopeasti ilman, että sinun tarvitsee huolehtia monista yksityiskohdista. Matalan tason API puolestaan tarjoaa paljon enemmän hallintaa koulutusprosessiin, minkä vuoksi sitä käytetään paljon tutkimuksessa, kun käsitellään uusia neuroverkkoarkkitehtuureja.

On myös tärkeää ymmärtää, että voit käyttää molempia API:ita yhdessä. Voit esimerkiksi kehittää oman verkkokerrosarkkitehtuurisi matalan tason API:lla ja käyttää sitä sitten osana suurempaa verkkoa, joka on rakennettu ja koulutettu korkean tason API:lla. Tai voit määritellä verkon korkean tason API:lla kerrosten sarjana ja käyttää sitten omaa matalan tason koulutussilmukkaasi optimointiin. Molemmat API:t käyttävät samoja perustavanlaatuisia käsitteitä, ja ne on suunniteltu toimimaan hyvin yhdessä.

## Oppiminen

Tällä kurssilla tarjoamme suurimman osan sisällöstä sekä PyTorchille että TensorFlow’lle. Voit valita haluamasi kehyksen ja käydä läpi vain sitä vastaavat muistikirjat. Jos et ole varma, kumman kehyksen valitsisit, lue internetistä keskusteluja aiheesta **PyTorch vai TensorFlow**. Voit myös tutustua molempiin kehyksiin saadaksesi niistä paremman käsityksen.

Käytämme mahdollisuuksien mukaan korkean tason API:ita yksinkertaisuuden vuoksi. Mielestämme on kuitenkin tärkeää ymmärtää, miten neuroverkot toimivat alusta lähtien, joten aloitamme matalan tason API:n ja tensorien käsittelyllä. Jos kuitenkin haluat päästä nopeasti alkuun etkä halua käyttää paljon aikaa näiden yksityiskohtien opetteluun, voit ohittaa ne ja siirtyä suoraan korkean tason API:ta käsitteleviin muistikirjoihin.

## ✍️ Harjoitukset: kehykset

Jatka opiskelua seuraavissa muistikirjoissa:

Matalan tason API | TensorFlow+Keras-muistikirja | PyTorch
--------------|-------------------------------------|--------------------------------
Korkean tason API| Keras | *PyTorch Lightning*

Kun olet oppinut kehykset, kerrataan ylisovittamisen käsite.

# Ylisovittaminen

Ylisovittaminen on koneoppimisessa äärimmäisen tärkeä käsite, ja on erittäin tärkeää ymmärtää se oikein!

Tarkastellaan seuraavaa tehtävää, jossa sovitetaan malli viiteen pisteeseen (joita kuvaavat `x` alla olevissa kaavioissa):

!lineaarinen | ylisovitettu
-------------------------|--------------------------
**Lineaarinen malli, 2 parametria** | **Epälineaarinen malli, 7 parametria**
Opetusvirhe = 5,3 | Opetusvirhe = 0
Validointivirhe = 5,1 | Validointivirhe = 20

* Vasemmalla näemme hyvän, suoran viivan sovituksen. Koska parametrien määrä on sopiva, malli tavoittaa pisteiden jakauman taustalla olevan idean.
* Oikealla malli on liian tehokas. Koska pisteitä on vain viisi ja mallissa on seitsemän parametria, se voi mukautua kulkemaan kaikkien pisteiden kautta, jolloin opetusvirheeksi tulee 0. Tämä kuitenkin estää mallia ymmärtämästä datan taustalla olevaa oikeaa mallia, joten validointivirhe on hyvin suuri.

On erittäin tärkeää löytää oikea tasapaino mallin monimutkaisuuden (parametrien määrän) ja opetusnäytteiden määrän välillä.

## Miksi ylisovittamista tapahtuu

  * Opetusdataa ei ole riittävästi
  * Malli on liian tehokas
  * Syötedatassa on liikaa kohinaa

## Miten ylisovittaminen havaitaan

Kuten yllä olevasta kaaviosta näet, ylisovittamisen voi havaita hyvin pienestä opetusvirheestä ja suuresta validointivirheestä. Tavallisesti koulutuksen aikana sekä opetus- että validointivirhe alkavat pienentyä, mutta jossain vaiheessa validointivirhe saattaa lakata pienenemästä ja alkaa kasvaa. Tämä on merkki ylisovittamisesta ja osoittaa, että koulutus kannattaa luultavasti pysäyttää tässä vaiheessa (tai ainakin tallentaa mallista tilannevedos).

ylisovittamisen

## Miten ylisovittamista ehkäistään

Jos huomaat ylisovittamista, voit tehdä jonkin seuraavista asioista:

 * Lisää opetusdatan määrää
 * Vähennä mallin monimutkaisuutta
 * Käytä jotakin regularisointimenetelmää, kuten Dropoutia, jota käsittelemme myöhemmin.

## Ylisovittaminen ja bias-varianssitasapaino

Ylisovittaminen on itse asiassa tapaus yleisemmästä tilastotieteen ongelmasta, jota kutsutaan bias-varianssitasapainoksi. Jos tarkastelemme mallimme mahdollisia virhelähteitä, voimme havaita kahdenlaisia virheitä:

* **Bias-virheet** johtuvat siitä, ettei algoritmimme pysty tunnistamaan opetusdatan välisiä suhteita oikein. Syynä voi olla se, ettei mallimme ole riittävän tehokas (**alisovittaminen**).
* **Varianssivirheet**, johtuvat siitä, että malli sovittaa syötedatan kohinaan merkityksellisten suhteiden sijaan (**ylisovittaminen**).

Koulutuksen aikana bias-virhe pienenee (mallimme oppiessa sovittamaan dataan), ja varianssivirhe kasvaa. Koulutus on tärkeää pysäyttää joko manuaalisesti (kun havaitsemme ylisovittamista) tai automaattisesti (ottamalla käyttöön regularisoinnin) ylisovittamisen ehkäisemiseksi.

## Yhteenveto

Tässä oppitunnissa opit kahden suosituimman tekoälykehyksen, TensorFlow’n ja PyTorchin, eri API:iden välisistä eroista. Lisäksi opit erittäin tärkeästä aiheesta eli ylisovittamisesta.

## 🚀 Haaste

Oheisten muistikirjojen lopusta löydät tehtäviä. Käy muistikirjat läpi ja tee tehtävät.

## Kertaus ja itsenäinen opiskelu

Tutustu seuraaviin aiheisiin:

- TensorFlow
- PyTorch
- Ylisovittaminen

Pohdi seuraavia kysymyksiä:

- Mitä eroa on TensorFlow’lla ja PyTorchilla?
- Mitä eroa on ylisovittamisella ja alisovittamisella?

## Tehtävä

Tässä harjoitustyössä sinun tulee ratkaista kaksi luokitteluongelmaa käyttämällä yksikerroksisia ja monikerroksisia täysin kytkettyjä verkkoja PyTorchilla tai TensorFlow’lla.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->