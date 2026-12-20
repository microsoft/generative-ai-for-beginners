# Osallistuminen

Tämä projekti toivottaa tervetulleiksi kontribuutiot ja ehdotukset. Useimmat kontribuutiot edellyttävät, että
hyväksyt Contributor License Agreement -sopimuksen (CLA) ja vakuutat, että sinulla on oikeus myöntää meille oikeudet käyttää kontribuutiotasi ja
että todella myönnät nämä oikeudet. Lisätietoja on osoitteessa
<https://cla.microsoft.com>.

> Tärkeää: kun käännät tämän repositorion tekstiä, älä käytä konekäännöstä. Yhteisö tarkistaa käännökset, joten ilmoittaudu vapaaehtoiseksi vain niiden kielten käännöksiin, joita osaat hyvin.

Kun lähetät pull requestin, CLA-bot määrittää automaattisesti, pitääkö sinun
toimittaa CLA, ja merkitsee pull requestin asianmukaisesti (esimerkiksi tunnisteella tai kommentilla). Noudata vain botin antamia
ohjeita. Tämä tarvitsee tehdä vain kerran kaikissa repositorioissa, jotka käyttävät CLA-sopimustamme.

## Toimintaohjeet

Tässä projektissa noudatetaan [Microsoftin avoimen lähdekoodin toimintaohjeita](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Lisätietoja saat lukemalla [toimintaohjeiden usein kysytyt kysymykset](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) tai ottamalla yhteyttä osoitteeseen [opencode@microsoft.com](mailto:opencode@microsoft.com) jos sinulla on muita kysymyksiä tai kommentteja.

## Kysymys tai ongelma?

Älä avaa GitHub-ongelmia yleisiä tukikysymyksiä varten, sillä GitHubin ongelmalistaa tulee käyttää ominaisuuspyyntöihin ja virheraportteihin. Näin voimme helpommin seurata varsinaisia koodin ongelmia ja virheitä sekä pitää yleisen keskustelun erillään itse koodista.

## Kirjoitusvirheet, ongelmat, bugit ja kontribuutiot

Kun teet muutoksia Generative AI for Beginners -repositorioon, noudata näitä suosituksia.

* Haarauta repositorio aina omaan tiliisi ennen muutosten tekemistä
* Älä yhdistä useita muutoksia yhteen pull requestiin. Lähetä esimerkiksi virheenkorjaukset ja dokumentaatiopäivitykset erillisinä pull requesteina
* Jos pull requestissasi on yhdistämisristiriitoja, päivitä paikallinen main-haarasi vastaamaan päärepositorion main-haaraa ennen muutosten tekemistä
* Jos lähetät käännöksen, luo yksi pull request kaikille käännetyille tiedostoille, sillä emme hyväksy sisällön osittaisia käännöksiä
* Jos lähetät korjauksen kirjoitusvirheeseen tai dokumentaatioon, voit tarvittaessa yhdistää muutokset yhteen pull requestiin

## Toimituksellinen laajuus ja kolmannen osapuolen tuotteet

Tämä opetussuunnitelma keskittyy Microsoftin teknologioihin ja toimittajaneutraaleihin avoimiin standardeihin. Kontribuutioilla tulee olla selkeä opetuksellinen tarkoitus, eikä niiden ensisijaisena tavoitteena saa olla kolmannen osapuolen kaupallisen tuotteen, isännöidyn palvelun, mallireitittimen, SDK:n, MCP-palvelimen tai muun tiettyyn toimittajaan sidotun tarjonnan esittely tai mainostaminen.

Avoimen lähdekoodin ohjelmistoihin ja kolmannen osapuolen riippuvuuksiin voi viitata, kun niitä tarvitaan avoimen standardin tai yhteentoimivuustilanteen selittämiseen, ne esitetään neutraalisti eikä niiden keskiössä ole tietyn toimittajan tuote tai isännöity päätepiste. Jos ehdottamaasi kontribuutioon sisältyy tietyn toimittajan tuote tai palvelu, avaa ongelma ja hanki ylläpitäjien hyväksyntä ennen pull requestin lähettämistä.

Kontribuuttorien on ilmoitettava mahdollisesta työsuhteestaan, omistuksestaan, sponsoroinnistaan tai muusta sidonnaisuudestaan kontribuutiossa mainittuun tuotteeseen tai palveluun. Älä esitä perusteettomia hinta-, suorituskyky-, tietoturva-, yksityisyys- tai vertailuväitteitä. Suoritettavien esimerkkien ei oletusarvoisesti tule lähettää oppijoiden tietoja ulkopuoliselle kolmannen osapuolen palvelulle eikä suorittaa siellä julkisia toimintoja.

## Yleisiä kirjoitusohjeita

- Varmista, että kaikki URL-osoitteet ovat hakasulkeissa, joita seuraa sulje, eikä niiden ympärillä tai sisällä ole ylimääräisiä välilyöntejä `[]()`.
- Varmista, että suhteellinen linkki (eli linkki repositorion muihin tiedostoihin ja kansioihin) alkaa merkinnällä `./` joka viittaa nykyisessä työhakemistossa sijaitsevaan tiedostoon tai kansioon, tai merkinnällä `../` joka viittaa ylemmässä työhakemistossa sijaitsevaan tiedostoon tai kansioon.
- Varmista, että suhteellisessa linkissä (eli linkissä repositorion muihin tiedostoihin ja kansioihin) on seurantatunniste (eli `?` tai `&` sitten `wt.mc_id=` tai `WT.mc_id=`) sen lopussa. Luotuun `translations/` hakemistoon johtavat linkit eivät tarvitse seurantatunnisteita, mutta niiden on silti osoitettava olemassa oleviin tiedostoihin.
- Varmista, että seuraaviin verkkotunnuksiin kuuluviin URL-osoitteisiin _github.com, microsoft.com, visualstudio.com, aka.ms ja azure.com_ on lisätty seurantatunniste (eli `?` tai `&` sitten `wt.mc_id=` tai `WT.mc_id=`) niiden loppuun.
- Varmista, etteivät linkkisi sisällä maakohtaista kielialuetta (eli `/en-us/` tai `/en/`).
- Varmista, että kaikki kuvat tallennetaan `./images` kansioon.
- Varmista, että kuvilla on kuvaavat nimet, joissa käytetään englannin aakkosia, numeroita ja väliviivoja.

## GitHub-työnkulut

Lisätietoja PDF-viennin määrityksestä ja TypeScript-riippuvuuksien ylläpidosta on kohdassa
[Repositorion työkalut](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Kun lähetät pull requestin, käynnistyy neljä erillistä työnkulkua, jotka tarkistavat, että edellä mainittuja sääntöjä noudatetaan.
Noudata vain tässä annettuja ohjeita, jotta työnkulkujen tarkistukset läpäistään.

- [Tarkista rikkinäiset suhteelliset polut](#check-broken-relative-paths)
- [Tarkista, että poluissa on seurantatunnisteet](#check-paths-have-tracking)
- [Tarkista, että URL-osoitteissa on seurantatunnisteet](#check-urls-have-tracking)
- [Tarkista, ettei URL-osoitteissa ole kielialuetta](#check-urls-dont-have-locale)

### Tarkista rikkinäiset suhteelliset polut

Tämä työnkulku varmistaa, että kaikki tiedostojesi suhteelliset polut toimivat.
Tämä repositorio on julkaistu GitHub Pagesissa, joten linkkejä, jotka yhdistävät kaiken toisiinsa, kirjoittaessa on oltava huolellinen, jotta ne eivät ohjaa ketään väärään paikkaan.

Varmista linkkien toimivuus tarkistamalla ne VS Codessa.

Kun viet kohdistimen tiedostossasi olevan linkin päälle, sinua kehotetaan avaamaan linkki painamalla **Ctrl-näppäintä ja napsauttamalla**

![Kuvakaappaus VS Coden linkin avaamisesta](../../translated_images/fi/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Jos napsautat linkkiä eikä se toimi paikallisesti, se ei varmasti toimi GitHubissakaan ja käynnistää työnkulun tarkistuksen.

Voit korjata ongelman kirjoittamalla linkin VS Coden avulla.

Kun kirjoitat `./` tai `../` VS Code ehdottaa kirjoittamaasi tekstiä vastaavia vaihtoehtoja.

![Kuvakaappaus VS Coden suhteellisen polun valinnasta](../../translated_images/fi/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Seuraa polkua napsauttamalla haluamaasi tiedostoa tai kansiota, niin voit olla varma, ettei polku ole rikkinäinen.

Kun lisäät oikean suhteellisen polun, tallennat muutokset ja lähetät ne, työnkulku käynnistyy uudelleen ja tarkistaa muutokset.
Jos tarkistus menee läpi, kaikki on kunnossa.

### Tarkista, että poluissa on seurantatunnisteet

Tämä työnkulku varmistaa, että suhteellisissa poluissa on seurantatunnisteet, lukuun ottamatta linkkejä luotuun `translations/` hakemistoon. Rikkinäisten polkujen tarkistus varmistaa silti, että käännöskohteet ovat olemassa.
Tämä repositorio on julkaistu GitHub Pagesissa, joten meidän on seurattava siirtymistä eri tiedostojen ja kansioiden välillä.

Varmista, että suhteellisissa poluissa on seurantatunniste, tarkistamalla, että niiden lopussa on seuraava teksti: `?wt.mc_id=` polun lopussa.
Jos se on lisätty suhteellisiin polkuihin, tämä tarkistus menee läpi.

Muussa tapauksessa saatat saada seuraavan virheilmoituksen.

![Kuvakaappaus GitHubin kommentista, joka osoittaa poluista puuttuvat seurantatunnisteet](../../translated_images/fi/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Voit korjata ongelman avaamalla työnkulun korostaman tiedostopolun ja lisäämällä seurantatunnisteen suhteellisten polkujen loppuun.

Kun lisäät seurantatunnisteen, tallennat muutokset ja lähetät ne, työnkulku käynnistyy uudelleen ja tarkistaa muutokset.
Jos tarkistus menee läpi, kaikki on kunnossa.

### Tarkista, että URL-osoitteissa on seurantatunnisteet

Tämä työnkulku varmistaa, että kaikissa verkko-osoitteissa on seurantatunniste.
Tämä repositorio on kaikkien saatavilla, joten meidän on seurattava käyttöä, jotta tiedämme, mistä liikenne tulee.

Varmista, että URL-osoitteissa on seurantatunniste, tarkistamalla, että niiden lopussa on seuraava teksti: `?wt.mc_id=` URL-osoitteen lopussa.
Jos se on lisätty URL-osoitteisiin, tämä tarkistus menee läpi.

Muussa tapauksessa saatat saada seuraavan virheilmoituksen.

![Kuvakaappaus GitHubin kommentista, joka osoittaa URL-osoitteista puuttuvat seurantatunnisteet](../../translated_images/fi/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Voit korjata ongelman avaamalla työnkulun korostaman tiedostopolun ja lisäämällä seurantatunnisteen URL-osoitteiden loppuun.

Kun lisäät seurantatunnisteen, tallennat muutokset ja lähetät ne, työnkulku käynnistyy uudelleen ja tarkistaa muutokset.
Jos tarkistus menee läpi, kaikki on kunnossa.

### Tarkista, ettei URL-osoitteissa ole kielialuetta

Tämä työnkulku varmistaa, ettei verkko-osoitteissa ole maakohtaista kielialuetta.
Tämä repositorio on kaikkien maailman ihmisten saatavilla, joten varmista, ettet lisää URL-osoitteisiin oman maasi kielialuetta.

Varmista, etteivät URL-osoitteet sisällä maakohtaista kielialuetta, tarkistamalla, ettei niissä ole seuraavia tekstejä: `/en-us/` tai `/en/` tai mitään muuta kielialuemerkintää missään URL-osoitteen kohdassa.
Jos niitä ei ole URL-osoitteissa, tämä tarkistus menee läpi.

Muussa tapauksessa saatat saada seuraavan virheilmoituksen.

![Kuvakaappaus GitHubin kommentista, joka osoittaa URL-osoitteisiin lisätyn maakohtaisen kielialueen](../../translated_images/fi/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Voit korjata ongelman avaamalla työnkulun korostaman tiedostopolun ja poistamalla maakohtaisen kielialueen URL-osoitteista.

Kun poistat maakohtaisen kielialueen, tallennat muutokset ja lähetät ne, työnkulku käynnistyy uudelleen ja tarkistaa muutokset.
Jos tarkistus menee läpi, kaikki on kunnossa.

Onnittelut! Palaamme asiaan mahdollisimman pian ja annamme palautetta kontribuutiostasi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->