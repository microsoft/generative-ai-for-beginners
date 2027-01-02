# Tietovaraston työkalut

## Vie opetussuunnitelma PDF-tiedostoksi

Käytä Node.js 22:ta tai uudempaa. Suorita tietovaraston juuresta:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linuxissa Playwright saattaa vaatia myös selaimen järjestelmäriippuvuuksia. Asenna ne
komennolla `npx playwright install --with-deps chromium`.

Muunnin lukee Markdown-lukujen linkit tiedostosta `docs/_sidebar.md`, järjestyksessä,
ja kirjoittaa tiedostoon `pdf/readme.pdf`. Muokkaa `docsifytopdf.js` muuttaaksesi sisältötiedostoja,
tulostuspolkua, tulostusmarginaaleja tai mediatilaa. Lukujen suhteelliset kuvat ratkaistaan niiden
alkuperäisistä hakemistoista. Väliaikainen HTML poistetaan aina, myös virhetilanteissa.

Vienti käyttää Markdown-it- ja Playwrightin Chromium -kirjastoja käytöstä poistetun
docsify-to-pdf-työkaluketjun sijaan. Renderöidyn dokumentin JavaScript on poistettu käytöstä.

## TypeScript-oppituntien riippuvuudet

TypeScript-oppituntisovellukset vaativat Node.js 20:n tai 22:n tai uudemman. Ne tilapäisesti
ohittavat vain nodemonin minimatch-riippuvuuden ja asettavat sen versioksi 11, koska nodemon 3.1.14
vaatii edelleen versiota 10. Pidä jokaisen lukitun minimatch-kopion versiona 11.0.10 tai
uudempaa, mukaan lukien globin transitiivinen riippuvuus, jota nodemonin ohitus ei
kata. Versioissa 11.0.6–11.0.9 on haavoittuvuus
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Poista ohitus, kun nodemon tukee upstreamissa korjattua minimatch-versiota.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->