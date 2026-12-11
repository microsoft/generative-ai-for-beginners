# Saugyklos įrankiai

## Mokymo programos eksportavimas į PDF

Naudokite Node.js 22 arba naujesnę versiją. Iš saugyklos šakninio katalogo paleiskite:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linux sistemoje „Playwright“ gali reikėti ir naršyklės sistemos priklausomybių. Įdiekite jas
naudodami `npx playwright install --with-deps chromium`.

Konverteris skaito Markdown skyrių nuorodas faile `docs/_sidebar.md`, eilės tvarka,
ir įrašo `pdf/readme.pdf`. Redaguokite `docsifytopdf.js` norėdami pakeisti turinio failus,
išvesties kelią, spausdinimo paraštes arba medijos režimą. Santykinių skyrių paveikslėlių ieškoma
jų pradiniuose kataloguose. Laikinasis HTML visada pašalinamas, net ir įvykus klaidai.

Eksportuojant naudojami Markdown-it ir „Playwright“ Chromium, o ne nebenaudojamas
docsify-to-pdf įrankių rinkinys. Atvaizduotame dokumente JavaScript išjungtas.

## TypeScript pamokų priklausomybės

TypeScript pamokų programėlėms reikia Node.js 20 arba 22 ar naujesnės versijos. Jos laikinai
pakeičia tik nodemon priklausomybės minimatch versiją į 11, nes nodemon 3.1.14
vis dar reikalauja 10 versijos. Užtikrinkite, kad kiekviena užrakinta minimatch kopija būtų 11.0.10 arba
naujesnė, įskaitant glob tranzityvinę priklausomybę, kuriai nodemon pakeitimas
netaikomas. 11.0.6–11.0.9 versijos yra paveiktos
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Pašalinkite pakeitimą, kai nodemon pagrindinėje saugykloje palaikys pataisytą minimatch versiją.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->