# Prisidėjimas

Šis projektas laukia jūsų indėlio ir pasiūlymų. Daugumai pakeitimų reikia
sutikti su Contributor License Agreement (CLA) ir patvirtinti, kad turite teisę
ir iš tikrųjų suteikiate mums teises naudoti jūsų indėlį. Išsamesnės informacijos rasite apsilankę
<https://cla.microsoft.com>.

> Svarbu: versdami tekstą šioje saugykloje nenaudokite automatinio vertimo. Vertimus patikrins bendruomenė, todėl vertimui rinkitės tik tas kalbas, kurias mokate.

Kai pateiksite pull request, CLA robotas automatiškai nustatys, ar jums reikia
pateikti CLA, ir atitinkamai pažymės PR (pvz., žyma, komentaras). Tiesiog vykdykite
roboto pateiktus nurodymus. Tai reikės atlikti tik vieną kartą visose mūsų CLA naudojančiose saugyklose.

## Elgesio kodeksas

Šiame projekte taikomas [„Microsoft“ atvirojo kodo elgesio kodeksas](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Daugiau informacijos rasite [elgesio kodekso DUK](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) arba susisiekite su [opencode@microsoft.com](mailto:opencode@microsoft.com) jei turite papildomų klausimų ar pastabų.

## Klausimas ar problema?

Nekurkite „GitHub“ problemų dėl bendrųjų pagalbos klausimų, nes „GitHub“ problemų sąrašas skirtas funkcijų užklausoms ir pranešimams apie klaidas. Taip galėsime lengviau sekti tikrąsias problemas ar kodo klaidas ir atskirti jas nuo bendrų diskusijų.

## Rašybos klaidos, problemos, klaidos ir indėlis

Pateikdami bet kokius „Generative AI for Beginners“ saugyklos pakeitimus, laikykitės šių rekomendacijų.

* Prieš atlikdami pakeitimus, visada sukurkite saugyklos šaką savo paskyroje
* Nedėkite kelių pakeitimų į vieną pull request. Pavyzdžiui, klaidų taisymus ir dokumentacijos atnaujinimus pateikite atskirais PR
* Jei jūsų pull request rodo sujungimo konfliktus, prieš atlikdami pakeitimus atnaujinkite savo vietinę pagrindinę šaką, kad ji atitiktų pagrindinėje saugykloje esančią šaką
* Jei pateikiate vertimą, sukurkite vieną PR su visais išverstais failais, nes nepriimame dalinių turinio vertimų
* Jei taisote rašybos klaidą ar dokumentaciją, prireikus galite sujungti pakeitimus į vieną PR

## Redakcinė aprėptis ir trečiųjų šalių produktai

Šioje mokymo programoje daugiausia dėmesio skiriama „Microsoft“ technologijoms ir nuo tiekėjų nepriklausantiems atviriesiems standartams. Prisidėdami siekite aiškaus mokomojo tikslo; indėlis neturi būti pirmiausia skirtas trečiosios šalies komerciniam produktui, nuomojamai paslaugai, modelių maršrutizatoriui, SDK, MCP serveriui ar kitam konkretaus tiekėjo pasiūlymui pristatyti ar reklamuoti.

Atvirojo kodo programinę įrangą ir trečiųjų šalių priklausomybes galima nurodyti, jei jos būtinos aiškinant atvirąjį standartą ar sąveikumo scenarijų, pateikiamos nešališkai ir nesutelkiamas dėmesys į konkretaus tiekėjo produktą ar nuomojamą galinį punktą. Jei siūlomame indėlyje minimas konkretaus tiekėjo produktas ar paslauga, prieš pateikdami pull request sukurkite problemą ir gaukite prižiūrėtojų patvirtinimą.

Prisidedantys asmenys privalo atskleisti bet kokius svarbius darbo, nuosavybės, rėmimo ar kitus ryšius su jų indėlyje nurodomu produktu ar paslauga. Nepateikite nepagrįstų teiginių apie kainas, našumą, saugumą, privatumą ar palyginimus. Pagal numatytuosius nustatymus vykdomi pavyzdžiai neturi perduoti besimokančiųjų duomenų ar atlikti viešų veiksmų naudojantis išorine trečiosios šalies paslauga.

## Bendrosios rašymo gairės

- Užtikrinkite, kad visi URL būtų apgaubti laužtiniais skliaustais, po kurių iškart eitų skliaustai, be tarpų nei tarp jų, nei jų viduje `[]()`.
- Užtikrinkite, kad kiekviena santykinė nuoroda (t. y. nuoroda į kitus saugyklos failus ir aplankus) prasideda `./` nurodančia į failą ar aplanką, esantį dabartiniame darbiniame kataloge, arba `../` nurodančia į failą ar aplanką, esantį aukštesniame darbiniame kataloge.
- Užtikrinkite, kad kiekviena santykinė nuoroda (t. y. nuoroda į kitus saugyklos failus ir aplankus) turėtų sekimo ID (t. y. `?` arba `&` tada `wt.mc_id=` arba `WT.mc_id=`) jos pabaigoje. Nuorodoms į sugeneruotą `translations/` katalogą sekimo ID nereikia, tačiau jos vis tiek turi nurodyti esamus failus.
- Užtikrinkite, kad kiekvienas URL iš šių domenų _github.com, microsoft.com, visualstudio.com, aka.ms ir azure.com_ turėtų sekimo ID (t. y. `?` arba `&` tada `wt.mc_id=` arba `WT.mc_id=`) savo pabaigoje.
- Užtikrinkite, kad nuorodose nebūtų šaliai būdingos lokalės (t. y. `/en-us/` arba `/en/`).
- Užtikrinkite, kad visi vaizdai būtų saugomi `./images` aplanke.
- Užtikrinkite, kad vaizdų pavadinimai būtų aprašomieji ir sudaryti iš lotyniškų raidžių, skaičių bei brūkšnelių.

## „GitHub“ darbo eigos

Apie PDF eksportavimo konfigūravimą ir „TypeScript“ priklausomybių priežiūrą skaitykite
[Saugyklos įrankiai](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Pateikus pull request, bus paleistos keturios skirtingos darbo eigos, tikrinančios, ar laikomasi pirmiau nurodytų taisyklių.
Kad darbo eigos patikros būtų sėkmingos, tiesiog vykdykite čia pateiktas instrukcijas.

- [Tikrinti, ar nėra neveikiančių santykinių nuorodų](#check-broken-relative-paths)
- [Tikrinti, ar nuorodose yra sekimo ID](#check-paths-have-tracking)
- [Tikrinti, ar URL yra sekimo ID](#check-urls-have-tracking)
- [Tikrinti, ar URL nėra lokalės](#check-urls-dont-have-locale)

### Tikrinti, ar nėra neveikiančių santykinių nuorodų

Ši darbo eiga patikrina, ar visi jūsų failuose esantys santykiniai keliai veikia.
Ši saugykla publikuojama „GitHub Pages“, todėl įvesdami nuorodas, kurios viską sujungia, būkite itin atidūs, kad nenukreiptumėte žmonių į netinkamą vietą.

Kad įsitikintumėte, jog nuorodos veikia tinkamai, patikrinkite jas naudodami VS code.

Pavyzdžiui, užvedus žymeklį ant bet kurios faile esančios nuorodos, būsite paraginti ją atidaryti paspaudus **ctrl + click**

![VS code nuorodų atidarymo ekrano kopija](../../translated_images/lt/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Jei spustelėjus nuorodą ji neveikia jūsų kompiuteryje, ji tikrai nepraeis darbo eigos patikros ir neveiks „GitHub“.

Norėdami išspręsti šią problemą, įveskite nuorodą naudodami VS code.

Kai įvedate `./` arba `../` VS code pasiūlys pasirinkti vieną iš galimų parinkčių pagal tai, ką įvedėte.

![VS code santykinio kelio pasirinkimo ekrano kopija](../../translated_images/lt/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Pasirinkite norimą failą ar aplanką spustelėdami jo kelią ir įsitikinsite, kad jūsų kelias veikia.

Įvedę teisingą santykinį kelią, išsaugokite pakeitimus ir nusiųskite juos; tada darbo eiga vėl bus paleista ir patikrins jūsų pakeitimus.
Jei patikrą atliksite sėkmingai, viskas paruošta.

### Tikrinti, ar nuorodose yra sekimo ID

Ši darbo eiga patikrina, ar santykiniuose keliuose yra sekimo ID, išskyrus nuorodas į sugeneruotą `translations/` katalogą. Neveikiančių kelių patikra vis tiek patvirtina tuos vertimo tikslus.
Ši saugykla publikuojama „GitHub Pages“, todėl turime sekti judėjimą tarp skirtingų failų ir aplankų.

Norėdami patikrinti, ar santykiniuose keliuose yra sekimo ID, tiesiog pažiūrėkite, ar jų pabaigoje yra šis tekstas `?wt.mc_id=` kelio pabaigoje.
Jei jis pridėtas prie santykinių kelių, šią patikrą išlaikysite.

Jei ne, galite gauti tokią klaidą.

![„GitHub“ patikros komentaras apie trūkstamus sekimo ID keliuose – ekrano kopija](../../translated_images/lt/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Norėdami išspręsti šią problemą, atidarykite darbo eigos nurodytą failą ir santykinių kelių pabaigoje pridėkite sekimo ID.

Pridėję sekimo ID, išsaugokite pakeitimus ir nusiųskite juos; tada darbo eiga vėl bus paleista ir patikrins jūsų pakeitimus.
Jei patikrą atliksite sėkmingai, viskas paruošta.

### Tikrinti, ar URL yra sekimo ID

Ši darbo eiga patikrina, ar visuose žiniatinklio URL yra sekimo ID.
Ši saugykla prieinama visiems, todėl turite užtikrinti prieigos stebėjimą ir sužinoti, iš kur ateina lankytojai.

Norėdami patikrinti, ar URL yra sekimo ID, tiesiog pažiūrėkite, ar URL pabaigoje yra šis tekstas `?wt.mc_id=` URL pabaigoje.
Jei jis pridėtas prie URL, šią patikrą išlaikysite.

Jei ne, galite gauti tokią klaidą.

![„GitHub“ patikros komentaras apie trūkstamus sekimo ID URL – ekrano kopija](../../translated_images/lt/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Norėdami išspręsti šią problemą, atidarykite darbo eigos nurodytą failą ir URL pabaigoje pridėkite sekimo ID.

Pridėję sekimo ID, išsaugokite pakeitimus ir nusiųskite juos; tada darbo eiga vėl bus paleista ir patikrins jūsų pakeitimus.
Jei patikrą atliksite sėkmingai, viskas paruošta.

### Tikrinti, ar URL nėra lokalės

Ši darbo eiga patikrina, ar žiniatinklio URL nėra šaliai būdingos lokalės.
Ši saugykla prieinama žmonėms visame pasaulyje, todėl URL neturi būti nurodyta jūsų šalies lokalė.

Norėdami patikrinti, ar URL nėra šalies lokalės, tiesiog ieškokite šių teksto dalių `/en-us/` arba `/en/` arba bet kurios kitos kalbos lokalės bet kurioje URL vietoje.
Jei URL jų nėra, šią patikrą išlaikysite.

Jei ne, galite gauti tokią klaidą.

![„GitHub“ patikros komentaras apie šalies lokalę – ekrano kopija](../../translated_images/lt/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Norėdami išspręsti šią problemą, atidarykite darbo eigos nurodytą failą ir pašalinkite iš URL šalies lokalę.

Pašalinę šalies lokalę, išsaugokite pakeitimus ir nusiųskite juos; tada darbo eiga vėl bus paleista ir patikrins jūsų pakeitimus.
Jei patikrą atliksite sėkmingai, viskas paruošta.

Sveikiname! Kuo greičiau atsiųsime jums atsiliepimą apie jūsų indėlį.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->