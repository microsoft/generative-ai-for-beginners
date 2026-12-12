# Kaastöö tegemine

See projekt ootab kaastöid ja ettepanekuid. Enamiku kaastööde puhul tuleb teil
nõustuda kaastöö litsentsilepinguga (CLA) millega kinnitate, et teil on õigus
ja annate meile tegelikult õiguse oma kaastööd kasutada. Üksikasju vaadake siit
<https://cla.microsoft.com>.

> Tähtis! Selles repos olevate tekstide tõlkimisel ärge kasutage masintõlget. Kontrollime tõlkeid kogukonna abiga, seega pakkuge tõlkimiseks abi ainult keeltes, mida valdate.

Kui esitate pull request'i, teeb CLA-bot automaatselt kindlaks, kas peate
esitama CLA ja märgib PR-i asjakohaselt (nt sildi või kommentaariga). Järgige lihtsalt
boti antud juhiseid. Peate seda tegema ainult ühe korra kõigis meie CLA-d kasutavates hoidlates.

## Käitumisjuhend

Selles projektis järgitakse [Microsofti avatud lähtekoodi käitumisjuhendit](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Lisateavet leiate [käitumisjuhendi KKK-st](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) või võtke ühendust aadressil [opencode@microsoft.com](mailto:opencode@microsoft.com) kui teil on lisaküsimusi või kommentaare.

## Küsimus või probleem?

Ärge esitage GitHubi üldiste tugiküsimuste jaoks probleeme (issues), sest GitHubi loendit tuleks kasutada funktsioonisoovide ja veateadete jaoks. Nii saame hõlpsamalt jälgida koodiga seotud tegelikke probleeme või vigu ning hoida üldise arutelu koodist eraldi.

## Kirjavead, probleemid, vead ja kaastööd

Kui esitate Generative AI for Beginnersi hoidlasse muudatusi, järgige neid soovitusi.

* Enne muudatuste tegemist tehke hoidlast alati enda kontole fork
* Ärge ühendage ühte pull request'i mitut muudatust. Näiteks esitage veaparandused ja dokumentatsiooni uuendused eraldi PR-idena
* Kui pull request'is ilmnevad ühendamiskonfliktid, värskendage enne muudatuste tegemist oma kohalikku main-haru, et see vastaks põhihoidla sisule
* Kui esitate tõlke, looge kõigi tõlgitud failide jaoks üks PR, sest me ei aktsepteeri sisu osalisi tõlkeid
* Kui esitate kirjavea paranduse või muudate dokumentatsiooni, võite vajaduse korral koondada muudatused ühte PR-i

## Toimetuslik ulatus ja kolmandate osapoolte tooted

See õppekava keskendub Microsofti tehnoloogiatele ja tarnijast sõltumatutele avatud standarditele. Kaastööl peab olema selge hariduslik eesmärk ning selle peamine eesmärk ei tohi olla kolmanda osapoole kommertstoote, majutatud teenuse, mudelisuunaja, SDK, MCP-serveri või muu kindla tarnija pakkumise tutvustamine või reklaamimine.

Avatud lähtekoodiga tarkvarale ja kolmandate osapoolte sõltuvustele võib viidata, kui need on vajalikud avatud standardi või koostalitlusvõime näite selgitamiseks, neid esitatakse neutraalselt ning käsitluse keskmes ei ole tarnija toode ega majutatud lõpp-punkt. Kui teie kavandatav kaastöö hõlmab konkreetse tarnija toodet või teenust, avage enne pull request'i esitamist probleem (issue) ja hankige haldaja heakskiit.

Kaastöölised peavad avalikustama asjakohase töösuhte, omandi, sponsorluse või muu seose kaastöös mainitud toote või teenusega. Ärge esitage põhjendamata väiteid hinna, jõudluse, turvalisuse, privaatsuse ega võrdluste kohta. Käivitatavad näited ei tohi vaikimisi edastada õppijate andmeid ega teha välise kolmanda osapoole teenuse kaudu avalikke toiminguid.

## Üldised kirjutamisjuhised

- Veenduge, et kõik teie URL-id oleksid nurksulgudes, millele järgneb sulgudes sihtkoht; nurksulgude ja sulgude ümber ega sees ei tohi olla tühikuid `[]()`.
- Veenduge, et iga suhteline link (st lingid hoidla teistele failidele ja kaustadele) algaks märgiga `./` mis viitab praeguses töökataloogis asuvale failile või kaustale, või märgiga `../` mis viitab ülemises töökataloogis asuvale failile või kaustale.
- Veenduge, et iga suhteline link (st lingid hoidla teistele failidele ja kaustadele) sisaldaks jälgimistunnust (st `?` või `&` seejärel `wt.mc_id=` või `WT.mc_id=`) selle lõpus. Genereeritud kataloogi suunduvatel linkidel `translations/` ei ole jälgimistunnuseid vaja, kuid need peavad siiski viitama olemasolevatele failidele.
- Veenduge, et URL-id järgmistest domeenidest _github.com, microsoft.com, visualstudio.com, aka.ms ja azure.com_ sisaldaksid jälgimistunnust (st `?` või `&` seejärel `wt.mc_id=` või `WT.mc_id=`) nende lõpus.
- Veenduge, et teie linkides poleks riigipõhist lokaatät (st `/en-us/` või `/en/`).
- Veenduge, et kõik pildid oleksid salvestatud kausta `./images` .
- Veenduge, et piltide nimed oleksid kirjeldavad ning koosneksid ingliskeelsetest tähtedest, numbritest ja sidekriipsudest.

## GitHubi töövood

PDF-i ekspordi seadistamise ja TypeScripti sõltuvuste hooldamise kohta lugege
[hoidla tööriistade dokumentatsioonist](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Pull request'i esitamisel käivitub nelja eri töövoogu, et kontrollida eespool toodud reeglite järgimist.
Töövoo kontrollide läbimiseks järgige lihtsalt siin toodud juhiseid.

- [Suhteliste linkide kehtivuse kontrollimine](#check-broken-relative-paths)
- [Linkide jälgimistunnuste kontrollimine](#check-paths-have-tracking)
- [URL-ide jälgimistunnuste kontrollimine](#check-urls-have-tracking)
- [URL-ide lokaatide kontrollimine](#check-urls-dont-have-locale)

### Suhteliste linkide kehtivuse kontrollimine

See töövoog kontrollib, kas failides olevad suhtelised teed toimivad.
See hoidla on avaldatud GitHub Pagesis, seega peate linkide sisestamisel olema väga tähelepanelik, et mitte suunata kedagi valesse kohta.

Linkide toimimise kontrollimiseks kasutage lihtsalt VS Code'i.

Näiteks kui viite kursoriga mõne failis oleva lingi kohale, kuvatakse viiba, mis palub lingi avada klahvikombinatsiooniga **Ctrl + klõps**

![VS Code'i kuvatõmmis lingi avamise viibast](../../translated_images/et/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Kui klõpsate lingil ja see kohapeal ei tööta, käivitub kindlasti töövoog ning link ei tööta ka GitHubis.

Probleemi lahendamiseks proovige link sisestada VS Code'i abil.

Kui sisestate `./` või `../` pakub VS Code sisestatu põhjal valikute loendist sobivaid võimalusi.

![VS Code'i kuvatõmmis suhtelise tee valimisest](../../translated_images/et/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Valige soovitud fail või kaust ja klõpsake sellel; nii võite olla kindel, et tee on kehtiv.

Kui olete lisanud õige suhtelise tee, salvestanud muudatused ja need üles lükanud, käivitub töövoog muudatuste kontrollimiseks uuesti.
Kui kontroll läbitakse, on kõik korras.

### Teede jälgimistunnuste kontrollimine

See töövoog tagab, et suhtelised teed sisaldavad jälgimistunnuseid, välja arvatud lingid genereeritud kataloogi. Katkiste teede kontroll valideerib ka need tõlgete sihtkohad. `translations/` Katkiste teede kontroll valideerib siiski need tõlgete sihtkohad.
See hoidla on avaldatud GitHub Pagesis, seega peame jälgima liikumist eri failide ja kaustade vahel.

Suhteliste teede jälgimistunnuste olemasolu kontrollimiseks otsige järgmist teksti `?wt.mc_id=` tee lõpust.
Kui see on suhtelistele teedele lisatud, läbite selle kontrolli.

Vastasel juhul võidakse kuvada järgmine tõrge.

![GitHubi kuvatõmmis kommentaarist, mis näitab teede puuduvaid jälgimistunnuseid](../../translated_images/et/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Probleemi lahendamiseks avage töövoos esile tõstetud failitee ja lisage suhteliste teede lõppu jälgimistunnus.

Kui olete jälgimistunnuse lisanud, muudatused salvestanud ja üles lükanud, käivitub töövoog muudatuste kontrollimiseks uuesti.
Kui kontroll läbitakse, on kõik korras.

### URL-ide jälgimistunnuste kontrollimine

See töövoog tagab, et kõik veebiaadressid sisaldavad jälgimistunnuseid.
See hoidla on kõigile kättesaadav, seega peate jälgima külastusi, et teada saada, kust liiklus tuleb.

URL-ide jälgimistunnuste olemasolu kontrollimiseks otsige järgmist teksti `?wt.mc_id=` URL-i lõpust.
Kui see on URL-idele lisatud, läbite selle kontrolli.

Vastasel juhul võidakse kuvada järgmine tõrge.

![GitHubi kuvatõmmis kommentaarist, mis näitab URL-ide puuduvaid jälgimistunnuseid](../../translated_images/et/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Probleemi lahendamiseks avage töövoos esile tõstetud failitee ja lisage URL-ide lõppu jälgimistunnus.

Kui olete jälgimistunnuse lisanud, muudatused salvestanud ja üles lükanud, käivitub töövoog muudatuste kontrollimiseks uuesti.
Kui kontroll läbitakse, on kõik korras.

### URL-ide lokaatide kontrollimine

See töövoog tagab, et ükski veebiaadress ei sisaldaks riigipõhist lokaatät.
See hoidla on kättesaadav kogu maailmas, seega veenduge, et URL-id ei sisaldaks teie riigi lokaatät.

URL-ide riigilokaadi puudumise kontrollimiseks otsige järgmist teksti `/en-us/` või `/en/` või mõnda muud keelelokaati URL-i mis tahes osas.
Kui seda URL-ides pole, läbite selle kontrolli.

Vastasel juhul võidakse kuvada järgmine tõrge.

![GitHubi kuvatõmmis kommentaarist, mis näitab URL-idele lisatud riigilokaati](../../translated_images/et/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Probleemi lahendamiseks avage töövoos esile tõstetud failitee ja eemaldage URL-idest riigilokaat.

Kui olete riigilokaadi eemaldanud, muudatused salvestanud ja üles lükanud, käivitub töövoog muudatuste kontrollimiseks uuesti.
Kui kontroll läbitakse, on kõik korras.

Palju õnne! Anname teile esimesel võimalusel teada, mida teie kaastööst arvame.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->