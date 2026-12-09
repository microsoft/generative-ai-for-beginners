# A tároló eszközei

## A tananyag exportálása PDF-be

Node.js 22-es vagy újabb verziót használjon. A tároló gyökérkönyvtárából futtassa:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linuxon a Playwrightnak böngésző-rendszerfüggőségekre is szüksége lehet. Telepítse őket
a következővel: `npx playwright install --with-deps chromium`.

Az átalakító beolvassa a Markdown-fejezetek hivatkozásait a `docs/_sidebar.md`fájlból, sorrendben,
és ide írja ki: `pdf/readme.pdf`Szerkessze `docsifytopdf.js` a tartalomfájlok módosításához,
a kimeneti útvonal, a nyomtatási margók vagy a médiamód módosításához. A relatív fejezetképek az
eredeti könyvtáraikból töltődnek be. Az ideiglenes HTML mindig törlődik, még hiba esetén is.

Az export a Markdown-it és a Playwright Chromiumját használja a már elavult
docsify-to-pdf eszközlánc helyett. A renderelt dokumentumban le van tiltva a JavaScript.

## A TypeScript-tananyagok függőségei

A TypeScript-tananyagok alkalmazásaihoz Node.js 20-as vagy 22-es, illetve újabb verzió szükséges. Ideiglenesen
csak a nodemon minimatch-függőségét írják felül a 11.0.8-as vagy újabb verzióra, mert
a nodemon 3.1.14 továbbra is a sebezhető 10-es verziót kéri. Távolítsa el a felülírást, ha a
nodemon upstream már javított minimatch-verziót támogat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->