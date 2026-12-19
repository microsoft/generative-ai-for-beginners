# Orodja repozitorija

## Izvoz učnega načrta v PDF

Uporabite Node.js 22 ali novejši. V korenu repozitorija zaženite:

```shell
npm ci
npm run pdf:install
npm run convert
```

V Linuxu bo Playwright morda potreboval tudi sistemske odvisnosti brskalnika. Namestite jih
z `npx playwright install --with-deps chromium`.

Pretvornik prebere povezave do poglavij Markdown v `docs/_sidebar.md`, po vrsti,
in zapiše `pdf/readme.pdf`. Uredite `docsifytopdf.js` za spremembo datotek z vsebino,
izhodne poti, robov za tiskanje ali načina medija. Relativne slike poglavij se razrešijo glede na
njihove izvirne imenike. Začasni HTML se vedno odstrani, tudi ob napaki.

Izvoz uporablja Markdown-it in Playwrightov Chromium namesto opuščene
verige orodij docsify-to-pdf. JavaScript v upodobljenem dokumentu je onemogočen.

## Odvisnosti lekcij TypeScript

Aplikacije lekcij TypeScript zahtevajo Node.js 20 ali 22 in novejši. Začasno
prepišejo samo odvisnost minimatch za nodemon na različico 11, ker nodemon 3.1.14
še vedno zahteva različico 10. Ohranite vse zaklenjene kopije minimatch na različici 11.0.10 ali
novejši, vključno s prehodno odvisnostjo glob, ki je prepis za nodemon ne
zajema. Različice od 11.0.6 do 11.0.9 so prizadete zaradi
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Odstranite prepis, ko bo nodemon v nadaljnjih različicah podpiral popravljeno različico minimatch.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->