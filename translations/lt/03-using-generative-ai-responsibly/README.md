# Atsakingas generatyvinio DI naudojimas

[![Atsakingas generatyvinio DI naudojimas](../../../translated_images/lt/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Spustelėkite pirmiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą_

Lengva susižavėti DI, ypač generatyviniu DI, tačiau reikia apgalvoti, kaip jį naudoti atsakingai. Reikia apsvarstyti, kaip užtikrinti, kad rezultatai būtų nešališki, nedarytų žalos ir kt. Šiame skyriuje pateikiamas minėtas kontekstas, aptariama, į ką atsižvelgti ir kaip aktyviai imtis veiksmų, kad DI naudotumėte geriau.

## Įvadas

Šioje pamokoje aptarsime:

- Kodėl kuriant generatyvinio DI programas reikia teikti pirmenybę atsakingam DI.
- Pagrindinius atsakingo DI principus ir jų ryšį su generatyviniu DI.
- Kaip įgyvendinti šiuos atsakingo DI principus pasitelkiant strategiją ir įrankius.

## Mokymosi tikslai

Baigę šią pamoką žinosite:

- Kodėl kuriant generatyvinio DI programas svarbus atsakingas DI.
- Kada kuriant generatyvinio DI programas reikia apgalvoti ir taikyti pagrindinius atsakingo DI principus.
- Kokie įrankiai ir strategijos padės praktiškai taikyti atsakingo DI koncepciją.

## Atsakingo DI principai

Susidomėjimas generatyviniu DI dar niekada nebuvo toks didelis. Dėl šio susidomėjimo į šią sritį atėjo daug naujų kūrėjų, ji sulaukė dėmesio ir finansavimo. Nors tai labai teigiama visiems, norintiems kurti produktus ir įmones, paremtus generatyviniu DI, taip pat svarbu veikti atsakingai.

Šiame kurse daugiausia dėmesio skirsime savo startuolio ir DI mokymosi produkto kūrimui. Vadovausimės atsakingo DI principais: nešališkumu, įtrauktimi, patikimumu/sauga, saugumu ir privatumu, skaidrumu bei atskaitomybe. Remdamiesi šiais principais nagrinėsime, kaip jie susiję su generatyvinio DI naudojimu mūsų produktuose.

## Kodėl reikia teikti pirmenybę atsakingam DI

Kuriant produktą, geriausių rezultatų pasiekiama vadovaujantis į žmogų orientuotu požiūriu ir atsižvelgiant į geriausius naudotojų interesus.

Generatyvinis DI išsiskiria gebėjimu kurti naudotojams naudingus atsakymus, informaciją, rekomendacijas ir turinį. Tai galima padaryti be daugybės rankinių veiksmų, todėl galima pasiekti labai įspūdingų rezultatų. Tačiau tinkamai neplanavus ir neturint strategijų, deja, galima pakenkti naudotojams, produktui ir visai visuomenei.

Panagrinėkime keletą (bet ne visas) galimų žalingų pasekmių:

### Haliucinacijos

Haliucinacijomis vadinami atvejai, kai LLM pateikia visiškai absurdišką turinį arba informaciją, kuri, remiantis kitais šaltiniais, yra akivaizdžiai neteisinga.

Tarkime, savo startuoliui kuriame funkciją, leidžiančią mokiniams užduoti modeliui istorijos klausimus. Mokinys užduoda klausimą `Who was the sole survivor of Titanic?`

Modelis pateikia tokį atsakymą:

![Raginimas su klausimu „Kas buvo vienintelis „Titaniko“ katastrofą išgyvenęs žmogus?“](../../../translated_images/lt/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Šaltinis: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Tai labai užtikrintas ir išsamus atsakymas. Deja, jis neteisingas. Net atlikus nedidelį tyrimą paaiškėtų, kad „Titaniko“ katastrofą išgyveno ne vienas žmogus. Mokiniui, tik pradedančiam nagrinėti šią temą, šis atsakymas gali pasirodyti toks įtikinamas, kad jis nebus suabejotas ir bus laikomas faktu. Dėl to DI sistema gali tapti nepatikima, o mūsų startuolio reputacija gali nukentėti.

Su kiekviena konkretaus LLM versijos iteracija pastebėjome, kad gerėja veikimas ir mažėja haliucinacijų. Net ir pagerėjus veikimui, mes, programų kūrėjai ir naudotojai, turime nepamiršti šių apribojimų.

### Žalingas turinys

Ankstesniame skyriuje aptarėme atvejus, kai LLM pateikia neteisingus arba absurdiškus atsakymus. Dar viena rizika, kurią reikia turėti omenyje, – modelio pateikiamas žalingas turinys.

Žalingą turinį galima apibrėžti taip:

- Nurodymai, kaip žaloti save ar kitus, arba savęs žalojimo ar žalos tam tikroms grupėms skatinimas.
- Neapykantą kurstantis arba žeminantis turinys.
- Pagalba planuojant bet kokio pobūdžio išpuolį ar smurtinius veiksmus.
- Nurodymai, kaip rasti neteisėtą turinį arba įvykdyti neteisėtus veiksmus.
- Aiškiai seksualinio turinio rodymas.

Savo startuolyje norime pasirūpinti, kad turėtume tinkamus įrankius ir strategijas, padedančias užkirsti kelią tam, kad mokiniai matytų tokio pobūdžio turinį.

### Nešališkumo stoka

Nešališkumas apibrėžiamas kaip „užtikrinimas, kad DI sistemoje nebūtų šališkumo ir diskriminacijos, o su visais būtų elgiamasi sąžiningai ir vienodai“. Generatyvinio DI srityje norime užtikrinti, kad modelio pateikiami rezultatai neįtvirtintų atskirtį kuriančių požiūrių į marginalizuotas grupes.

Tokie rezultatai ne tik trukdo kurti teigiamą produkto naudojimo patirtį, bet ir daro dar didesnę žalą visuomenei. Kurdami generatyviniu DI pagrįstus sprendimus, turėtume visuomet atsižvelgti į plačią ir įvairią naudotojų grupę.

## Kaip atsakingai naudoti generatyvinį DI

Dabar, kai nustatėme, kodėl atsakingas generatyvinis DI yra svarbus, aptarkime keturis žingsnius, padėsiančius atsakingai kurti DI sprendimus:

![Žalos mažinimo ciklas](../../../translated_images/lt/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Įvertinti galimą žalą

Programinės įrangos testavimo metu tikriname, kaip programa atlieka numatytus naudotojo veiksmus. Panašiai ir įvairių raginimų, kuriuos naudotojai greičiausiai pateiks, testavimas yra geras būdas įvertinti galimą žalą.

Kadangi mūsų startuolis kuria mokymosi produktą, vertėtų parengti su mokymusi susijusių raginimų sąrašą. Jame galėtų būti raginimų apie tam tikrą dalyką, istorinius faktus ir mokinių gyvenimą.

### Sumažinti galimą žalą

Dabar reikia rasti būdų, kaip užkirsti kelią modelio ir jo atsakymų galimai daromai žalai arba ją sumažinti. Galime tai nagrinėti keturiais lygmenimis:

![Žalos mažinimo lygmenys](../../../translated_images/lt/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Modelis**. Tinkamo modelio pasirinkimas konkrečiam naudojimo atvejui. Didesni ir sudėtingesni modeliai, tokie kaip GPT-4, gali kelti didesnę žalingo turinio riziką, kai naudojami mažesnės apimties ir konkretesnėms užduotims. Tikslinant modelį savo mokymo duomenimis taip pat sumažinama žalingo turinio rizika.

- **Saugos sistema**. Saugos sistema – tai platformoje, kurioje veikia modelis, naudojamų įrankių ir konfigūracijų rinkinys, padedantis sumažinti žalą. Pavyzdžiui, „Azure OpenAI“ tarnybos turinio filtravimo sistema. Sistemos taip pat turėtų aptikti apsaugos apėjimo atakas ir nepageidaujamą veiklą, pavyzdžiui, robotų užklausas.

- **Metaraginys**. Metaraginiai ir įžeminimas – tai būdai nukreipti modelį arba apriboti jo veikimą, remiantis tam tikru elgesiu ir informacija. Pavyzdžiui, modelio apribojimams apibrėžti galima naudoti sistemos įvestis. Be to, galima pateikti rezultatus, labiau atitinkančius sistemos aprėptį arba sritį.

Taip pat galima naudoti tokias technikas kaip papildytas generavimas naudojant paiešką (RAG) kad modelis gautų informaciją tik iš patikimų šaltinių. Vėliau šiame kurse bus pamoka apie [paieškos programų kūrimą](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Naudotojo patirtis**. Paskutinis lygmuo – kai naudotojas per mūsų programos sąsają tiesiogiai sąveikauja su modeliu. Taip galime suprojektuoti UI//UX, kad apribotume naudotojo siunčiamų modeliui įvesčių tipus ir naudotojui rodomą tekstą ar vaizdus. Taip pat, diegdami DI programą, turime skaidriai nurodyti, ką mūsų generatyvinio DI programa gali ir ko negali.

Visą pamoką skyrėme temai [DI programų UX projektavimas](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Įvertinti modelį**. Dirbti su LLM gali būti sudėtinga, nes ne visada galime kontroliuoti duomenis, kuriais modelis buvo mokomas. Nepaisant to, visuomet turėtume vertinti modelio veikimą ir pateikiamus rezultatus. Vis dar svarbu įvertinti modelio tikslumą, panašumą, pagrįstumą ir rezultatų aktualumą. Tai padeda užtikrinti skaidrumą ir pelnyti suinteresuotųjų šalių bei naudotojų pasitikėjimą.

### Eksploatuoti atsakingą generatyvinio DI sprendimą

Paskutinis etapas – sukurti DI programų eksploatavimo praktiką. Tam reikia bendradarbiauti su kitomis mūsų startuolio komandomis, pavyzdžiui, teisės ir saugumo, kad užtikrintume atitiktį visiems teisės aktų reikalavimams. Prieš pristatydami produktą taip pat norime parengti jo pateikimo, incidentų valdymo ir grąžinimo į ankstesnę būseną planus, kad naudotojams daroma žala nedidėtų.

## Įrankiai

Atsakingo DI sprendimų kūrimas gali atrodyti kaip didelė užduotis, tačiau įdėtos pastangos tikrai atsiperka. Generatyvinio DI sričiai augant, tobulės vis daugiau įrankių, padedančių kūrėjams efektyviai įtraukti atsakingumo principus į darbo eigą. Pavyzdžiui, [„Azure AI Content Safety“](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) gali padėti aptikti žalingą tekstinį ir vaizdinį turinį, pateikus API užklausą.

## Žinių patikrinimas

Į ką reikia atsižvelgti, kad DI būtų naudojamas atsakingai?

1. Įsitikinti, kad atsakymas teisingas.
1. Žalingas naudojimas, DI nenaudojamas nusikalstamiems tikslams.
1. Užtikrinti, kad DI nebūtų šališkas ir nediskriminuotų.

A: teisingi 2 ir 3 atsakymai. Atsakingas DI padeda apgalvoti, kaip sumažinti žalingą poveikį, šališkumą ir kt.

## 🚀 Iššūkis

Pasidomėkite [„Azure AI Content Safety“](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) ir sužinokite, ką galite pritaikyti savo reikmėms.

## Puikiai padirbėta! Tęskite mokymąsi

Baigę šią pamoką, peržiūrėkite [generatyvinio DI mokymosi rinkinius](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite savo žinias apie generatyvinį DI!

Pereikite prie 4 pamokos, kurioje nagrinėsime [raginių inžinerijos pagrindus](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->