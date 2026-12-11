# A tároló eszközei

## A tananyag exportálása PDF-be

Használjon Node.js 22-t vagy újabbat. A tároló gyökérkönyvtárából futtassa:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linuxon a Playwrightnek böngésző-rendszerfüggőségekre is szüksége lehet. Telepítse őket
a következő paranccsal `npx playwright install --with-deps chromium`.

A konverter a Markdown-fejezetek hivatkozásait az alábbi fájl alapján olvassa be `docs/_sidebar.md`, sorrendben,
és ide írja `pdf/readme.pdf`. `docsifytopdf.js` a tartalomfájlok módosításához,
a kimeneti útvonal, a nyomtatási margók vagy a médiamód megváltoztatásához. A fejezetek relatív képeit az
eredeti könyvtáraikhoz képest oldja fel. Az ideiglenes HTML-fájl mindig törlődik, hiba esetén is.

Az export a már nem használt
docsify-to-pdf eszközlánc helyett Markdown-it és a Playwright Chromiumját használja. A renderelt dokumentumban a JavaScript le van tiltva.

## A TypeScript-leckék függőségei

A TypeScript-leckék alkalmazásaihoz Node.js 20 vagy újabb, illetve Node.js 22 vagy újabb szükséges. Ideiglenesen
csak a nodemon minimatch-függőségét írják felül a 11-es verzióra, mivel a nodemon 3.1.14
továbbra is a 10-es verziót kéri. Minden rögzített minimatch-példány maradjon a 11.0.10-es vagy
újabb verzión, beleértve a glob tranzitív függőségét is, amelyre a nodemon felülírása nem
terjed ki. A 11.0.6–11.0.9 verziókat érinti a
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Távolítsa el a felülírást, amikor a nodemon upstream támogatni fog egy javított minimatch-verziót.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->