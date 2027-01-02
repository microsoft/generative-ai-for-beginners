# Erinevate LLM-ide uurimine ja võrdlemine

[![Erinevate LLM-ide uurimine ja võrdlemine](../../../translated_images/et/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Klõpsake ülaloleval pildil, et vaadata selle õppetunni videot_

Eelmises õppetunnis nägime, kuidas generatiivne tehisintellekt muudab tehnoloogiamaastikku, kuidas suured keelemudelid (LLM-id) töötavad ja kuidas ettevõte – nagu meie idufirma – saab neid oma kasutusjuhtudel rakendada ja kasvada! Selles peatükis võrdleme ja vastandame eri tüüpi suuri keelemudeleid (LLM-e) et mõista nende plusse ja miinuseid.

Meie idufirma teekonna järgmine samm on uurida praegust LLM-ide maastikku ja mõista, millised neist sobivad meie kasutusjuhtudeks.

## Sissejuhatus

Selles õppetunnis käsitletakse järgmist:

- Praeguse maastiku eri tüüpi LLM-id.
- Erinevate mudelite katsetamine, korduv täiustamine ja võrdlemine Azure’is teie kasutusjuhtude jaoks.
- LLM-i juurutamine.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskate:

- Valida oma kasutusjuhuks sobiva mudeli.
- Mõista, kuidas mudeli jõudlust testida, täiustada ja parandada.
- Teada, kuidas ettevõtted mudeleid juurutavad.

## Eri tüüpi LLM-ide mõistmine

LLM-e saab liigitada mitmel viisil, lähtudes nende arhitektuurist, treeningandmetest ja kasutusjuhust. Nende erinevuste mõistmine aitab meie idufirmal valida olukorrale sobiva mudeli ning mõista, kuidas selle jõudlust testida, täiustada ja parandada.

LLM-mudeleid on palju eri tüüpi. Mudeli valik sõltub sellest, milleks soovite neid kasutada, millised andmed teil on, kui palju olete valmis maksma ja paljust muust.

Kui soovite kasutada mudeleid teksti, heli, video või piltide genereerimiseks ja muuks selliseks, võite valida erinevat tüüpi mudeleid.

- **Helituvastus ja kõnetuvastus**. Whisperi-laadsed mudelid on endiselt kasulikud üldotstarbelised kõnetuvastusmudelid, kuid tootmiskeskkonna jaoks on nüüd saadaval ka uuemad kõne tekstiks teisendavad mudelid, näiteks `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, ja diariseerimise variandid. Hinnake oma kasutusjuhtu silmas pidades keelte tuge, diariseerimist, reaalajatuge, latentsust ja maksumust. Lisateavet leiate [OpenAI kõne tekstiks teisendamise dokumentatsioonist](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Piltide genereerimine**. DALL-E ja Midjourney on tuntud piltide genereerimise võimalused, kuid praegused OpenAI pildiliidesed keskenduvad GPT Image’i mudelitele, näiteks `gpt-image-2`, samas kui levinud valikute hulka kuuluvad ka Stable Diffusioni, Imageni, Fluxi ja teiste mudeliperede mudelid. Võrrelge viiba järgimist, redigeerimise tuge, stiili juhtimist, ohutusnõudeid ja litsentsitingimusi. Lisateavet leiate [OpenAI piltide genereerimise juhendist](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) ja selle õppekava 9. peatükist.

- **Teksti genereerimine**. Tekstimudelite hulka kuuluvad nüüd tipptasemel mudelid, arutlusmudelid, väiksemad ja väikese latentsusega mudelid ning avatud kaaludega mudelid. Praeguste näidete hulka kuuluvad OpenAI GPT-5.x mudelid, Anthropic Claude 4.x mudelid, Google Gemini 3.x mudelid, Meta Llama 4 mudelid ja Mistrali mudelid. Ärge tehke valikut ainult väljalaskekuupäeva või hinna põhjal; võrrelge ülesande kvaliteeti, latentsust, kontekstiakent, tööriistade kasutamist, ohutuskäitumist, piirkondlikku kättesaadavust ja kogukulu. Hea koht mudelite võrdlemiseks on [Microsoft Foundry mudelikataloog](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) kus saab võrrelda Azure’is saadaolevaid mudeleid.

- **Multimodaalsus**. Paljud praegused mudelid suudavad töödelda enamat kui teksti. Mõned võtavad sisendina vastu pilte, heli või videot; mõned saavad kasutada tööriistu; spetsialiseeritud mudelid suudavad aga pilte, heli või videot genereerida. Näiteks toetavad praegused OpenAI mudelid teksti- ja pildisisendit, Gemini mudelid võivad olenevalt variandist toetada teksti, koodi, pildi, heli ja video sisendit ning Llama 4 Scout ja Maverick on avatud kaaludega algupäraselt multimodaalsed mudelid. Enne mudeli ümber töövoo loomist kontrollige alati mudelikaardilt toetatud sisend- ja väljundmodaliteete.

Mudeli valimine annab teile teatud põhivõimalused, kuid neist ei pruugi piisata. Sageli on teil ettevõttespetsiifilisi andmeid, mida peate kuidagi LLM-ile edastama. Selleks on mitu võimalust, millest räägime järgmistes jaotistes.

### Alusmudelid ja LLM-id

Mõiste „alusmudel” [võtsid kasutusele Stanfordi teadlased](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) ning defineerisid selle kui tehisintellekti mudeli, mis vastab teatud kriteeriumidele, näiteks:

- **Neid treenitakse juhendamata või isejuhendatud õppe abil**, ehk neid treenitakse märgendamata multimodaalsete andmete põhjal ning nende treenimiseks pole vaja andmeid käsitsi annoteerida ega märgendada.
- **Need on väga suured mudelid**, mis põhinevad väga sügavatel närvivõrkudel ja mida on treenitud miljardite parameetritega.
- **Tavaliselt on need mõeldud teiste mudelite „aluseks”**, ehk neid saab kasutada lähtepunktina teiste mudelite loomiseks, näiteks peenhäälestuse abil.

![Alusmudelid ja LLM-id](../../../translated_images/et/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Pildi allikas: [Alusmudelite ja suurte keelemudelite põhjalik juhend | autor Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Selle erinevuse täpsustamiseks vaatleme ajaloolise näitena ChatGPT-d. ChatGPT varased versioonid kasutasid alusmudelina GPT-3.5 mudelit. Seejärel kasutas OpenAI vestluspõhiseid andmeid ja joondustehnikaid, et luua peenhäälestatud versioon, mis toimis vestlusolukordades, näiteks vestlusrobotites, paremini. Tänapäevased tehisintellektiteenused suunavad päringuid sageli mitme mudelivariandi vahel, mistõttu teenuse nimi ja selle aluseks oleva mudeli nimi ei pruugi olla samad.

![Alusmudel](../../../translated_images/et/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Pildi allikas: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Avatud kaaludega/avatud lähtekoodiga ja omanduslikud mudelid

Teine võimalus LLM-e liigitada on selle järgi, kas need on avatud kaaludega, avatud lähtekoodiga või omanduslikud.

Avatud lähtekoodiga ja avatud kaaludega mudelite mudelifailid on vaatamiseks, allalaadimiseks või kohandamiseks saadaval, kuid nende litsentsid erinevad. Mõned on täielikult avatud lähtekoodiga, teised aga avatud kaaludega mudelid, mille kasutamisel kehtivad piirangud. Need võivad olla kasulikud, kui ettevõte vajab juurutamise, andmete asukoha, kulude või kohandamise üle suuremat kontrolli. Enne tootmiskeskkonnas kasutamist peavad meeskonnad siiski üle vaatama litsentsitingimused, teenindamise kulud, hoolduse, turvauuendused ja hindamise kvaliteedi. Näited on [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), mõned [Mistrali mudelid](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst)ning paljud mudelid, mida majutatakse platvormil [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Omanduslikud mudelid kuuluvad teenusepakkujale ja neid majutab teenusepakkuja. Need mudelid on sageli optimeeritud hallatud tootmiskeskkonnas kasutamiseks ning võivad pakkuda tugevat tuge, ohutussüsteeme, tööriistade integratsiooni ja skaleeritavust. Kliendid ei saa aga tavaliselt mudelite kaale uurida ega muuta ning peavad üle vaatama teenusepakkuja privaatsuse, andmete säilitamise, nõuetele vastavuse ja lubatud kasutuse tingimused. Näited on [OpenAI mudelid](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst)ja [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Manustused, piltide genereerimine ning teksti ja koodi genereerimine

LLM-e saab liigitada ka nende genereeritava väljundi järgi.

Manustused on mudelite loodud arvulised esitusviisid, milleks tekst teisendatakse. Need hõlbustavad masinatel sõnade ja lausete vaheliste seoste mõistmist ning neid saab kasutada teiste mudelite sisendina, näiteks klassifitseerimis- või klasterdamismudelite puhul, mis toimivad arvandmetega paremini. Manustusmudeleid kasutatakse sageli ülekandeõppes: mudel treenitakse ülesande jaoks, mille kohta on palju andmeid, ning seejärel mudeli kaalud (manustused) kasutatakse uuesti muude järgnevate ülesannete jaoks. Selle kategooria üks näide on [OpenAI manustused](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Manustus](../../../translated_images/et/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Piltide genereerimise mudelid genereerivad pilte. Neid kasutatakse sageli piltide redigeerimiseks, sünteesimiseks ja teisendamiseks. Piltide genereerimise mudeleid treenitakse sageli suurte pildiandmestike, näiteks [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst)põhjal ning neid saab kasutada uute piltide genereerimiseks või olemasolevate piltide redigeerimiseks, kasutades näiteks pildi täitmise, ülieraldusvõime suurendamise ja värvimise tehnikaid. Näited on [GPT Image’i mudelid](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [Stable Diffusioni mudelid](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst)ja Imageni mudelid.

![Piltide genereerimine](../../../translated_images/et/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Teksti ja koodi genereerimise mudelid genereerivad teksti või koodi. Neid kasutatakse sageli teksti kokkuvõtmiseks, tõlkimiseks ja küsimustele vastamiseks. Teksti genereerimise mudeleid treenitakse sageli suurte tekstiandmestike, näiteks [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst)põhjal ning neid saab kasutada uue teksti genereerimiseks või küsimustele vastamiseks. Koodi genereerimise mudeleid, näiteks [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst)treenitakse sageli suurtel koodiandmestikel, näiteks GitHubi andmetel, ning neid saab kasutada uue koodi genereerimiseks või olemasoleva koodi vigade parandamiseks.

![Teksti ja koodi genereerimine](../../../translated_images/et/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Kodeerija-dekooder ja ainult dekooder

LLM-ide eri arhitektuuritüüpide kirjeldamiseks kasutame analoogiat.

Kujutage ette, et teie juht andis teile ülesande koostada õpilastele viktoriin. Teil on kaks kolleegi: üks vastutab sisu loomise ja teine selle ülevaatamise eest.

Sisu looja sarnaneb ainult dekooderiga mudeliga: ta saab vaadata teemat, näha, mida olete juba kirjutanud, ja jätkata sisu loomist selle konteksti põhjal. Sellised mudelid sobivad hästi kaasahaarava ja informatiivse sisu kirjutamiseks, kuid pole alati parim valik, kui ülesandeks on ainult teabe klassifitseerimine, otsimine või kodeerimine. Ainult dekooderiga mudelite perekondade näited on GPT ja Llama mudelid.

Ülevaataja sarnaneb ainult kodeerijaga mudeliga: ta vaatab kursuse sisu ja vastuseid, märkab nendevahelisi seoseid ning mõistab konteksti, kuid ei ole hea sisu genereerimises. Ainult kodeerijaga mudeli näide on BERT.

Kujutage ette, et meil on ka keegi, kes saaks viktoriini nii koostada kui ka üle vaadata. See oleks kodeerija-dekooderiga mudel. Näited on BART ja T5.

### Teenus ja mudel

Räägime nüüd teenuse ja mudeli erinevusest. Teenus on pilveteenusepakkuja pakutav toode, mis koosneb sageli mudelite, andmete ja muude komponentide kombinatsioonist. Mudel on teenuse põhikomponent ning sageli alusmudel, näiteks LLM.

Teenused on sageli optimeeritud tootmiskeskkonnas kasutamiseks ja neid on graafilise kasutajaliidese kaudu tihti lihtsam kasutada kui mudeleid. Teenused pole aga alati tasuta ning nende kasutamiseks võib olla vaja tellimust või maksta tasu. Vastutasuks saab kasutada teenuse omaniku seadmeid ja ressursse, kulusid optimeerida ning hõlpsasti skaleerida. Üks teenuse näide on [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), mis pakub kasutuspõhist hinnastust, mille puhul võetakse kasutajatelt tasu vastavalt teenuse kasutamise mahule. Azure OpenAI Service pakub lisaks mudelite võimalustele ka ettevõttetaseme turvalisust ja vastutustundliku tehisintellekti raamistikku.

Mudelid on närvivõrkude artefaktid: parameetrid, kaalud, arhitektuur, tokeniseerija ja toetav konfiguratsioon. Mudeli käitamine kohalikus või privaatses keskkonnas eeldab sobivat riistvara, teenindustaristut, seiret ning sobivat avatud lähtekoodiga/avatud kaaludega mudeli litsentsi või ärilitsentsi. Avatud kaaludega mudeleid, nagu Llama 4 või Mistrali mudelid, saab ise majutada, kuid selleks on siiski vaja arvutusvõimsust ja tehnilist asjatundlikkust.

## Erinevate mudelite testimine ja korduv täiustamine, et mõista nende jõudlust Azure’is

Kui meie meeskond on tutvunud praeguse LLM-ide maastikuga ja leidnud oma olukordade jaoks sobivad kandidaadid, on järgmine samm katsetada neid oma andmete ja töökoormusega. See on korduv protsess, mis toimub katsete ja mõõtmiste abil.
Enamik mudeleid, mida eelmistes lõikudes mainisime (OpenAI mudelid, avatud kaaludega mudelid, nagu Llama 4 ja Mistral, ning Hugging Face’i mudelid) on saadaval teenuses [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), endise nimega Azure AI Studio/Azure AI Foundry on ühtne Azure’i platvorm tehisintellektirakenduste ja agentide loomiseks. See aitab arendajatel hallata elutsüklit alates katsetamisest ja hindamisest kuni juurutamise, seire ja juhtimiseni. Microsoft Foundry mudelikataloog võimaldab kasutajal:

- Leida kataloogist huvipakkuva alusmudeli, sealhulgas Azure’i müüdavad mudelid ning partnerite ja kogukonna pakkujate mudelid. Kasutajad saavad filtreerida ülesande, pakkuja, litsentsi, juurutusvõimaluse või nime järgi.

![Mudelikataloog](../../../translated_images/et/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Vaadata mudelikaarti, sealhulgas kasutusotstarbe ja treeningandmete üksikasjalikku kirjeldust, koodinäiteid ning sisemise hindamisteegi hindamistulemusi.

![Mudelikaart](../../../translated_images/et/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Võrrelda valdkonnas saadaolevate mudelite ja andmestike võrdlusnäitajaid, et teha kindlaks, milline neist vastab ettevõtte vajadustele, kasutades [mudelite võrdlusnäitajate](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) paani.

![Mudelite võrdlusnäitajad](../../../translated_images/et/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Peenhäälestada toetatud mudeleid kohandatud treeningandmetel, et parandada mudeli jõudlust kindla töökoormuse korral, kasutades Microsoft Foundry katsetamis- ja jälgimisvõimalusi.

![Mudeli peenhäälestus](../../../translated_images/et/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Juurutada algne eeltreenitud mudel või selle peenhäälestatud versioon kaugasukoha reaalaja järelduspunkti, kasutades hallatud arvutusressursse või serverita juurutusvõimalusi, et rakendused saaksid seda kasutada.

![Mudeli juurutamine](../../../translated_images/et/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Kõik kataloogis olevad mudelid pole praegu peenhäälestuseks/ega tarbimispõhiseks juurutamiseks saadaval. Mudeli võimaluste ja piirangute kohta leiate üksikasju mudelikaardilt.

## LLM-i tulemuste parandamine

Oleme oma idufirmatiimiga uurinud eri tüüpi LLM-e ja pilveplatvormi (Microsoft Foundry) abil, mis võimaldab meil võrrelda eri mudeleid, hinnata neid katseandmetel, parandada jõudlust ja juurutada neid järelduspunktidesse.

Millal peaks aga kaaluma mudeli peenhäälestamist, mitte eeltreenitud mudeli kasutamist? Kas on muid viise mudeli jõudluse parandamiseks kindlate töökoormuste korral?

Ettevõte saab LLM-ilt vajalike tulemuste saamiseks kasutada mitut lähenemisviisi. LLM-i tootmiskeskkonnas juurutamisel saab valida eri tüüpi ja erineva treenitustasemega mudeleid, mille keerukus, maksumus ja kvaliteet erinevad. Siin on mõned lähenemisviisid:

- **Kontekstiga viipade koostamine**. Eesmärk on anda viiba koostamisel piisavalt konteksti, et saada soovitud vastused.

- **Otsinguga täiendatud genereerimine (RAG)**. Teie andmed võivad näiteks asuda andmebaasis või veebiteenuse lõpp-punktis. Selleks et need andmed või nende alamhulk oleksid viiba koostamise ajal kaasatud, saate asjakohased andmed hankida ja lisada need kasutaja viiba osaks.

- **Peenhäälestatud mudel**. Siin treenisite mudelit oma andmetel edasi, mis muutis selle täpsemaks ja teie vajadustele paremini vastavaks, kuid see võib olla kulukas.

![LLM-ide juurutamine](../../../translated_images/et/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Pildi allikas: [Neli viisi, kuidas ettevõtted LLM-e juurutavad | Fiddler AI ajaveeb](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Kontekstiga viipade koostamine

Eeltreenitud LLM-id toimivad üldiste loomuliku keele ülesannete puhul väga hästi ka lühikese viibaga, näiteks täiendamist vajava lause või küsimusega – seda nimetatakse „nullnäitega“ õppeks.

Mida täpsemalt kasutaja oma päringu sõnastab, lisades üksikasjaliku ülesande ja näiteid – ehk konteksti –, seda täpsem ja kasutaja ootustele vastavam on vastus. Kui viip sisaldab ainult üht näidet, räägime „ühenäitelisest“ õppest; mitme näite korral „väheste näidetega“ õppest.
Kontekstiga viipade koostamine on kõige kulutõhusam viis alustamiseks.

### Otsinguga täiendatud genereerimine (RAG)

LLM-id saavad vastuse genereerimiseks kasutada ainult andmeid, mida kasutati nende treenimisel. See tähendab, et nad ei tea midagi faktidest, mis ilmnesid pärast treenimist, ega pääse ligi mitteavalikule teabele (näiteks ettevõtte andmetele).
Seda saab lahendada RAG-i abil. See tehnika täiendab viipa väliste andmetega, mis esitatakse dokumendilõikudena, arvestades viiba pikkuse piiranguid. Seda toetavad vektorandmebaaside tööriistad (näiteks [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) mis hangivad eri etteantud andmeallikatest kasulikud lõigud ja lisavad need viiba konteksti.

See tehnika on väga kasulik siis, kui ettevõttel pole LLM-i peenhäälestamiseks piisavalt andmeid, aega ega ressursse, kuid ta soovib siiski konkreetse töökoormuse jõudlust parandada ning vähendada hallutsineeritud, aegunud või põhjendamata vastuste riski.

### Peenhäälestatud mudel

Peenhäälestamine on siirdeõpet kasutav protsess, mille käigus mudel „kohandatakse“ järgnevaks ülesandeks või kindla probleemi lahendamiseks. Erinevalt väheste näidetega õppest ja RAG-ist luuakse selle tulemusena uus mudel, mille kaalud ja nihked on uuendatud. Selleks on vaja treeningnäiteid, millest igaüks koosneb ühest sisendist ((viibast)) ja sellega seotud väljundist ((vastusest).).
Seda lähenemisviisi tasub eelistada järgmistel juhtudel:

- **Väiksemate, kindla ülesande jaoks mõeldud mudelite kasutamine**. Ettevõte soovib suure ja tipptasemel mudeli korduva viipamise asemel peenhäälestada väiksemat mudelit kitsa ülesande jaoks, et saada kulutõhusam ja kiirem lahendus.

- **Latentsusega arvestamine**. Latentsus on konkreetse kasutusjuhtumi puhul oluline, mistõttu ei saa kasutada väga pikki viipasid, või ei mahu mudelile õpetatavate näidete arv viiba pikkuse piirangu sisse.

- **Püsiva käitumise kohandamine**. Ettevõttel on palju kvaliteetseid näiteid ja ta soovib, et mudel järgiks järjepidevalt ülesande mustrit, väljundvormingut, tooni või valdkonnapõhist stiili. Kui peamine probleem on värsked faktid või sageli muutuv privaatne teave, kasutage RAG-i, selle asemel et loota üksnes peenhäälestamisele.

### Treenitud mudel

LLM-i nullist treenimine on kahtlemata kõige keerulisem ja nõudlikum lähenemisviis, mis vajab tohutul hulgal andmeid, oskuslikke spetsialiste ja sobivat arvutusvõimsust. Seda võimalust tasub kaaluda ainult siis, kui ettevõttel on valdkonnapõhine kasutusjuhtum ja suur hulk selle valdkonnaga seotud andmeid.

## Teadmiste kontroll

Milline lähenemisviis võiks aidata LLM-i vastuste kvaliteeti parandada?

1. Kontekstiga viipade koostamine
1. RAG
1. Peenhäälestatud mudel

V: Abiks võivad olla kõik kolm. Alustage kiirete paranduste saamiseks viipade koostamisest ja konteksti lisamisest ning kasutage RAG-i siis, kui mudel vajab värskeid fakte või ettevõtte privaatseid andmeid. Valige peenhäälestamine, kui teil on piisavalt kvaliteetseid näiteid ja soovite, et mudel järgiks järjepidevalt ülesannet, vormingut, tooni või valdkonnale omast mustrit.

## 🚀 Väljakutse

Lugege lähemalt, kuidas saate [RAG-i kasutada](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) oma ettevõttes.

## Tubli töö! Jätkake õppimist

Pärast selle õppetüki läbimist tutvuge meie [generatiivse tehisintellekti õppekogumikuga](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) et oma teadmisi generatiivsest tehisintellektist edasi täiendada!

Liikuge edasi 3. õppetüki juurde, kus vaatame, kuidas [generatiivset tehisintellekti vastutustundlikult arendada](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->