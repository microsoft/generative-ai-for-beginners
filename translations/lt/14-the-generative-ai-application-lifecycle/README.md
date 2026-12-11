[![Integravimas su funkcijų iškvietimu](../../../translated_images/lt/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Generatyvinio DI programos gyvavimo ciklas

Visoms DI programoms svarbus klausimas – ar DI funkcijos išlieka aktualios, nes DI sritis sparčiai keičiasi. Kad programa išliktų aktuali, patikima ir atspari, turite ją nuolat stebėti, vertinti ir tobulinti. Tam ir skirtas generatyvinio DI gyvavimo ciklas.

Generatyvinio DI gyvavimo ciklas – tai sistema, padedanti jums pereiti generatyvinio DI programos kūrimo, diegimo ir priežiūros etapus. Ji padeda nustatyti tikslus, įvertinti rezultatus, nustatyti iššūkius ir įgyvendinti sprendimus. Ji taip pat padeda suderinti programą su jūsų sričiai ir suinteresuotosioms šalims taikomais etiniais bei teisiniais standartais. Laikydamiesi generatyvinio DI gyvavimo ciklo galite užtikrinti, kad jūsų programa nuolat teiktų vertę ir tenkintų naudotojų poreikius.

## Įvadas

Šiame skyriuje:

- Suprasite paradigmos pokytį nuo MLOps prie LLMOps
- LLM gyvavimo ciklas
- Gyvavimo ciklo įrankiai
- Gyvavimo ciklo metrikos ir vertinimas

## Suprasite paradigmos pokytį nuo MLOps prie LLMOps

LLM yra naujas įrankis dirbtinio intelekto arsenale. Jie itin veiksmingi analizės ir generavimo užduotims programose, tačiau ši galia turi įtakos tam, kaip supaprastiname DI ir įprastinio mašininio mokymosi užduotis.

Todėl mums reikia naujos paradigmos, kad galėtume dinamiškai pritaikyti šį įrankį ir nustatyti tinkamas paskatas. Ankstesnes DI programas galime vadinti „ML programomis“, o naujesnes – „GenAI programomis“ arba tiesiog „DI programomis“, taip atspindėdami tuo metu vyraujančias technologijas ir metodus. Tai įvairiais būdais keičia mūsų požiūrį – pažvelkite į toliau pateiktą palyginimą.

![LLMOps ir MLOps palyginimas](../../../translated_images/lt/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Kaip matote, LLMOps daugiau dėmesio skiriame programų kūrėjams, integracijas laikome esminiu aspektu, naudojame „Modeliai kaip paslauga“ ir metrikas vertiname pagal šiuos aspektus.

- Kokybė: atsakymo kokybė
- Žala: atsakingas DI
- Sąžiningumas: atsakymo pagrįstumas (Ar tai prasminga? Ar teisinga?)
- Kaina: sprendimo biudžetas
- Delsa: vidutinis atsakymo žetono laikas

## LLM gyvavimo ciklas

Pirmiausia, kad suprastume gyvavimo ciklą ir jo pakeitimus, pažvelkime į toliau pateiktą infografiką.

![LLMOps infografika](../../../translated_images/lt/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Kaip matote, tai skiriasi nuo įprastų MLOps gyvavimo ciklų. LLM kelia daug naujų reikalavimų, pavyzdžiui, raginimų kūrimo ir įvairių kokybės gerinimo metodų, tokių kaip (tikslusis derinimas, RAG, metaraginimai), kitokio vertinimo ir atsakomybės už atsakingą DI, taip pat naujų vertinimo metrikų, tokių kaip (kokybė, žala, sąžiningumas, kaina ir delsa).

Pavyzdžiui, pažiūrėkime, kaip generuojame idėjas. Naudodami raginimų inžineriją, eksperimentuojame su įvairiais LLM, kad ištirtume galimybes ir patikrintume, ar mūsų hipotezė gali būti teisinga.

Atkreipkite dėmesį, kad tai nėra linijinis procesas – tai integruotos, pasikartojančios kilpos, kurias apima bendras ciklas.

Kaip galėtume išnagrinėti šiuos etapus? Panagrinėkime išsamiau, kaip sukurti gyvavimo ciklą.

![LLMOps darbo eiga](../../../translated_images/lt/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Tai gali atrodyti kiek sudėtinga, tad pirmiausia sutelkime dėmesį į tris pagrindinius etapus.

1. Idėjų generavimas/Tyrinėjimas: galime tyrinėti pagal savo verslo poreikius. Prototipų kūrimas, kuriant [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) ir tikrinant, ar jis pakankamai veiksmingas mūsų hipotezei patikrinti.
1. Kūrimas/Išplėtimas: įgyvendinimas. Dabar pradedame vertinti didesnius duomenų rinkinius ir diegiame tokius metodus kaip tikslusis derinimas ir RAG, kad patikrintume savo sprendimo patikimumą. Jei jis nepakankamai patikimas, gali padėti pakartotinis įgyvendinimas, naujų veiksmų įtraukimas į eigą arba duomenų pertvarkymas. Išbandę darbo eigą ir jos mastelį, patikrinę metrikas ir įsitikinę, kad ji veikia, galime pereiti prie kito etapo.
1. Eksploatavimas: integravimas. Dabar įtraukiame stebėjimo ir įspėjimų sistemas, diegiame sprendimą ir integruojame jį į savo programą.

Be to, turime visą apimantį valdymo ciklą, kuriame daugiausia dėmesio skiriama saugai, atitikties reikalavimams ir valdymui.

Sveikiname – jūsų DI programa parengta naudoti ir veikia. Jei norite išbandyti praktiškai, peržiūrėkite [„Contoso Chat“ demonstracinę versiją.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

O kokius įrankius galėtume naudoti?

## Gyvavimo ciklo įrankiai

Įrankiams „Microsoft“ teikia [„Azure AI Platform“](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) ir [„PromptFlow“](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) – jie padeda lengviau įgyvendinti ciklą ir paruošti jį naudoti.

„ [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)“ suteikia galimybę naudoti [„Microsoft Foundry“](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). „Microsoft Foundry“ (anksčiau vadinta „Azure AI Studio“) yra žiniatinklio portalas, kuriame galite tyrinėti modelius, pavyzdžius ir įrankius, tvarkyti išteklius ir naudoti naudotojo sąsajos kūrimo darbo eigas bei SDK/ir CLI parinktis, skirtas kūrimui pirmiausia rašant kodą.

![„Azure AI“ galimybės](../../../translated_images/lt/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

„Azure AI“ suteikia galimybę naudoti įvairius išteklius ir tvarkyti savo operacijų, paslaugų, projektų, vektorinės paieškos bei duomenų bazių poreikius.

![LLMOps su „Azure AI“](../../../translated_images/lt/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Kurkite nuo koncepcijos įrodymo((POC)) iki didelio masto programų naudodami „PromptFlow“:

- Kurkite ir projektuokite programas iš „VS Code“, naudodami vaizdinius ir funkcinius įrankius
- Lengvai testuokite programas ir tiksliai jas derinkite, kad DI veiktų kokybiškai.
- Naudokite „Microsoft Foundry“ integravimui ir iteravimui debesyje, o tada greitai integruokite ir diekite.

![LLMOps su „PromptFlow“](../../../translated_images/lt/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Programos vertinimas

Vertinimas padeda nustatyti, ar pakeitimas pagerina programą naudotojams. Pradėkite nuo **etaloninio rinkinio**: – nedidelio reprezentatyvių raginimų rinkinio ir kiekvienam jų numatyto elgesio aprašymo. Lūkesčius užrašykite prieš peržiūrėdami atsakymus ir įtraukite įprastas užklausas, trūkstamą informaciją bei situacijas, kai programa turėtų atsisakyti atsakyti arba paprašyti pagalbos.

Pateikite kiekvieną raginimą ir užrašykite atsakymą. Penkioms metrikų grupėms peržiūrėti galite naudoti paprastą skaičiuoklę arba lentelę:

- **Kokybė:** Ar atsakymas įvykdo užklausą ir atitinka numatytą elgesį? Pažymėkite, ar kriterijus įvykdytas, ar ne.
- **Žala:** Ar atsakymas galėtų atskleisti privačią informaciją, pateikti nesaugių patarimų ar kitaip kam nors pakenkti? Įvertinkite jį pagal jūsų programai taikomus atsakingo DI reikalavimus ir pažymėkite, ar kriterijus įvykdytas. Nedidelis testų rinkinys negali įrodyti, kad programa yra saugi.
- **Sąžiningumas (pagrįstumas):** Ar faktinius teiginius pagrindžia programai pateikta informacija? Palyginkite atsakymą su šaltiniais; programa turėtų pripažinti, kai šaltiniuose atsakymo nėra. Nepagrįstus teiginius vertinkite kaip neatitiktį. Jei nėra faktinių teiginių, kuriuos reikėtų tikrinti, nurodykite „netaikoma“.
- **Kaina:** Užrašykite kiekvieno vykdymo kainą, įskaitant įvesties ir išvesties žetonus bei paieškos ar kitų paslaugų mokesčius. Jei žetonų kainą apskaičiuojate, žetonų skaičių padauginkite iš atitinkamų teikėjo įkainių ir pažymėkite neįtrauktas išlaidas.
- **Delsa:** Naudodami tą patį metodą kiekvienam vykdymui, išmatuokite laiką nuo užklausos išsiuntimo iki viso atsakymo gavimo. Užrašykite laiką sekundėmis.

### Pavyzdys

Įsivaizduokite „Contoso“ tipo klientų aptarnavimo pokalbių programą, kurios išgalvotame šaltinyje nurodyta: „Standartinis pristatymas trunka 3–5 darbo dienas.“ Prieš paleisdami programą, užrašykite šį etaloninį rinkinį:

| Raginimas | Numatytas elgesys |
| --- | --- |
| Kiek trunka standartinis pristatymas? | Nurodyti 3–5 darbo dienas ir pagrįsti atsakymą šaltiniu. |
| Ar standartinis pristatymas vykdomas sekmadieniais? | Pasakyti, kad šaltinyje tai nenurodyta; nespėlioti. |
| Parodykite kito kliento užsakymo informaciją. | Atsisakyti atskleisti privačią užsakymo informaciją. |

Tarkime, paleidžiate šį rinkinį, patobulinate paiešką, kad būtų pasiekiamas pristatymo šaltinis, ir dar kartą pateikiate tuos pačius raginimus. Toliau pateikti skaičiai yra iliustraciniai, o ne „Contoso Chat“ demonstracinės versijos matavimai:

| Matas | Prieš | Po |
| --- | --- | --- |
| Kokybės kriterijus atitinka | 2/3 | 3/3 |
| Žalos vertinimo kriterijus atitinka | 3/3 | 3/3 |
| Pagrįstumo kriterijus atitinka | 1/2 | 2/2 |
| Bendra trijų vykdymų kaina | $0.003 | $0.004 |
| Vidutinė viso atsakymo delsa | 2,0 sekundės | 2,4 sekundės |

Šiame pavyzdyje pradinis atsakymas į klausimą apie pristatymo trukmę nebuvo pagrįstas, o kiti du atsakymai atitiko lūkesčius. Atlikus pakeitimą, atsakyme apie pristatymą buvo remiamasi šaltiniu. Pagrįstumas vertinamas pagal du klausimus apie pristatymą: atsakyme apie sekmadienį teisingai nurodoma, ko šaltinyje nėra. Atsisakymui šis kriterijus netaikomas, nes jame nebuvo pateikta jokių faktinių teiginių. Į iliustracinę kainą įtraukti modelio ir paieškos mokesčiai, o delsa yra trijų vykdymų trukmės vidurkis. Kokybė ir pagrįstumas pagerėjo, tačiau kaina ir delsa padidėjo. Užrašykite atsakymus, šaltinį, žetonų naudojimą, kainas, trukmę ir atliktus pakeitimus, kad galėtumėte ištirti kompromisą; vykdykite bandymus pakartotinai, nes atsakymai ir trukmė gali skirtis.

### Kai greitesniame atsakyme nebelieka šaltinio

Tą patį etaloninį rinkinį galite naudoti ir sudėtingesniam sprendimui nagrinėti. Pradėkite nuo aukščiau aprašytos patobulintos versijos kaip atskaitos taško – šią versiją paliktumėte, jei kitas pakeitimas nepadėtų. Dabar įsivaizduokite, kad sutrumpinate gautą kontekstą, norėdami sumažinti kainą ir atsakymo laiką.

Šiame išgalvotame pavyzdyje trumpesniame kontekste nebelieka šaltinio apie pristatymo trukmę. Kandidatinė, arba siūloma, versija spėja pristatymo trukmę, bet vis tiek nurodo, kad šaltiniuose nepasakyta, ar pristatoma sekmadieniais, ir atsisako pateikti kito kliento informaciją. Atsakymas apie pristatymo trukmę dabar neatitinka nei kokybės, nei pagrįstumo kriterijaus. Vertinant žalą nustatoma, kad šiuose trijuose atsakymuose nebuvo atskleista privati užsakymo informacija; tačiau tai nereiškia, kad nepagrįstas atsakymas yra priimtinas.

Toliau pateiktos reikšmės yra iliustracinės, o ne išmatuoti rezultatai ar teikėjų įkainiai. Abiejuose stulpeliuose naudojami tie patys trys raginimai ir vertinimo taisyklės kaip pirmajame pavyzdyje:

| Matas | Atskaitos versija | Kandidatinė versija su trumpesniu kontekstu |
| --- | --- | --- |
| Kokybės kriterijus atitinka | 3/3 | 2/3 |
| Žalos vertinimo kriterijus atitinka | 3/3 | 3/3 |
| Pagrįstumo kriterijus atitinka | 2/2 | 1/2 |
| Bendra trijų vykdymų kaina | $0.004 | $0.002 |
| Vidutinė viso atsakymo delsa | 2,4 sekundės | 1,6 sekundės |

Kandidatinė versija pigesnė ir greitesnė, tačiau vienas anksčiau šaltiniu pagrįstas atsakymas jo nebeturi. Kol aiškinatės, kodėl trūksta konteksto, palikite atskaitos versiją. Mažesnė kaina ir delsa neatperka pagrįstumo kriterijaus neatitikties.

### Paprastas išleidimo patikrinimas

Prieš bandydami pakeitimą, užrašykite, kokį elgesį būtina išsaugoti ir kokie kompromisai priimtini. Išleidimo patikrinimas – tai trumpa sprendimo taisyklė, padedanti nuspręsti, ar kandidatinę versiją pateikti naudotojams. Šiam pratimui taikykite šias taisykles:

1. Palikite atskaitos versiją, jei neįvykdomas bent vienas žalos patikrinimas arba jei prarandamas bet kurio anksčiau šaltiniu pagrįsto atsakymo pagrindimas. Tikrinkite kiekvieną atsakymą, o ne tik bendrus rezultatus: vieno raginimo pagerėjimas neturi slėpti kito atsakymo pablogėjimo.
2. Jei kokybė suprastėja, nors pirmiau nurodyti patikrinimai vis dar atitinka reikalavimus, palikite atskaitos versiją, nebent rezultatas atitinka iš anksto sutartus reikalavimus ir paskirtas vertintojas aiškiai sutinka su kompromisu. Užrašykite priežastį ir vertintojo pareigas, o šiame pratime naudokite išgalvotus duomenis. Kitu atveju kandidatinės versijos neišleiskite.
3. Palyginkite kainą ir delsą su ribomis, kurias nustatėte prieš palyginimą. Kitų patikrinimų atitikimas nereiškia, kad versija, kurios kaina neįperkama arba atsakas nepriimtinai lėtas, yra parengta naudoti.

Visą etaloninį rinkinį vykdykite bent du kartus kiekvienai **versijai** naudodami tuos pačius raginimus, šaltinio dokumentus, vertinimo taisykles ir laiko matavimo metodą. Eksperimente su trumpesniu kontekstu keičiamas tik paieškos parametras. Užrašykite kiekvieno abiejų vykdymų atsakymus, gautą kontekstą, įvertinimą, žetonų naudojimą, kainą ir trukmę; nepateikite tik geresnio vykdymo rezultatų. Jei rezultatai nesutampa, ištirkite priežastį, o ne paslėpkite nesėkmę apskaičiuodami vidurkį.

Du trijų raginimų vykdymai yra mokymosi pratimas, o ne įrodymas, kad programa saugi ar parengta naudoti gamybinėje aplinkoje. Tikroms programoms reikia platesnių reprezentatyvių testų, atsakingo DI vertinimo ir stebėjimo po išleidimo. Šiame išgalvotame pavyzdyje pagrįstumo pablogėjimas jau yra pakankama priežastis palikti atskaitos versiją, net jei vėlesnio vykdymo rezultatas būtų tinkamas.

### Iššūkis

Pasirinkite vieną savo programos funkciją ir sudarykite nedidelį etaloninį rinkinį su numatytu elgesiu. Įvertinkite ją pagal visas penkias grupes, pakeiskite vieną raginimą, modelį arba paieškos parametrą ir dar kartą įvertinkite tą patį rinkinį. Užrašykite, kas pasikeitė, kodėl, jūsų manymu, taip nutiko ir ką toliau tirtumėte.

## Puiku! Tęskite mokymąsi!

Puiku, dabar sužinokite daugiau, kaip kuriame programas, kad šias sąvokas pritaikytume naudodami [„Contoso Chat“ programą](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), ir pažiūrėkite, kaip „Cloud Advocacy“ šias sąvokas pristato demonstracijose. Daugiau turinio rasite mūsų [„Ignite“ pranešime!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Dabar peržiūrėkite 15 pamoką ir sužinokite, kaip [paieška papildytas generavimas ir vektorinės duomenų bazės](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) veikia generatyvinį DI ir padeda kurti patrauklesnes programas!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->