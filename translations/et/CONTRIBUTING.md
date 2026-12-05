# Panustamine

See projekt ootab panuseid ja ettepanekuid. Enamik panustest nõuab, et nõustuksite
panustaja litsentsilepinguga (CLA), milles kinnitate, et teil on õigus
ja te tegelikult annate meile õiguse kasutada teie panust. Lisateabe saamiseks külastage
<https://cla.microsoft.com>.

> Tähtis: kui tõlgite selle hoidla teksti, palun veenduge, et te ei kasutaks masintõlget. Me kontrollime tõlkeid kogukonna kaudu, nii et palun kandideerige tõlkimiseks ainult neis keeltes, mida valdate.

Kui esitate tõmbepäringu, otsustab CLA-bot automaatselt, kas peate
esitamaks CLA ja kaunistab PR-i vastavalt (nt silt, kommentaar). Lihtsalt järgige
boti antud juhiseid. Seda peate tegema ainult üks kord kõigi meie CLA-d kasutavate hoidlate puhul.

## Käitumisjuhend

See projekt on võtnud kasutusele [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Lisateabe saamiseks lugege [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) või võtke ühendust [opencode@microsoft.com](mailto:opencode@microsoft.com), kui teil on lisaküsimusi või kommentaare.

## Küsimus või probleem?

Palun ärge avage GitHubi teemasid üldiste toetus küsimuste jaoks, kuna GitHubi nimekirja tuleks kasutada uute funktsioonide soovituste ja vigade teatamise tarbeks. Sel moel saame lihtsamini jälgida tõelisi koodist tingitud probleeme või vigu ja hoida üldise arutelu eraldi tegelikust koodist.

## Trükivead, probleemid, vead ja panused

Kui esitate muudatusi Generative AI for Beginners hoidlas, järgige palun neid soovitusi.

* Alati tehke hoidla fork oma kontole enne muudatuste tegemist
* Ärge kombineerige mitut muudatust ühte tõmbepäringusse. Näiteks esitage vigade parandused ja dokumentatsiooni uuendused eraldi PR-ides
* Kui teie tõmbepäring näitab ühendamis konflikte, värskendage kindlasti oma kohalikku maini, et see peegeldaks peamist hoidlat enne muudatuste tegemist
* Kui esitate tõlkeid, tehke palun üks PR kõigi tõlgitud failide jaoks, kuna me ei aktsepteeri osalisi tõlkeid sisu kohta
* Kui esitate trükivea või dokumentatsiooni paranduse, võite sobivuse korral kombineerida muudatused üheks PR-iks

## Toimetuslik ulatus ja kolmandate osapoolte tooted

See õppekava keskendub Microsofti tehnoloogiatele ja tarnijast sõltumatutele avatud standarditele. Panused peaksid teenima selget hariduslikku eesmärki ega tohi olla peamiselt mõeldud kolmanda osapoole ärilise toote, majutatud teenuse, mudeliruuteri, SDK, MCP serveri või muu tarnijapõhise pakkumise tutvustamiseks või reklaamimiseks.

Avatud lähtekoodiga tarkvara ja kolmandate osapoolte sõltuvusi võib mainida juhul, kui need on vajalikud avatud standardi või ühilduvusstsenaariumi selgitamiseks, esitatakse objektiivselt ega keskendu tarnija tootele või majutatud lõpp-punktile. Kui teie ettepanek sisaldab tarnijapõhist toodet või teenust, avage teema ja hankige hooldaja heakskiit enne tõmbepäringu esitamist.

Panustajad peavad avalikustama kõik asjakohased töösuhted, omandiõiguse, sponsorluse või muu seose toodete või teenustega, mida nende panus puudutab. Ärge lisage toetamatuid hinnakujunduse, jõudluse, turvalisuse, privaatsuse ega võrdlevaid väiteid. Käivitatavad näited ei tohi vaikimisi edastada õppurite andmeid ega teha avalikke toiminguid läbi välist kolmanda osapoole teenust.

## Üldised kirjutamisjuhised

- Veenduge, et kõik teie URL-id on ümbritsetud nurksulgudega, mida järgneb sulgude paar ilma lisatühikuteta nende ümber või sees `[]()`.
- Veenduge, et iga suhteline link (st lingid teistele failidele ja kaustadele hoidlas) algaks `./`-ga, mis viitab faili või kaustale, mis asub praeguses töökataloogis, või `../`-ga, mis viitab failile või kaustale, mis asub ülemises töökataloogis.
- Veenduge, et igal suhtelisel lingil (st linkid teistele failidele ja kaustadele hoidlas) oleks selle lõpus jälgimise ID (st `?` või `&` ja seejärel `wt.mc_id=` või `WT.mc_id=`).
- Veenduge, et igal URL-il järgmistest domeenidest _github.com, microsoft.com, visualstudio.com, aka.ms ja azure.com_ oleks selle lõpus jälgimise ID (st `?` või `&` ja seejärel `wt.mc_id=` või `WT.mc_id=`).
- Veenduge, et teie linkides ei oleks riigipõhist lokaali (st `/en-us/` või `/en/`).
- Veenduge, et kõik pildid oleksid salvestatud kausta `./images`.
- Veenduge, et piltidel oleksid kirjeldavad nimed, kasutades pildi nimes inglise tähti, numbreid ja sidekriipse.

## GitHubi töövood

PDF-eksportimise seadistuse ja TypeScripti sõltuvuste hoolduse kohta vt
[Repository tooling](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Kui esitate tõmbepäringu, käivitatakse neli erinevat töövoogu, et kontrollida eelnevaid reegleid.
Järgige lihtsalt siin loetletud juhiseid, et töövoo kontrollid läbida.

- [Kontrolli katkiseid suhteid](#check-broken-relative-paths)
- [Kontrolli, et radadel oleks jälgimine](#check-paths-have-tracking)
- [Kontrolli, et URL-idel oleks jälgimine](#check-urls-have-tracking)
- [Kontrolli, et URL-idel ei oleks lokaali](#check-urls-dont-have-locale)

### Kontrolli katkiseid suhteid

See töövoog tagab, et kõik teie failides olevad suhtelised rajad töötavad.
Hoidla on paigaldatud GitHubi lehtedele, seega peate linkide sisestamisel olema väga ettevaatlik, et mitte suunata kedagi valesse kohta.

Selleks, et veenduda, et teie lingid töötavad korralikult, kasutage lihtsalt VS koodi kontrollimiseks.

Näiteks kui hõljutate hiirt mis tahes lingil oma failides, kuvatakse teile võimalus linki järgida, klõpsates **ctrl + klõps**.

![VS code follow links screenshot](../../translated_images/et/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Kuvapilt VS koodi üleskutsest lingi jälgimiseks, kui lingil hõljutate.")

Kui klõpsate lingil ja see ei tööta lokaalselt, siis kindlasti käivitab see töövoo ja ei tööta ka GitHubis.

Selle probleemi lahendamiseks proovige lingi sisestamisel abi saada VS koodist.

Kui kirjutate `./` või `../`, pakub VS kood teile saadaolevate valikute põhjal valikut vastavalt sellele, mida te kirjutasite.

![VS code select relative path screenshot](../../translated_images/et/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Kuvapilt VS koodist, mis palub hüpikmenüüst valida suhtelise tee.")

Järgige teed, klõpsates soovitud failil või kaustal, ja olete kindel, et teie rada ei ole katkine.

Kui lisate õige suhtelise tee, salvestate ja lükkate oma muudatused, siis töövoog käivitub uuesti, et teie muudatusi kontrollida.
Kui kontroll läbitakse, olete valmis.

### Kontrolli, et radadel oleks jälgimine

See töövoog tagab, et igal suhtelisel teel oleks jälgimine sees.
Hoidla on paigaldatud GitHubi lehtedele, seega tuleb jälgida liikumist erinevate failide ja kaustade vahel.

Et olla kindel, et teie suhtelistel teedel on jälgimine, kontrollige tee lõpus teksti `?wt.mc_id=`.
Kui see on teie suhtelistel teedel lisatud, läbite selle kontrolli.

Kui ei, võib ilmneda järgmine viga.

![GitHub check paths missing tracking comment screenshot](../../translated_images/et/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Kuvapilt GitHubi kommentaarist, mis näitab suhteliste teede jälgimise puudumist")

Selle probleemi parandamiseks avage töövoo poolt esile tõstetud failitee ja lisage suhteliste teede lõppu jälgimise ID.

Kui olete lisatud jälgimise ID, salvestage ja lükkake oma muudatused, töövoog käivitub uuesti teie muudatusi kontrollima.
Kui kontroll läbitakse, olete valmis.

### Kontrolli, et URL-idel oleks jälgimine

See töövoog tagab, et igal veebiaadressil oleks jälgimine sees.
Hoidla on kõigile kättesaadav, seega peate jälgima ligipääsu, et teada saada, kust liiklus tuleb.

Et olla kindel, et teie URL-idel on jälgimine, kontrollige URL-i lõpus teksti `?wt.mc_id=`.
Kui see on teie URL-ide lõpus, läbite selle kontrolli.

Kui ei, võib ilmneda järgmine viga.

![GitHub check urls missing tracking comment screenshot](../../translated_images/et/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Kuvapilt GitHubi kommentaarist, mis näitab URL-ide jälgimise puudumist")

Selle probleemi parandamiseks avage töövoo poolt esile tõstetud failitee ja lisage URL-ide lõppu jälgimise ID.

Kui olete lisatud jälgimise ID, salvestage ja lükkake oma muudatused, töövoog käivitub uuesti teie muudatusi kontrollima.
Kui kontroll läbitakse, olete valmis.

### Kontrolli, et URL-idel ei oleks lokaali

See töövoog tagab, et URL-del ei oleks riigipõhist lokaali.
Hoidla on kättesaadav kõigile maailma rahvastele, seega tuleb veenduda, et te ei lisaks oma riigi lokaali URL-idesse.

Et veenduda, et teie URL-idel ei ole riigipõhist lokaali, kontrollige URL-i kogu ulatuses teksti `/en-us/` või `/en/` või mingit muud keelelikku lokaali.
Kui seda teie URL-ides pole, läbite selle kontrolli.

Kui on, võib ilmneda järgmine viga.

![GitHub check country locale comment screenshot](../../translated_images/et/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Kuvapilt GitHubi kommentaarist, mis näitab riigipõhise lokaali lisamist URL-idele")

Selle probleemi lahendamiseks avage töövoo poolt esile tõstetud failitee ja eemaldage URL-idest riigipõhine lokaal.

Kui olete riigipõhise lokaali eemaldanud, salvestage ja lükkake oma muudatused, töövoog käivitub uuesti muutusi kontrollima.
Kui kontroll läbitakse, olete valmis.

Õnnitleme! Anname teile panuse kohta tagasisidet esimesel võimalusel.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->