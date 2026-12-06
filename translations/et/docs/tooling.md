# Hoidla tööriistad

## Eksporti õppekava PDF-failina

Kasuta Node.js versiooni 22 või uuemat. Hoidla juurist käivita:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linuxis võib Playwright vajada ka brauseri süsteemisõltuvusi. Paigalda need
käsuga `npx playwright install --with-deps chromium`.

Konverter loeb järjest Markdown'i peatükkide lingid failis `docs/_sidebar.md`,
ja kirjutab faili `pdf/readme.pdf`. Muuda `docsifytopdf.js`, et muuta sisufailid,
väljundtee, trükiservad või meediumirežiim. Suhtelised peatükkide pildid leitakse nende
algsetest kataloogidest. Ajutine HTML eemaldatakse alati, ka ebaõnnestumise korral.

Eksport kasutab Markdown-it ja Playwright'i Chromiumi, mitte pensionile jäänud
docsify-to-pdf tööriistaketti. Renderdatud dokumendis on JavaScript keelatud.

## TypeScripti õppetüki sõltuvused

TypeScripti õppetüki rakendused vajavad Node.js versiooni 20 või 22 ja uuemat. Nad ajutiselt
asendavad ainult nodemoni minimatch sõltuvuse versiooniga 11.0.8 või uuem, kuna
nodemon 3.1.14 kasutab veel haavatavat versiooni 10. Eemalda asendus, kui
nodemon toetab upstream'is parandatud minimatch versiooni.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->