# Repositorion työkalut

## Vie opetussuunnitelma PDF-tiedostoksi

Käytä Node.js-versiota 22 tai uudempaa. Suorita repositorion juurihakemistosta:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linuxissa Playwright saattaa vaatia myös selaimen järjestelmäriippuvuuksia. Asenna ne
komennolla `npx playwright install --with-deps chromium`.

Muunnin lukee Markdown-lukujen linkit tiedostosta `docs/_sidebar.md` järjestyksessä
ja kirjoittaa tiedoston `pdf/readme.pdf`. Muokkaa tiedostoa `docsifytopdf.js` muuttaaksesi sisältötiedostoja,
tulosteen polkua, tulostusmarginaaleja tai mediatilaa. Suhteelliset kuvatiedostojen polut ratkaistaan niiden
alkuperäisistä hakemistoista. Väliaikainen HTML poistetaan aina, myös virhetilanteissa.

Viennissä käytetään Markdown-it- ja Playwrightin Chromium-työkaluja käytöstä poistetun
docsify-to-pdf-työkaluketjun sijaan. JavaScript on renderöidyssä dokumentissa pois käytöstä.

## TypeScript-oppitunnin riippuvuudet

TypeScript-oppitunnin sovellukset vaativat Node.js-version 20 tai 22 tai uudemman. Ne
ohittavat väliaikaisesti vain nodemonin minimatch-riippuvuuden ja käyttävät versiota 11.0.8 tai uudempaa, koska
nodemon 3.1.14 pyytää edelleen haavoittuvaa versiota 10. Poista ohitus, kun
nodemon tukee ylävirrassa korjattua minimatch-versiota.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->