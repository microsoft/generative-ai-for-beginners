# Kaastöö tegemine

See projekt ootab kaastöid ja ettepanekuid. Enamiku kaastööde puhul peate
nõustuma kaastöö litsentsilepinguga (CLA) kinnitades, et teil on õigus seda teha,
ning annate meile ka tegelikult õiguse oma kaastööd kasutada. Lisateavet leiate aadressilt
<https://cla.microsoft.com>.

> Tähtis! Selles hoidlas teksti tõlkides ärge kasutage masintõlget. Kontrollime tõlkeid kogukonna abiga, seega pakkuge tõlkimiseks oma abi vaid keeltes, mida valdate.

Pull-päringu esitamisel teeb CLA-bot automaatselt kindlaks, kas teil on vaja
esitada CLA, ja märgistab PR-i vastavalt (nt sildi või kommentaariga). Järgige lihtsalt
boti antud juhiseid. Meie CLA-d kasutavate hoidlate puhul peate seda tegema ainult ühe korra.

## Käitumisjuhend

See projekt järgib dokumenti [Microsofti avatud lähtekoodi käitumisjuhend](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Lisateavet leiate dokumendist [käitumisjuhendi KKK](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) või võtke ühendust aadressil [opencode@microsoft.com](mailto:opencode@microsoft.com) kui teil on lisaküsimusi või kommentaare.

## Küsimus või probleem?

Ärge avage GitHubis üldiste tugiküsimuste jaoks probleeme, sest GitHubi probleemiloend on mõeldud funktsioonisoovide ja veateadete jaoks. Nii saame koodiga seotud tegelikke probleeme või vigu lihtsamalt jälgida ja hoida üldise arutelu koodist lahus.

## Kirjavead, probleemid, vead ja kaastööd

Kui teete Generative AI for Beginnersi hoidlasse muudatusi, järgige palun neid soovitusi.

* Enne muudatuste tegemist tehke hoidlast alati oma kontole hark
* Ärge koondage ühte pull-päringusse mitut eri muudatust. Näiteks esitage veaparandused ja dokumentatsiooni uuendused eraldi PR-idena
* Kui teie pull-päringus on liitmis-konflikte, uuendage enne muudatuste tegemist oma kohalik main-haru nii, et see vastaks põhihoidla main-harule
* Tõlke esitamisel tehke kõigi tõlgitud failide jaoks üks PR, sest me ei aktsepteeri sisu osalisi tõlkeid
* Kirjavea paranduse või dokumentatsiooni muudatuste korral võite sobivusel koondada muudatused ühte PR-i

## Toimetuslik ulatus ja kolmandate osapoolte tooted

See õppekava keskendub Microsofti tehnoloogiatele ja tarnijaneutraalsetele avatud standarditele. Kaastöödel peab olema selge hariduslik eesmärk ning nende peamine eesmärk ei tohi olla kolmanda osapoole kommertstoote, majutatud teenuse, mudelisuunaja, SDK, MCP-serveri või muu konkreetse tarnija pakkumise tutvustamine või reklaamimine.

Avatud lähtekoodiga tarkvarale ja kolmandate osapoolte sõltuvustele võib viidata siis, kui need on vajalikud avatud standardi või koostalitlusvõime juhtumi selgitamiseks, neid käsitletakse neutraalselt ning keskmes ei ole tarnija toode ega majutatud lõpp-punkt. Kui teie kavandatav kaastöö hõlmab konkreetse tarnija toodet või teenust, avage probleem ja hankige hooldaja nõusolek enne pull-päringu esitamist.

Kaastöölised peavad avalikustama kõik asjakohased töösuhted, omandiõigused, sponsorluse või muud seosed kaastöös viidatud toote või teenusega. Ärge esitage põhjendamata väiteid hinna, jõudluse, turvalisuse, privaatsuse ega võrdluste kohta. Käivitatavad näited ei tohi vaikimisi edastada õppijate andmeid ega teha välise kolmanda osapoole teenuse kaudu avalikke toiminguid.

## Üldised kirjutamisjuhised

- Veenduge, et kõik URL-id oleksid nurksulgudes ja neile järgneksid ümarsulud ning et sulgude ümber ega sees poleks tühikuid `[]()`.
- Veenduge, et kõik suhtelised lingid (st lingid hoidlas olevatele teistele failidele ja kaustadele) algaksid märgiga `./` viidates failile või kaustale, mis asub praeguses töökataloogis, või märgiga `../` viidates failile või kaustale, mis asub ülemises töökataloogis.
- Veenduge, et kõik suhtelised lingid (st lingid hoidlas olevatele teistele failidele ja kaustadele) sisaldaksid jälgimis-ID-d (st `?` või `&` seejärel `wt.mc_id=` või `WT.mc_id=`) nende lõpus. Loodud `translations/` kataloogi viivad lingid on jälgimis-ID-st vabastatud, kuid peavad siiski osutama olemasolevatele failidele.
- Veenduge, et kõigi järgmiste domeenide URL-id _github.com, microsoft.com, visualstudio.com, aka.ms ja azure.com_ sisaldaksid jälgimis-ID-d (st `?` või `&` seejärel `wt.mc_id=` või `WT.mc_id=`) nende lõpus.
- Veenduge, et teie lingid ei sisaldaks riigipõhist lokaliseeringut (st `/en-us/` või `/en/`).
- Veenduge, et kõik pildid oleksid salvestatud kausta `./images` .
- Veenduge, et piltide nimed oleksid kirjeldavad ning kasutaksid ingliskeelseid tähti, numbreid ja sidekriipse.

## GitHubi töövood

PDF-i eksportimise seadistamise ja TypeScripti sõltuvuste hooldamise kohta vaadake
[hoidla tööriistad](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Pull-päringu esitamisel käivitatakse neli eri töövoogu, et kontrollida eespool toodud reeglite järgimist.
Töövoo kontrollide läbimiseks järgige siin toodud juhiseid.

- [Kontrolli katkisi suhtelisi teid](#check-broken-relative-paths)
- [Kontrolli, kas teedel on jälgimis-ID](#check-paths-have-tracking)
- [Kontrolli, kas URL-idel on jälgimis-ID](#check-urls-have-tracking)
- [Kontrolli, et URL-id ei sisaldaks lokaliseeringut](#check-urls-dont-have-locale)

### Kontrolli katkisi suhtelisi teid

See töövoog kontrollib, kas failides olevad suhtelised teed toimivad.
See hoidla on juurutatud GitHub Pagesi, seega peate linkide sisestamisel olema väga ettevaatlik, et need ei suunaks kedagi valesse kohta.

Linkide toimimise kontrollimiseks kasutage lihtsalt VS Code'i.

Näiteks kuvatakse failides mis tahes lingi kohal kursorit hoides viip lingi avamiseks klahvikombinatsiooniga **Ctrl + klõps**

![VS Code'i lingi avamise kuvatõmmis](../../translated_images/et/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Kui klõpsate lingil ja see ei tööta kohalikus keskkonnas, siis kindlasti käivitub töövoog ning link ei tööta ka GitHubis.

Selle probleemi lahendamiseks proovige link sisestada VS Code'i abil.

Kui sisestate `./` või `../` pakub VS Code teile sisestatu põhjal loendist sobivaid valikuid.

![VS Code'i suhtelise tee valimise kuvatõmmis](../../translated_images/et/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Valige soovitud fail või kaust sellel klõpsates ja võite kindel olla, et teie tee pole katki.

Pärast õige suhtelise tee lisamist salvestage muudatused ja lükake need üles; töövoog käivitub uuesti, et muudatused üle kontrollida.
Kui kontroll läbitakse, on kõik korras.

### Kontrolli, kas teedel on jälgimis-ID

See töövoog tagab, et suhtelised teed sisaldavad jälgimis-ID-d, välja arvatud lingid loodud `translations/` kataloogi. Katkiste teede kontroll valideerib siiski ka need tõlke sihtkohad.
See hoidla on juurutatud GitHub Pagesi, seega peame jälgima liikumist eri failide ja kaustade vahel.

Veendumaks, et teie suhtelised teed sisaldavad jälgimis-ID-d, kontrollige lihtsalt, kas tee lõpus on järgmine tekst `?wt.mc_id=` tee lõpus.
Kui see on teie suhtelistele teedele lisatud, läbite selle kontrolli.

Vastasel juhul võite saada järgmise veateate.

![GitHubi kommentaari kuvatõmmis kontrollist, mis näitab jälgimis-ID puudumist teedel](../../translated_images/et/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Selle probleemi lahendamiseks avage töövoos esile tõstetud failitee ja lisage suhteliste teede lõppu jälgimis-ID.

Pärast jälgimis-ID lisamist salvestage muudatused ja lükake need üles; töövoog käivitub uuesti, et muudatused üle kontrollida.
Kui kontroll läbitakse, on kõik korras.

### Kontrolli, kas URL-idel on jälgimis-ID

See töövoog tagab, et kõik veebiaadressid sisaldavad jälgimis-ID-d.
See hoidla on kõigile kättesaadav, seega peate liiklust jälgima, et teada saada, kust see tuleb.

Veendumaks, et teie URL-id sisaldavad jälgimis-ID-d, kontrollige lihtsalt, kas URL-i lõpus on järgmine tekst `?wt.mc_id=` URL-i lõpus.
Kui see on teie URL-idele lisatud, läbite selle kontrolli.

Vastasel juhul võite saada järgmise veateate.

![GitHubi kommentaari kuvatõmmis kontrollist, mis näitab jälgimis-ID puudumist URL-idel](../../translated_images/et/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Selle probleemi lahendamiseks avage töövoos esile tõstetud failitee ja lisage URL-ide lõppu jälgimis-ID.

Pärast jälgimis-ID lisamist salvestage muudatused ja lükake need üles; töövoog käivitub uuesti, et muudatused üle kontrollida.
Kui kontroll läbitakse, on kõik korras.

### Kontrolli, et URL-id ei sisaldaks lokaliseeringut

See töövoog tagab, et veebiaadressid ei sisaldaks riigipõhist lokaliseeringut.
See hoidla on kättesaadav kõigile üle maailma, seega ärge lisage URL-idesse oma riigi lokaliseeringut.

Veendumaks, et teie URL-id ei sisalda riigipõhist lokaliseeringut, kontrollige lihtsalt, ega URL-is pole järgmist teksti `/en-us/` või `/en/` või mõnda muud keelelokaliseeringut.
Kui seda teie URL-ides pole, läbite selle kontrolli.

Vastasel juhul võite saada järgmise veateate.

![GitHubi kommentaari kuvatõmmis, mis näitab URL-idele lisatud riigi lokaliseeringut](../../translated_images/et/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Selle probleemi lahendamiseks avage töövoos esile tõstetud failitee ja eemaldage URL-idest riigi lokaliseering.

Pärast riigi lokaliseeringu eemaldamist salvestage muudatused ja lükake need üles; töövoog käivitub uuesti, et muudatused üle kontrollida.
Kui kontroll läbitakse, on kõik korras.

Palju õnne! Anname teile esimesel võimalusel tagasisidet teie kaastöö kohta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->