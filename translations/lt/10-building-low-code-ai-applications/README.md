# Žemo kodo DI programų kūrimas

[![Žemo kodo DI programų kūrimas](../../../translated_images/lt/10-lesson-banner.a01ac8fe3fd86310.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/1vzq3Nd8GBA?si=h6LHWJXdmqf6mhDg)

> _(Spustelėkite aukščiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

## Įvadas

Dabar, kai jau išmokome kurti vaizdus generuojančias programas, pakalbėkime apie žemą kodą. Generatyvinį DI galima naudoti įvairiose srityse, įskaitant žemo kodo sprendimus, bet kas yra žemas kodas ir kaip galime jį papildyti DI?

Programų ir sprendimų kūrimas tapo lengvesnis tiek tradiciniams kūrėjams, tiek jų nekuriantiems žmonėms, nes naudojamos žemo kodo kūrimo platformos. Žemo kodo kūrimo platformos leidžia kurti programas ir sprendimus naudojant mažai kodo arba visai jo nerašant. Tam suteikiama vaizdinė kūrimo aplinka, kurioje galima vilkti ir mesti komponentus, kad būtų kuriamos programos ir sprendimai. Taip galima kurti programas ir sprendimus greičiau ir naudojant mažiau išteklių. Šioje pamokoje išsamiai aptarsime, kaip naudoti žemą kodą ir kaip patobulinti žemo kodo kūrimą naudojant DI ir Power Platform.

Power Platform suteikia organizacijoms galimybę įgalinti savo komandas kurti sprendimus intuityvioje žemo kodo arba jokio kodo nereikalaujančioje aplinkoje. Ši aplinka padeda supaprastinti sprendimų kūrimo procesą. Naudojant Power Platform, sprendimus galima sukurti per dienas ar savaites, o ne mėnesius ar metus. Power Platform sudaro penki pagrindiniai produktai: Power Apps, Power Automate, Power BI, Power Pages ir Copilot Studio.

Šioje pamokoje aptariama:

- Generatyvinio DI Power Platform įvadas
- Įvadas į Copilot ir kaip juo naudotis
- Generatyvinio DI naudojimas programoms ir srautams Power Platform kurti
- Power Platform DI modelių supratimas naudojant AI Builder
- Pažangiųjų agentų kūrimas naudojant Microsoft Copilot Studio

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Suprasti, kaip Copilot veikia Power Platform.

- Sukurti mokinių užduočių stebėjimo programą mūsų švietimo startuoliui.

- Sukurti sąskaitų faktūrų apdorojimo srautą, kuris naudoja DI informacijai iš sąskaitų faktūrų išgauti.

- Taikyti geriausią praktiką naudojant DI modelį „Kurti tekstą naudojant GPT“.

- Suprasti, kas yra Microsoft Copilot Studio ir kaip ja kurti pažangiuosius agentus.

Šioje pamokoje naudosite šiuos įrankius ir technologijas:

- **Power Apps**, mokinių užduočių stebėjimo programai kurti; ši platforma suteikia žemo kodo kūrimo aplinką programoms, skirtoms duomenims stebėti, tvarkyti ir su jais sąveikauti, kurti.

- **Dataverse**, mokinių užduočių stebėjimo programos duomenims saugoti; Dataverse suteiks žemo kodo duomenų platformą programos duomenims saugoti.

- **Power Automate**, sąskaitų faktūrų apdorojimo srautui kurti; ši žemo kodo kūrimo aplinka leis kurti darbo eigas sąskaitų faktūrų apdorojimo procesui automatizuoti.

- **AI Builder**, sąskaitų faktūrų apdorojimo DI modeliui; naudosite iš anksto sukurtus DI modelius mūsų startuolio sąskaitoms faktūroms apdoroti.

## Generatyvinis DI Power Platform

Žemo kodo kūrimo ir programų tobulinimas naudojant generatyvinį DI yra viena iš svarbiausių Power Platform sričių. Siekiama suteikti visiems galimybę kurti DI pagrįstas programas, svetaines, ataskaitų sritis ir automatizuoti procesus naudojant DI, _nereikalaujant jokių duomenų mokslo žinių_. Šis tikslas pasiekiamas integruojant generatyvinį DI į Power Platform žemo kodo kūrimo aplinką per Copilot ir AI Builder.

### Kaip tai veikia?

Copilot yra DI asistentas, leidžiantis kurti Power Platform sprendimus aprašant savo poreikius natūralia kalba ir pateikiant juos keliais pokalbio veiksmais. Pavyzdžiui, galite paprašyti DI asistento nurodyti, kokius laukus naudos jūsų programa, ir jis sukurs tiek programą, tiek jos duomenų modelį. Taip pat galite aprašyti, kaip nustatyti srautą Power Automate.

Copilot funkcijas taip pat galite naudoti savo programos ekranuose, kad naudotojai galėtų gauti įžvalgų bendraudami pokalbio forma.

AI Builder yra Power Platform siūloma žemo kodo DI galimybė, leidžianti naudoti DI modelius procesams automatizuoti ir rezultatams prognozuoti. Naudodami AI Builder galite įtraukti DI į programas ir srautus, kurie jungiasi prie jūsų duomenų Dataverse arba įvairiuose debesies duomenų šaltiniuose, pavyzdžiui, SharePoint, OneDrive ar Azure.

Copilot pasiekiama visuose Power Platform produktuose: Power Apps, Power Automate, Power BI, Power Pages ir Copilot Studio (anksčiau vadintoje Power Virtual Agents). AI Builder pasiekiama Power Apps ir Power Automate. Šioje pamokoje daugiausia dėmesio skirsime tam, kaip naudoti Copilot ir AI Builder Power Apps ir Power Automate, kad sukurtume sprendimą savo švietimo startuoliui.

### Copilot Power Apps

Power Platform dalis Power Apps suteikia žemo kodo kūrimo aplinką programoms, skirtoms duomenims stebėti, tvarkyti ir su jais sąveikauti, kurti. Tai programų kūrimo paslaugų rinkinys su plečiama duomenų platforma ir galimybe prisijungti prie debesies paslaugų bei vietinių duomenų. Power Apps leidžia kurti programas, veikiančias naršyklėse, planšetiniuose kompiuteriuose ir telefonuose, ir bendrinti jas su bendradarbiais. Power Apps supaprastina programų kūrimą naudodama paprastą sąsają, todėl pritaikytas programas gali kurti kiekvienas verslo naudotojas ar profesionalus kūrėjas. Programų kūrimo patirtį taip pat pagerina generatyvinis DI per Copilot.

Power Apps Copilot DI asistento funkcija leidžia aprašyti, kokios programos jums reikia ir kokią informaciją ji turėtų stebėti, rinkti ar rodyti. Tada Copilot pagal jūsų aprašą sukuria interaktyvią „Canvas“ programą. Vėliau galite ją pritaikyti savo poreikiams. DI Copilot taip pat sugeneruoja ir pasiūlo Dataverse lentelę su laukais, reikalingais norimiems stebėti duomenims saugoti, ir pavyzdiniais duomenimis. Vėliau šioje pamokoje aptarsime, kas yra Dataverse ir kaip ją naudoti Power Apps. Tada galite pritaikyti lentelę savo poreikiams, bendraudami su DI Copilot asistentu. Ši funkcija lengvai pasiekiama Power Apps pagrindiniame ekrane.

### Copilot Power Automate

Power Platform dalis Power Automate leidžia naudotojams kurti automatizuotas darbo eigas tarp programų ir paslaugų. Ji padeda automatizuoti pasikartojančius verslo procesus, pavyzdžiui, komunikaciją, duomenų rinkimą ir sprendimų tvirtinimą. Paprasta sąsaja leidžia automatizuoti užduotis bet kokio techninio pasirengimo naudotojams (nuo pradedančiųjų iki patyrusių kūrėjų) . Darbo eigų kūrimo patirtį taip pat pagerina generatyvinis DI per Copilot.

Power Automate Copilot DI asistento funkcija leidžia aprašyti, kokio srauto jums reikia ir kokius veiksmus jis turi atlikti. Tada Copilot pagal jūsų aprašą sukuria srautą. Vėliau galite jį pritaikyti savo poreikiams. DI Copilot taip pat sugeneruoja ir pasiūlo veiksmus, reikalingus norimai užduočiai automatizuoti. Vėliau šioje pamokoje aptarsime, kas yra srautai ir kaip juos naudoti Power Automate. Tada galite pritaikyti veiksmus savo poreikiams, bendraudami su DI Copilot asistentu. Ši funkcija lengvai pasiekiama Power Automate pagrindiniame ekrane.

## Pažangiųjų agentų kūrimas naudojant Microsoft Copilot Studio

[Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio?WT.mc_id=academic-105485-koreyst) (anksčiau vadinta Power Virtual Agents) yra žemo kodo Power Platform komponentas, skirtas kurti **DI agentus** — pokalbio formos Copilot asistentus, galinčius atsakyti į klausimus, atlikti veiksmus ir automatizuoti užduotis už jūsų naudotojus. Kaip ir visoje Power Platform, šie agentai kuriami vaizdinėje aplinkoje, kurioje pirmiausia naudojama natūrali kalba: aprašote, ką agentas turėtų daryti, o Copilot Studio padeda parengti jo instrukcijas, žinias ir veiksmus.

Mūsų švietimo startuoliui galėtumėte sukurti agentą, kuris atsakytų į mokinių klausimus apie kursus, patikrintų užduočių terminus ir net išsiųstų el. laišką dėstytojui — visa tai nerašant kodo.

Štai kelios naujausios funkcijos, dėl kurių Copilot Studio yra tokia galinga:

- **Generatyviniai atsakymai iš jūsų žinių šaltinių**. Užuot patys kūrę kiekvieną pokalbį, galite prijungti **žinių šaltinius** — viešąsias svetaines, SharePoint, OneDrive, Dataverse, įkeltus failus arba įmonės duomenis per jungtis — ir agentas pagal juos pateiks pagrįstus atsakymus.

- **Generatyvinis veiksmų koordinavimas**. Užuot rėmęsis griežtai apibrėžtomis frazėmis, agentas naudoja DI užklausai suprasti ir dinamiškai nusprendžia, kokias žinias, temas ir veiksmus sujungti jai įvykdyti, įskaitant kelių veiksmų atlikimą paeiliui.

- **Veiksmai ir jungtys**. Agentai gali ne tik kalbėtis, bet ir *atlikti* veiksmus. Agentams galite suteikti veiksmų, pagrįstų daugiau nei 1 500 iš anksto sukurtų Power Platform jungčių, Power Automate srautais, pasirinktinėmis REST API, raginimais arba **Model Context Protocol (MCP)** serveriais.

- **Autonominiai agentai**. Agentai neapsiriboja atsakymais pokalbio lange. Galite kurti **autonominius agentus** kurie suaktyvinami įvykus tam tikriems įvykiams, pavyzdžiui, gavus naują el. laišką, Dataverse sukūrus naują įrašą arba įkėlus failą, o tada veikia fone, kad atliktų užduotį.

- **Kelių agentų veiksmų koordinavimas**. Agentai gali iškviesti kitus agentus. Copilot Studio agentas gali perduoti užduotį kitiems agentams arba būti jais papildytas, įskaitant Microsoft 365 Copilot paskelbtus agentus ir Microsoft Foundry sukurtus agentus.

- **Modelio pasirinkimas**. Be integruotų modelių, galite naudoti modelius iš Microsoft Foundry modelių katalogo ir pritaikyti, kaip jūsų agentas samprotauja bei atsako.

- **Skelbimas bet kuriame kanale**. Sukurtą agentą galima paskelbti keliuose kanaluose — Microsoft Teams, Microsoft 365 Copilot, svetainėje, pasirinktinėje programoje ir kitur. Saugumas, autentifikavimas ir analizė tvarkomi Power Platform administravimo aplinkoje.

Pirmąjį agentą galite pradėti kurti svetainėje [copilotstudio.microsoft.com](https://copilotstudio.microsoft.com?WT.mc_id=academic-105485-koreyst) o daugiau sužinoti galite [Microsoft Copilot Studio dokumentacijoje](https://learn.microsoft.com/microsoft-copilot-studio/?WT.mc_id=academic-105485-koreyst).

## Užduotis: naudojant Copilot valdyti mūsų startuolio mokinių užduotis ir sąskaitas faktūras

Mūsų startuolis studentams siūlo internetinius kursus. Startuolis sparčiai išaugo ir dabar jam darosi sunku patenkinti kursų paklausą. Startuolis pasamdė jus Power Platform kūrėju, kad padėtumėte sukurti žemo kodo sprendimą mokinių užduotims ir sąskaitoms faktūroms valdyti. Sprendimas turėtų padėti programoje stebėti ir tvarkyti mokinių užduotis bei automatizuoti sąskaitų faktūrų apdorojimą darbo eiga. Jūsų paprašyta sprendimą kurti naudojant generatyvinį DI.

Pradėdami naudoti Copilot galite pasinaudoti [Power Platform Copilot raginimų biblioteka](https://github.com/pnp/powerplatform-prompts?WT.mc_id=academic-109639-somelezediko) ir joje esančiais raginimais. Šioje bibliotekoje pateikiamas raginimų, kuriuos galite naudoti programoms ir srautams su Copilot kurti, sąrašas. Bibliotekoje esančius raginimus taip pat galite naudoti kaip pavyzdį, kaip aprašyti Copilot savo poreikius.

### Sukurkite mūsų startuoliui mokinių užduočių stebėjimo programą

Mūsų startuolio pedagogams sunku sekti mokinių užduotis. Jie užduotims sekti naudojo skaičiuoklę, tačiau padaugėjus mokinių ją tapo sunku tvarkyti. Jie paprašė jūsų sukurti programą, kuri padėtų stebėti ir tvarkyti mokinių užduotis. Programa turėtų leisti įtraukti naujas užduotis, jas peržiūrėti, atnaujinti ir ištrinti. Be to, pedagogai ir mokiniai turėtų galėti peržiūrėti įvertintas ir dar neįvertintas užduotis.

Programą kursite naudodami Copilot Power Apps ir atlikdami toliau nurodytus veiksmus:

1. Eikite į [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) pagrindinį ekraną.

1. Pagrindinio ekrano teksto lauke aprašykite norimą sukurti programą. Pavyzdžiui, **_Noriu sukurti programą mokinių užduotims stebėti ir tvarkyti_**. Spustelėkite mygtuką **Siųsti** ir nusiųskite raginimą DI Copilot.

![Aprašykite norimą sukurti programą](../../../translated_images/lt/copilot-chat-prompt-powerapps.84250f341d060830.webp?WT.mc_id=academic-105485-koreyst)

1. DI Copilot pasiūlys Dataverse lentelę su laukais, reikalingais norimiems stebėti duomenims saugoti, ir pavyzdiniais duomenimis. Tada galite pritaikyti lentelę savo poreikiams, bendraudami su DI Copilot asistentu.

   > **Svarbu**: Dataverse yra pagrindinė Power Platform duomenų platforma. Tai žemo kodo duomenų platforma programų duomenims saugoti. Tai visiškai valdoma paslauga, kuri saugiai saugo duomenis Microsoft Cloud ir yra parengiama jūsų Power Platform aplinkoje. Joje įdiegtos duomenų valdymo galimybės, pavyzdžiui, duomenų klasifikavimas, duomenų kilmės sekimas, išsami prieigos kontrolė ir kt. Daugiau apie Dataverse galite sužinoti [čia](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

   ![Siūlomi naujos lentelės laukai](../../../translated_images/lt/copilot-dataverse-table-powerapps.f4cc07b5d5f9327b.webp?WT.mc_id=academic-105485-koreyst)

1. Pedagogai nori siųsti el. laiškus mokiniams, kurie pateikė užduotis, kad informuotų juos apie užduočių atlikimo eigą. Naudodami Copilot galite į lentelę įtraukti naują lauką mokinio el. pašto adresui saugoti. Pavyzdžiui, galite naudoti šį raginimą, kad į lentelę įtrauktumėte naują lauką: **_Noriu įtraukti stulpelį mokinio el. pašto adresui saugoti_**. Spustelėkite mygtuką **Siųsti** ir nusiųskite raginimą DI Copilot.

![Naujo lauko įtraukimas](../../../translated_images/lt/copilot-new-column.35e15ff21acaf274.webp?WT.mc_id=academic-105485-koreyst)

1. DI Copilot sugeneruos naują lauką, kurį galėsite pritaikyti savo poreikiams.

1. Sukūrę lentelę spustelėkite **Kurti programą** mygtuką ir sukurkite programą.

1. DI Copilot pagal jūsų aprašą sukurs interaktyvią „Canvas“ programą. Vėliau galėsite ją pritaikyti savo poreikiams.

1. Kad pedagogai galėtų siųsti mokiniams el. laiškus, naudodami Copilot galite į programą įtraukti naują ekraną. Pavyzdžiui, galite naudoti šį raginimą, kad įtrauktumėte į programą naują ekraną: **_Noriu įtraukti ekraną, skirtą el. laiškams mokiniams siųsti_**. Spustelėkite mygtuką **Siųsti** ir nusiųskite raginimą DI Copilot.

![Naujo ekrano įtraukimas naudojant raginimą](../../../translated_images/lt/copilot-new-screen.2e0bef7132a17392.webp?WT.mc_id=academic-105485-koreyst)

1. DI Copilot sugeneruos naują ekraną, kurį galėsite pritaikyti savo poreikiams.

1. Kai baigsite naudotis programa, spustelėkite **Išsaugoti** mygtuką, kad išsaugotumėte programą.

1. Norėdami bendrinti programą su pedagogais, spustelėkite **Bendrinti** mygtuką, tada dar kartą spustelėkite **Bendrinti** mygtuką. Tada galėsite bendrinti programą su pedagogais įvesdami jų el. pašto adresus.

> **Namų darbas**: Ką tik sukurta programa yra gera pradžia, tačiau ją galima patobulinti. Naudodami el. pašto funkciją pedagogai gali siųsti el. laiškus mokiniams tik rankiniu būdu, įvesdami jų el. pašto adresus. Ar galite pasitelkti „Copilot“ automatizavimui sukurti, kad pedagogai galėtų automatiškai siųsti el. laiškus mokiniams, kai šie pateikia užduotis? Užuomina: naudojant tinkamą raginimą galima pasitelkti „Copilot“ sistemoje „Power Automate“ šiam sprendimui sukurti.

### Sukurkite mūsų startuoliui sąskaitų faktūrų informacijos lentelę

Mūsų startuolio finansų komandai sunku sekti sąskaitas faktūras. Komanda naudojo skaičiuoklę sąskaitoms faktūroms sekti, tačiau didėjant jų skaičiui ją tapo sunku tvarkyti. Jūsų paprašėte sukurti lentelę, kurioje būtų galima saugoti, sekti ir tvarkyti gautų sąskaitų faktūrų informaciją. Lentelė turėtų būti naudojama kuriant automatizavimą, kuris ištrauktų visą sąskaitų faktūrų informaciją ir išsaugotų ją lentelėje. Be to, lentelė turėtų leisti finansų komandai peržiūrėti apmokėtas ir neapmokėtas sąskaitas faktūras.

„Power Platform“ pagrindą sudaro duomenų platforma „Dataverse“, kurioje galite saugoti programų ir sprendimų duomenis. „Dataverse“ yra mažai kodo reikalaujanti duomenų platforma programų duomenims saugoti. Tai visiškai valdoma paslauga, kuri saugiai saugo duomenis „Microsoft“ debesyje ir yra parengiama jūsų „Power Platform“ aplinkoje. Joje įdiegtos duomenų valdymo galimybės, tokios kaip duomenų klasifikavimas, duomenų kilmės stebėjimas, išsami prieigos kontrolė ir kt. Daugiau sužinoti galite [apie „Dataverse“ čia](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

Kodėl mūsų startuoliui reikėtų naudoti „Dataverse“? Standartinės ir tinkintos „Dataverse“ lentelės suteikia saugią debesijos saugyklą jūsų duomenims. Lentelėse galima saugoti įvairių tipų duomenis – panašiai kaip vienoje „Excel“ darbaknygėje naudojant kelis darbalapius. Lentelėse galite saugoti duomenis, susijusius su jūsų organizacijos ar verslo poreikiais. Naudodamas „Dataverse“, mūsų startuolis gaus šios naudos (bet ja neapsiribos):

- **Lengva tvarkyti**: Ir metaduomenys, ir duomenys saugomi debesyje, todėl nereikia rūpintis jų saugojimo ar tvarkymo ypatumais. Galite sutelkti dėmesį į programų ir sprendimų kūrimą.

- **Saugu**: „Dataverse“ suteikia saugią debesijos saugyklą jūsų duomenims. Galite valdyti, kas turi prieigą prie lentelių duomenų ir kaip gali juos pasiekti, naudodami vaidmenimis pagrįstą saugą.

- **Išsamūs metaduomenys**: Duomenų tipai ir ryšiai naudojami tiesiogiai „Power Apps“.

- **Logika ir tikrinimas**: Verslo logikai įgyvendinti ir duomenų tikslumui užtikrinti galite naudoti verslo taisykles, apskaičiuojamuosius laukus ir tikrinimo taisykles.

Dabar, kai žinote, kas yra „Dataverse“ ir kodėl verta ją naudoti, pažiūrėkime, kaip galite pasitelkti „Copilot“ lentelei „Dataverse“ sukurti, kuri atitiktų mūsų finansų komandos poreikius.

> **Pastaba** : Šią lentelę naudosite kitame skyriuje kurdami automatizavimą, kuris ištrauks visą sąskaitų faktūrų informaciją ir išsaugos ją lentelėje.

Norėdami sukurti lentelę „Dataverse“ naudodami „Copilot“, atlikite toliau nurodytus veiksmus:

1. Eikite į [„Power Apps“](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) pagrindinį ekraną.

2. Kairiojoje naršymo juostoje pasirinkite **Lentelės** ir spustelėkite **Aprašyti naują lentelę**.

![Pasirinkite naują lentelę](../../../translated_images/lt/describe-new-table.0792373eb757281e.webp?WT.mc_id=academic-105485-koreyst)

1. Ekrane **Aprašyti naują lentelę** naudodami teksto lauką aprašykite norimą sukurti lentelę. Pavyzdžiui, **_Noriu sukurti lentelę sąskaitų faktūrų informacijai saugoti_**. Spustelėkite **Siųsti** mygtuką, kad nusiųstumėte raginimą DI „Copilot“.

![Aprašykite lentelę](../../../translated_images/lt/copilot-chat-prompt-dataverse.feb2f81e5872b9d2.webp?WT.mc_id=academic-105485-koreyst)

1. DI „Copilot“ pasiūlys „Dataverse“ lentelę su laukais, reikalingais norimiems sekti duomenims saugoti, ir pateiks pavyzdinių duomenų. Tada galite tinkinti lentelę pagal savo poreikius, atlikdami dialogo veiksmus su DI „Copilot“ asistento funkcija.

![Siūloma „Dataverse“ lentelė](../../../translated_images/lt/copilot-dataverse-table.b3bc936091324d9d.webp?WT.mc_id=academic-105485-koreyst)

1. Finansų komanda nori išsiųsti tiekėjui el. laišką ir informuoti jį apie dabartinę sąskaitos faktūros būseną. Naudodami „Copilot“ galite į lentelę įtraukti naują lauką tiekėjo el. pašto adresui saugoti. Pavyzdžiui, laukui įtraukti galite naudoti šį raginimą: **_Noriu įtraukti stulpelį tiekėjo el. pašto adresui saugoti_**. Spustelėkite **Siųsti** mygtuką, kad nusiųstumėte raginimą DI „Copilot“.

1. DI „Copilot“ sukurs naują lauką, kurį galėsite tinkinti pagal savo poreikius.

1. Baigę kurti lentelę, spustelėkite **Kurti** mygtuką, kad sukurtumėte lentelę.

## DI modeliai „Power Platform“ su „AI Builder“

„AI Builder“ yra mažai kodo reikalaujanti DI galimybė, pasiekiama „Power Platform“ platformoje. Ji leidžia naudoti DI modelius procesams automatizuoti ir rezultatams prognozuoti. Naudodami „AI Builder“ galite įtraukti DI į programas ir srautus, kurie jungiasi prie jūsų duomenų „Dataverse“ arba įvairiuose debesijos duomenų šaltiniuose, pavyzdžiui, „SharePoint“, „OneDrive“ ar „Azure“.

## Iš anksto sukurti DI modeliai ir tinkinti DI modeliai

„AI Builder“ siūlo dviejų tipų DI modelius: iš anksto sukurtus ir tinkintus. Iš anksto sukurti DI modeliai yra parengti naudoti „Microsoft“ išmokyti modeliai, pasiekiami „Power Platform“ platformoje. Jie leidžia įtraukti išmaniųjų funkcijų į programas ir srautus, nekaupiant duomenų ir nekuriant, nemokant bei nepublikuojant savo modelių. Šiuos modelius galite naudoti procesams automatizuoti ir rezultatams prognozuoti.

„Power Platform“ platformoje pasiekiami iš anksto sukurti DI modeliai:

- **Pagrindinių frazių išskyrimas**: Šis modelis iš teksto išskiria pagrindines frazes.
- **Kalbos aptikimas**: Šis modelis aptinka teksto kalbą.
- **Sentimentų analizė**: Šis modelis tekste aptinka teigiamą, neigiamą, neutralų arba mišrų sentimentą.
- **Vizitinių kortelių skaitytuvas**: Šis modelis iš vizitinių kortelių išskiria informaciją.
- **Teksto atpažinimas**: Šis modelis iš vaizdų išskiria tekstą.
- **Objektų aptikimas**: Šis modelis aptinka ir iš vaizdų išskiria objektus.
- **Dokumentų apdorojimas**: Šis modelis iš formų išskiria informaciją.
- **Sąskaitų faktūrų apdorojimas**: Šis modelis iš sąskaitų faktūrų išskiria informaciją.

Naudodami tinkintus DI modelius, galite į „AI Builder“ įtraukti savo modelį, kad jis veiktų kaip bet kuris kitas tinkintas „AI Builder“ modelis ir galėtumėte jį mokyti naudodami savo duomenis. Šiuos modelius galite naudoti procesams automatizuoti ir rezultatams prognozuoti tiek „Power Apps“, tiek „Power Automate“. Naudojant savo modelį taikomi tam tikri apribojimai. Daugiau apie šiuos apribojimus skaitykite [apribojimus](https://learn.microsoft.com/ai-builder/byo-model#limitations?WT.mc_id=academic-105485-koreyst).

![„AI Builder“ modeliai](../../../translated_images/lt/ai-builder-models.8069423b84cfc47f.webp?WT.mc_id=academic-105485-koreyst)

## Užduotis #2 – Sukurkite mūsų startuoliui sąskaitų faktūrų apdorojimo srautą

Finansų komandai sunku apdoroti sąskaitas faktūras. Komanda naudojo skaičiuoklę sąskaitoms faktūroms sekti, tačiau didėjant jų skaičiui ją tapo sunku tvarkyti. Jūsų paprašėte sukurti darbo eigą, kuri padėtų apdoroti sąskaitas faktūras naudojant DI. Darbo eiga turėtų iš sąskaitų faktūrų ištraukti informaciją ir išsaugoti ją „Dataverse“ lentelėje. Be to, darbo eiga turėtų išsiųsti finansų komandai el. laišką su ištraukta informacija.

Dabar, kai žinote, kas yra „AI Builder“ ir kodėl verta jį naudoti, pažiūrėkime, kaip galite panaudoti anksčiau aptartą sąskaitų faktūrų apdorojimo DI modelį „AI Builder“ aplinkoje ir sukurti darbo eigą, kuri padėtų finansų komandai apdoroti sąskaitas faktūras.

Norėdami sukurti darbo eigą, kuri padėtų finansų komandai apdoroti sąskaitas faktūras naudojant „AI Builder“ sąskaitų faktūrų apdorojimo DI modelį, atlikite toliau nurodytus veiksmus:

1. Eikite į [„Power Automate“](https://make.powerautomate.com?WT.mc_id=academic-105485-koreyst) pagrindinį ekraną.

2. Naudodami pagrindiniame ekrane esantį teksto lauką aprašykite norimą sukurti darbo eigą. Pavyzdžiui, **_Apdoroti sąskaitą faktūrą, kai ji gaunama į mano pašto dėžutę_**. Spustelėkite **Siųsti** mygtuką, kad nusiųstumėte raginimą DI „Copilot“.

   ![„Copilot“ sistemoje „Power Automate“](../../../translated_images/lt/copilot-chat-prompt-powerautomate.f377e478cc8412de.webp?WT.mc_id=academic-105485-koreyst)

3. DI „Copilot“ pasiūlys veiksmus, kuriuos reikia atlikti norimai užduočiai automatizuoti. Galite spustelėti **Kitas** mygtuką ir pereiti prie tolesnių veiksmų.

4. Kitame veiksme „Power Automate“ paragins nustatyti srautui reikalingus ryšius. Baigę spustelėkite **Kurti srautą** mygtuką, kad sukurtumėte srautą.

5. DI „Copilot“ sukurs srautą, kurį galėsite tinkinti pagal savo poreikius.

6. Atnaujinkite srauto paleidiklį ir nustatykite **Aplankas** į aplanką, kuriame bus saugomos sąskaitos faktūros. Pavyzdžiui, aplanką galite nustatyti kaip **Gautieji**. Spustelėkite **Rodyti išplėstines parinktis** ir nustatykite parinktį **Tik su priedais** į reikšmę **Taip**. Taip užtikrinsite, kad srautas būtų vykdomas tik gavus el. laišką su priedu nurodytame aplanke.

7. Iš srauto pašalinkite šiuos veiksmus: **HTML į tekstą**, **Sukurti**, **Sukurti 2**, **Sukurti 3** ir **Sukurti 4** nes jų nenaudosite.

8. Pašalinkite veiksmą **Sąlyga** iš srauto, nes jo nenaudosite. Srautas turėtų atrodyti taip, kaip parodyta toliau pateiktoje ekrano kopijoje:

   ![„Power Automate“: veiksmų šalinimas](../../../translated_images/lt/powerautomate-remove-actions.7216392fe684ceba.webp?WT.mc_id=academic-105485-koreyst)

9. Spustelėkite **Įtraukti veiksmą** mygtuką ir ieškokite **„Dataverse“**. Pasirinkite veiksmą **Įtraukti naują eilutę** .

10. Atlikdami veiksmą **Išskirti informaciją iš sąskaitų faktūrų** nustatykite **Sąskaitos faktūros failas** į **Priedo turinys** iš el. laiško. Taip užtikrinsite, kad srautas ištrauktų informaciją iš sąskaitos faktūros priedo.

11. Pasirinkite anksčiau sukurtą **Lentelę** . Pavyzdžiui, galite pasirinkti lentelę **Sąskaitų faktūrų informacija** . Toliau nurodytiems laukams užpildyti pasirinkite ankstesnio veiksmo dinaminį turinį:

    - ID
    - Suma
    - Data
    - Pavadinimas
    - Būsena – nustatykite **Būseną** į reikšmę **Laukiama**.
    - Tiekėjo el. pašto adresas – naudokite **Nuo** dinaminį turinį iš paleidiklio **Kai gaunamas naujas el. laiškas** .

    ![„Power Automate“: eilutės įtraukimas](../../../translated_images/lt/powerautomate-add-row.5edce45e5dd3d51e.webp?WT.mc_id=academic-105485-koreyst)

12. Baigę kurti srautą, spustelėkite **Išsaugoti** mygtuką, kad išsaugotumėte srautą. Tada galite jį išbandyti: nusiųskite el. laišką su sąskaita faktūra į paleidiklyje nurodytą aplanką.

> **Namų darbas**: Ką tik sukurtas srautas yra gera pradžia. Dabar pagalvokite, kaip sukurti automatizavimą, kuris leistų mūsų finansų komandai išsiųsti tiekėjui el. laišką ir informuoti jį apie dabartinę sąskaitos faktūros būseną. Užuomina: srautas turi būti vykdomas pasikeitus sąskaitos faktūros būsenai.

## Naudokite teksto generavimo DI modelį „Power Automate“ aplinkoje

„AI Builder“ modelis „Create Text with GPT“ leidžia generuoti tekstą pagal raginimą ir veikia naudodamas „Microsoft Azure OpenAI Service“. Ši galimybė leidžia į programas ir srautus įtraukti GPT (generatyvinio iš anksto išmokyto transformatoriaus) technologiją ir kurti įvairius automatizuotus srautus bei informatyvias programas.

GPT modeliai intensyviai mokomi naudojant didžiulius duomenų kiekius, todėl, gavę raginimą, jie gali kurti tekstą, labai panašų į žmogaus kalbą. Integravus tokius DI modelius kaip GPT į darbo eigų automatizavimą, galima supaprastinti ir automatizuoti daugybę užduočių.

Pavyzdžiui, galite kurti srautus, kurie automatiškai generuotų tekstą įvairiais atvejais, pavyzdžiui, el. laiškų juodraščius, produktų aprašus ir kt. Modelį taip pat galite naudoti tekstui generuoti įvairioms programoms, pavyzdžiui, pokalbių robotams ir klientų aptarnavimo programoms, kurios padeda klientų aptarnavimo agentams veiksmingai ir efektyviai atsakyti į klientų užklausas.

![Sukurti raginimą](../../../translated_images/lt/create-prompt-gpt.69d429300c2e870a.webp?WT.mc_id=academic-105485-koreyst)

Norėdami sužinoti, kaip naudoti šį DI modelį „Power Automate“ aplinkoje, peržiūrėkite modulį [DI galimybių įtraukimas naudojant „AI Builder“ ir GPT](https://learn.microsoft.com/training/modules/ai-builder-text-generation/?WT.mc_id=academic-109639-somelezediko) .

## Puikiai padirbėta! Tęskite mokymąsi

Baigę šią pamoką, peržiūrėkite mūsų [generatyvinio DI mokymosi rinktinę](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite generatyvinio DI žinias!

Norite tinkinti „Copilot“ ir išnaudoti dar daugiau jo galimybių? Peržiūrėkite [„Awesome Copilot“](https://github.com/github/awesome-copilot?WT.mc_id=academic-105485-koreyst) – bendruomenės parengtą instrukcijų, agentų, įgūdžių ir konfigūracijų rinkinį, padėsiantį kuo geriau išnaudoti „GitHub Copilot“.

Pereikite prie 11 pamokos, kurioje aptarsime, kaip [integruoti generatyvinį DI su funkcijų iškvietimu](../11-integrating-with-function-calling/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->