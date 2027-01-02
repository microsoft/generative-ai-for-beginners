# Saugyklos įrankiai

## Mokymo programos eksportavimas į PDF

Naudokite Node.js 22 arba naujesnę versiją. Iš saugyklos šakninio katalogo paleiskite:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linux sistemoje Playwright taip pat gali reikėti naršyklės sistemos priklausomybių. Įdiekite jas
naudodami `npx playwright install --with-deps chromium`.

Konverteris skaito Markdown skyrių nuorodas faile `docs/_sidebar.md`, eilės tvarka,
ir įrašo `pdf/readme.pdf`. Redaguokite `docsifytopdf.js` norėdami pakeisti turinio failus,
išvesties kelią, spausdinimo paraštes arba medijos režimą. Santykinių skyrių vaizdų keliai nustatomi pagal
jų pradinius katalogus. Laikinas HTML visada pašalinamas, net jei įvyksta klaida.

Eksportuojant naudojami Markdown-it ir Playwright Chromium, o ne pasenusios
docsify-to-pdf įrankių grandinės. Atvaizduojamame dokumente JavaScript išjungtas.

## TypeScript pamokų priklausomybės

TypeScript pamokų programoms reikia Node.js 20 arba 22 ar naujesnės versijos. Jos laikinai
nustato tik nodemon minimatch priklausomybės 11 versiją, nes nodemon 3.1.14
vis dar reikalauja 10 versijos. Visos užrakintos minimatch kopijos turi būti 11.0.10 arba
vėlesnės, įskaitant glob tranzityviąją priklausomybę, kurios nodemon perrašymas neįtraukia į
aprėptį.
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Pašalinkite perrašymą, kai nodemon pagrindiniame projekte palaikys pataisytą minimatch versiją.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->