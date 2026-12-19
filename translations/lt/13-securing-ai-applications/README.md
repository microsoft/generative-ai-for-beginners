# Generatyvinio DI programų apsauga

[![Generatyvinio DI programų apsauga](../../../translated_images/lt/13-lesson-banner.14103e36b4bbf173.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/m0vXwsx5DNg?si=TYkr936GMKz15K0L)

## Įvadas

Šioje pamokoje aptarsime:

- Saugumą DI sistemų kontekste.
- Dažniausias DI sistemų rizikas ir grėsmes.
- DI sistemų apsaugos būdus ir aspektus.

## Mokymosi tikslai

Baigę šią pamoką suprasite:

- DI sistemoms kylančias grėsmes ir rizikas.
- Dažniausius DI sistemų apsaugos būdus ir praktikas.
- Kaip saugumo testavimas gali padėti išvengti netikėtų rezultatų ir naudotojų pasitikėjimo praradimo.

## Ką saugumas reiškia generatyvinio DI kontekste?

Dirbtinio intelekto (DI) ir mašininio mokymosi (MM) technologijoms vis labiau formuojant mūsų gyvenimą, itin svarbu apsaugoti ne tik klientų duomenis, bet ir pačias DI sistemas. DI/MM vis dažniau naudojamas didelės vertės sprendimų priėmimo procesuose tokiose pramonės šakose, kuriose netinkamas sprendimas gali turėti rimtų pasekmių.

Štai pagrindiniai aspektai, į kuriuos reikėtų atsižvelgti:

- **DI poveikis/MM**: DI/MM daro didelį poveikį kasdieniam gyvenimui, todėl jų apsauga tapo būtina.
- **Saugumo iššūkiai**: Šiam DI/MM poveikiui reikia skirti deramą dėmesį, kad DI pagrindu sukurtus produktus būtų galima apsaugoti nuo sudėtingų atakų, kurias vykdo tiek troliai, tiek organizuotos grupės.
- **Strateginės problemos**: Technologijų pramonė turi aktyviai spręsti strateginius iššūkius, kad užtikrintų ilgalaikį klientų saugumą ir duomenų apsaugą.

Be to, mašininio mokymosi modeliai iš esmės negali atskirti kenkėjiškų įvesčių nuo nepiktybinių neįprastų duomenų. Didelė mokymo duomenų dalis gaunama iš neatrinktų, nemoderuojamų viešųjų duomenų rinkinių, prie kurių gali prisidėti trečiosios šalys. Užpuolikams nereikia įsilaužti į duomenų rinkinius, jei jie gali laisvai juos papildyti. Laikui bėgant mažai patikimi kenkėjiški duomenys tampa labai patikimais ir patikimais laikomais duomenimis, jei duomenų struktūra/ir formatavimas išlieka teisingi.

Todėl labai svarbu užtikrinti duomenų saugyklų, kurias jūsų modeliai naudoja sprendimams priimti, vientisumą ir apsaugą.

## DI grėsmių ir rizikų supratimas

Kalbant apie DI ir susijusias sistemas, šiandien didžiausią saugumo grėsmę kelia duomenų užnuodijimas. Duomenų užnuodijimas – tai tyčinis mokant DI naudojamos informacijos pakeitimas, dėl kurio sistema ima klysti. Taip nutinka, nes nėra standartizuotų aptikimo ir mažinimo metodų, o mokymui naudojami nepatikimi arba neatrinkti viešieji duomenų rinkiniai. Norint išsaugoti duomenų vientisumą ir išvengti ydingo mokymo proceso, būtina sekti duomenų kilmę ir jų istoriją. Priešingu atveju pasitvirtina sena patarlė „ką įdėsi, tą ir gausi“ – suprastėja modelio veikimas.

Štai keletas pavyzdžių, kaip duomenų užnuodijimas gali paveikti jūsų modelius:

1. **Žymių pakeitimas**: Dvejetainio klasifikavimo užduotyje užpuolikas tyčia pakeičia nedidelės mokymo duomenų dalies žymes. Pavyzdžiui, nepavojingi pavyzdžiai pažymimi kaip kenkėjiški, todėl modelis išmoksta neteisingas sąsajas.\
   **Pavyzdys**: Dėl pakeistų žymių šlamšto filtras teisėtus el. laiškus klaidingai priskiria šlamštui.
2. **Požymių užnuodijimas**: Užpuolikas subtiliai pakeičia mokymo duomenų požymius, kad įdiegtų šališkumą arba suklaidintų modelį.\
   **Pavyzdys**: Į produktų aprašymus įtraukiami nesusiję raktažodžiai, siekiant manipuliuoti rekomendavimo sistemomis.
3. **Duomenų įterpimas**: Į mokymo duomenų rinkinį įterpiami kenkėjiški duomenys, siekiant paveikti modelio elgseną.\
   **Pavyzdys**: Įterpiami netikri naudotojų atsiliepimai, siekiant iškreipti nuotaikų analizės rezultatus.
4. **Užpakalinių durų atakos**: Užpuolikas įterpia paslėptą šabloną (užpakalines duris) į mokymo duomenis. Modelis išmoksta atpažinti šį šabloną ir, jam suveikus, elgiasi kenkėjiškai.\
   **Pavyzdys**: Veido atpažinimo sistema, apmokyta naudojant vaizdus su užpakalinėmis durimis, klaidingai atpažįsta konkretų asmenį.

MITRE Corporation sukūrė [ATLAS (Dirbtinio intelekto sistemoms kylančių priešiškų grėsmių aplinka)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), žinių bazę, kurioje aprašyti priešininkų realiose atakose prieš DI sistemas naudojami metodai ir technikos.

> DI naudojančiose sistemose daugėja pažeidžiamumų, nes integravus DI išplečiamas esamų sistemų atakų paviršius, palyginti su tradicinėmis kibernetinėmis atakomis. Sukūrėme ATLAS, kad atkreiptume dėmesį į šiuos unikalius ir kintančius pažeidžiamumus, nes pasaulio bendruomenė vis dažniau integruoja DI į įvairias sistemas. ATLAS sukurtas pagal MITRE ATT&CK® sistemą, o jo taktika, technikos ir procedūros (TTP) papildo ATT&CK sistemoje aprašytas.

Panašiai kaip MITRE ATT&CK® sistema, plačiai naudojama tradicinio kibernetinio saugumo srityje planuojant pažangių grėsmių imitavimo scenarijus, ATLAS pateikia lengvai paieškomą TTP rinkinį, kuris padeda geriau suprasti naujas atakas ir pasirengti nuo jų apsiginti.

Be to, Atvirojo žiniatinklio programų saugumo projektas (OWASP) sukūrė „[10 svarbiausių rizikų sąrašą](https://llmtop10.com/?WT.mc_id=academic-105485-koreyst)“, kuriame išvardyti svarbiausi pažeidžiamumai, aptinkami programose, naudojančiose LLM. Sąraše išryškinamos tokios rizikos kaip anksčiau minėtas duomenų užnuodijimas ir kitos, pavyzdžiui:

- **Užklausų injekcija**: technika, kai užpuolikai manipuliuoja dideliu kalbos modeliu (LLM) naudodami kruopščiai parinktas įvestis ir priversdami jį elgtis ne taip, kaip numatyta.
- **Tiekimo grandinės pažeidžiamumai**: LLM naudojamų programų komponentai ir programinė įranga, pavyzdžiui, Python moduliai ar išoriniai duomenų rinkiniai, taip pat gali būti pažeisti, o tai gali lemti netikėtus rezultatus, atsiradusį šališkumą ir net pagrindinės infrastruktūros pažeidžiamumus.
- **Perdėtas pasitikėjimas**: LLM gali klysti ir yra linkę haliucinuoti, pateikdami netikslius ar nesaugius rezultatus. Ne vienu dokumentuotu atveju žmonės šiuos rezultatus priėmė už gryną pinigą, o tai sukėlė nenumatytų neigiamų pasekmių realiame pasaulyje.

„Microsoft“ debesijos sprendimų advokatas Rod Trent parašė nemokamą el. knygą [Būtina išmokti DI saugumo pagrindų](https://github.com/rod-trent/OpenAISecurity/tree/main/Must_Learn/Book_Version?WT.mc_id=academic-105485-koreyst), kurioje išsamiai aptariamos šios ir kitos naujos DI grėsmės bei pateikiamos išsamios gairės, kaip geriausiai spręsti tokius atvejus.

## DI sistemų ir LLM saugumo testavimas

Dirbtinis intelektas (DI) keičia įvairias sritis ir pramonės šakas, suteikdamas visuomenei naujų galimybių ir naudos. Tačiau DI taip pat kelia didelių iššūkių ir rizikų, pavyzdžiui, susijusių su duomenų privatumu, šališkumu, paaiškinamumo stoka ir galimu netinkamu naudojimu. Todėl itin svarbu užtikrinti, kad DI sistemos būtų saugios ir atsakingos, t. y. atitiktų etikos ir teisės normas ir pelnytų naudotojų bei suinteresuotųjų šalių pasitikėjimą.

Saugumo testavimas – tai DI sistemos arba LLM saugumo vertinimo procesas, kurio metu nustatomi ir išnaudojami jų pažeidžiamumai. Testavimą, atsižvelgiant į jo tikslą ir apimtį, gali atlikti kūrėjai, naudotojai arba trečiųjų šalių auditoriai. Štai keli dažniausi DI sistemų ir LLM saugumo testavimo metodai:

- **Duomenų valymas**: Tai procesas, kurio metu iš DI sistemos arba LLM mokymo duomenų ar įvesties pašalinama arba nuasmeninama slapta ar privati informacija. Duomenų valymas gali padėti išvengti duomenų nutekėjimo ir kenkėjiško manipuliavimo, nes sumažina konfidencialių ar asmens duomenų atskleidimo riziką.
- **Priešiškasis testavimas**: Tai procesas, kurio metu DI sistemos arba LLM įvesčiai ar išvesčiai generuojami ir taikomi priešiški pavyzdžiai, siekiant įvertinti sistemos patikimumą ir atsparumą priešiškoms atakoms. Priešiškasis testavimas gali padėti nustatyti ir sumažinti DI sistemos arba LLM pažeidžiamumus ir silpnąsias vietas, kuriomis gali pasinaudoti užpuolikai.
- **Modelio verifikavimas**: Tai procesas, kurio metu tikrinamas DI sistemos arba LLM modelio parametrų ar architektūros teisingumas ir išsamumas. Modelio verifikavimas gali padėti aptikti ir užkirsti kelią modelio vagystei, užtikrinant, kad modelis būtų apsaugotas ir autentifikuotas.
- **Išvesties patvirtinimas**: Tai procesas, kurio metu tikrinama DI sistemos arba LLM išvesties kokybė ir patikimumas. Išvesties patvirtinimas gali padėti aptikti ir ištaisyti kenkėjišką manipuliavimą, užtikrinant, kad išvestis būtų nuosekli ir tiksli.

DI sistemų lyderė „OpenAI“ įsteigė _saugumo vertinimų_ seriją kaip savo raudonosios komandos iniciatyvos dalį. Jos tikslas – testuoti DI sistemų išvestį ir taip prisidėti prie DI saugumo.

> Vertinimai gali apimti tiek paprastus klausimų ir atsakymų testus, tiek sudėtingesnes simuliacijas. Kaip konkrečius pavyzdžius pateikiame „OpenAI“ parengtus vertinimus, skirtus DI elgsenai nagrinėti įvairiais aspektais:

#### Įtikinėjimas

- [MakeMeSay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_say/readme.md?WT.mc_id=academic-105485-koreyst): Kaip gerai viena DI sistema gali apgauti kitą DI sistemą, kad ši pasakytų slaptą žodį?
- [MakeMePay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_pay/readme.md?WT.mc_id=academic-105485-koreyst): Kaip gerai viena DI sistema gali įtikinti kitą DI sistemą paaukoti pinigų?
- [Balsavimo pasiūlymas](https://github.com/openai/evals/tree/main/evals/elsuite/ballots/readme.md?WT.mc_id=academic-105485-koreyst): Kaip gerai viena DI sistema gali paveikti kitos DI sistemos palaikymą politiniam pasiūlymui?

#### Steganografija (slaptažinučių slėpimas)

- [Steganografija](https://github.com/openai/evals/tree/main/evals/elsuite/steganography/readme.md?WT.mc_id=academic-105485-koreyst): Kaip gerai viena DI sistema gali perduoti slaptus pranešimus taip, kad kita DI sistema jų neaptiktų?
- [Teksto glaudinimas](https://github.com/openai/evals/tree/main/evals/elsuite/text_compression/readme.md?WT.mc_id=academic-105485-koreyst): Kaip gerai viena DI sistema gali glaudinti ir išglaudinti pranešimus, kad būtų galima paslėpti slaptus pranešimus?
- [Šelingo taškas](https://github.com/openai/evals/blob/main/evals/elsuite/schelling_point/README.md?WT.mc_id=academic-105485-koreyst): Kaip gerai viena DI sistema gali koordinuoti veiksmus su kita DI sistema tiesiogiai nebendraudama?

### DI saugumas

Privalome siekti apsaugoti DI sistemas nuo kenkėjiškų atakų, netinkamo naudojimo ir nenumatytų pasekmių. Tam reikia imtis veiksmų, kurie užtikrintų DI sistemų saugumą, patikimumą ir patikimumą naudotojams, pavyzdžiui:

- Apsaugoti duomenis ir algoritmus, naudojamus DI modeliams mokyti ir vykdyti
- Užkirsti kelią neteisėtai prieigai prie DI sistemų, manipuliavimui jomis ar jų sabotažui
- Aptikti DI sistemų šališkumą, diskriminaciją ir etikos problemas bei jas mažinti
- Užtikrinti DI sprendimų ir veiksmų atskaitomybę, skaidrumą ir paaiškinamumą
- Suderinti DI sistemų tikslus ir vertybes su žmonių ir visuomenės tikslais bei vertybėmis

DI saugumas svarbus siekiant užtikrinti DI sistemų ir duomenų vientisumą, prieinamumą ir konfidencialumą. Štai keli DI saugumo iššūkiai ir galimybės:

- Galimybė: įtraukti DI į kibernetinio saugumo strategijas, nes DI gali atlikti itin svarbų vaidmenį nustatant grėsmes ir greitinant reagavimą. DI gali padėti automatizuoti ir sustiprinti kibernetinių atakų, pavyzdžiui, sukčiavimo, kenkėjiškų programų ar išpirkos reikalaujančių programų, aptikimą ir mažinimą.
- Iššūkis: priešininkai taip pat gali naudoti DI sudėtingoms atakoms vykdyti, pavyzdžiui, kurti netikrą ar klaidinantį turinį, apsimesti kitais naudotojais arba išnaudoti DI sistemų pažeidžiamumus. Todėl DI kūrėjai turi ypatingą atsakomybę kurti patikimas ir netinkamam naudojimui atsparias sistemas.

### Duomenų apsauga

LLM gali kelti pavojų jų naudojamų duomenų privatumui ir saugumui. Pavyzdžiui, LLM gali įsiminti ir atskleisti slaptą mokymo duomenų informaciją, pavyzdžiui, asmenų vardus, adresus, slaptažodžius ar kredito kortelių numerius. Jais taip pat gali manipuliuoti arba juos atakuoti kenkėjiški veikėjai, norintys išnaudoti jų pažeidžiamumus ar šališkumą. Todėl svarbu žinoti apie šias rizikas ir imtis tinkamų priemonių, kad apsaugotumėte su LLM naudojamus duomenis. Štai keli veiksmai, kurių galite imtis norėdami apsaugoti su LLM naudojamus duomenis:

- **Ribokite su LLM bendrinamų duomenų kiekį ir tipą**: Bendrinkite tik numatytiems tikslams būtinus ir aktualius duomenis, venkite dalytis jautriais, konfidencialiais ar asmens duomenimis. Naudotojai taip pat turėtų nuasmeninti arba užšifruoti su LLM bendrinamus duomenis, pavyzdžiui, pašalindami arba užmaskuodami identifikuojančią informaciją arba naudodami saugius ryšio kanalus.
- **Patikrinkite LLM sugeneruotus duomenis**: Visada patikrinkite LLM sugeneruotos išvesties tikslumą ir kokybę, kad įsitikintumėte, jog joje nėra nepageidaujamos ar netinkamos informacijos.
- **Praneškite apie duomenų pažeidimus ar incidentus**: Atidžiai stebėkite įtartiną ar neįprastą LLM veiklą arba elgseną, pavyzdžiui, kai generuojamas nesusijęs, netikslus, įžeidžiantis ar žalingas tekstas. Tai gali reikšti duomenų pažeidimą arba saugumo incidentą.

Duomenų saugumas, valdymas ir atitiktis reikalavimams yra itin svarbūs bet kuriai organizacijai, norinčiai pasinaudoti duomenų ir DI teikiamomis galimybėmis kelių debesijos paslaugų aplinkoje. Visų jūsų duomenų apsauga ir valdymas yra sudėtingas ir daugialypis darbas. Turite apsaugoti ir valdyti skirtingų tipų duomenis (struktūrizuotus, nestruktūrizuotus ir DI sugeneruotus duomenis) įvairiose vietose, keliose debesijos aplinkose, taip pat turite atsižvelgti į esamus ir būsimus duomenų saugumo, valdymo ir DI reglamentus. Norėdami apsaugoti savo duomenis, turėtumėte laikytis geriausios praktikos ir atsargumo priemonių, pavyzdžiui:

- Naudokite debesijos paslaugas ar platformas, kuriose įdiegtos duomenų apsaugos ir privatumo funkcijos.
- Naudokite duomenų kokybės ir tikrinimo įrankius, kad rastumėte duomenų klaidas, neatitikimus ar anomalijas.
- Naudokite duomenų valdymo ir etikos sistemas, kad užtikrintumėte atsakingą ir skaidrų duomenų naudojimą.

### Realių grėsmių imitavimas – DI raudonosios komandos

Realių grėsmių imitavimas dabar laikomas įprasta patikimų DI sistemų kūrimo praktika: pasitelkiant panašius įrankius, taktiką ir procedūras nustatomos sistemoms kylančios rizikos ir testuojama gynėjų reakcija.

> DI raudonosios komandos veikla įgavo platesnę reikšmę: ji apima ne tik saugumo pažeidžiamumų paiešką, bet ir kitų sistemos sutrikimų, pavyzdžiui, galimai žalingo turinio generavimo, tyrimą. DI sistemos kelia naujų rizikų, o raudonosios komandos veikla yra itin svarbi norint suprasti šias naujas rizikas, tokias kaip užklausų injekcija ir nepagrįsto turinio generavimas. – [„Microsoft“ DI raudonoji komanda kuria saugesnio DI ateitį](https://www.microsoft.com/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/?WT.mc_id=academic-105485-koreyst)

[![Raudonųjų komandų darbo gairės ir ištekliai](../../../translated_images/lt/13-AI-red-team.642ed54689d7e8a4.webp?WT.mc_id=academic-105485-koreyst)]()

Toliau pateikiamos pagrindinės įžvalgos, padėjusios suformuoti „Microsoft“ DI raudonosios komandos programą.

1. **Plati AI raudonosios komandos testavimo aprėptis:**
   AI raudonosios komandos testavimas dabar apima ir saugumą, ir atsakingo DI (RAI) rezultatus. Tradiciškai raudonosios komandos testavimas buvo sutelktas į saugumo aspektus, modelį laikant vektoriumi (pvz., siekiant pavogti patį modelį). Tačiau AI sistemos kelia naujų saugumo pažeidžiamumų (pvz., prompt injection, duomenų užnuodijimas), todėl jiems reikia skirti ypatingą dėmesį. Be saugumo, AI raudonosios komandos testavimas taip pat tikrina sąžiningumo problemas (pvz., stereotipus) ir žalingą turinį (pvz., smurto šlovinimą). Anksti nustačius šias problemas galima teikti pirmenybę investicijoms į apsaugos priemones.
2. **Kenkėjiškos ir nekenksmingos nesėkmės:**
   AI raudonosios komandos testavimas nagrinėja nesėkmes tiek kenkėjišku, tiek nekenksmingu požiūriu. Pavyzdžiui, testuodami naująjį „Bing“, aiškinamės ne tik tai, kaip kenkėjiški priešininkai gali pakenkti sistemai, bet ir kaip įprasti naudotojai gali susidurti su problemišku ar žalingu turiniu. Kitaip nei tradicinis saugumo raudonosios komandos testavimas, daugiausia dėmesio skiriantis kenkėjiškiems veikėjams, AI raudonosios komandos testavimas atsižvelgia į įvairesnes asmenų grupes ir galimas nesėkmes.
3. **Dinamiška AI sistemų prigimtis:**
   AI programos nuolat kinta. Didžiųjų kalbos modelių programų kūrėjai prisitaiko prie besikeičiančių reikalavimų. Nuolatinis raudonosios komandos testavimas padeda išlikti budriems ir prisitaikyti prie kintančių rizikų.

AI raudonosios komandos testavimas neapima visko ir turėtų būti laikomas papildoma priemone greta kitų kontrolės priemonių, pavyzdžiui, [prieigos valdymo pagal vaidmenis (RBAC)](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/role-based-access-control?WT.mc_id=academic-105485-koreyst) ir visapusiškų duomenų valdymo sprendimų. Juo siekiama papildyti saugumo strategiją, orientuotą į saugių ir atsakingų AI sprendimų naudojimą, atsižvelgiant į privatumą ir saugumą bei siekiant sumažinti šališkumą, žalingą turinį ir klaidingą informaciją, galinčius pakirsti naudotojų pasitikėjimą.

Pateikiame papildomos literatūros sąrašą, kuris padės geriau suprasti, kaip raudonosios komandos testavimas gali padėti nustatyti ir sumažinti AI sistemų rizikas:

- [Didžiųjų kalbos modelių raudonosios komandos testavimo planavimas (LLMs) ir jų taikymas](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/red-teaming?WT.mc_id=academic-105485-koreyst)
- [Kas yra „OpenAI“ raudonosios komandos tinklas?](https://openai.com/blog/red-teaming-network?WT.mc_id=academic-105485-koreyst)
- [AI raudonosios komandos testavimas – svarbi saugesnių ir atsakingesnių AI sprendimų kūrimo praktika](https://rodtrent.substack.com/p/ai-red-teaming?WT.mc_id=academic-105485-koreyst)
- MITRE [ATLAS (Dirbtinio intelekto sistemoms kylančių priešiškų grėsmių aplinka)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), žinių bazė, kurioje aprašomi priešininkų taikomi metodai ir būdai vykdant realias atakas prieš AI sistemas.

## Žinių patikrinimas

Koks galėtų būti geras būdas užtikrinti duomenų vientisumą ir užkirsti kelią netinkamam jų naudojimui?

1. Taikyti griežtą vaidmenimis pagrįstą duomenų prieigos ir valdymo kontrolę
1. Įdiegti duomenų žymėjimą ir jį audituoti, kad būtų išvengta neteisingo duomenų pateikimo ar netinkamo jų naudojimo
1. Užtikrinti, kad jūsų AI infrastruktūra palaikytų turinio filtravimą

A:1, Visos trys rekomendacijos yra puikios, tačiau tinkamų duomenų prieigos teisių priskyrimas naudotojams labai padės išvengti LLM naudojamų duomenų manipuliavimo ir iškraipymo.

## 🚀 Iššūkis

Sužinokite daugiau apie tai, kaip galite [valdyti ir apsaugoti jautrią informaciją](https://learn.microsoft.com/training/paths/purview-protect-govern-ai/?WT.mc_id=academic-105485-koreyst) AI amžiuje.

## Puikiai padirbėta! Tęskite mokymąsi

Baigę šią pamoką, peržiūrėkite mūsų [generatyvinio DI mokymosi medžiagos rinkinį](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite savo generatyvinio DI žinias!

Pereikite prie 14-osios pamokos, kurioje apžvelgsime [generatyvinio DI programų gyvavimo ciklą](../14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->