# Unelte pentru depozit

## Exportă curriculumul în PDF

Folosește Node.js 22 sau o versiune ulterioară. Din rădăcina depozitului, rulează:

```shell
npm ci
npm run pdf:install
npm run convert
```

Pe Linux, Playwright ar putea necesita și dependențe de sistem pentru browser. Instalează-le
cu `npx playwright install --with-deps chromium`.

Convertorul citește link-urile capitolelor din Markdown în `docs/_sidebar.md`, în ordine,
și scrie `pdf/readme.pdf`. Editează `docsifytopdf.js` pentru a schimba fișierele de conținut,
calea de ieșire, marginile pentru tipărire sau modul media. Imaginile relative din capitole se rezolvă din
directoarele lor originale. HTML-ul temporar este întotdeauna eliminat, inclusiv în caz de eșec.

Exportul folosește Markdown-it și Chromium-ul lui Playwright în locul toolchain-ului abandonat
docsify-to-pdf. JavaScript-ul din documentul redat este dezactivat.

## Dependențe pentru lecția de TypeScript

Aplicațiile lecției de TypeScript necesită Node.js 20 sau 22 și ulterior. Ele suprascriu temporar
doar dependența minimatch a nodemon la versiunea 11.0.8 sau mai nouă deoarece
nodemon 3.1.14 încă solicită versiunea vulnerabilă 10. Elimină această suprascriere când
nodemon va suporta o versiune patch-uită minimatch upstream.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->