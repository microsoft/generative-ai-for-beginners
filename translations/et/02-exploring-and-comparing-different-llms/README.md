# Erinevate LLM-ide uurimine ja võrdlemine

[![Erinevate LLM-ide uurimine ja võrdlemine](../../../translated_images/et/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Klõpsake üleval oleval pildil, et vaadata selle tunni videot_

Eelmise tunni põhjal oleme näinud, kuidas generatiivne tehisintellekt muudab tehnoloogiaalast maastikku, kuidas toimivad suured keelemudelid (LLMid) ja kuidas äriüksus – nagu meie idufirma – saab neid oma kasutusjuhtumite jaoks rakendada ja kasvada! Selles peatükis võrdleme ja vastandame erinevat tüüpi suuri keelemudeleid (LLMs), et mõista nende plusse ja miinuseid.

Järgmine samm meie idufirma teekonnal on uurida praegust LLM-ide maastikku ja mõista, millised neist sobivad meie kasutusjuhtumiks.

## Sissejuhatus

See tund hõlmab:

- Erinevad LLM-tüübid praegusel maastikul.
- Mudelite testimine, iteratsioon ja võrdlus teie kasutusjuhtumi jaoks Azure’is.
- Kuidas LLM-i juurutada.

## Õpieesmärgid

Selle tunni läbimisel saate:

- Valida oma kasutusjuhtumi jaoks sobiv mudel.
- Mõista, kuidas testida, itereerida ja mudeli jõudlust parandada.
- Teada, kuidas ettevõtted mudeleid juurutavad.

## Mõista erinevaid LLM-tüüpe

LLM-e saab kategooriateks jaotada nende arhitektuuri, treeningandmete ja kasutusjuhtumi põhjal. Nende erinevuste mõistmine aitab meie idufirmal valida olukorrale sobivaima mudeli ja aru saada, kuidas testida, itereerida ja jõudlust parandada.

On palju erinevaid LLM-mudeleid, mudeli valik sõltub sellest, milleks neid kasutatakse, teie andmetest, sellest, kui palju olete valmis maksma, ja muudest teguritest.

Sõltuvalt sellest, kas soovite mudeleid kasutada teksti, heli, video, pildi genereerimiseks jne, võib valida erineva tüübi.

- **Heli ja kõnetuvastus**. Whisper-tüüpi mudelid on endiselt kasulikud üldotstarbelised kõnetuvastusmudelid, kuid tootmises valitakse ka uuemaid kõnelt tekstiks mudeleid nagu `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` ja diariseerimisvariandid. Hinnake keelekatvust, diariseerimist, reaalajas tuge, latentsust ja kulusid oma stsenaariumis. Lisateabe leiate [OpenAI kõnelt tekstiks dokumentatsioonist](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Pildigeneratsioon**. DALL-E ja Midjourney on tuntud pildigeneratsiooni valikud, kuid praegused OpenAI pildirakenduse API-d keskenduvad GPT pildimudelitele nagu `gpt-image-2`, samal ajal kui Stable Diffusion, Imagen, Flux ja teised mudelisarjad on samuti tavalised valikud. Võrrelge käsuviite täpsust, redigeerimistuge, stiilikontrolli, turvanõudeid ja litsentsimist. Lisateavet leiate [OpenAI pildigeneratsiooni juhendist](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) ja selle õppekava 9. peatükist.

- **Teksti genereerimine**. Tekstimudelid hõlmavad nüüd tipptasemel mudeleid, põhjendusmudeleid, väikse latentsusega mudeleid ja avatud kaaludega mudeleid. Praegused näited on OpenAI GPT-5.x mudelid, Anthropic Claude 4.x mudelid, Google Gemini 3.x mudelid, Meta Llama 4 mudelid ja Mistral mudelid. Ärge valige ainult väljaandmise kuupäeva või hinna järgi; võrrelge ülesande kvaliteeti, latentsust, kontekstiakent, tööriistade kasutamist, turvalisuse käitumist, piirkondlikku saadavust ja kogu kulu. [Microsoft Foundry mudelikataloog](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) on hea koht Azure'is saadaolevate mudelite võrdlemiseks.

- **Mitmemodaalsus**. Paljud praegused mudelid saavad töödelda rohkem kui ainult teksti. Mõned aktsepteerivad pildi-, heli- või video sisendit; mõned saavad kutsuda tööriistu; ja spetsialiseeritud mudelid saavad genereerida pilte, heli või videot. Näiteks toetavad praegused OpenAI mudelid teksti ja pildi sisendit, Gemini mudelid toetavad sõltuvalt variandist teksti, koodi, pilti, heli ja videot ning Llama 4 Scout ja Maverick on avatud kaaludega loomupäraselt mitmemodaalsed mudelid. Enne töövoo ehitamist kontrollige alati iga mudeli kaardilt toetatud sisenemis- ja väljundmoodaalsusi.

Mudeli valimine tähendab, et saate mõned põhifunktsioonid, mis võivad siiski mitte piisata. Sageli on teil ettevõttes spetsiifilised andmed, millest peate LLM-ile kuidagi rääkima. Selleks on mitu erinevat valikut, neist tuleb juttu järgmistes jaotistes.

### Põhimudelite ja LLM-ide võrdlus

Mõistet Põhimudel [kasutasid Stanfordi teadlased](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) ja defineerisid selle kui AI mudel, mis järgib teatud kriteeriume, näiteks:

- **Neid treenitakse järelevalveta või enesejuhitud õppe abil**, mis tähendab, et neid treenitakse märgistamata mitmemodaalsete andmete peal ning nende treeninguks ei ole vaja inimeste annotatsiooni ega märgistamist.
- **Need on väga suured mudelid**, põhinedes väga sügavatel närvivõrkudel, mida on treenitud miljardite parameetritega.
- **Tavaliselt on neid mõeldud alusteks teiste mudelite jaoks**, mida saab peenhäälestada, et ehitada nende peale teisi mudeleid.

![Põhimudelid versus LLM-id](../../../translated_images/et/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Pildi allikas: [Essential Guide to Foundation Models and Large Language Models | autor Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Selle eristuse selgitamiseks võtame ajaloolise näitena ChatGPT. Varasemad ChatGPT versioonid kasutasid baasina GPT-3.5 mudelit. OpenAI kasutas seejärel vestluspõhiseid andmeid ja joondustehnikaid, et luua peenhäälestatud versioon, mis toimis paremini vestlussituatsioonides, nagu chatbotid. Kaasaegsed tehisintellekti teenused suunavad sageli mitme mudelivariandi vahel, nii et teenuse nimi ja põhimudel ei ole alati samad.

![Põhimudel](../../../translated_images/et/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Pildi allikas: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Avatud kaalude/avatud lähtekoodi versus patenteeritud mudelid

Teine viis LLM-ide kategoriseerimiseks on see, kas need on avatud kaaludega, avatud lähtekoodiga või patenteeritud.

Avatud lähtekoodi ja avatud kaaludega mudelid võimaldavad mudeli artefakte uurida, alla laadida või kohandada, kuid nende litsentsid erinevad. Mõned on täielikult avatud lähtekoodiga, teised avatud kaaludega mudelid koos kasutuspiirangutega. Need võivad olla kasulikud, kui ettevõte vajab suuremat kontrolli juurutamise, andmete paiknemise, kulude või kohandamise üle. Kuid meeskonnad peavad enne tootmiskasutusse võttu alati läbi vaatama litsentsitingimused, teeninduskulud, hoolduse, turvavärskendused ja hindamiskvaliteedi. Näited on [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), mõned [Mistrali mudelid](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst) ja paljud mudelid, mis on hostitud [Hugging Face’is](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Patenteeritud mudelid kuuluvad ja neid haldab teenusepakkuja. Need mudelid on sageli optimeeritud hallatud tootmiskasutuseks ning pakuvad tugevat tuge, turvasüsteeme, tööriistade integratsiooni ja ulatust. Kuid kliendid ei saa tavaliselt mudeli kaaludele ligi ega neid muuta ning nad peavad vaatama teenusepakkuja tingimusi privaatsuse, säilitamise, vastavuse ja lubatud kasutuse kohta. Näited on [OpenAI mudelid](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst) ja [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Embedding ehk sisendvektorite genereerimine versus pildigeneratsioon versus teksti- ja koodigeneratsioon

LLM-e võib kategoriseerida ka selle põhjal, millist väljundit nad genereerivad.

Sisendvektorid on mudelid, mis suudavad teksti konverteerida numbrilisse vormi, mida nimetatakse embedding-uks ehk sisendvektoriks, mis on sisendteksti numbriline esitus. Embedding’d lihtsustavad masinatele sõnade või lausetevaheliste seoste mõistmist ning seda väljundit saab kasutada teiste mudelite, näiteks klassifitseerimis- või klasterdamismudelite sisendina, millel on parem jõudlus numbriliste andmete töötlemisel. Embedding-mudeleid kasutatakse sageli ülekandeõppes, kus mudel ehitatakse ümber liigülesande jaoks, millel on palju andmeid, ning seejärel kasutatakse mudeli kaalusid (embedding’e) uuesti teistes alamülesannetes. Selle kategooria näide on [OpenAI embedding’id](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Embedding](../../../translated_images/et/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Pildigeneratsiooni mudelid on mudelid, mis genereerivad pilte. Neid kasutatakse tihti piltide redigeerimiseks, sünteesimiseks ja teisendamiseks. Pildigeneratsiooni mudeleid treenitakse sageli suurte pildiainejooksude peal, nagu [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), ning neid saab kasutada uute piltide loomiseks või olemasolevate piltide muutmiseks, näiteks inpainting, superresolutsiooni ja värvimise tehnikaid kasutades. Näited on [GPT pildimudelid](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [Stable Diffusion mudelid](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst) ja Imagen mudelid.

![Pildigeneratsioon](../../../translated_images/et/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Teksti- ja koodigeneratsiooni mudelid on mudelid, mis genereerivad teksti või koodi. Neid kasutatakse tihti tekstide kokkuvõtmiseks, tõlkimiseks ja küsimustele vastamiseks. Tekstigeneratsiooni mudeleid treenitakse suurte tekstikogumite peal, nagu [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), ning neid saab kasutada uue teksti genereerimiseks või küsimustele vastamiseks. Koodigeneratsiooni mudelid, nagu [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), on treenitud suurte koodikogumike peal, näiteks GitHubis, ning neid saab kasutada uue koodi kirjutamiseks või olemasolevates koodides vigade parandusena.

![Teksti ja koodi genereerimine](../../../translated_images/et/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Kodeerija–dekodeerija versus ainult dekodeerija

Räägime erinevatest LLM-arhitektuuri tüüpidest analoogia abil.

Kujutage ette, et teie juhi ülesandeks on teha viktoriin õpilastele. Teil on kaks kolleegi; üks loob sisu ja teine vaatab selle üle.

Sisulooja on nagu ainult dekodeerija mudel: ta vaatab teemat, näeb, mida juba kirjutatud on, ja jätkab sisu genereerimist selle konteksti põhjal. Nad on väga head kaasahaarava ja informatiivse sisu kirjutamisel, kuid ei ole alati parim valik, kui ülesandeks on ainult klassifitseerimine, taastamine või info kodeerimine. Ainult dekodeerija mudeliperekondade näited on GPT ja Llama mudelid.

Ülevaataja on nagu ainult kodeerija mudel: ta vaatab kirjutatud kursust ja vastuseid, märkab nende omavahelist seost ja mõistab konteksti, kuid ei ole hea sisu genereerija. Kodeerija ainult mudeli näide on BERT.

Kujutage ette, et meil võib olla keegi, kes suudab nii viktoriini luua kui ka üle vaadata – see on kodeerija-dekodeerija mudel. Näideteks on BART ja T5.

### Teenus versus mudel

Nüüd räägime teenuse ja mudeli erinevusest. Teenus on pilveteenuse pakkuja pakutav toode, tihti kombinatsioon mudelitest, andmetest ja muudest komponentidest. Mudel on teenuse põhikomponent, tihti põhimudel nagu LLM.

Teenused on sageli optimeeritud tootmiskasutuseks ja neid on tihti lihtsam kasutada kui mudeleid graafilise kasutajaliidese kaudu. Kuid teenused pole alati tasuta ning võivad nõuda tellimust või tasu kasutamise eest, võimaldades kasutada teenuse omaniku seadmeid ja ressursse, optimeerides kulusid ja võimaldades hõlpsat skaleerimist. Näiteks on [Azure OpenAI teenus](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), mis pakub tasu vastavalt kasutusele plaani, kus kasutajatelt võetakse tasu proportsionaalselt teenuse kasutamise ulatusega. Azure OpenAI teenus pakub ka ettevõtte tasemel turvalisust ja vastutustundliku tehisintellekti raamistiku mudelite võimete peal.

Mudelid on närvivõrgu artefaktid: parameetrid, kaalud, arhitektuur, tokeniseerija ja tugikonfiguratsioon. Mudeli kohalikuks või privaatseks jooksutamiseks on vaja sobivat riistvara, teenindusinfrastruktuuri, jälgimist ning kas ühilduvat avatud lähtekoodi/kaalude litsentsi või ärilist litsentsi. Avatud kaaludega mudelid nagu Llama 4 või Mistral mudelid saab self-hostida, kuid need nõuavad siiski arvutusvõimsust ja operatiivset ekspertiisi.

## Kuidas testida ja iteratsioonidega erinevate mudelite jõudlust mõista Azure’is

Kui meie meeskond on uurinud praegust LLM-ide maastikku ja leidnud mõningad head kandidaadid oma stsenaariumite jaoks, on järgmine samm neid testida oma andmete ja töökoormuse peal. See on iteratiivne protsess, mis põhineb eksperimentidel ja mõõtmistel.
Enamik mudeleid, mida eelnevalt mainiti (OpenAI mudelid, avatud kaaludega mudelid nagu Llama 4 ja Mistral, ning Hugging Face mudelid), on saadaval [Microsoft Foundry mudelites](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), varem Azure AI Studio/Azure AI Foundry, on ühtne Azure platvorm AI rakenduste ja agentide loomiseks. See aitab arendajatel hallata elutsüklit alates katsetamisest ja hindamisest kuni juurutamise, jälgimise ja halduseni. Microsoft Foundry mudelikataloog võimaldab kasutajal:

- Leida kataloogist huvipakkuv põhimudel, kaasa arvatud Azure’i müüdavad mudelid ning partnerite ja kogukonna pakutavad mudelid. Kasutajad saavad filtreerida ülesande, pakkuja, litsentsi, juurutamisvaliku või nime järgi.

![Mudelide kataloog](../../../translated_images/et/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Vaadata mudelikaarti, sealhulgas üksikasjalikku kirjeldust kavandatud kasutusest ja treeningandmetest, koodinäidiseid ja hindamistulemusi sisemise hindamise teegis.

![Mudelikaart](../../../translated_images/et/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Võrrelda tööstusharu olemasolevate mudelite ja andmekogumitega seotud võrdlusaluseid, et hinnata, milline mudel sobib äristsenaariumiga, kasutades [Mudelivõrdlusi](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) paneeli.

![Mudelide võrdlus](../../../translated_images/et/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Peenhäälestada toetatud mudeleid kohandatud treeningandmetega, et parandada mudeli jõudlust konkreetses töökoormuses, kasutades Microsoft Foundry katsetamise ja jälgimise võimalusi.

![Mudeli peenhäälestamine](../../../translated_images/et/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Juurutada algne eeltreenitud mudel või peenhäälestatud versioon kaugloendamise reaalajas lõpp-punkti, kasutades haldatud arvutus- või serverivabu juurutamisvõimalusi, et võimaldada rakendustel seda tarbida.

![Mudeli juurutamine](../../../translated_images/et/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Kõik kataloogis olevad mudelid ei ole praegu saadaval peenhäälestamiseks ja/või tasu järgi juurutamiseks. Kontrollige mudelikaarti, et saada teavet mudeli võimekuse ja piirangute kohta.

## LLM-i tulemuste parandamine

Oleme oma idufirma meeskonnaga uurinud erinevaid LLM-e ja pilveplatvormi (Microsoft Foundry), mis võimaldab meil võrrelda erinevaid mudeleid, testandmete põhjal hinnata, parandada jõudlust ning juurutada neid järeldmispunktides.

Kuid millal tasub mudelit peenhäälestada, mitte kasutada juba eelõpetatud mudelit? Kas on olemas muid lähenemisviise mudeli jõudluse parandamiseks konkreetsetes töökoormustes?

Äridel on mitu võimalust, kuidas saada LLM-ist soovitud tulemusi. LLM-i tootmisse juurutamisel saab valida erinevat tüüpi mudeleid, mille treenitusaste, keerukus, hind ja kvaliteet erinevad. Siin on mõned erinevad lähenemisviisid:

- **Kontekstiga promptide insenerlustöö**. Idee on anda päringul piisavalt konteksti, et saada vajalikud vastused.

- **Tõmbepõhine täiendav genereerimine (Retrieval Augmented Generation, RAG)**. Sinu andmed võivad eksisteerida andmebaasis või veebipunktis, ja selleks, et need andmed või nende alamhulk oleksid päringu hetkeks kaasatud, võid sa vajalikud andmed pärida ja teha need kasutaja prompti osaks.

- **Peenhäälestatud mudel**. Siin on mudelit edasi treenitud oma andmete peal, mis teeb mudeli täpsemaks ja paremini sinu vajadustele vastavaks, kuid see võib olla kulukas.

![LLMs deployment](../../../translated_images/et/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Pildi allikas: [Four Ways that Enterprises Deploy LLMs | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Kontekstiga promptide insenerlustöö

Eelõpetatud LLMid töötavad väga hästi üldistatud loomuliku keele ülesannetes, isegi kui neid kutsuda lühikese prompti ehk näiteks lause lõpetamiseks või küsimuseks – nn “null-sõrme” (zero-shot) õppimine.

Kuid mida enam kasutaja saab oma päringut raamistada, esitledes üksikasjalikku taotlust ja näiteid – Kontekst –, seda täpsem ja kasutaja ootustele lähem on vastus. Sellisel juhul nimetatakse seda “ühe-näite õppimiseks” (one-shot learning), kui prompt sisaldab vaid ühte näidet, ja “mitme-näite õppimiseks” (few-shot learning), kui on mitu näidet.
Kontekstiga promptide insenerlustöö on kõige kulutõhusam lähenemisviis alustamiseks.

### Tõmbepõhine täiendav genereerimine (RAG)

LLM-idel on piirang, et nad saavad kasutusele võtta ainult andmeid, mida on treeningu ajal kasutatud vastuse genereerimiseks. See tähendab, et nad ei tea midagi pärast treeningut juhtunud faktidest ega pääse ligi mitteavalikele andmetele (näiteks ettevõtte andmed).
Seda piirangut saab ületada RAG-i abil, mis täiendab päringut väliste andmetega dokumentide lõikudena, arvestades prompti pikkuse piiranguid. Selle toeks on vektoriandmebaasi tööriistad (nt [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)), mis otsivad kasulikke lõike erinevatest eeldefineeritud andmeallikatest ja lisavad need prompti konteksti.

See tehnika on väga kasulik olukorras, kus ettevõttel ei ole piisavalt andmeid, aega ega ressursse LLM-i peenhäälestamiseks, kuid ta soovib siiski parandada jõudlust konkreetse töökoormuse puhul ja vähendada hallutsineeritud, aegunud või toetamatute vastuste riski.

### Peenhäälestatud mudel

Peenhäälestamine on protsess, mis kasutab ülekanneõpet (transfer learning), et “kohandada” mudelit allülesande jaoks või konkreetse probleemi lahendamiseks. Erinevalt vähese näitega õppimisest ja RAG-ist tekitab see uue mudeli, millel on uuendatud kaalud ja nihked. Selleks on vaja treeningnäidete komplekti, mis koosneb ühest sisendist (prompt) ja selle vastavast väljundist (täide).
See on eelistatud lähenemisviis, kui:

- **Kasutatakse väiksemaid spetsiifilisi mudeleid.** Ettevõte soovib peenhäälestada väiksema mudeli kitsamaks ülesandeks, mitte pidevalt suuremat laiaulatuslikku mudelit kutsuda, mis annab kulutõhusama ja kiirem lahenduse.

- **Arvestatakse latentsusaega.** Latentsusaeg on konkreetse kasutusjuhtumi puhul oluline, seega ei saa kasutada väga pikki prompt’e või mudeli õppimiseks vajalike näidete hulka ei mahu prompti pikkuse piiridesse.

- **Stabiilse käitumise kohandamine.** Ettevõttel on palju kvaliteetseid näiteid ja soovib, et mudel järgiks järjekindlalt ülesande mustrit, väljundformaat, tooni või domeenispetsiifilist stiili. Kui peamiseks probleemiks on värsked faktid või pidevalt muutuv privaatteave, siis RAG on parem valik kui tugineda ainult peenhäälestamisele.

### Treenitud mudel

LLM-i nullist treenimine on kahtlemata kõige keerulisem ja komplekssem meetod, mis nõuab tohutult andmeid, oskustega ressursse ja vastavat arvutusvõimsust. Seda varianti tasub kaaluda ainult olukorras, kus ettevõttel on domeenispetsiifiline kasutusjuhtum ja suur hulk domeenikeskseid andmeid.

## Teadmiste kontroll

Milline võiks olla hea lähenemisviis LLM-i täite tulemuste parandamiseks?

1. Kontekstiga promptide insenerlustöö
1. RAG
1. Peenhäälestatud mudel

V: Kõik kolm aitavad. Alustage kiireteks parandusteks kontektiga promptide insenerlusest ja kasutage RAG-i, kui mudel vajab värskeid fakte või ärisalajasi andmeid. Valige peenhäälestamine, kui teil on piisavalt kvaliteetseid näiteid ja mudel peab järjekindlalt jälgima ülesande, formaadi, tooni või domeenimustrit.

## 🚀 Väljakutse

Loe rohkem, kuidas saate [kasutada RAG-i](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) oma äri jaoks.

## Suurepärane töö, jätka õppimist

Pärast selle õppetüki läbimist vaata meie [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), et oma generatiivse tehisintellekti teadmisi veelgi täiendada!

Mine edasi 3. õppetükki, kus vaatleme, kuidas [ehitada generatiivset tehisintellekti vastutustundlikult](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->