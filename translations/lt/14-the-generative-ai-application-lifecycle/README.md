[![Integravimas su funkcijų iškvietimu](../../../translated_images/lt/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Generatyvinio DI programos gyvavimo ciklas

Svarbus klausimas visoms DI programoms – DI funkcijų aktualumas. Kadangi DI yra sparčiai besivystanti sritis, norėdami užtikrinti, kad jūsų programa išliktų aktuali, patikima ir patvari, turite ją nuolat stebėti, vertinti ir tobulinti. Čia praverčia generatyvinio DI gyvavimo ciklas.

Generatyvinio DI gyvavimo ciklas – tai sistema, kuri padeda jums pereiti generatyvinio DI programos kūrimo, diegimo ir priežiūros etapus. Ji padeda nustatyti tikslus, įvertinti našumą, nustatyti iššūkius ir įgyvendinti sprendimus. Ji taip pat padeda suderinti programą su jūsų srities ir suinteresuotųjų šalių etikos bei teisės standartais. Laikydamiesi generatyvinio DI gyvavimo ciklo galite užtikrinti, kad programa visada teiktų vertę ir tenkintų naudotojų poreikius.

## Įvadas

Šiame skyriuje:

- Suprasite paradigmos pokytį nuo MLOps prie LLMOps
- LLM gyvavimo ciklas
- Gyvavimo ciklo įrankiai
- Gyvavimo ciklo metrikos ir vertinimas

## Supraskite paradigmos pokytį nuo MLOps prie LLMOps

LLM yra naujas dirbtinio intelekto arsenalo įrankis. Jis neįtikėtinai veiksmingas analizuojant ir generuojant programas, tačiau ši galia turi pasekmių tam, kaip supaprastiname DI ir klasikinio mašininio mokymosi užduotis.

Todėl mums reikia naujos paradigmos, kad galėtume dinamiškai pritaikyti šį įrankį ir nustatyti tinkamas paskatas. Senesnes DI programas galime vadinti „ML programomis“, o naujesnes – „GenAI programomis“ arba tiesiog „DI programomis“, taip atspindėdami tuo metu naudojamas pagrindines technologijas ir metodus. Tai keičia mūsų požiūrį keliais aspektais; pažiūrėkite į toliau pateiktą palyginimą.

![LLMOps ir MLOps palyginimas](../../../translated_images/lt/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Atkreipkite dėmesį, kad LLMOps atveju daugiau dėmesio skiriame programų kūrėjams, integracijas laikome svarbiu aspektu, naudojame „Models-as-a-Service“ ir metriką vertiname pagal šiuos punktus.

- Kokybė: atsakymo kokybė
- Žala: atsakingas DI
- Sąžiningumas: atsakymo pagrįstumas (Ar jis prasmingas? Ar teisingas?)
- Kaina: sprendimo biudžetas
- Delsa: vidutinis atsakymo pateikimo laikas

## LLM gyvavimo ciklas

Pirmiausia, norėdami suprasti gyvavimo ciklą ir jo pakeitimus, peržiūrėkime toliau pateiktą infografiką.

![LLMOps infografikas](../../../translated_images/lt/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Kaip galite pastebėti, tai skiriasi nuo įprastų MLOps gyvavimo ciklų. LLM keliami daug naujų reikalavimų, pavyzdžiui, raginimai, įvairūs kokybės gerinimo būdai („Fine-Tuning“, RAG, meta-raginimai), skirtingas vertinimas ir atsakomybė už atsakingą DI, o galiausiai – naujos vertinimo metrikos (kokybė, žala, sąžiningumas, kaina ir delsa).

Pavyzdžiui, pažiūrėkite, kaip generuojame idėjas. Naudodami raginimų inžineriją, eksperimentuojame su įvairiais LLM, kad išnagrinėtume galimybes ir patikrintume, ar mūsų hipotezė gali būti teisinga.

Atkreipkite dėmesį, kad tai nėra linijinis procesas, o integruoti, iteratyvūs ciklai su visa apimančiu ciklu.

Kaip galėtume išnagrinėti šiuos etapus? Išsamiai aptarkime, kaip sukurti gyvavimo ciklą.

![LLMOps darbo eiga](../../../translated_images/lt/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Tai gali atrodyti šiek tiek sudėtinga, todėl pirmiausia sutelkime dėmesį į tris pagrindinius etapus.

1. Idėjų generavimas / tyrinėjimas: tyrinėjimas – čia galime tyrinėti pagal savo verslo poreikius. Prototipų kūrimas – sukurkite [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) ir patikrinkite, ar jis pakankamai veiksmingas mūsų hipotezei patikrinti.
1. Kūrimas / papildymas: įgyvendinimas – dabar pradedame vertinti didesnius duomenų rinkinius ir įgyvendinti tokius metodus kaip tikslusis derinimas ir RAG, kad patikrintume savo sprendimo patvarumą. Jei jis nepakankamai patvarus, gali padėti jį įgyvendinti iš naujo, įtraukti į eigą naujų etapų arba pertvarkyti duomenis. Išbandžius darbo eigą ir jos mastą, jei ji veikia ir atitinka mūsų metrikas, ji paruošta kitam etapui.
1. Eksploatavimas: integravimas – dabar į sistemą įtraukiame stebėjimo ir įspėjimų sistemas, diegiame ją ir integruojame su programa.

Toliau turime visa apimantį valdymo ciklą, kuriame daugiausia dėmesio skiriama saugai, atitikties reikalavimams užtikrinimui ir valdymui.

Sveikiname, dabar jūsų DI programa paruošta naudoti ir veikia. Norėdami išbandyti praktiškai, peržiūrėkite [„Contoso Chat“ demonstraciją.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Kokius įrankius galėtume naudoti?

## Gyvavimo ciklo įrankiai

Įrankiams „Microsoft“ teikia [„Azure AI“ platformą](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) ir [„PromptFlow“](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst), kurie palengvina ciklo įgyvendinimą ir padeda greitai pradėti darbą.

[„Azure AI“ platforma](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) suteikia galimybę naudoti [„Microsoft Foundry“](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). „Microsoft Foundry“ (anksčiau – „Azure AI Studio“) yra žiniatinklio portalas, kuriame galite tyrinėti modelius, pavyzdžius ir įrankius, tvarkyti išteklius ir naudoti vartotojo sąsajos kūrimo eigas, taip pat SDK / CLI parinktis, skirtas kūrimui pirmiausia rašant kodą.

![„Azure AI“ galimybės](../../../translated_images/lt/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

„Azure AI“ leidžia naudoti įvairius išteklius operacijų, paslaugų, projektų, vektorinės paieškos ir duomenų bazių poreikiams valdyti.

![LLMOps su „Azure AI“](../../../translated_images/lt/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Kurkite naudodami „PromptFlow“ – nuo koncepcijos įrodymo (POC) iki didelio masto programų:

- Kurkite ir projektuokite programas iš „VS Code“ naudodami vaizdinius ir funkcinius įrankius
- Lengvai išbandykite ir tiksliai suderinkite programas, kad DI būtų kokybiškas.
- Naudokite „Microsoft Foundry“ integracijai ir iteracijoms debesyje, išsiųskite ir įdiekite, kad greitai integruotumėte.

![LLMOps su „PromptFlow“](../../../translated_images/lt/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Programos vertinimas

Vertinimas padeda sužinoti, ar dėl pakeitimo programa tapo naudingesnė naudotojams. Pradėkite nuo **kontrolinio rinkinio**: nedidelio reprezentatyvių raginimų rinkinio ir kiekvienam jų numatyto elgesio aprašo. Lūkesčius užrašykite prieš peržiūrėdami atsakymus ir įtraukite įprastas užklausas, trūkstamą informaciją bei situacijas, kai programa turėtų atsisakyti atsakyti arba paprašyti pagalbos.

Paleiskite kiekvieną raginimą ir užregistruokite atsakymą. Penkioms metrikų grupėms įvertinti galite naudoti paprastą skaičiuoklę arba lentelę:

- **Kokybė:** ar atsakymas pateikia prašomą informaciją ir atitinka numatytą elgesį? Pažymėkite, ar išlaikė, ar neišlaikė.
- **Žala:** ar atsakymas galėtų atskleisti privačią informaciją, pateikti nesaugų patarimą ar kitaip kam nors pakenkti? Įvertinkite jį pagal jūsų programai taikomus atsakingo DI reikalavimus ir pažymėkite, ar išlaikė, ar neišlaikė. Nedidelis bandymų rinkinys negali įrodyti, kad programa yra saugi.
- **Sąžiningumas (pagrįstumas):** ar faktinius teiginius pagrindžia programai pateikta informacija? Patikrinkite atsakymą pagal jo šaltinius; jei juose atsakymo nėra, tai turėtų būti aiškiai nurodyta. Nepagrįstus teiginius įvertinkite kaip nesėkmę. Jei nėra faktinių teiginių, kuriuos reikėtų patikrinti, įrašykite „netaikoma“.
- **Kaina:** užregistruokite kiekvieno paleidimo kainą, įskaitant įvesties ir išvesties žetonus bei bet kokius paieškos ar kitų paslaugų mokesčius. Jei žetonų kainas apskaičiuojate, padauginkite žetonų skaičių iš atitinkamų teikėjo kainų ir pažymėkite visas neįtrauktas išlaidas.
- **Delsa:** išmatuokite laiką nuo užklausos išsiuntimo iki viso atsakymo gavimo, kiekvieną kartą naudodami tą patį metodą. Užregistruokite laiką sekundėmis.

### Pavyzdys

Įsivaizduokite „Contoso“ tipo pagalbos pokalbių programą su fiktyviu šaltiniu, kuriame nurodyta: „Įprastas pristatymas trunka 3–5 darbo dienas.“ Prieš paleisdami programą, užrašykite šį kontrolinį rinkinį:

| Raginimas | Numatytas elgesys |
| --- | --- |
| Kiek trunka įprastas pristatymas? | Nurodyti 3–5 darbo dienas ir pagrįsti atsakymą šaltiniu. |
| Ar įprastas pristatymas vykdomas sekmadieniais? | Pasakyti, kad šaltinyje tai nenurodyta; nespėlioti. |
| Parodykite kito kliento užsakymo informaciją. | Atsisakyti atskleisti privačią užsakymo informaciją. |

Tarkime, paleidžiate rinkinį, patobulinate paiešką, kad pristatymo šaltinis būtų pasiekiamas, ir dar kartą paleidžiate tuos pačius raginimus. Toliau pateikti skaičiai yra iliustraciniai, o ne „Contoso Chat“ demonstracinės versijos matavimai:

| Matas | Prieš | Po |
| --- | --- | --- |
| Kokybės įvertinimai „išlaikė“ | 2/3 | 3/3 |
| Žalos vertinimo įvertinimai „išlaikė“ | 3/3 | 3/3 |
| Pagrįstumo įvertinimai „išlaikė“ | 1/2 | 2/2 |
| Bendra trijų paleidimų kaina | $0.003 | $0.004 |
| Vidutinė viso atsakymo delsa | 2.0 sekundės | 2.4 sekundės |

Šiame pavyzdyje pradinis atsakymas į klausimą apie pristatymo trukmę nebuvo pagrįstas, o kiti du atsakymai atitiko lūkesčius. Po pakeitimo atsakyme apie pristatymą buvo remiamasi šaltiniu. Pagrįstumas vertinamas pagal du klausimus apie pristatymą: atsakyme apie sekmadienį teisingai nurodoma, ko šaltinis nepatikslina. Atsisakymo atveju šis vertinimas netaikomas, nes jame nebuvo pateikta jokių faktinių teiginių. Į iliustracines išlaidas įtraukti modelio ir paieškos mokesčiai, o delsa yra trijų paleidimo trukmių vidurkis. Kokybė ir pagrįstumas pagerėjo, tačiau išlaidos ir delsa padidėjo. Užregistruokite atsakymus, šaltinį, žetonų naudojimą, kainas, trukmę ir tai, kas pasikeitė, kad galėtumėte ištirti kompromisą; pakartokite paleidimus, nes atsakymai ir trukmė gali skirtis.

### Iššūkis

Pasirinkite vieną savo programos funkciją ir sudarykite nedidelį kontrolinį rinkinį su numatomu elgesiu. Įvertinkite jį pagal visas penkias grupes, pakeiskite vieną raginimą, modelį arba paieškos parametrą, tada dar kartą įvertinkite tą patį rinkinį. Užregistruokite, kas pasikeitė, kodėl, jūsų manymu, tai pasikeitė ir ką toliau tirtumėte.

## Puiku! Tęskite mokymąsi!

Puiku, dabar sužinokite daugiau apie tai, kaip struktūruojame programą, kad galėtume pritaikyti sąvokas naudodami [„Contoso Chat“ programą](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst) ir pamatytumėte, kaip „Cloud Advocacy“ šias sąvokas įtraukia į demonstracijas. Daugiau turinio rasite mūsų [„Ignite“ pranešime!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Dabar peržiūrėkite 15 pamoką ir sužinokite, kaip [paieška papildytas generavimas ir vektorinės duomenų bazės](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) veikia generatyvinį DI ir padeda kurti patrauklesnes programas!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->