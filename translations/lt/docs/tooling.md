# Saugyklos įrankiai

## Eksportuoti mokymo programą į PDF

Naudokite Node.js 22 arba naujesnę versiją. Iš saugyklos šaknies vykdykite:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linux sistemoje Playwright taip pat gali reikėti naršyklės sistemos priklausomybių. Įdiekite jas
su `npx playwright install --with-deps chromium`.

Konverteris skaito Markdown skyriaus nuorodas `docs/_sidebar.md` tvarka,
ir rašo `pdf/readme.pdf`. Redaguokite `docsifytopdf.js`, jei norite pakeisti turinio failus,
išvesties kelią, spausdinimo paraštes ar medijos režimą. Santykiniai skyriaus vaizdai sprendžiami
iš jų originalių katalogų. Laikinas HTML visada pašalinamas, įskaitant ir klaidos atveju.

Eksportas naudoja Markdown-it ir Playwright Chromium vietoje pasenusios
docsify-to-pdf įrankių grandinės. JavaScript atvaizduotame dokumente yra išjungtas.

## TypeScript pamokos priklausomybės

TypeScript pamokų programėlėms reikia Node.js 20 arba 22 ir naujesnių versijų. Jos laikinai
pakeičia tik nodemon minimatch priklausomybės versiją į 11.0.8 arba naujesnę, nes
nodemon 3.1.14 vis dar naudoja pažeidžiamą 10 versiją. Pašalinkite pakeitimą, kai
nodemon palaikys pataisytą minimatch versiją aukštesnėje grandyje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->