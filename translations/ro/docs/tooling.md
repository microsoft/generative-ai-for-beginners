# Instrumente pentru repository

## Exportarea programei în PDF

Folosiți Node.js 22 sau o versiune ulterioară. Din rădăcina repository-ului, rulați:

```shell
npm ci
npm run pdf:install
npm run convert
```

Pe Linux, Playwright poate necesita și dependențe de sistem pentru browser. Instalați-le
cu `npx playwright install --with-deps chromium`.

Convertorul citește linkurile către capitolele Markdown din `docs/_sidebar.md`, în ordine,
și scrie `pdf/readme.pdf`. Editați `docsifytopdf.js` pentru a schimba fișierele cu conținut, calea de ieșire, marginile de imprimare sau modul media. Imaginile relative din capitole sunt găsite pornind de la
directoarele lor originale. Fișierele HTML temporare sunt șterse întotdeauna, inclusiv în caz de eroare.
Exportul folosește Markdown-it și Chromium din Playwright, în locul lanțului de instrumente retras

docsify-to-pdf. JavaScript-ul din documentul randat este dezactivat.
Dependențele lecțiilor TypeScript

## Aplicațiile lecțiilor TypeScript necesită Node.js 20 sau 22 și versiuni ulterioare. Ele suprascriu temporar

doar dependența minimatch a lui nodemon la versiunea 11, deoarece nodemon 3.1.14
solicită încă versiunea 10. Păstrați fiecare copie minimatch blocată la versiunea 11.0.10 sau
ulterioară, inclusiv dependența tranzitivă a lui glob, pe care suprascrierea pentru nodemon nu o
acoperă. Versiunile 11.0.6 până la 11.0.9 sunt afectate de
GHSA-3924-r96c-gp9w
[Eliminați suprascrierea când nodemon va accepta în upstream o versiune minimatch corectată.](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Eliminați suprascrierea când nodemon va accepta în upstream o versiune minimatch corectată.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->