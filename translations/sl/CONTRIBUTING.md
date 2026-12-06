# Prispevanje

Ta projekt pozdravlja prispevke in predloge. Za večino prispevkov morate
sprejeti pogodbo o licenciranju prispevkov (CLA), s katero izjavite, da imate pravico
podeliti in da nam dejansko podeljujete pravice za uporabo svojega prispevka. Več informacij najdete na
<https://cla.microsoft.com>.

> Pomembno: pri prevajanju besedila v tem skladišču ne uporabljajte strojnega prevajanja. Prevode bomo preverili s pomočjo skupnosti, zato se javite za prevajanje samo v jezike, ki jih dobro obvladate.

Ko pošljete zahtevo za združitev (pull request), bo CLA-bot samodejno ugotovil, ali morate
predložiti CLA, in ustrezno označil zahtevo za združitev (npr. z oznako ali komentarjem). Preprosto upoštevajte
navodila, ki jih poda bot. To boste morali narediti samo enkrat za vsa skladišča, ki uporabljajo naš CLA.

## Kodeks ravnanja

Ta projekt je sprejel [Microsoftov kodeks ravnanja za odprtokodne projekte](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Za več informacij preberite [pogosta vprašanja o kodeksu ravnanja](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) ali se za dodatna vprašanja oziroma pripombe obrnite na [opencode@microsoft.com](mailto:opencode@microsoft.com).

## Vprašanje ali težava?

Za splošna vprašanja o podpori ne odpirajte prijav na GitHubu, saj je seznam GitHub namenjen predlogom funkcij in poročanju o napakah. Tako bomo lažje spremljali dejanske težave ali napake v kodi ter splošno razpravo ločili od razprave o sami kodi.

## Tipkarske napake, težave, hrošči in prispevki

Pri pošiljanju kakršnih koli sprememb v skladišče Generative AI for Beginners upoštevajte ta priporočila.

* Preden začnete spreminjati skladišče, ga vedno razvejite v svoj račun
* V eni zahtevi za združitev ne združujte več sprememb. Napake in posodobitve dokumentacije na primer pošljite v ločenih zahtevah PR
* Če se pri vaši zahtevi za združitev pojavijo spori pri združevanju, pred spreminjanjem poskrbite, da bo vaša lokalna glavna veja posodobljena in enaka glavni veji v osrednjem skladišču
* Če pošiljate prevod, ustvarite eno zahtevo PR za vse prevedene datoteke, saj ne sprejemamo delnih prevodov vsebine
* Če pošiljate popravek tipkarske napake ali dokumentacije, lahko po potrebi združite spremembe v eno zahtevo PR

## Uredniški obseg in izdelki tretjih oseb

Ta učni načrt se osredotoča na Microsoftove tehnologije in odprte standarde, ki niso vezani na določenega ponudnika. Prispevki morajo imeti jasen izobraževalni namen in ne smejo biti namenjeni predvsem uvajanju ali promociji komercialnega izdelka tretje osebe, gostovane storitve, usmerjevalnika modelov, kompleta za razvoj programske opreme (SDK), strežnika MCP ali druge ponudnikove specifične ponudbe.

Odprtokodno programsko opremo in odvisnosti tretjih oseb lahko omenite, kadar so potrebne za razlago odprtega standarda ali scenarija interoperabilnosti, so predstavljene nepristransko in se ne osredotočajo na izdelek ali gostovano končno točko določenega ponudnika. Če vaš predlagani prispevek vključuje izdelek ali storitev določenega ponudnika, odprite prijavo in pridobite odobritev vzdrževalcev, preden pošljete zahtevo za združitev.

Prispevajoči morajo razkriti vsako relevantno zaposlitev, lastništvo, sponzorstvo ali drugo povezavo z izdelkom ali storitvijo, omenjeno v njihovem prispevku. Ne vključujte neutemeljenih trditev o cenah, zmogljivosti, varnosti, zasebnosti ali primerjavah. Primeri, ki jih je mogoče zagnati, ne smejo privzeto pošiljati podatkov udeležencev ali izvajati javnih dejanj prek zunanje storitve tretje osebe.

## Splošna navodila za pisanje

- Poskrbite, da so vsi vaši URL-ji zapisani v oglatih oklepajih, ki jim sledijo okrogli oklepaji, brez dodatnih presledkov okoli njih ali znotraj njih `[]()`.
- Poskrbite, da se vsaka relativna povezava (tj. povezava do drugih datotek in map v skladišču) začne z `./`, ki se nanaša na datoteko ali mapo v trenutnem delovnem imeniku, ali z `../`, ki se nanaša na datoteko ali mapo v nadrejenem delovnem imeniku.
- Poskrbite, da ima vsaka relativna povezava (tj. povezava do drugih datotek in map v skladišču) na koncu ID za sledenje (tj. `?` ali `&`, ki mu sledi `wt.mc_id=` ali `WT.mc_id=`).
- Poskrbite, da ima vsak URL iz naslednjih domen _github.com, microsoft.com, visualstudio.com, aka.ms in azure.com_ na koncu ID za sledenje (tj. `?` ali `&`, ki mu sledi `wt.mc_id=` ali `WT.mc_id=`).
- Poskrbite, da povezave ne vsebujejo lokalizacije za določeno državo (tj. `/en-us/` ali `/en/`).
- Poskrbite, da so vse slike shranjene v mapi `./images`.
- Poskrbite, da imajo slike opisna imena, sestavljena iz angleških znakov, številk in vezajev.

## Delovni postopki GitHub

Za nastavitev izvoza v PDF in vzdrževanje odvisnosti TypeScript glejte
[Orodja skladišča](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Ko pošljete zahtevo za združitev, se bodo zagnali štirje različni delovni postopki, ki preverijo upoštevanje zgornjih pravil.
Upoštevajte tukaj navedena navodila, da uspešno opravite preverjanja delovnih postopkov.

- [Preverjanje neveljavnih relativnih poti](#check-broken-relative-paths)
- [Preverjanje, ali imajo poti ID za sledenje](#check-paths-have-tracking)
- [Preverjanje, ali imajo URL-ji ID za sledenje](#check-urls-have-tracking)
- [Preverjanje, ali URL-ji vsebujejo lokalizacijo](#check-urls-dont-have-locale)

### Preverjanje neveljavnih relativnih poti

Ta delovni postopek preveri, ali delujejo vse relativne poti v vaših datotekah.
To skladišče je objavljeno na straneh GitHub, zato morate biti pri vnašanju povezav, ki povezujejo vse elemente, zelo previdni, da koga ne usmerite na napačno mesto.

Če želite preveriti, ali vaše povezave pravilno delujejo, to storite z VS Code.

Če se na primer s kazalcem pomaknete nad katero koli povezavo v datotekah, boste pozvani, da jo odprete s pritiskom na **ctrl + klik**

![Posnetek zaslona odpiranja povezav v VS Code](../../translated_images/sl/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Posnetek zaslona poziva v VS Code za odpiranje povezave, ko se s kazalcem pomaknete nanjo.")

Če kliknete povezavo in ta lokalno ne deluje, bo zagotovo sprožila delovni postopek in ne bo delovala na GitHubu.

Če želite odpraviti to težavo, poskusite povezavo vnesti s pomočjo VS Code.

Ko vnesete `./` ali `../`, vas bo VS Code pozval, da izberete eno od možnosti, ki so na voljo glede na vneseno besedilo.

![Posnetek zaslona izbire relativne poti v VS Code](../../translated_images/sl/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Posnetek zaslona poziva v VS Code za izbiro relativne poti s pojavnega seznama.")

Sledite poti tako, da kliknete želeno datoteko ali mapo, in prepričani boste, da vaša pot ni neveljavna.

Ko dodate pravilno relativno pot, shranite in potisnete spremembe, se bo delovni postopek znova zagnal ter preveril vaše spremembe.
Če preverjanje uspe, ste pripravljeni.

### Preverjanje, ali imajo poti ID za sledenje

Ta delovni postopek preveri, ali vse relativne poti vsebujejo ID za sledenje.
To skladišče je objavljeno na straneh GitHub, zato moramo spremljati prehode med različnimi datotekami in mapami.

Če želite preveriti, ali vaše relativne poti vsebujejo ID za sledenje, na koncu poti poiščite naslednje besedilo `?wt.mc_id=`.
Če je dodano na koncu relativnih poti, bo preverjanje uspešno.

V nasprotnem primeru se lahko pojavi naslednja napaka.

![Posnetek zaslona komentarja preverjanja poti GitHub z manjkajočim ID-jem za sledenje](../../translated_images/sl/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Posnetek zaslona komentarja GitHub, ki prikazuje manjkajoči ID za sledenje v relativnih poteh")

Če želite odpraviti to težavo, odprite pot do datoteke, ki jo je izpostavil delovni postopek, in na konec relativnih poti dodajte ID za sledenje.

Ko dodate ID za sledenje, shranite in potisnete spremembe, se bo delovni postopek znova zagnal ter preveril vaše spremembe.
Če preverjanje uspe, ste pripravljeni.

### Preverjanje, ali imajo URL-ji ID za sledenje

Ta delovni postopek preveri, ali vsi spletni URL-ji vsebujejo ID za sledenje.
To skladišče je na voljo vsem, zato morate poskrbeti za sledenje dostopom, da boste vedeli, od kod prihaja promet.

Če želite preveriti, ali vaši URL-ji vsebujejo ID za sledenje, na koncu URL-ja poiščite naslednje besedilo `?wt.mc_id=`.
Če je dodano na koncu URL-jev, bo preverjanje uspešno.

V nasprotnem primeru se lahko pojavi naslednja napaka.

![Posnetek zaslona komentarja preverjanja URL-jev GitHub z manjkajočim ID-jem za sledenje](../../translated_images/sl/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Posnetek zaslona komentarja GitHub, ki prikazuje manjkajoči ID za sledenje v URL-jih")

Če želite odpraviti to težavo, odprite pot do datoteke, ki jo je izpostavil delovni postopek, in na konec URL-jev dodajte ID za sledenje.

Ko dodate ID za sledenje, shranite in potisnete spremembe, se bo delovni postopek znova zagnal ter preveril vaše spremembe.
Če preverjanje uspe, ste pripravljeni.

### Preverjanje, ali URL-ji vsebujejo lokalizacijo

Ta delovni postopek preveri, ali kateri koli spletni URL vsebuje lokalizacijo za določeno državo.
To skladišče je na voljo ljudem po vsem svetu, zato v URL-je ne vključujte lokalizacije za svojo državo.

Če želite preveriti, ali vaši URL-ji vsebujejo lokalizacijo za določeno državo, kjer koli v URL-ju poiščite naslednje besedilo: `/en-us/`, `/en/` ali katero koli drugo jezikovno lokalizacijo.
Če je v vaših URL-jih ni, bo preverjanje uspešno.

V nasprotnem primeru se lahko pojavi naslednja napaka.

![Posnetek zaslona komentarja preverjanja lokalizacije države GitHub](../../translated_images/sl/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Posnetek zaslona komentarja GitHub, ki prikazuje dodano lokalizacijo države v URL-jih")

Če želite odpraviti to težavo, odprite pot do datoteke, ki jo je izpostavil delovni postopek, in iz URL-jev odstranite lokalizacijo države.

Ko odstranite lokalizacijo države, shranite in potisnete spremembe, se bo delovni postopek znova zagnal ter preveril vaše spremembe.
Če preverjanje uspe, ste pripravljeni.

Čestitamo! Čim prej vam bomo poslali povratne informacije o vašem prispevku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->