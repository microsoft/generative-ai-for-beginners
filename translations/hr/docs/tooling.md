# Alati repozitorija

## Izvoz nastavnog plana i programa u PDF

Upotrijebite Node.js 22 ili noviju verziju. U korijenu repozitorija pokrenite:

```shell
npm ci
npm run pdf:install
npm run convert
```

Na Linuxu Playwright može zahtijevati i sistemske ovisnosti preglednika. Instalirajte ih
pomoću `npx playwright install --with-deps chromium`.

Pretvarač čita poveznice poglavlja u Markdownu u `docs/_sidebar.md`, redom,
te zapisuje `pdf/readme.pdf`. Uredite `docsifytopdf.js` da biste promijenili datoteke sadržaja,
izlaznu putanju, margine ispisa ili način rada medija. Relativne slike poglavlja učitavaju se iz
svojih izvornih direktorija. Privremeni HTML uvijek se uklanja, čak i u slučaju pogreške.

Za izvoz se upotrebljavaju Markdown-it i Chromium iz Playwrighta umjesto zastarjelog
alata docsify-to-pdf. JavaScript u prikazanom dokumentu je onemogućen.

## Ovisnosti lekcija TypeScripta

Aplikacije lekcija TypeScripta zahtijevaju Node.js 20 ili 22 i novije verzije. Privremeno
nadjačavaju samo nodemonovu ovisnost minimatch na verziju 11 jer nodemon 3.1.14
i dalje zahtijeva verziju 10. Zadržite svaku zaključanu kopiju minimatcha na verziji 11.0.10 ili
novijoj, uključujući prijelaznu ovisnost paketa glob, na koju nadjačavanje za nodemon ne
utječe. Verzije od 11.0.6 do 11.0.9 pogođene su ranjivošću
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Uklonite nadjačavanje kad nodemon u upstreamu bude podržavao zakrpanu verziju minimatcha.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->