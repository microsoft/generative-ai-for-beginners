# Osallistuminen

Tämä projekti toivottaa tervetulleiksi osallistumiset ja ehdotukset. Useimmat osallistumiset edellyttävät, että
hyväksyt Contributor License Agreement (CLA) -sopimuksen, jossa ilmoitat, että sinulla on oikeus
myöntää meille oikeudet käyttää osallistumistasi ja että todella myönnät nämä oikeudet. Lisätietoja on osoitteessa
<https://cla.microsoft.com>.

> Tärkeää: kun käännät tämän repositorion tekstejä, älä käytä konekäännöstä. Tarkistamme käännökset yhteisön avulla, joten ilmoittaudu vapaaehtoiseksi kääntämään vain niille kielille, joita osaat hyvin.

Kun lähetät pull requestin, CLA-botti selvittää automaattisesti, onko sinun toimitettava
CLA, ja merkitsee PR:n asianmukaisesti (esim. tunnisteella tai kommentilla). Noudata vain botin antamia
ohjeita. Sinun tarvitsee tehdä tämä vain kerran kaikissa CLA-sopimustamme käyttävissä repositorioissa.

## Toimintaohjeet

Tämä projekti noudattaa [Microsoftin avoimen lähdekoodin toimintaohjeita](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Lisätietoja saat lukemalla [toimintaohjeiden usein kysytyt kysymykset](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) tai ottamalla yhteyttä osoitteeseen [opencode@microsoft.com](mailto:opencode@microsoft.com), jos sinulla on muita kysymyksiä tai kommentteja.

## Kysymys tai ongelma?

Älä avaa GitHub-ongelmaraportteja yleisiä tukikysymyksiä varten, sillä GitHubin luetteloa tulee käyttää ominaisuuspyyntöihin ja virheraportteihin. Näin voimme seurata varsinaisia koodiin liittyviä ongelmia ja virheitä helpommin ja pitää yleisen keskustelun erillään varsinaisesta koodista.

## Kirjoitusvirheet, ongelmat, bugit ja osallistuminen

Noudata näitä suosituksia, kun teet muutoksia Generative AI for Beginners -repositorioon.

* Haarauta repositorio aina omaan tiliisi ennen muutosten tekemistä
* Älä yhdistä useita muutoksia yhteen pull requestiin. Lähetä esimerkiksi virheenkorjaukset ja dokumentaatiopäivitykset erillisinä PR:inä
* Jos pull requestissasi on yhdistämisristiriitoja, päivitä paikallinen main-haarasi vastaamaan päärepositoriossa olevaa versiota ennen muutosten tekemistä
* Jos lähetät käännöksen, luo yksi PR kaikille käännetyille tiedostoille, sillä emme hyväksy sisällöstä osittaisia käännöksiä
* Jos korjaat kirjoitusvirheen tai dokumentaatiota, voit tarvittaessa yhdistää muutokset yhdeksi PR:ksi

## Toimituksellinen laajuus ja kolmansien osapuolten tuotteet

Tämä opetussuunnitelma keskittyy Microsoftin teknologioihin ja toimittajariippumattomiin avoimiin standardeihin. Osallistumisilla tulee olla selkeä opetuksellinen tarkoitus, eikä niiden ensisijaisena tarkoituksena saa olla kolmannen osapuolen kaupallisen tuotteen, isännöidyn palvelun, mallireitittimen, SDK:n, MCP-palvelimen tai muun toimittajakohtaisen tarjonnan esittely tai mainostaminen.

Avoimen lähdekoodin ohjelmistoihin ja kolmansien osapuolten riippuvuuksiin voidaan viitata, kun ne ovat tarpeen avoimen standardin tai yhteentoimivuustilanteen selittämiseksi, ne esitellään puolueettomasti eivätkä ne keskity toimittajan tuotteeseen tai isännöityyn päätepisteeseen. Jos ehdottamaasi osallistumiseen sisältyy toimittajakohtainen tuote tai palvelu, avaa ongelmaraportti ja hanki ylläpitäjän hyväksyntä ennen pull requestin lähettämistä.

Osallistujien on ilmoitettava kaikki merkitykselliset työsuhteet, omistukset, sponsoroinnit ja muut sidonnaisuudet osallistumisessaan mainittuun tuotteeseen tai palveluun. Älä esitä perusteettomia hinta-, suorituskyky-, tietoturva-, tietosuoja- tai vertailuväitteitä. Suoritettavat esimerkit eivät oletusarvoisesti saa lähettää oppijoiden tietoja tai suorittaa julkisia toimintoja ulkoisen kolmannen osapuolen palvelun kautta.

## Yleisiä kirjoitusohjeita

- Varmista, että kaikki URL-osoitteet on ympäröity hakasulkeilla, joita seuraa sulkeissa oleva osoite, eikä niiden ympärillä tai sisällä ole ylimääräisiä välilyöntejä `[]()`.
- Varmista, että suhteelliset linkit (eli linkit muihin tiedostoihin ja kansioihin repositoriossa) alkavat merkillä `./`, joka viittaa nykyisessä työhakemistossa sijaitsevaan tiedostoon tai kansioon, tai merkillä `../`, joka viittaa ylemmässä työhakemistossa sijaitsevaan tiedostoon tai kansioon.
- Varmista, että kaikissa suhteellisissa linkeissä (eli linkeissä muihin tiedostoihin ja kansioihin repositoriossa) on lopussa seurantatunnus (eli `?` tai `&`, jota seuraa `wt.mc_id=` tai `WT.mc_id=`).
- Varmista, että kaikissa seuraavien verkkotunnusten URL-osoitteissa _github.com, microsoft.com, visualstudio.com, aka.ms ja azure.com_ on lopussa seurantatunnus (eli `?` tai `&`, jota seuraa `wt.mc_id=` tai `WT.mc_id=`).
- Varmista, etteivät linkkisi sisällä maakohtaista kieliasetusta (eli `/en-us/` tai `/en/`).
- Varmista, että kaikki kuvat on tallennettu kansioon `./images`.
- Varmista, että kuvilla on kuvaavat nimet, joissa käytetään englannin kirjaimia, numeroita ja väliviivoja.

## GitHubin työnkulut

Katso PDF-vientiä koskevat määritykset ja TypeScript-riippuvuuksien ylläpito-ohjeet kohdasta
[Repositorion työkalut](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Kun lähetät pull requestin, käynnistyy neljä eri työnkulkua aiempien sääntöjen tarkistamiseksi.
Noudata tässä lueteltuja ohjeita, jotta työnkulkujen tarkistukset menevät läpi.

- [Tarkista rikkinäiset suhteelliset polut](#check-broken-relative-paths)
- [Tarkista, että poluissa on seurantatunnus](#check-paths-have-tracking)
- [Tarkista, että URL-osoitteissa on seurantatunnus](#check-urls-have-tracking)
- [Tarkista, ettei URL-osoitteissa ole kieliasetusta](#check-urls-dont-have-locale)

### Rikkinäisten suhteellisten polkujen tarkistaminen

Tämä työnkulku varmistaa, että kaikki tiedostojesi suhteelliset polut toimivat.
Tämä repositorio julkaistaan GitHub Pagesissa, joten linkkejä kirjoittaessasi sinun on oltava hyvin huolellinen, jotta et ohjaa ketään väärään paikkaan.

Varmista linkkien toimivuus helposti tarkistamalla ne VS Codessa.

Kun viet hiiren minkä tahansa tiedostossasi olevan linkin päälle, sinua kehotetaan avaamaan linkki painamalla **ctrl + click**

![VS Coden kuvakaappaus linkin avaamisesta](../../translated_images/fi/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Kuvakaappaus VS Coden kehotteesta avata linkki, kun siirrät hiiren linkin päälle.")

Jos napsautat linkkiä eikä se toimi paikallisesti, työnkulku käynnistyy varmasti eikä linkki toimi GitHubissa.

Korjaa ongelma kirjoittamalla linkki VS Coden avulla.

Kun kirjoitat `./` tai `../`, VS Code kehottaa valitsemaan kirjoittamaasi tekstiä vastaavista käytettävissä olevista vaihtoehdoista.

![VS Coden kuvakaappaus suhteellisen polun valinnasta](../../translated_images/fi/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Kuvakaappaus VS Coden ponnahdusluettelosta, jossa voi valita suhteellisen polun.")

Seuraa polkua napsauttamalla haluamaasi tiedostoa tai kansiota, niin voit olla varma, ettei polkusi ole rikkinäinen.

Kun olet lisännyt oikean suhteellisen polun, tallentanut ja lähettänyt muutoksesi, työnkulku käynnistyy uudelleen muutosten tarkistamiseksi.
Jos läpäiset tarkistuksen, olet valmis.

### Polkujen seurantatunnusten tarkistaminen

Tämä työnkulku varmistaa, että kaikissa suhteellisissa poluissa on seurantatunnus.
Tämä repositorio julkaistaan GitHub Pagesissa, joten tiedostojen ja kansioiden välistä siirtymistä on seurattava.

Varmista, että suhteellisissa poluissasi on seurantatunnus, tarkistamalla, että polun lopussa on seuraava teksti `?wt.mc_id=`.
Jos se on lisätty suhteellisiin polkuihisi, läpäiset tämän tarkistuksen.

Muussa tapauksessa saatat nähdä seuraavan virheen.

![Kuvakaappaus GitHubin kommentista, joka ilmoittaa polkujen puuttuvista seurantatunnuksista](../../translated_images/fi/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Kuvakaappaus GitHubin kommentista, joka kertoo suhteellisista poluista puuttuvista seurantatunnuksista")

Korjaa ongelma avaamalla työnkulun korostama tiedostopolku ja lisäämällä seurantatunnus suhteellisten polkujen loppuun.

Kun olet lisännyt seurantatunnuksen, tallentanut ja lähettänyt muutoksesi, työnkulku käynnistyy uudelleen muutosten tarkistamiseksi.
Jos läpäiset tarkistuksen, olet valmis.

### URL-osoitteiden seurantatunnusten tarkistaminen

Tämä työnkulku varmistaa, että kaikissa verkko-URL-osoitteissa on seurantatunnus.
Tämä repositorio on kaikkien saatavilla, joten sinun on seurattava käyttöä, jotta tiedät, mistä liikenne tulee.

Varmista, että URL-osoitteissasi on seurantatunnus, tarkistamalla, että URL-osoitteen lopussa on seuraava teksti `?wt.mc_id=`.
Jos se on lisätty URL-osoitteisiisi, läpäiset tämän tarkistuksen.

Muussa tapauksessa saatat nähdä seuraavan virheen.

![Kuvakaappaus GitHubin kommentista, joka ilmoittaa URL-osoitteiden puuttuvista seurantatunnuksista](../../translated_images/fi/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Kuvakaappaus GitHubin kommentista, joka kertoo URL-osoitteista puuttuvista seurantatunnuksista")

Korjaa ongelma avaamalla työnkulun korostama tiedostopolku ja lisäämällä seurantatunnus URL-osoitteiden loppuun.

Kun olet lisännyt seurantatunnuksen, tallentanut ja lähettänyt muutoksesi, työnkulku käynnistyy uudelleen muutosten tarkistamiseksi.
Jos läpäiset tarkistuksen, olet valmis.

### URL-osoitteiden kieliasetusten tarkistaminen

Tämä työnkulku varmistaa, ettei missään verkko-URL-osoitteessa ole maakohtaista kieliasetusta.
Tämä repositorio on saatavilla kaikkialla maailmassa, joten varmista, ettet lisää URL-osoitteisiin oman maasi kieliasetusta.

Varmista, ettei URL-osoitteissasi ole maakohtaista kieliasetusta, tarkistamalla, ettei URL-osoitteessa esiinny seuraavia tekstejä `/en-us/` tai `/en/` tai mitään muuta kieliasetusta.
Jos niitä ei esiinny URL-osoitteissasi, läpäiset tämän tarkistuksen.

Muussa tapauksessa saatat nähdä seuraavan virheen.

![Kuvakaappaus GitHubin kommentista, joka ilmoittaa maakohtaisesta kieliasetuksesta](../../translated_images/fi/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Kuvakaappaus GitHubin kommentista, joka kertoo URL-osoitteisiin lisätystä maakohtaisesta kieliasetuksesta")

Korjaa ongelma avaamalla työnkulun korostama tiedostopolku ja poistamalla maakohtainen kieliasetus URL-osoitteista.

Kun olet poistanut maakohtaisen kieliasetuksen, tallentanut ja lähettänyt muutoksesi, työnkulku käynnistyy uudelleen muutosten tarkistamiseksi.
Jos läpäiset tarkistuksen, olet valmis.

Onnittelut! Palaamme asiaan mahdollisimman pian ja annamme palautetta osallistumisestasi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->