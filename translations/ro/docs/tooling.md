# Instrumente pentru depozit

## Exportați programa în PDF

Folosiți Node.js 22 sau o versiune ulterioară. Din rădăcina depozitului, rulați:

```shell
npm ci
npm run pdf:install
npm run convert
```

Pe Linux, Playwright poate necesita și dependențe de sistem pentru browser. Instalați-le
cu `npx playwright install --with-deps chromium`.

Convertorul citește linkurile către capitolele Markdown din `docs/_sidebar.md`, în ordine,
și scrie `pdf/readme.pdf`. Editați `docsifytopdf.js` pentru a schimba fișierele cu conținut,
calea de ieșire, marginile de imprimare sau modul media. Imaginile relative din capitole sunt rezolvate pornind de la
directoarele lor originale. Fișierele HTML temporare sunt întotdeauna șterse, inclusiv în caz de eșec.

Exportul folosește Markdown-it și Chromium din Playwright în locul lanțului de instrumente
docsify-to-pdf retras. JavaScript-ul din documentul redat este dezactivat.

## Dependențele lecțiilor TypeScript

Aplicațiile lecțiilor TypeScript necesită Node.js 20 sau 22 și versiuni ulterioare. Acestea suprascriu temporar
doar dependența minimatch a nodemon cu versiunea 11, deoarece nodemon 3.1.14
solicită în continuare versiunea 10. Păstrați fiecare copie minimatch blocată la versiunea 11.0.10 sau
ulterioară, inclusiv dependența tranzitivă a glob, pe care suprascrierea nodemon nu o
acoperă. Versiunile 11.0.6 până la 11.0.9 sunt afectate de
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Eliminați suprascrierea când nodemon acceptă în amonte o versiune minimatch cu remedieri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->