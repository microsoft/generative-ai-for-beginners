# Alati repozitorija

## Izvoz nastavnog plana i programa u PDF

Upotrijebite Node.js 22 ili noviju verziju. U korijenskom direktoriju repozitorija pokrenite:

```shell
npm ci
npm run pdf:install
npm run convert
```

Na Linuxu će Playwrightu možda biti potrebne i sistemske ovisnosti preglednika. Instalirajte ih
pomoću `npx playwright install --with-deps chromium`.

Pretvarač čita poveznice na poglavlja u Markdownu iz datoteke `docs/_sidebar.md` redom
i zapisuje `pdf/readme.pdf`. Uredite `docsifytopdf.js` da biste promijenili datoteke sadržaja,
izlaznu putanju, margine ispisa ili način rada medija. Putanje do slika u poglavljima određuju se
prema njihovim izvornim direktorijima. Privremeni HTML uvijek se uklanja, čak i u slučaju pogreške.

Izvoz upotrebljava Markdown-it i Playwrightov Chromium umjesto zastarjelog
skupa alata docsify-to-pdf. JavaScript u prikazanom dokumentu onemogućen je.

## Ovisnosti TypeScript lekcija

Aplikacije TypeScript lekcija zahtijevaju Node.js 20 ili 22 i novije verzije. Privremeno
nadjačavaju samo nodemonovu ovisnost minimatch i postavljaju je na verziju 11.0.8 ili noviju jer
nodemon 3.1.14 i dalje traži ranjivu verziju 10. Uklonite nadjačavanje kada
nodemon u upstreamu bude podržavao zakrpanu verziju minimatcha.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->