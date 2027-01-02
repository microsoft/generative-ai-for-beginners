# Prispevanje

Ta projekt pozdravlja prispevke in predloge. Za večino prispevkov morate
se strinjati z licenčno pogodbo za prispevke (CLA) in izjaviti, da imate pravico, da
nam dejansko podelite pravice za uporabo svojega prispevka. Podrobnosti so na voljo na
<https://cla.microsoft.com>.

> Pomembno: pri prevajanju besedila v tem repozitoriju ne uporabljajte strojnega prevajanja. Prevode bomo preverili s pomočjo skupnosti, zato se prevajanja lotite samo za jezike, ki jih dobro obvladate.

Ko oddate zahtevo za združitev, bo bot CLA samodejno ugotovil, ali morate
predložiti CLA, in ustrezno označil zahtevo za združitev (npr. z oznako ali komentarjem). Preprosto upoštevajte
navodila, ki jih poda bot. To boste morali storiti samo enkrat za vse repozitorije, ki uporabljajo naš CLA.

## Kodeks ravnanja

Ta projekt je sprejel [Microsoftov kodeks ravnanja za odprtokodne projekte](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Za več informacij preberite [pogosta vprašanja o kodeksu ravnanja](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) ali pišite na [opencode@microsoft.com](mailto:opencode@microsoft.com) z dodatnimi vprašanji ali komentarji.

## Vprašanje ali težava?

Za splošna vprašanja o podpori ne odpirajte prijav v GitHubu, saj je seznam GitHub namenjen zahtevam za nove funkcije in poročilom o napakah. Tako bomo lažje spremljali dejanske težave ali napake v kodi ter ločili splošno razpravo od razprave o sami kodi.

## Tipkarske napake, težave, napake in prispevki

Pri pošiljanju kakršnih koli sprememb v repozitorij Generative AI for Beginners upoštevajte ta priporočila.

* Pred spreminjanjem vedno ustvarite razcep repozitorija v svojem računu
* V eni zahtevi za združitev ne združujte več sprememb. Popravke napak in posodobitve dokumentacije na primer pošljite v ločenih zahtevah za združitev
* Če so v vaši zahtevi za združitev prikazana neskladja pri združevanju, pred spreminjanjem poskrbite, da bo vaša lokalna veja main zrcalila vsebino veje main v glavnem repozitoriju
* Če pošiljate prevod, ustvarite eno zahtevo za združitev za vse prevedene datoteke, saj ne sprejemamo nepopolnih prevodov vsebine
* Če pošiljate popravek tipkarske napake ali dokumentacije, lahko po potrebi združite spremembe v eni zahtevi za združitev

## Uredniški obseg in izdelki tretjih oseb

Ta učni načrt se osredotoča na Microsoftove tehnologije in odprte standarde, ki niso vezani na določenega ponudnika. Prispevki morajo imeti jasen izobraževalni namen in ne smejo biti namenjeni predvsem uvajanju ali promociji komercialnega izdelka tretje osebe, gostovane storitve, usmerjevalnika modelov, SDK-ja, strežnika MCP ali druge ponudnikove ponudbe.

Odprtokodno programsko opremo in odvisnosti tretjih oseb lahko omenite, kadar so potrebne za razlago odprtega standarda ali scenarija interoperabilnosti, so predstavljene nepristransko in se ne osredotočajo na izdelek ali gostovano končno točko določenega ponudnika. Če vaš predlagani prispevek vključuje izdelek ali storitev določenega ponudnika, odprite prijavo in pred pošiljanjem zahteve za združitev pridobite odobritev vzdrževalcev.

Sodelujoči morajo razkriti morebitno relevantno zaposlitev, lastništvo, sponzorstvo ali drugo povezavo z izdelkom ali storitvijo, omenjeno v njihovem prispevku. Ne vključujte neutemeljenih trditev o cenah, zmogljivosti, varnosti, zasebnosti ali primerjavah. Primeri, ki jih je mogoče zagnati, privzeto ne smejo pošiljati podatkov udeležencev ali izvajati javnih dejanj prek zunanje storitve tretje osebe.

## Splošne smernice za pisanje

- Poskrbite, da bodo vsi vaši URL-ji obdani z oglatimi oklepaji, ki jim sledijo okrogli oklepaji, brez dodatnih presledkov okoli njih ali znotraj njih `[]()`.
- Poskrbite, da se vsaka relativna povezava (tj. povezave do drugih datotek in map v repozitoriju) začne z `./` ki se nanaša na datoteko ali mapo v trenutnem delovnem imeniku ali z `../` ki se nanaša na datoteko ali mapo v nadrejenem delovnem imeniku.
- Poskrbite, da vsaka relativna povezava (tj. povezave do drugih datotek in map v repozitoriju) vsebuje ID za sledenje (tj. `?` ali `&` nato `wt.mc_id=` ali `WT.mc_id=`) na koncu. Povezave v ustvarjenem `translations/` imeniku so izvzete iz zahteve po ID-jih za sledenje, vendar morajo še vedno kazati na obstoječe datoteke.
- Poskrbite, da vsak URL iz naslednjih domen _github.com, microsoft.com, visualstudio.com, aka.ms in azure.com_ vsebuje ID za sledenje (tj. `?` ali `&` nato `wt.mc_id=` ali `WT.mc_id=`) na koncu.
- Poskrbite, da povezave ne vsebujejo krajevne oznake, specifične za državo (tj. `/en-us/` ali `/en/`).
- Poskrbite, da bodo vse slike shranjene v mapi `./images` .
- Poskrbite, da bodo imena slik opisna ter sestavljena iz angleških črk, številk in vezajev.

## Poteki dela GitHub

Za nastavitev izvoza v PDF in vzdrževanje odvisnosti TypeScript glejte
[Orodja repozitorija](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Ko pošljete zahtevo za združitev, se bodo zagnali štirje različni poteki dela, da preverijo upoštevanje zgornjih pravil.
Za uspešno preverjanje potekov dela preprosto upoštevajte tukaj navedena navodila.

- [Preverjanje neveljavnih relativnih poti](#check-broken-relative-paths)
- [Preverjanje, ali imajo poti ID za sledenje](#check-paths-have-tracking)
- [Preverjanje, ali imajo URL-ji ID za sledenje](#check-urls-have-tracking)
- [Preverjanje, ali URL-ji vsebujejo krajevno oznako](#check-urls-dont-have-locale)

### Preverjanje neveljavnih relativnih poti

Ta potek dela preveri, ali vse relativne poti v vaših datotekah delujejo.
Ta repozitorij je objavljen na straneh GitHub Pages, zato morate biti pri vnašanju povezav, ki povezujejo vsebino, zelo previdni, da ne usmerite nikogar na napačno mesto.

Če želite preveriti, ali povezave pravilno delujejo, uporabite VS Code.

Če se na primer v datotekah pomaknete nad katero koli povezavo, se bo prikazal poziv, da ji sledite s pritiskom na **Ctrl + klik**

![Posnetek zaslona sledenja povezavam v VS Code](../../translated_images/sl/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Če kliknete povezavo in ta ne deluje lokalno, bo potek dela zagotovo zaznal težavo in povezava ne bo delovala niti v GitHubu.

Težavo odpravite tako, da povezavo vnesete s pomočjo VS Code.

Ko vnesete `./` ali `../` vas bo VS Code pozval, da med razpoložljivimi možnostmi izberete ustrezno glede na vneseno.

![Posnetek zaslona izbire relativne poti v VS Code](../../translated_images/sl/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Sledite poti tako, da kliknete želeno datoteko ali mapo, in prepričani boste, da vaša pot ni neveljavna.

Ko dodate pravilno relativno pot, shranite in potisnete spremembe, se bo potek dela znova zagnal in preveril vaše spremembe.
Če preverjanje uspe, je vse v redu.

### Preverjanje, ali imajo poti ID za sledenje

Ta potek dela preveri, ali relativne poti vsebujejo ID-je za sledenje, razen povezav v ustvarjeni `translations/` imenik. Preverjanje neveljavnih poti še vedno potrjuje, da cilji teh povezav obstajajo.
Ta repozitorij je objavljen na straneh GitHub Pages, zato moramo spremljati premike med različnimi datotekami in mapami.

Če želite preveriti, ali vaše relativne poti vsebujejo ID za sledenje, poiščite to besedilo `?wt.mc_id=` na koncu poti.
Če je dodano na konec relativnih poti, bo preverjanje uspešno.

V nasprotnem primeru se lahko prikaže naslednja napaka.

![Posnetek zaslona komentarja GitHub o manjkajočem ID-ju za sledenje v poteh](../../translated_images/sl/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Težavo odpravite tako, da odprete pot do datoteke, ki jo je označil potek dela, in na konec relativnih poti dodate ID za sledenje.

Ko dodate ID za sledenje, shranite in potisnete spremembe, se bo potek dela znova zagnal in preveril vaše spremembe.
Če preverjanje uspe, je vse v redu.

### Preverjanje, ali imajo URL-ji ID za sledenje

Ta potek dela preveri, ali vsi spletni URL-ji vsebujejo ID za sledenje.
Ta repozitorij je dostopen vsem, zato morate poskrbeti za sledenje dostopom in ugotoviti, od kod prihaja promet.

Če želite preveriti, ali vaši URL-ji vsebujejo ID za sledenje, poiščite to besedilo `?wt.mc_id=` na koncu URL-ja.
Če je dodano na konec URL-jev, bo preverjanje uspešno.

V nasprotnem primeru se lahko prikaže naslednja napaka.

![Posnetek zaslona komentarja GitHub o manjkajočem ID-ju za sledenje v URL-jih](../../translated_images/sl/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Težavo odpravite tako, da odprete pot do datoteke, ki jo je označil potek dela, in na konec URL-jev dodate ID za sledenje.

Ko dodate ID za sledenje, shranite in potisnete spremembe, se bo potek dela znova zagnal in preveril vaše spremembe.
Če preverjanje uspe, je vse v redu.

### Preverjanje, ali URL-ji vsebujejo krajevno oznako

Ta potek dela preveri, ali spletni URL-ji vsebujejo krajevno oznako, specifično za državo.
Ta repozitorij je dostopen ljudem po vsem svetu, zato v URL-je ne vključujte krajevne oznake svoje države.

Če želite preveriti, ali vaši URL-ji vsebujejo krajevno oznako države, poiščite to besedilo `/en-us/` ali `/en/` ali katero koli drugo krajevno oznako jezika kjer koli v URL-ju.
Če tega v URL-jih ni, bo preverjanje uspešno.

V nasprotnem primeru se lahko prikaže naslednja napaka.

![Posnetek zaslona komentarja GitHub o dodani krajevni oznaki države v URL-jih](../../translated_images/sl/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Težavo odpravite tako, da odprete pot do datoteke, ki jo je označil potek dela, in iz URL-jev odstranite krajevno oznako države.

Ko odstranite krajevno oznako države, shranite in potisnete spremembe, se bo potek dela znova zagnal in preveril vaše spremembe.
Če preverjanje uspe, je vse v redu.

Čestitamo! Čim prej vam bomo odgovorili s povratnimi informacijami o vašem prispevku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->