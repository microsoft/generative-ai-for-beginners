# Johdanto neuroverkkoihin. Monikerroksinen perceptron

Edellisessä osiossa opit yksinkertaisimmasta neuroverkon mallista – yksikerroksisesta perceptronista, lineaarisesta kaksiluokkaisesta luokittelumallista.

Tässä osiossa laajennamme tätä mallia joustavammaksi viitekehykseksi, jonka avulla voimme:

* suorittaa **moniluokkaista luokittelua** kaksiluokkaisen luokittelun lisäksi
* ratkaista **regressio-ongelmia** luokittelun lisäksi
* erottaa luokkia, jotka eivät ole lineaarisesti erotettavissa

Lisäksi kehitämme oman modulaarisen Python-viitekehyksemme, jonka avulla voimme rakentaa erilaisia neuroverkkoarkkitehtuureja.

## Koneoppimisen formalisointi

Aloitetaan koneoppimisongelman formalisoinnista. Oletetaan, että meillä on koulutusaineisto **X** tunnisteineen **Y**, ja meidän on rakennettava malli *f* joka tekee mahdollisimman tarkkoja ennusteita. Ennusteiden laatua mitataan **häviöfunktiolla** &lagran;. Usein käytetään seuraavia häviöfunktioita:

* Regressio-ongelmassa, jossa meidän on ennustettava luku, voimme käyttää **absoluuttista virhettä** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|tai **neliövirhettä** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Luokittelussa käytämme **0–1-häviötä** (joka on käytännössä sama kuin **mallin** tarkkuus)tai **logistista häviötä.**.

Yksikerroksisessa perceptronissa funktio *f* määriteltiin lineaariseksi funktioksi *f(x)=wx+b* (tässä *w* on painomatriisi, *x* on syötepiirteiden vektori ja *b* on harhavektori). Eri neuroverkkoarkkitehtuureissa tämä funktio voi olla monimutkaisempi.

> Luokittelussa on usein hyödyllistä saada vastaavien luokkien todennäköisyydet verkon tulosteena. Mielivaltaisten lukujen muuntamiseksi todennäköisyyksiksi (esimerkiksi tulosteen normalisoimiseksi), käytämme usein **softmax-** funktiota &sigma;, ja funktio *f* muuttuu muotoon *f(x)=&sigma;(wx+b)*

Määritelmässä *f* yllä *w* ja *b* kutsutaan **parametreiksi** &theta;=⟨*w,b*⟩. Annetun aineiston ⟨**X**,**Y**⟩, avulla voimme laskea koko aineiston kokonaisvirheen parametrien funktiona &theta;.

> ✅ **Neuroverkon koulutuksen tavoitteena on minimoida virhe muuttamalla parametreja &theta;**

## Gradienttilaskeutumisoptimointi

Tunnettu funktion optimointimenetelmä on nimeltään **gradienttilaskeutuminen**. Ajatuksena on, että voimme laskea derivaatan (moniulotteisessa tapauksessa **gradientiksi kutsutun**) häviöfunktion suhteen parametrien osalta ja muuttaa parametreja niin, että virhe pienenee. Tämä voidaan formuloida seuraavasti:

* Alusta parametrit satunnaisilla arvoilla w<sup>(0)</sup>, b<sup>(0)</sup>
* Toista seuraavaa vaihetta useita kertoja:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Koulutuksen aikana optimointiaskeleet on tarkoitus laskea koko aineiston perusteella (muista, että häviö lasketaan summana kaikkien koulutusnäytteiden yli). Käytännössä käytämme kuitenkin pieniä aineiston osia, joita kutsutaan **minieriksi**, ja laskemme gradientit aineiston osajoukon perusteella. Koska osajoukko valitaan joka kerta satunnaisesti, tätä menetelmää kutsutaan **stokastiseksi gradienttilaskeutumiseksi** ((SGD).).

## Monikerroksiset perceptronit ja takaisinetenemisalgoritmi

Kuten edellä näimme, yksikerroksinen verkko pystyy luokittelemaan lineaarisesti erotettavissa olevia luokkia. Monipuolisemman mallin rakentamiseksi voimme yhdistää useita verkkokerroksia. Matemaattisesti tämä tarkoittaisi, että funktio *f* olisi monimutkaisempi ja laskettaisiin useassa vaiheessa:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Tässä &alpha; on **epälineaarinen aktivointifunktio**, &sigma; on softmax-funktio, ja parametrit &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradienttilaskeutumisalgoritmi pysyisi samana, mutta gradienttien laskeminen olisi vaikeampaa. Ketjusäännön avulla voimme laskea derivaatat seuraavasti:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> Ketjusääntöä käytetään häviöfunktion derivaattojen laskemiseen parametrien suhteen.

Huomaa, että kaikkien näiden lausekkeiden vasemmanpuoleinen osa on sama, joten voimme laskea derivaatat tehokkaasti aloittamalla häviöfunktiosta ja etenemällä laskentagraafissa ”taaksepäin”. Siksi monikerroksisen perceptronin koulutusmenetelmää kutsutaan **takaisinetenemiseksi**, eli ”backpropiksi”.



> TODO: kuvan lähdeviite

> Käsittelemme backpropia paljon yksityiskohtaisemmin muistikirjaesimerkissä.  

## Yhteenveto

Tässä oppitunnissa rakensimme oman neuroverkko­kirjastomme ja käytimme sitä yksinkertaiseen kaksiulotteiseen luokittelutehtävään.

## 🚀 Haaste

Oheisessa muistikirjassa toteutat oman viitekehyksesi monikerroksisten perceptronien rakentamiseen ja kouluttamiseen. Näet yksityiskohtaisesti, miten nykyaikaiset neuroverkot toimivat.

Siirry OwnFramework-muistikirjaan ja käy se läpi.



## Kertaus ja itsenäinen opiskelu

Takaisinetenemisalgoritmi on yleinen tekoälyssä ja koneoppimisessa käytetty algoritmi, jota kannattaa tutkia tarkemmin

## Tehtävä

Tässä laboratoriotyössä sinun tulee käyttää tässä oppitunnissa rakentamaasi viitekehystä MNIST-käsinkirjoitettujen numeroiden luokitteluun.

* Ohjeet
* Muistikirja

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->