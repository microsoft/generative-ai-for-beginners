# Osallistuminen

Tämä projekti toivottaa tervetulleiksi osallistujien ehdotukset ja muutokset. Useimmat muutokset edellyttävät, että
hyväksyt Contributor License Agreement -sopimuksen (CLA) ja vakuutat, että sinulla on oikeus
ja että myönnät meille tosiasiallisesti oikeuden käyttää panostasi. Lisätietoja on osoitteessa
<https://cla.microsoft.com>.

> Tärkeää: kun käännät tämän repositorion tekstejä, älä käytä konekäännöstä. Yhteisö tarkistaa käännökset, joten ilmoittaudu vapaaehtoiseksi kääntämään vain kielille, joita osaat hyvin.

Kun lähetät pull requestin, CLA-botti selvittää automaattisesti, tarvitseeko sinun
toimittaa CLA, ja merkitsee pull requestin asianmukaisesti (esimerkiksi tunnisteella tai kommentilla). Seuraa vain botin
antamia ohjeita. Tämä tarvitsee tehdä vain kerran kaikissa repositorioissa, joissa CLA on käytössä.

## Toimintaohjeet

Tässä projektissa noudatetaan [Microsoftin avoimen lähdekoodin toimintaohjeita](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Lisätietoja saat lukemalla [toimintaohjeiden usein kysytyt kysymykset](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) tai ottamalla yhteyttä osoitteeseen [opencode@microsoft.com](mailto:opencode@microsoft.com) jos sinulla on muita kysymyksiä tai kommentteja.

## Kysymys tai ongelma?

Älä avaa GitHub-ongelmaa yleisiä tukikysymyksiä varten, sillä GitHubin ongelmalistaa tulee käyttää ominaisuuspyyntöihin ja virheraportteihin. Näin voimme seurata varsinaisia koodiin liittyviä ongelmia ja virheitä helpommin sekä pitää yleisen keskustelun erillään itse koodista.

## Kirjoitusvirheet, ongelmat, bugit ja osallistuminen

Kun lähetät muutoksia Generative AI for Beginners -repositorioon, noudata seuraavia suosituksia.

* Tee repositoriosta aina oma haarautus omalle tilillesi ennen muutosten tekemistä
* Älä yhdistä useita muutoksia yhteen pull requestiin. Lähetä esimerkiksi virheenkorjaukset ja dokumentaatiopäivitykset erillisinä pull requesteina
* Jos pull requestissasi on yhdistämisristiriitoja, päivitä paikallinen main-haarasi vastaamaan päätietovaraston main-haaraa ennen muutosten tekemistä
* Jos lähetät käännöksen, luo yksi pull request, joka sisältää kaikki käännetyt tiedostot, sillä emme hyväksy sisällön osittaisia käännöksiä
* Jos lähetät korjauksen kirjoitusvirheeseen tai dokumentaatioon, voit tarvittaessa yhdistää muutokset yhteen pull requestiin

## Toimituksellinen laajuus ja kolmannen osapuolen tuotteet

Tämä opetussuunnitelma keskittyy Microsoftin teknologioihin ja toimittajariippumattomiin avoimiin standardeihin. Osallistumisella tulee olla selkeä opetuksellinen tarkoitus, eikä sen ensisijaisena tarkoituksena saa olla kolmannen osapuolen kaupallisen tuotteen, isännöidyn palvelun, mallireitittimen, SDK:n, MCP-palvelimen tai muun toimittajakohtaisen tarjonnan esittely tai markkinointi.

Avoimen lähdekoodin ohjelmistoihin ja kolmannen osapuolen riippuvuuksiin voi viitata, kun ne ovat tarpeen avoimen standardin tai yhteentoimivuustilanteen selittämiseksi, niitä käsitellään puolueettomasti eikä keskiössä ole toimittajan tuote tai isännöity päätepiste. Jos ehdottamasi muutos sisältää toimittajakohtaisen tuotteen tai palvelun, avaa ongelma ja hanki ylläpitäjän hyväksyntä ennen pull requestin lähettämistä.

Osallistujien on ilmoitettava kaikki olennaiset työsuhteensa, omistussuhteensa, sponsorointinsa tai muut sidonnaisuutensa tuotteeseen tai palveluun, johon heidän panoksessaan viitataan. Älä esitä perusteettomia hinta-, suorituskyky-, turvallisuus-, tietosuoja- tai vertailuväitteitä. Suoritettavat esimerkit eivät saa oletusarvoisesti lähettää oppijan tietoja tai tehdä julkisia toimia ulkoisen kolmannen osapuolen palvelun kautta.

## Yleisiä kirjoitusohjeita

- Varmista, että kaikki URL-osoitteet ovat hakasulkeissa, joita seuraa sulkeissa oleva osoite, eikä niiden ympärillä tai sisällä ole ylimääräisiä välilyöntejä `[]()`.
- Varmista, että jokainen suhteellinen linkki (eli linkki repositorion muihin tiedostoihin ja kansioihin) alkaa merkillä `./` joka viittaa nykyisessä työhakemistossa sijaitsevaan tiedostoon tai kansioon, tai merkillä `../` joka viittaa ylemmässä työhakemistossa sijaitsevaan tiedostoon tai kansioon.
- Varmista, että jokaisessa suhteellisessa linkissä (eli linkissä repositorion muihin tiedostoihin ja kansioihin) on seurantatunniste (eli `?` tai `&` ja sitten `wt.mc_id=` tai `WT.mc_id=`) sen lopussa. Luotuun `translations/` hakemistoon johtavat linkit eivät tarvitse seurantatunnisteita, mutta niiden on silti osoitettava olemassa oleviin tiedostoihin.
- Varmista, että jokaisessa seuraavien verkkotunnusten URL-osoitteessa _github.com, microsoft.com, visualstudio.com, aka.ms ja azure.com_ on seurantatunniste (eli `?` tai `&` ja sitten `wt.mc_id=` tai `WT.mc_id=`) sen lopussa.
- Varmista, etteivät linkit sisällä maakohtaista kielialuetta (eli `/en-us/` tai `/en/`).
- Varmista, että kaikki kuvat on tallennettu `./images` kansioon.
- Varmista, että kuvien nimet ovat kuvaavia ja sisältävät englanninkielisiä merkkejä, numeroita ja yhdysmerkkejä.

## GitHub-työnkulut

PDF-viennin määritysohjeet ja TypeScript-riippuvuuksien ylläpidon löydät sivulta
[Repositorion työkalut](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Kun lähetät pull requestin, neljä eri työnkulkua käynnistyy ja tarkistaa, että edellä mainittuja sääntöjä noudatetaan.
Noudata tässä lueteltuja ohjeita, jotta työnkulkujen tarkistukset menevät läpi.

- [Tarkista rikkinäiset suhteelliset polut](#check-broken-relative-paths)
- [Tarkista, että poluissa on seurantatunniste](#check-paths-have-tracking)
- [Tarkista, että URL-osoitteissa on seurantatunniste](#check-urls-have-tracking)
- [Tarkista, etteivät URL-osoitteet sisällä kielialuetta](#check-urls-dont-have-locale)

### Tarkista rikkinäiset suhteelliset polut

Tämä työnkulku varmistaa, että tiedostojesi suhteelliset polut toimivat.
Tämä repositorio julkaistaan GitHub Pagesissa, joten linkkejä kirjoittaessasi sinun on oltava erityisen huolellinen, jotta et ohjaa ketään väärään paikkaan.

Voit varmistaa linkkien toimivuuden helposti tarkistamalla ne VS Codessa.

Kun viet hiiren tiedostoissasi olevan linkin päälle, voit siirtyä linkkiin painamalla näppäinyhdistelmää **Ctrl + napsautus**

![Kuvakaappaus VS Coden linkin avaamisesta](../../translated_images/fi/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Jos napsautat linkkiä eikä se toimi paikallisesti, työnkulun tarkistus epäonnistuu varmasti eikä linkki toimi myöskään GitHubissa.

Voit korjata ongelman kirjoittamalla linkin VS Coden avulla.

Kun kirjoitat `./` tai `../` VS Code ehdottaa kirjoittamasi tekstin perusteella vaihtoehtoja, joista voit valita.

![Kuvakaappaus VS Coden suhteellisen polun valinnasta](../../translated_images/fi/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Siirry polkua pitkin napsauttamalla haluamaasi tiedostoa tai kansiota, niin voit olla varma, ettei polku ole rikkinäinen.

Kun olet lisännyt oikean suhteellisen polun, tallenna ja siirrä muutokset etärepositorioon. Työnkulku käynnistyy uudelleen ja tarkistaa muutokset.
Kun tarkistus menee läpi, kaikki on kunnossa.

### Tarkista, että poluissa on seurantatunniste

Tämä työnkulku varmistaa, että suhteellisissa poluissa on seurantatunniste, lukuun ottamatta linkkejä luotuun `translations/` hakemistoon. Rikkinäisten polkujen tarkistus varmistaa silti, että käännöskohteet ovat kelvollisia.
Tämä repositorio julkaistaan GitHub Pagesissa, joten meidän on seurattava siirtymistä tiedostojen ja kansioiden välillä.

Voit varmistaa, että suhteellisissa poluissasi on seurantatunniste, tarkistamalla, että polun lopussa on seuraava teksti `?wt.mc_id=` .
Jos se on lisätty suhteellisten polkujesi loppuun, tämä tarkistus menee läpi.

Muussa tapauksessa saatat nähdä seuraavan virheen.

![Kuvakaappaus GitHubin kommentista, jossa ilmoitetaan puuttuvista seurantatunnisteista poluissa](../../translated_images/fi/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Voit korjata ongelman avaamalla työnkulun korostaman tiedostopolun ja lisäämällä seurantatunnisteen suhteellisten polkujen loppuun.

Kun olet lisännyt seurantatunnisteen, tallenna ja siirrä muutokset etärepositorioon. Työnkulku käynnistyy uudelleen ja tarkistaa muutokset.
Kun tarkistus menee läpi, kaikki on kunnossa.

### Tarkista, että URL-osoitteissa on seurantatunniste

Tämä työnkulku varmistaa, että jokaisessa verkko-osoitteessa on seurantatunniste.
Tämä repositorio on kaikkien saatavilla, joten sinun on varmistettava, että käyttöä seurataan ja liikenteen lähde tunnetaan.

Voit varmistaa, että URL-osoitteissasi on seurantatunniste, tarkistamalla, että URL-osoitteen lopussa on seuraava teksti `?wt.mc_id=` .
Jos se on lisätty URL-osoitteidesi loppuun, tämä tarkistus menee läpi.

Muussa tapauksessa saatat nähdä seuraavan virheen.

![Kuvakaappaus GitHubin kommentista, jossa ilmoitetaan puuttuvista seurantatunnisteista URL-osoitteissa](../../translated_images/fi/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Voit korjata ongelman avaamalla työnkulun korostaman tiedostopolun ja lisäämällä seurantatunnisteen URL-osoitteiden loppuun.

Kun olet lisännyt seurantatunnisteen, tallenna ja siirrä muutokset etärepositorioon. Työnkulku käynnistyy uudelleen ja tarkistaa muutokset.
Kun tarkistus menee läpi, kaikki on kunnossa.

### Tarkista, etteivät URL-osoitteet sisällä kielialuetta

Tämä työnkulku varmistaa, ettei verkkosivuston URL-osoite sisällä maakohtaista kielialuetta.
Tämä repositorio on saatavilla kaikkialla maailmassa, joten URL-osoitteisiin ei pidä sisällyttää oman maasi kielialuetta.

Voit varmistaa, etteivät URL-osoitteesi sisällä maakohtaista kielialuetta, tarkistamalla, ettei URL-osoitteessa ole seuraavaa tekstiä `/en-us/` tai `/en/` tai mitään muuta kielialuetunnusta.
Jos sitä ei ole URL-osoitteissasi, tämä tarkistus menee läpi.

Muussa tapauksessa saatat nähdä seuraavan virheen.

![Kuvakaappaus GitHubin kommentista, jossa ilmoitetaan URL-osoitteeseen lisätystä maakielialueesta](../../translated_images/fi/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Voit korjata ongelman avaamalla työnkulun korostaman tiedostopolun ja poistamalla maakohtaisen kielialueen URL-osoitteista.

Kun olet poistanut maakohtaisen kielialueen, tallenna ja siirrä muutokset etärepositorioon. Työnkulku käynnistyy uudelleen ja tarkistaa muutokset.
Kun tarkistus menee läpi, kaikki on kunnossa.

Onnittelut! Palaamme asiaan mahdollisimman pian ja annamme palautetta osallistumisestasi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->