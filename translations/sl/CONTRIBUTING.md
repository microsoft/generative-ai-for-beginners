# Prispevanje

Ta projekt spodbuja prispevke in predloge. Za večino prispevkov morate
sprejeti pogodbo o licenci za prispevke (CLA) in izjaviti, da imate pravico
in nam to pravico tudi dejansko podeliti, da uporabimo vaš prispevek. Podrobnosti najdete na
<https://cla.microsoft.com>.

> Pomembno: pri prevajanju besedila v tem repozitoriju ne uporabljajte strojnega prevajanja. Prevode bomo preverjali s pomočjo skupnosti, zato se javite samo za prevajanje v jezike, ki jih dobro obvladate.

Ko oddate zahtevo za združitev, bo bot CLA samodejno ugotovil, ali morate
predložiti CLA, in ustrezno označil zahtevo za združitev (npr. z oznako ali komentarjem). Preprosto upoštevajte
navodila bota. To boste morali storiti samo enkrat za vse repozitorije, ki uporabljajo naš CLA.

## Kodeks ravnanja

Ta projekt je sprejel [Microsoftov kodeks ravnanja za odprtokodne projekte](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Za več informacij preberite [pogosta vprašanja o kodeksu ravnanja](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) ali pišite na [opencode@microsoft.com](mailto:opencode@microsoft.com) z dodatnimi vprašanji ali komentarji.

## Vprašanje ali težava?

Za splošna vprašanja o podpori ne odpirajte težav v GitHubu, saj je seznam GitHub namenjen zahtevam za funkcije in poročilom o napakah. Tako bomo lažje spremljali dejanske težave ali napake v kodi ter ločili splošno razpravo od same kode.

## Tipkarske napake, težave, napake in prispevki

Kadar koli pošiljate spremembe v repozitorij Generative AI for Beginners, upoštevajte naslednja priporočila.

* Pred spreminjanjem vedno ustvarite razcep repozitorija v svojem računu
* V eni zahtevi za združitev ne združujte več sprememb. Popravke napak in posodobitve dokumentacije na primer pošljite v ločenih zahtevah za združitev
* Če so v vaši zahtevi za združitev prikazani konflikti pri združevanju, pred spreminjanjem poskrbite, da bo vaša lokalna veja main zrcalila vsebino veje main v glavnem repozitoriju
* Če pošiljate prevod, ustvarite eno zahtevo za združitev za vse prevedene datoteke, saj delnih prevodov vsebine ne sprejemamo
* Če pošiljate popravek tipkarske napake ali dokumentacije, lahko po potrebi združite spremembe v eni zahtevi za združitev

## Uredniški obseg in izdelki tretjih oseb

Ta učni načrt se osredotoča na Microsoftove tehnologije in odprte standarde, neodvisne od ponudnikov. Prispevki morajo imeti jasen izobraževalni namen in ne smejo biti namenjeni predvsem uvajanju ali promociji komercialnega izdelka tretje osebe, gostovane storitve, usmerjevalnika modelov, SDK-ja, strežnika MCP ali druge ponudbe, specifične za ponudnika.

Odprtokodno programsko opremo in odvisnosti tretjih oseb je mogoče omeniti, kadar so potrebne za razlago odprtega standarda ali scenarija interoperabilnosti, so predstavljene nepristransko in niso osredotočene na izdelek ali gostovano končno točko določenega ponudnika. Če vaš predlagani prispevek vključuje izdelek ali storitev, specifično za ponudnika, odprite težavo in pred pošiljanjem zahteve za združitev pridobite odobritev vzdrževalcev.

Sodelavci morajo razkriti vsako pomembno zaposlitev, lastništvo, sponzorstvo ali drugo povezavo z izdelkom ali storitvijo, omenjeno v njihovem prispevku. Ne navajajte nepodprtih trditev o cenah, zmogljivosti, varnosti, zasebnosti ali primerjavah. Primeri, ki jih je mogoče zagnati, privzeto ne smejo pošiljati podatkov udeležencev ali izvajati javnih dejanj prek zunanje storitve tretje osebe.

## Splošne smernice za pisanje

- Poskrbite, da bodo vsi vaši URL-ji zapisani v oglatih oklepajih, ki jim sledijo okrogli oklepaji, brez dodatnih presledkov okoli njih ali znotraj njih `[]()`.
- Poskrbite, da se vsaka relativna povezava (tj. povezava do drugih datotek in map v repozitoriju) začne z `./` ki kaže na datoteko ali mapo v trenutnem delovnem imeniku ali `../` ki kaže na datoteko ali mapo v nadrejenem delovnem imeniku.
- Poskrbite, da ima vsaka relativna povezava (tj. povezava do drugih datotek in map v repozitoriju) ID za sledenje (tj. `?` ali `&` nato `wt.mc_id=` ali `WT.mc_id=`) na koncu. Povezave v ustvarjeni imenik `translations/` so izvzete iz zahteve po ID-jih za sledenje, vendar morajo še vedno kazati na obstoječe datoteke.
- Poskrbite, da bo vsak URL iz naslednjih domen _github.com, microsoft.com, visualstudio.com, aka.ms in azure.com_ imel ID za sledenje (tj. `?` ali `&` nato `wt.mc_id=` ali `WT.mc_id=`) na koncu.
- Poskrbite, da vaše povezave ne vsebujejo krajevne nastavitve za določeno državo (tj. `/en-us/` ali `/en/`).
- Poskrbite, da bodo vse slike shranjene v mapi `./images` .
- Poskrbite, da bodo imena slik opisna in sestavljena iz angleških znakov, številk ter vezajev.

## GitHubovi delovni tokovi

Za navodila za nastavitev izvoza v PDF in vzdrževanje odvisnosti TypeScript glejte
[Orodja repozitorija](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Ko oddate zahtevo za združitev, se bodo zagnali štirje različni delovni tokovi, ki bodo preverili upoštevanje zgornjih pravil.
Upoštevajte navodila na tej strani, da bodo preverjanja delovnih tokov uspešna.

- [Preverjanje neveljavnih relativnih poti](#check-broken-relative-paths)
- [Preverjanje, ali imajo poti ID-je za sledenje](#check-paths-have-tracking)
- [Preverjanje, ali imajo URL-ji ID-je za sledenje](#check-urls-have-tracking)
- [Preverjanje, ali URL-ji vsebujejo krajevne nastavitve](#check-urls-dont-have-locale)

### Preverjanje neveljavnih relativnih poti

Ta delovni tok preverja, ali vse relativne poti v vaših datotekah delujejo.
Ta repozitorij je objavljen na straneh GitHub, zato morate biti pri vnašanju povezav, ki povezujejo vse dele, zelo previdni, da ljudi ne usmerite na napačno mesto.

Če želite preveriti, ali povezave delujejo pravilno, uporabite VS Code.

Ko na primer kazalec premaknete nad katero koli povezavo v datotekah, se prikaže poziv, da odprete povezavo s pritiskom tipk **Ctrl + klik**

![Posnetek zaslona funkcije odpiranja povezav v VS Code](../../translated_images/sl/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Če kliknete povezavo in ta lokalno ne deluje, bo preverjanje delovnega toka zagotovo spodletelo in povezava ne bo delovala niti v GitHubu.

Težavo odpravite tako, da povezavo vnesete s pomočjo VS Code.

Ko vnesete `./` ali `../` vas bo VS Code pozval, da izberete eno od razpoložljivih možnosti glede na vneseno besedilo.

![Posnetek zaslona izbire relativne poti v VS Code](../../translated_images/sl/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Sledite poti tako, da kliknete želeno datoteko ali mapo, in prepričani boste, da vaša pot ni neveljavna.

Ko dodate pravilno relativno pot, shranite spremembe in jih potisnite v repozitorij; nato se bo delovni tok znova zagnal in preveril vaše spremembe.
Če preverjanje uspe, ste pripravljeni.

### Preverjanje, ali imajo poti ID-je za sledenje

Ta delovni tok preverja, ali imajo relativne poti ID-je za sledenje, razen povezav v ustvarjeni imenik `translations/` . Preverjanje neveljavnih poti še vedno preverja te cilje prevodov.
Ta repozitorij je objavljen na straneh GitHub, zato moramo spremljati prehajanje med različnimi datotekami in mapami.

Če želite preveriti, ali vaše relativne poti vsebujejo ID za sledenje, poiščite naslednje besedilo `?wt.mc_id=` na koncu poti.
Če je dodano na konec relativnih poti, bo to preverjanje uspešno.

V nasprotnem primeru se lahko prikaže naslednja napaka.

![Posnetek zaslona komentarja GitHubovega preverjanja o manjkajočem sledenju poti](../../translated_images/sl/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Težavo odpravite tako, da odprete pot do datoteke, ki jo je označil delovni tok, in na konec relativnih poti dodate ID za sledenje.

Ko dodate ID za sledenje, shranite spremembe in jih potisnite v repozitorij; nato se bo delovni tok znova zagnal in preveril vaše spremembe.
Če preverjanje uspe, ste pripravljeni.

### Preverjanje, ali imajo URL-ji ID-je za sledenje

Ta delovni tok preverja, ali vsi spletni URL-ji vsebujejo podatke za sledenje.
Ta repozitorij je na voljo vsem, zato morate spremljati dostop, da ugotovite, od kod prihaja promet.

Če želite preveriti, ali vaši URL-ji vsebujejo podatke za sledenje, poiščite naslednje besedilo `?wt.mc_id=` na koncu URL-ja.
Če je dodano na konec URL-jev, bo to preverjanje uspešno.

V nasprotnem primeru se lahko prikaže naslednja napaka.

![Posnetek zaslona komentarja GitHubovega preverjanja o manjkajočem sledenju URL-jev](../../translated_images/sl/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Težavo odpravite tako, da odprete pot do datoteke, ki jo je označil delovni tok, in na konec URL-jev dodate ID za sledenje.

Ko dodate ID za sledenje, shranite spremembe in jih potisnite v repozitorij; nato se bo delovni tok znova zagnal in preveril vaše spremembe.
Če preverjanje uspe, ste pripravljeni.

### Preverjanje, ali URL-ji vsebujejo krajevno nastavitev

Ta delovni tok preverja, ali spletni URL-ji vsebujejo krajevno nastavitev za določeno državo.
Ta repozitorij je na voljo ljudem po vsem svetu, zato v URL-je ne vključujte krajevne nastavitve svoje države.

Če želite preveriti, ali vaši URL-ji vsebujejo krajevno nastavitev države, poiščite naslednje besedilo `/en-us/` ali `/en/` ali katero koli drugo krajevno nastavitev jezika kjer koli v URL-ju.
Če tega ni v vaših URL-jih, bo to preverjanje uspešno.

V nasprotnem primeru se lahko prikaže naslednja napaka.

![Posnetek zaslona komentarja GitHubovega preverjanja o krajevni nastavitvi države](../../translated_images/sl/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Težavo odpravite tako, da odprete pot do datoteke, ki jo je označil delovni tok, in iz URL-jev odstranite krajevno nastavitev države.

Ko odstranite krajevno nastavitev države, shranite spremembe in jih potisnite v repozitorij; nato se bo delovni tok znova zagnal in preveril vaše spremembe.
Če preverjanje uspe, ste pripravljeni.

Čestitamo! Čim prej vam bomo poslali povratne informacije o vašem prispevku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->