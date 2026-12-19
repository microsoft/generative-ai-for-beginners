# Hoidla tööriistad

## Ekspordi õppekava PDF-iks

Kasuta Node.js 22 või uuemat. Käivita hoidla juurkaustast:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linuxis võib Playwright vajada ka brauseri süsteemisõltuvusi. Paigalda need
käsuga `npx playwright install --with-deps chromium`.

Teisendaja loeb Markdowni peatükilinke failist `docs/_sidebar.md`, järjekorras,
ja kirjutab `pdf/readme.pdf`. Muuda `docsifytopdf.js` sisufaile,
väljundrada, prindiveeriseid või meediumirežiimi. Suhteliste peatükkide piltide teed lahendatakse nende
algsetest kataloogidest. Ajutine HTML eemaldatakse alati, ka tõrke korral.

Eksport kasutab Markdown-it-i ja Playwrighti Chromiumit, mitte aegunud
docsify-to-pdf-i tööriistaahelat. Renderdatud dokumendis on JavaScript keelatud.

## TypeScripti õppetundide sõltuvused

TypeScripti õpperakendused nõuavad Node.js 20 või versiooni 22 või uuemat. Need ajutiselt
määravad ainult nodemoni minimatchi-sõltuvuse versiooniks 11, sest nodemon 3.1.14
nõuab endiselt versiooni 10. Hoidke kõik lukustatud minimatchi koopiad versioonil 11.0.10 või
uuemal, sealhulgas globby transitiivne sõltuvus, mida nodemoni override ei
hõlma. Versioone 11.0.6 kuni 11.0.9 mõjutab
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Eemaldage override, kui nodemon toetab ülesvoolu paigatud minimatchi versiooni.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->