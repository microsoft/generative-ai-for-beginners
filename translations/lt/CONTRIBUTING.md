# Prisidėjimas

Šis projektas laukiaprisidėjimų ir pasiūlymų. Daugumai prisidėjimų reikia, kad jūs
sutiktumėte su Bendradarbio Licencijos Sutartimi (CLA), kurioje deklaruojate, kad turite teisę,
ir iš tiesų suteikiate mums teises naudoti jūsų prisidėjimą. Daugiau informacijos rasite
<https://cla.microsoft.com>.

> Svarbu: verčiant tekstus šiame repozitorijoje, prašome ne naudoti mašininio vertimo. Vertimus patvirtins bendruomenė, todėl prašome savanoriauti tik verčiant į kalbas, kuriomis gerai mokate.

Kai pateikiate pull request'ą, CLA-botas automatiškai nustatys, ar turite pateikti CLA,
ir pažymės PR tinkamai (pvz., etiketė, komentaras). Tiesiog vykdykite bot'o
nurodymus. Tai reikės padaryti tik kartą visuose mūsų CLA naudojančiuose repozitorijose.

## Elgesio kodeksas

Šis projektas priėmė [Microsoft atvirojo kodo elgesio kodeksą](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Daugiau informacijos rasite [Elgesio kodekso DUK](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) arba kreipkitės į [opencode@microsoft.com](mailto:opencode@microsoft.com) su papildomais klausimais ar komentarais.

## Klausimas ar problema?

Prašome neatidaryti GitHub problemų dėl bendros palaikymo pagalbos klausimų, nes GitHub sąrašą turėtumėte naudoti funkcijų užklausoms ir klaidų reportams. Tokiu būdu galime lengviau stebėti tikras problemas ar klaidas kode ir palaikyti bendrą diskusiją atskirai nuo kodo.

## Rašybos klaidos, problemos, klaidos ir prisidėjimai

Kai teikiate bet kokius pakeitimus Generative AI for Beginners repozitorijui, prašome laikytis šių rekomendacijų.

* Visada atsiskirkite (fork) šį repozitoriją į savo paskyrą prieš darydami pakeitimus
* Nekombinuokite kelių pakeitimų į vieną pull request'ą. Pavyzdžiui, pateikite klaidų taisymus ir dokumentacijos atnaujinimus atskirais PR.
* Jei jūsų pull request rodo susikirtimų (merge conflicts), įsitikinkite, kad atnaujinote savo vietinį main'o atspindį pagal pagrindinį repozitoriją prieš darydami pakeitimus
* Jei teikiate vertimą, prašome sukurti vieną PR su visais išvertais failais, nes nepriimame dalinių vertimų turiniui
* Jei taisote rašybos klaidas ar dokumentacijos klaidas, galite derinti keitimus viename PR ten, kur tai tinkama

## Redakcinis apimties apribojimas ir trečiųjų šalių produktai

Ši mokymo medžiaga koncentruojasi į Microsoft technologijas ir tiekėjams neutralius atvirus standartus. Prisidėjimai turi turėti aiškų edukacinį tikslą ir neturi būti skirti pirminiam trečiosios šalies komercinio produkto, talpinamos paslaugos, modelių maršrutizatoriaus, SDK, MCP serverio ar kito tiekėjui specifinio pasiūlymo pristatymui ar reklamai.

Atvirojo kodo programinė įranga ir trečiųjų šalių priklausomybės gali būti minimos, kai jos būtinos atviro standarto ar suderinamumo scenarijaus paaiškinimui, pateikiamos neutraliu būdu ir nesikoncentruoja į tiekėjo produktą ar talpinamą pabaigos tašką. Jei jūsų siūlomas prisidėjimas apima tiekėjišką produktą ar paslaugą, atidarykite problemą ir gaukite prižiūrėtojo patvirtinimą prieš pateikdami pull request'ą.

Prisidėtojai turi atskleisti bet kokius susijusius įdarbinimo, nuosavybės, rėmimo ar kitokius ryšius su prisidėjime minimais produktais ar paslaugomis. Nenaudokite nepagrįstų kainodaros, našumo, saugumo, privatumo ar lyginamųjų teiginių. Veikiantys pavyzdžiai neturi pagal numatytuosius nustatymus perduoti besimokančiųjų duomenų ar vykdyti viešas veiklas per išorinę trečiąją paslaugą.

## Bendros rašymo gairės

- Užtikrinkite, kad visi jūsų URL būtų apgaubti kvadratinėse skliaustuose, po kurių eina skliausteliai be papildomų tarpų aplink ar viduje jų `[]()`.
- Užtikrinkite, kad bet kuris santykinis nuoroda (t.y. nuorodos į kitus failus ir aplankus repozitorijoje) prasidėtų `./`, nurodančiu failą ar aplanką esamame darbo kataloge, arba `../`, nurodančiu failą ar aplanką tėviniame darbo kataloge.
- Užtikrinkite, kad bet kuri santykinė nuoroda (t.y. nuorodos į kitus failus ir aplankus repozitorijoje) turi stebėjimo ID (t.y. `?` arba `&` po to `wt.mc_id=` arba `WT.mc_id=`) gale.
- Užtikrinkite, kad bet kuris URL iš šių domenų _github.com, microsoft.com, visualstudio.com, aka.ms ir azure.com_ turi stebėjimo ID (t.y. `?` arba `&` po to `wt.mc_id=` arba `WT.mc_id=`) gale.
- Užtikrinkite, kad jūsų nuorodose nėra šaliai specifinės lokalės (t.y. `/en-us/` arba `/en/`).
- Užtikrinkite, kad visi vaizdai saugomi `./images` aplanke.
- Užtikrinkite, kad vaizdai turi aprašomuosius pavadinimus, naudodami anglų raides, skaičius ir brūkšnelius vaizdo pavadinime.

## GitHub darbo eigos (workflows)

PDF eksportui ir TypeScript priklausomybių priežiūrai žr.
[Repozitorijos įrankiai](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Kai pateikiate pull request, bus automatiškai paleistos keturios skirtingos darbo eigos, kad patikrintų aukščiau minėtas taisykles.
Paprasčiausiai vykdykite čia pateiktas instrukcijas, kad praeitumėte darbo eigos patikrinimus.

- [Patikrinti sulaužytus santykinius kelius](#check-broken-relative-paths)
- [Patikrinti, ar keliai turi stebėjimą](#check-paths-have-tracking)
- [Patikrinti, ar URL turi stebėjimą](#check-urls-have-tracking)
- [Patikrinti, ar URL neturi lokalės](#check-urls-dont-have-locale)

### Patikrinti sulaužytus santykinius kelius

Ši darbo eiga užtikrina, kad bet kuris santykinis kelias jūsų failuose veiktų.
Šis repozitorijus talpinamas GitHub puslapiuose, todėl būtina labai atidžiai rašyti nuorodas, kad jos neklaidintų vartotojų nurodydamos klaidingą vietą.

Norint įsitikinti, kad nuorodos veikia tinkamai, tiesiog naudokite VS Code, kad tai patikrintumėte.

Pavyzdžiui, užvedus pelės žymeklį ant bet kurios nuorodos jūsų failuose, bus pasiūlyta sekti nuorodą paspaudus **ctrl + click**

![VS code sekti nuorodas ekrano kopija](../../translated_images/lt/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "VS code pranešimas sekti nuorodą, kai užvedate pelės žymeklį ant nuorodos.")

Jei paspausite nuorodą ir ji neveikia vietoje, tai tikrai sukels darbo eigos klaidą ir neveiks GitHub.

Norėdami išspręsti šią problemą, pabandykite įvesti nuorodą pasinaudodami VS Code pagalba.

Kai įvesite `./` arba `../` VS Code pasiūlys jums pasirinkti iš galimų variantų pagal tai, ką įvedėte.

![VS code pasirinkti santykinį kelią ekrano kopija](../../translated_images/lt/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "VS code pranešimas pasirinkti santykinį kelią iš iššokančio sąrašo.")

Sekite kelią spustelėdami norimą failą ar aplanką ir būsite tikri, kad jūsų kelias nėra sulaužytas.

Kai pridėsite tinkamą santykinį kelią, išsaugokite ir išsiųskite pakeitimus, darbo eiga bus vėl paleista, kad patikrintų jūsų pataisas.
Jei patikrinimą praeisite, viskas tvarkoje.

### Patikrinti, ar keliai turi stebėjimą

Ši darbo eiga užtikrina, kad bet kuris santykinis kelias turėtų stebėjimą.
Šis repozitorijus talpinamas GitHub puslapiuose, todėl reikia sekti judėjimą tarp skirtingų failų ir aplankų.

Norėdami įsitikinti, kad jūsų santykiniai keliai turi stebėjimą, patikrinkite, ar gale yra tekstas `?wt.mc_id=`.
Jei jis pridėtas prie jūsų santykinių kelių, patikrinimas bus sėkmingas.

Jei ne, galite gauti tokią klaidą.

![GitHub patikrinimo keliai neturi stebėjimo komentaras ekrano kopija](../../translated_images/lt/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "GitHub komentaro ekrano kopija, rodanti, kad santykiniai keliai neturi stebėjimo")

Norėdami ištaisyti šią problemą, atidarykite failą, kurį darbo eiga pažymėjo, ir pridėkite stebėjimo ID gale santykinių kelių.

Kai pridėsite stebėjimo ID, išsaugokite ir išsiųskite pakeitimus, darbo eiga vėl patikrins.
Jei patikrinimą praeisite, viskas tvarkoje.

### Patikrinti, ar URL turi stebėjimą

Ši darbo eiga užtikrina, kad bet kuris internetinis URL turėtų stebėjimą.
Šis repozitorijus prieinamas visiems, todėl reikia sekti prieigą, kad žinotume iš kur ateina srautas.

Norėdami įsitikinti, kad jūsų URL turi stebėjimą, patikrinkite, ar gale yra tekstas `?wt.mc_id=`.
Jei jis pridėtas prie jūsų URL, patikrinimas bus sėkmingas.

Jei ne, galite gauti tokią klaidą.

![GitHub patikrinimo URL neturi stebėjimo komentaras ekrano kopija](../../translated_images/lt/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "GitHub komentaro ekrano kopija, rodanti, kad URL neturi stebėjimo")

Norėdami ištaisyti šią problemą, atidarykite failą, kurį darbo eiga pažymėjo, ir pridėkite stebėjimo ID gale URL.

Kai pridėsite stebėjimo ID, išsaugokite ir išsiųskite pakeitimus, darbo eiga vėl patikrins.
Jei patikrinimą praeisite, viskas tvarkoje.

### Patikrinti, ar URL neturi lokalės

Ši darbo eiga užtikrina, kad bet kuris internetinis URL neturėtų šalies specifinės lokalės.
Šis repozitorijus prieinamas visiems pasaulyje, todėl reikia užtikrinti, kad jūsų šaliai lokalė nebūtų įtraukta į URL.

Norėdami įsitikinti, kad jūsų URL neturi šalies lokalės, patikrinkite, ar nėra teksto `/en-us/` arba `/en/` ar bet kurios kitos kalbos lokalės bet kur URL.
Jei jos nėra jūsų URL, patikrinimas bus sėkmingas.

Jei yra, galite gauti tokią klaidą.

![GitHub patikrinimo šalies lokalė URL komentaras ekrano kopija](../../translated_images/lt/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "GitHub komentaro ekrano kopija, rodanti, kad URL pridėta šalies lokalė")

Norėdami ištaisyti šią problemą, atidarykite failą, kurį darbo eiga pažymėjo, ir pašalinkite šalies lokalę iš URL.

Kai pašalinsite šalies lokalę, išsaugokite ir išsiųskite pakeitimus, darbo eiga vėl patikrins.
Jei patikrinimą praeisite, viskas tvarkoje.

Sveikiname! Mes kuo greičiau su jumis susisieksime su atsiliepimais apie jūsų prisidėjimą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->