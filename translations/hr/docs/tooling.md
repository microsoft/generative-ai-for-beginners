# Alati repozitorija

## Izvoz kurikuluma u PDF

Koristite Node.js 22 ili noviji. U korijenu repozitorija pokrenite:

```shell
npm ci
npm run pdf:install
npm run convert
```

U Linuxu Playwright može zahtijevati i sistemske ovisnosti preglednika. Instalirajte ih
pomoću `npx playwright install --with-deps chromium`.

Pretvarač čita poveznice na poglavlja u Markdownu u `docs/_sidebar.md`, redom,
i zapisuje `pdf/readme.pdf`. Uredite `docsifytopdf.js` da biste promijenili datoteke sa sadržajem,
izlaznu putanju, margine ispisa ili način rada medija. Relativne slike poglavlja razrješavaju se iz
njihovih izvornih direktorija. Privremeni HTML uvijek se uklanja, čak i u slučaju neuspjeha.

Izvoz koristi Markdown-it i Chromium iz Playwrighta umjesto zastarjelog
lanca alata docsify-to-pdf. JavaScript u prikazanom dokumentu je onemogućen.

## Ovisnosti lekcija za TypeScript

Aplikacije lekcija za TypeScript zahtijevaju Node.js 20 ili 22 i noviji. Privremeno
nadjačavaju samo ovisnost minimatch alata nodemon na verziju 11 jer nodemon 3.1.14
i dalje traži verziju 10. Svaku zaključanu kopiju minimatcha zadržite na verziji 11.0.10 ili
novijoj, uključujući tranzitivnu ovisnost paketa glob, koju nadjačavanje za nodemon ne
obuhvaća. Verzije 11.0.6 do 11.0.9 zahvaćene su ranjivošću
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Uklonite nadjačavanje kada nodemon u izvornom projektu podrži zakrpanu verziju minimatcha.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->