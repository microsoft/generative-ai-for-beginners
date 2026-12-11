# Repositooriumi tööriistad

## Ekspordi õppekava PDF-iks

Kasutage Node.js-i versiooni 22 või uuemat. Käivitage hoidla juurkataloogist:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linuxis võib Playwright vajada ka brauseri süsteemseid sõltuvusi. Installige need
käsuga `npx playwright install --with-deps chromium`.

Konverter loeb Markdowni peatükkide lingid failist `docs/_sidebar.md`, järjekorras,
ja kirjutab `pdf/readme.pdf`. Muutke `docsifytopdf.js` sisufaile, väljundteed, printimise veeriseid või meediumirežiimi.
Suhteliste peatükkide pildid leitakse
nende algsetest kataloogidest. Ajutine HTML eemaldatakse alati, ka tõrke korral.

Ekspordiks kasutatakse Markdown-it-i ja Playwrighti Chromiumi, mitte enam kasutusel olevat
docsify-to-pdf-i tööriistaahelat. Renderdatud dokumendis on JavaScript keelatud.

## TypeScripti õppetundide sõltuvused

TypeScripti õpperakendused vajavad Node.js-i versiooni 20 või 22 või uuemat. Need ajutiselt
alistavad ainult nodemoni minimatch-sõltuvuse versioonile 11, sest nodemon 3.1.14
nõuab endiselt versiooni 10. Hoidke kõik lukustatud minimatchi koopiad versioonil 11.0.10 või
uuemal, sealhulgas globi transitiivne sõltuvus, mida nodemoni alistus ei
hõlma. Versioonid 11.0.6 kuni 11.0.9 on mõjutatud turvanõrkusest
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Eemaldage alistus, kui nodemon toetab ülesvoolus parandatud minimatchi versiooni.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->