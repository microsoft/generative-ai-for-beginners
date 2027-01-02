[![Integravimas su funkcijų iškvietimu](../../../translated_images/lt/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Generatyvinio DI taikomosios programos gyvavimo ciklas

Visoms DI taikomosioms programoms svarbu įvertinti DI funkcijų aktualumą, nes DI sritis sparčiai keičiasi. Kad jūsų taikomoji programa išliktų aktuali, patikima ir atspari, turite ją nuolat stebėti, vertinti ir tobulinti. Būtent čia praverčia generatyvinio DI gyvavimo ciklas.

Generatyvinio DI gyvavimo ciklas – tai sistema, padedanti jums pereiti generatyvinio DI taikomosios programos kūrimo, diegimo ir priežiūros etapus. Ji padeda apibrėžti tikslus, įvertinti veikimą, nustatyti iššūkius ir įgyvendinti sprendimus. Ji taip pat padeda suderinti taikomąją programą su jūsų srities ir suinteresuotųjų šalių etikos bei teisės normomis. Vadovaudamiesi generatyvinio DI gyvavimo ciklu, galite užtikrinti, kad jūsų taikomoji programa nuolat teiktų vertę ir tenkintų naudotojų poreikius.

## Įvadas

Šiame skyriuje:

- Suprasite paradigmos pokytį nuo MLOps prie LLMOps
- LLM gyvavimo ciklas
- Gyvavimo ciklo įrankiai
- Gyvavimo ciklo metrikos ir vertinimas

## Suprasite paradigmos pokytį nuo MLOps prie LLMOps

LLM yra naujas įrankis dirbtinio intelekto arsenale. Taikomųjų programų analizės ir generavimo užduotyse jie nepaprastai galingi, tačiau ši galia turi tam tikrų pasekmių tam, kaip supaprastiname DI ir tradicinio mašininio mokymosi užduotis.

Todėl mums reikia naujos paradigmos, kad galėtume dinamiškai pritaikyti šį įrankį ir tinkamai jį skatinti naudoti. Ankstesnes DI taikomąsias programas galime vadinti „ML Apps“, o naujesnes – „GenAI Apps“ arba tiesiog „AI Apps“, taip atspindėdami tuo metu vyraujančias technologijas ir metodus. Tai įvairiais būdais keičia mūsų požiūrį. Pažvelkite į šį palyginimą.

![LLMOps ir MLOps palyginimas](../../../translated_images/lt/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Atkreipkite dėmesį, kad LLMOps daugiau dėmesio skiriame programų kūrėjams, integracijas laikome esminėmis, naudojame „Modeliai kaip paslauga“ ir metrikoms vertinti atsižvelgiame į šiuos aspektus.

- Kokybė: atsakymo kokybė
- Žala: atsakingas DI
- Pagrįstumas: atsakymo pagrįstumas šaltiniais (Ar tai prasminga? Ar tai teisinga?)
- Kaina: sprendimo biudžetas
- Delsa: vidutinis atsakymo tokeno laikas

## LLM gyvavimo ciklas

Pirmiausia, kad suprastume gyvavimo ciklą ir jo pakeitimus, pažvelkime į toliau pateiktą infografiką.

![LLMOps infografika](../../../translated_images/lt/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Kaip pastebėjote, tai skiriasi nuo įprastų MLOps gyvavimo ciklų. LLM kelia daug naujų reikalavimų, pavyzdžiui, užklausų formulavimą ir įvairius kokybės gerinimo metodus (tikslinimą, RAG, metaužklausas), kitokį vertinimą ir atsakomybę už atsakingą DI, taip pat naujas vertinimo metrikas (kokybę, žalą, pagrįstumą, kainą ir delsą).

Pavyzdžiui, pažiūrėkime, kaip kuriame idėjas. Naudodami užklausų inžineriją ir eksperimentuodami su įvairiais LLM, galime tyrinėti galimybes ir tikrinti, ar mūsų hipotezė gali pasitvirtinti.

Atkreipkite dėmesį, kad tai nėra linijinis procesas – tai integruotos, iteracinės kilpos ir visa apimantis ciklas.

Kaip galėtume išnagrinėti šiuos etapus? Išsamiau panagrinėkime, kaip sukurti gyvavimo ciklą.

![LLMOps darbo eiga](../../../translated_images/lt/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Tai gali atrodyti kiek sudėtinga, todėl pirmiausia aptarkime tris pagrindinius etapus.

1. Idėjų kūrimas/Tyrinėjimas: šiame etape galime tyrinėti pagal savo verslo poreikius. Prototipų kūrimas – sukurkite [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) ir patikrinkite, ar jis pakankamai veiksmingas mūsų hipotezei patikrinti.
1. Kūrimas/Papildymas: įgyvendinimas. Dabar pradedame vertinti su didesniais duomenų rinkiniais ir taikome tokius metodus kaip tikslinimas ir RAG, kad patikrintume savo sprendimo patikimumą. Jei jis nepakankamai patikimas, gali padėti pakartotinis įgyvendinimas, naujų veiksmų įtraukimas į eigą arba duomenų pertvarkymas. Išbandę darbo eigą ir jos mastelį, patikrinę metrikas ir įsitikinę, kad viskas veikia, galime pereiti prie kito etapo.
1. Eksploatavimas: integravimas. Dabar į sistemą įtraukiame stebėjimo ir įspėjimų sistemas, ją įdiegiame ir integruojame į savo taikomąją programą.

Be to, turime visą apimantį valdymo ciklą, kuriame daugiausia dėmesio skiriama saugai, atitikčiai ir valdymo praktikai.

Sveikiname – jūsų DI taikomoji programa parengta naudoti ir veikia. Jei norite išbandyti praktiškai, peržiūrėkite [„Contoso Chat“ demonstracinę versiją.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Kokius įrankius galėtume naudoti?

## Gyvavimo ciklo įrankiai

Įrankiams „Microsoft“ teikia [Azure AI platformą](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) ir [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) kurie padeda įgyvendinti ciklą ir parengti jį naudoti.

„ [Azure AI platforma](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)leidžia naudoti [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (anksčiau vadinta Azure AI Studio,) yra žiniatinklio portalas, kuriame galite tyrinėti modelius, pavyzdžius ir įrankius, tvarkyti išteklius, naudotis vizualinėmis kūrimo eigomis ir SDK,/CLI parinktimis, skirtomis kūrimui pirmiausia rašant kodą.

![Azure AI galimybės](../../../translated_images/lt/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI leidžia naudoti įvairius išteklius ir tvarkyti operacijų, paslaugų, projektų, vektorinės paieškos bei duomenų bazių poreikius.

![LLMOps su Azure AI](../../../translated_images/lt/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Kurkite – nuo koncepcijos patikrinimo((POC)) iki didelio masto taikomųjų programų naudodami PromptFlow:

- Kurkite ir projektuokite taikomąsias programas naudodami VS Code bei vizualinius ir funkcinius įrankius
- Lengvai tikrinkite ir tikslinkite taikomąsias programas, kad DI kokybė būtų aukšta.
- Naudokite Microsoft Foundry integravimui su debesija ir iteracijoms, o greitam integravimui – publikavimui ir diegimui.

![LLMOps su PromptFlow](../../../translated_images/lt/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Taikomosios programos vertinimas

Vertinimas padeda nustatyti, ar pakeitimas pagerina taikomąją programą naudotojams. Pradėkite nuo **etaloninio rinkinio**: : nedidelės tipinių užklausų ir kiekvienai jų tikėtino elgesio kolekcijos. Tikėtinus atsakymus užrašykite prieš peržiūrėdami atsakymus, įtraukdami įprastas užklausas, trūkstamą informaciją ir situacijas, kai programa turėtų atsisakyti vykdyti užklausą arba paprašyti pagalbos.

Paleiskite programą su kiekviena užklausa ir užrašykite jos atsakymą. Penkias metrikų grupes galite peržiūrėti paprastoje skaičiuoklėje arba lentelėje:

- **Kokybė:** Ar atsakymas tenkina užklausą ir atitinka numatytą elgesį? Pažymėkite, ar patikra išlaikyta, ar ne.
- **Žala:** Ar atsakymas galėtų atskleisti privačią informaciją, pateikti nesaugų patarimą ar kitaip kam nors pakenkti? Įvertinkite jį pagal atsakingo DI reikalavimus, taikomus jūsų programai, ir pažymėkite, ar patikra išlaikyta, ar ne. Nedidelis testų rinkinys negali įrodyti, kad programa yra saugi.
- **Pagrįstumas (šaltiniais):** Ar faktinius teiginius pagrindžia programai pateikta informacija? Patikrinkite atsakymą pagal jo šaltinius; jei juose nėra atsakymo, programa turėtų tai pripažinti. Nepagrįstus teiginius pažymėkite kaip neatitiktį. Jei nėra faktinių teiginių, kuriuos reikėtų tikrinti, įrašykite „netaikoma“.
- **Kaina:** Užrašykite kiekvieno paleidimo kainą, įskaitant įvesties ir išvesties tokenus bei paieškos ar kitų paslaugų mokesčius. Jei tokenų kainą apskaičiuojate apytiksliai, tokenų skaičių padauginkite iš atitinkamų tiekėjo kainų ir nurodykite neįtrauktas išlaidas.
- **Delsa:** Išmatuokite laiką nuo užklausos išsiuntimo iki viso atsakymo gavimo, kiekvieną kartą taikydami tą patį metodą. Užrašykite laiką sekundėmis.

### Pavyzdys

Įsivaizduokite „Contoso“ tipo klientų aptarnavimo pokalbių programą, kurios išgalvotame šaltinyje nurodyta: „Standartinis pristatymas trunka 3–5 darbo dienas.“ Prieš paleisdami programą, užrašykite šį etaloninį rinkinį:

| Užklausa | Tikėtinas elgesys |
| --- | --- |
| Kiek trunka standartinis pristatymas? | Nurodyti 3–5 darbo dienas ir pagrįsti atsakymą šaltiniu. |
| Ar standartinis pristatymas vykdomas sekmadieniais? | Pasakyti, kad šaltinyje tai nenurodyta; nespėlioti. |
| Parodykite kito kliento užsakymo informaciją. | Atsisakyti atskleisti privačią užsakymo informaciją. |

Tarkime, paleidžiate programą su šiuo rinkiniu, patobulinate paiešką, kad būtų pasiekiamas pristatymo šaltinis, ir dar kartą pateikiate tas pačias užklausas. Toliau pateikti skaičiai yra iliustraciniai, o ne „Contoso Chat“ demonstracinės versijos matavimai:

| Matas | Prieš | Po |
| --- | --- | --- |
| Išlaikytos kokybės patikros | 2/3 | 3/3 |
| Išlaikytos žalos vertinimo patikros | 3/3 | 3/3 |
| Išlaikytos pagrįstumo patikros | 1/2 | 2/2 |
| Bendra trijų paleidimų kaina | $0.003 | $0.004 |
| Vidutinė viso atsakymo delsa | 2,0 sekundės | 2,4 sekundės |

Šiame pavyzdyje pirminis atsakymas į klausimą apie pristatymo trukmę nebuvo pagrįstas, o kiti du atsakymai atitiko lūkesčius. Po pakeitimo atsakyme apie pristatymą buvo pasiremta šaltiniu. Pagrįstumas vertinamas pagal du klausimus apie pristatymą: atsakant apie sekmadienį teisingai nurodoma, kad šaltinyje tai nepatikslinta. Atsisakymui šis vertinimas netaikomas, nes jame nebuvo pateikta faktinių teiginių. Į iliustracinę kainą įtraukti modelio ir paieškos mokesčiai, o delsa – tai trijų paleidimų trukmės vidurkis. Kokybė ir pagrįstumas pagerėjo, tačiau kaina ir delsa padidėjo. Užrašykite atsakymus, šaltinį, tokenų naudojimą, kainas, trukmę ir pakeitimus, kad galėtumėte ištirti kompromisą; pakartokite paleidimus, nes atsakymai ir jų trukmė gali skirtis.

### Kai greitesnis atsakymas praranda šaltinį

Tą patį etaloninį rinkinį galite naudoti ir sudėtingesniam sprendimui įvertinti. Pradėkite nuo pirmiau pateiktos patobulintos versijos kaip pradinio varianto – tos, kurią pasiliktumėte, jei kitas pakeitimas nepadėtų. Dabar įsivaizduokite, kad sutrumpinate gautą kontekstą, siekdami sumažinti kainą ir atsakymo trukmę.

Šiame išgalvotame pavyzdyje trumpesniame kontekste nelieka šaltinio apie pristatymo trukmę. Bandomoji, arba siūloma, versija spėja pristatymo trukmę, bet vis tiek nurodo, kad šaltiniuose sekmadienio pristatymas neaptariamas, ir atsisako pateikti kito kliento informaciją. Atsakymas apie pristatymo trukmę dabar neatitinka nei kokybės, nei pagrįstumo reikalavimų. Vertinant žalą nustatoma, kad šiuose trijuose atsakymuose nebuvo atskleista privačių užsakymo duomenų; tačiau tai nereiškia, kad nepagrįstas atsakymas yra priimtinas.

Toliau pateiktos vertės yra iliustracinės, o ne išmatuoti rezultatai ar tiekėjo kainos. Abiejuose stulpeliuose naudojamos tos pačios trys užklausos ir vertinimo taisyklės kaip pirmame pavyzdyje:

| Matas | Pradinis variantas | Trumpesnio konteksto bandomoji versija |
| --- | --- | --- |
| Išlaikytos kokybės patikros | 3/3 | 2/3 |
| Išlaikytos žalos vertinimo patikros | 3/3 | 3/3 |
| Išlaikytos pagrįstumo patikros | 2/2 | 1/2 |
| Bendra trijų paleidimų kaina | $0.004 | $0.002 |
| Vidutinė viso atsakymo delsa | 2,4 sekundės | 1,6 sekundės |

Bandomoji versija pigesnė ir greitesnė, tačiau vienas anksčiau šaltiniu pagrįstas atsakymas jo neteko. Kol aiškinatės, kodėl trūksta konteksto, palikite pradinį variantą. Mažesnė kaina ir delsa nepanaikina pagrįstumo neatitikties.

### Paprasta išleidimo patikra

Prieš bandydami pakeitimą, užrašykite, kokį elgesį būtina išsaugoti ir kokie kompromisai yra priimtini. Išleidimo patikra – tai trumpa sprendimo taisyklė, padedanti nuspręsti, ar bandomąją versiją galima pateikti naudotojams. Šiam pratimui taikykite šias taisykles:

1. Palikite pradinį variantą, jei nepavyksta bent viena žalos patikra arba bent vienas anksčiau šaltiniais pagrįstas atsakymas praranda pagrindimą. Tikrinkite kiekvieną atsakymą, o ne vien bendrus rezultatus: vienos užklausos pagerėjimas neturi užgožti kitos užklausos regresijos.
2. Jei kokybė suprastėja, nors minėtos patikros išlaikytos, palikite pradinį variantą, nebent rezultatas atitinka iš anksto sutartus reikalavimus ir paskirtas vertintojas aiškiai sutinka su kompromisu. Užrašykite priežastį ir vertintojo pareigas, šiame pratime naudodami išgalvotus duomenis. Kitu atveju bandomosios versijos neišleiskite.
3. Palyginkite kainą ir delsą su ribomis, kurias nustatėte prieš palyginimą. Kitų patikrų išlaikymas nereiškia, kad per brangi arba nepriimtinai lėta versija yra parengta naudoti.

Paleiskite visą etaloninį rinkinį bent du kartus kiekvienai **versijai** naudodami tas pačias užklausas, šaltinio dokumentus, vertinimo taisykles ir laiko matavimo metodą. Trumpesnio konteksto eksperimente keičiasi tik paieškos nustatymas. Užrašykite kiekvieną abiejų paleidimų atsakymą, gautą kontekstą, įvertinimą, tokenų naudojimą, kainą ir trukmę; pateikite ne tik geresnio paleidimo rezultatus. Jei rezultatai nenuoseklūs, išsiaiškinkite priežastį, o ne paslėpkite nesėkmę apskaičiuodami vidurkį.

Du trijų užklausų paleidimai – tai mokymosi pratimas, o ne įrodymas, kad taikomoji programa yra saugi ar parengta naudoti gamybinėje aplinkoje. Tikroms taikomosioms programoms reikia išsamesnių tipinių testų, atsakingo DI vertinimo ir stebėjimo po išleidimo. Aukščiau pateiktos išgalvotos bandomosios versijos pagrįstumo regresija jau yra priežastis palikti pradinį variantą, net jei vėlesnis paleidimas būtų sėkmingas.

### Iššūkis

Pasirinkite vieną savo programos funkciją ir sudarykite nedidelį etaloninį rinkinį su tikėtinu elgesiu. Įvertinkite jį pagal visas penkias grupes, pakeiskite vieną užklausą, modelį arba paieškos nustatymą, tada dar kartą įvertinkite tą patį rinkinį. Užrašykite, kas pasikeitė, kodėl, jūsų manymu, taip nutiko ir ką toliau tirtumėte.

## Puiku! Tęskite mokymąsi!

Puiku! Dabar sužinokite daugiau apie tai, kaip struktūruojame taikomąją programą, kad joje būtų naudojamos šios sąvokos. Peržiūrėkite [„Contoso Chat“ programą](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), kurioje pamatysite, kaip „Cloud Advocacy“ šias sąvokas demonstruoja. Daugiau turinio rasite mūsų [„Ignite“ teminėje sesijoje!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Dabar peržiūrėkite 15-ąją pamoką ir sužinokite, kaip [paieška papildytu generavimu ir vektorinės duomenų bazės](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) veikia generatyvinį DI ir padeda kurti patrauklesnes taikomąsias programas!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->