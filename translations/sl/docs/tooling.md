# Orodja repozitorija

## Izvoz učnega načrta v PDF

Uporabite Node.js 22 ali novejšo različico. V korenski mapi repozitorija zaženite:

```shell
npm ci
npm run pdf:install
npm run convert
```

V Linuxu lahko Playwright zahteva tudi sistemske odvisnosti brskalnika. Namestite jih
z `npx playwright install --with-deps chromium`.

Pretvornik prebere povezave do poglavij Markdown v `docs/_sidebar.md` v navedenem vrstnem redu
in zapiše `pdf/readme.pdf`. Uredite `docsifytopdf.js`, da spremenite datoteke z vsebino,
izhodno pot, robove za tiskanje ali način medija. Relativne slike poglavij se razrešijo glede na
njihove izvirne mape. Začasna koda HTML se vedno odstrani, tudi ob napaki.

Izvoz namesto opuščene verige orodij docsify-to-pdf uporablja Markdown-it in Chromium v Playwrightu.
JavaScript v upodobljenem dokumentu je onemogočen.

## Odvisnosti lekcij TypeScript

Aplikacije lekcij TypeScript zahtevajo Node.js 20 ali 22 oziroma novejšo različico. Začasno
preglasijo samo odvisnost minimatch v nodemonu na različico 11.0.8 ali novejšo, ker
nodemon 3.1.14 še vedno zahteva ranljivo različico 10. Odstranite preglasitev, ko
nodemon v nadrejenem projektu podpre popravljeno različico minimatch.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->