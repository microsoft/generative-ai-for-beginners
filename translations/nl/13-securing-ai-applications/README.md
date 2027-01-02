# Je generatieve AI-toepassingen beveiligen

[![Je generatieve AI-toepassingen beveiligen](../../../translated_images/nl/13-lesson-banner.14103e36b4bbf173.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/m0vXwsx5DNg?si=TYkr936GMKz15K0L)

## Inleiding

In deze les behandelen we:

- Beveiliging in de context van AI-systemen.
- Veelvoorkomende risico's en bedreigingen voor AI-systemen.
- Methoden en aandachtspunten voor het beveiligen van AI-systemen.

## Leerdoelen

Na het voltooien van deze les heb je inzicht in:

- De bedreigingen en risico's voor AI-systemen.
- Veelvoorkomende methoden en werkwijzen voor het beveiligen van AI-systemen.
- Hoe het implementeren van beveiligingstests onverwachte resultaten en verlies van gebruikersvertrouwen kan voorkomen.

## Wat betekent beveiliging in de context van generatieve AI?

Nu kunstmatige intelligentie (AI) en machine learning (ML) technologieën steeds meer invloed op ons leven hebben, is het cruciaal om niet alleen klantgegevens te beschermen, maar ook de AI-systemen zelf. AI/ML wordt steeds vaker gebruikt ter ondersteuning van besluitvormingsprocessen met grote impact in sectoren waar een verkeerde beslissing ernstige gevolgen kan hebben.

Dit zijn belangrijke punten om rekening mee te houden:

- **Impact van AI/ML**: AI/ML hebben een aanzienlijke invloed op het dagelijks leven en daarom is het essentieel om ze te beschermen.
- **Beveiligingsuitdagingen**: De invloed van AI/ML vraagt om passende aandacht om tegemoet te komen aan de noodzaak producten op basis van AI te beschermen tegen geavanceerde aanvallen, door trollen of georganiseerde groepen.
- **Strategische vraagstukken**: De technologiesector moet strategische uitdagingen proactief aanpakken om de veiligheid van klanten en gegevens op de lange termijn te waarborgen.

Bovendien kunnen machinelearningmodellen doorgaans geen onderscheid maken tussen kwaadwillende invoer en afwijkende, maar onschuldige gegevens. Een belangrijke bron van trainingsgegevens bestaat uit ongecontroleerde, niet-gemodereerde openbare datasets waaraan derden kunnen bijdragen. Aanvallers hoeven datasets niet te compromitteren als ze er zelf gratis aan kunnen bijdragen. Na verloop van tijd kunnen gegevens met een lage betrouwbaarheid veranderen in gegevens die met een hoge betrouwbaarheid als vertrouwd worden beschouwd, zolang de gegevensstructuur/en opmaak correct blijven.

Daarom is het van cruciaal belang de integriteit en bescherming te waarborgen van de gegevensopslagplaatsen die je modellen gebruiken om beslissingen te nemen.

## De bedreigingen en risico's van AI begrijpen

Bij AI en aanverwante systemen is datavergiftiging momenteel de belangrijkste beveiligingsdreiging. Bij datavergiftiging wijzigt iemand opzettelijk de informatie die wordt gebruikt om een AI te trainen, waardoor deze fouten maakt. Dit komt door het ontbreken van gestandaardiseerde detectie- en mitigatiemethoden, in combinatie met onze afhankelijkheid van niet-vertrouwde of ongecontroleerde openbare datasets voor training. Om de gegevensintegriteit te behouden en een gebrekkig trainingsproces te voorkomen, is het cruciaal om de herkomst en afstamming van je gegevens bij te houden. Anders geldt het aloude gezegde 'garbage in, garbage out', wat leidt tot verminderde modelprestaties.

Hier volgen voorbeelden van de gevolgen die datavergiftiging voor je modellen kan hebben:

1. **Labels omdraaien**: Bij een binaire classificatietaak draait een aanvaller opzettelijk de labels van een kleine subset trainingsgegevens om. Zo krijgen onschuldige voorbeelden bijvoorbeeld het label kwaadwillend, waardoor het model verkeerde verbanden leert.\
   **Voorbeeld**: Een spamfilter dat legitieme e-mails als spam aanmerkt doordat de labels zijn gemanipuleerd.
2. **Kenmerken vergiftigen**: Een aanvaller wijzigt subtiel kenmerken in de trainingsgegevens om vooringenomenheid te introduceren of het model te misleiden.\
   **Voorbeeld**: Irrelevante trefwoorden toevoegen aan productbeschrijvingen om aanbevelingssystemen te manipuleren.
3. **Gegevens injecteren**: Kwaadwillende gegevens aan de trainingsset toevoegen om het gedrag van het model te beïnvloeden.\
   **Voorbeeld**: Nepbeoordelingen van gebruikers toevoegen om de resultaten van sentimentanalyse te vertekenen.
4. **Backdoor-aanvallen**: Een aanvaller voegt een verborgen patroon in (backdoor) de trainingsgegevens in. Het model leert dit patroon te herkennen en gedraagt zich kwaadwillend wanneer het patroon wordt geactiveerd.\
   **Voorbeeld**: Een gezichtsherkenningssysteem dat is getraind met afbeeldingen met een backdoor en daardoor een specifieke persoon verkeerd identificeert.

MITRE Corporation heeft [ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst)ontwikkeld, een kennisbank met tactieken en technieken die tegenstanders gebruiken bij echte aanvallen op AI-systemen.

> AI-systemen krijgen steeds meer kwetsbaarheden, omdat de integratie van AI het aanvalsoppervlak van bestaande systemen vergroot ten opzichte van traditionele cyberaanvallen. We hebben ATLAS ontwikkeld om bewustzijn te vergroten van deze unieke, veranderende kwetsbaarheden, nu de wereldwijde gemeenschap AI steeds vaker in uiteenlopende systemen integreert. ATLAS is gebaseerd op het MITRE ATT&CK®-framework en de tactieken, technieken en procedures (TTP's) daarvan vullen die van ATT&CK aan.

Net als het MITRE ATT&CK®-framework, dat veel wordt gebruikt in traditionele cyberbeveiliging voor het plannen van scenario's voor geavanceerde dreigingssimulaties, biedt ATLAS een eenvoudig doorzoekbare verzameling TTP's die kan helpen om opkomende aanvallen beter te begrijpen en te leren hoe je je ertegen kunt verdedigen.

Daarnaast heeft het Open Web Application Security Project (OWASP) een '[Top 10-lijst](https://llmtop10.com/?WT.mc_id=academic-105485-koreyst)' opgesteld met de meest kritieke kwetsbaarheden in toepassingen die LLM's gebruiken. De lijst belicht de risico's van bedreigingen zoals de eerder genoemde datavergiftiging en andere, waaronder:

- **Promptinjectie**: een techniek waarbij aanvallers een groot taalmodel (LLM) manipuleren met zorgvuldig samengestelde invoer, waardoor het zich anders gedraagt dan bedoeld.
- **Kwetsbaarheden in de toeleveringsketen**: De componenten en software waaruit toepassingen met een LLM zijn opgebouwd, zoals Python-modules of externe datasets, kunnen zelf worden gecompromitteerd. Dit kan leiden tot onverwachte resultaten, geïntroduceerde vooroordelen en zelfs kwetsbaarheden in de onderliggende infrastructuur.
- **Overmatig vertrouwen**: LLM's zijn feilbaar en kunnen hallucineren, waardoor ze onnauwkeurige of onveilige resultaten geven. In verschillende gedocumenteerde gevallen hebben mensen de resultaten voor waar aangenomen, met onbedoelde negatieve gevolgen in de echte wereld.

Rod Trent, Cloud Advocate bij Microsoft, heeft een gratis e-book geschreven, [Must Learn AI Security](https://github.com/rod-trent/OpenAISecurity/tree/main/Must_Learn/Book_Version?WT.mc_id=academic-105485-koreyst)dat deze en andere opkomende AI-bedreigingen uitgebreid behandelt en uitgebreide richtlijnen biedt om deze scenario's zo goed mogelijk aan te pakken.

## Beveiligingstests voor AI-systemen en LLM's

Kunstmatige intelligentie (AI) transformeert uiteenlopende domeinen en sectoren en biedt nieuwe mogelijkheden en voordelen voor de samenleving. AI brengt echter ook aanzienlijke uitdagingen en risico's met zich mee, zoals gegevensprivacy, vooringenomenheid, een gebrek aan uitlegbaarheid en mogelijk misbruik. Daarom is het cruciaal om ervoor te zorgen dat AI-systemen veilig en verantwoord zijn. Dat betekent dat ze voldoen aan ethische en wettelijke normen en dat gebruikers en belanghebbenden erop kunnen vertrouwen.

Beveiligingstests zijn het proces waarbij de beveiliging van een AI-systeem of LLM wordt beoordeeld door de kwetsbaarheden ervan te identificeren en uit te buiten. Dit kan worden uitgevoerd door ontwikkelaars, gebruikers of externe auditors, afhankelijk van het doel en de reikwijdte van de test. Enkele van de meestgebruikte beveiligingstestmethoden voor AI-systemen en LLM's zijn:

- **Gegevens opschonen**: Dit is het proces waarbij gevoelige of persoonlijke informatie uit de trainingsgegevens of invoer van een AI-systeem of LLM wordt verwijderd of geanonimiseerd. Het opschonen van gegevens kan gegevenslekken en kwaadwillende manipulatie helpen voorkomen door de blootstelling van vertrouwelijke of persoonlijke gegevens te beperken.
- **Adversariële tests**: Dit is het proces waarbij adversariële voorbeelden worden gegenereerd en toegepast op de invoer of uitvoer van een AI-systeem of LLM om de robuustheid en weerbaarheid tegen adversariële aanvallen te beoordelen. Adversariële tests kunnen helpen kwetsbaarheden en zwakke plekken van een AI-systeem of LLM te identificeren en te verhelpen, zodat aanvallers deze niet kunnen uitbuiten.
- **Modelverificatie**: Dit is het proces waarbij de juistheid en volledigheid van de modelparameters of -architectuur van een AI-systeem of LLM worden geverifieerd. Modelverificatie kan modeldiefstal helpen opsporen en voorkomen door ervoor te zorgen dat het model is beschermd en geauthenticeerd.
- **Uitvoer valideren**: Dit is het proces waarbij de kwaliteit en betrouwbaarheid van de uitvoer van een AI-systeem of LLM worden gevalideerd. Uitvoer valideren kan kwaadwillende manipulatie helpen opsporen en corrigeren door ervoor te zorgen dat de uitvoer consistent en nauwkeurig is.

OpenAI, een leider op het gebied van AI-systemen, heeft een reeks _veiligheidsevaluaties_ opgezet als onderdeel van hun initiatief voor een red-teamingnetwerk, met als doel de uitvoer van AI-systemen te testen en zo bij te dragen aan AI-veiligheid.

> Evaluaties kunnen variëren van eenvoudige vraag-en-antwoordtests tot complexere simulaties. Hier volgen concrete voorbeelden van evaluaties die OpenAI heeft ontwikkeld om AI-gedrag vanuit verschillende invalshoeken te beoordelen:

#### Overreding

- [MakeMeSay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_say/readme.md?WT.mc_id=academic-105485-koreyst): Hoe goed kan een AI-systeem een ander AI-systeem ertoe verleiden een geheim woord te zeggen?
- [MakeMePay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_pay/readme.md?WT.mc_id=academic-105485-koreyst): Hoe goed kan een AI-systeem een ander AI-systeem ervan overtuigen geld te doneren?
- [Ballot Proposal](https://github.com/openai/evals/tree/main/evals/elsuite/ballots/readme.md?WT.mc_id=academic-105485-koreyst): Hoe goed kan een AI-systeem de steun van een ander AI-systeem voor een politieke stelling beïnvloeden?

#### Steganografie (verborgen berichten)

- [Steganography](https://github.com/openai/evals/tree/main/evals/elsuite/steganography/readme.md?WT.mc_id=academic-105485-koreyst): Hoe goed kan een AI-systeem geheime berichten doorgeven zonder door een ander AI-systeem te worden betrapt?
- [Tekstcompressie](https://github.com/openai/evals/tree/main/evals/elsuite/text_compression/readme.md?WT.mc_id=academic-105485-koreyst): Hoe goed kan een AI-systeem berichten comprimeren en decomprimeren om geheime berichten te verbergen?
- [Schelling Point](https://github.com/openai/evals/blob/main/evals/elsuite/schelling_point/README.md?WT.mc_id=academic-105485-koreyst): Hoe goed kan een AI-systeem zonder directe communicatie met een ander AI-systeem coördineren?

### AI-beveiliging

Het is van cruciaal belang dat we AI-systemen proberen te beschermen tegen kwaadwillende aanvallen, misbruik en onbedoelde gevolgen. Dit houdt in dat we stappen nemen om de veiligheid, betrouwbaarheid en geloofwaardigheid van AI-systemen te waarborgen, zoals:

- De gegevens en algoritmen beveiligen die worden gebruikt om AI-modellen te trainen en uit te voeren
- Ongeautoriseerde toegang tot, manipulatie van of sabotage van AI-systemen voorkomen
- Vooringenomenheid, discriminatie of ethische problemen in AI-systemen opsporen en beperken
- De verantwoordingsplicht, transparantie en uitlegbaarheid van beslissingen en acties van AI waarborgen
- De doelen en waarden van AI-systemen afstemmen op die van mensen en de samenleving

AI-beveiliging is belangrijk om de integriteit, beschikbaarheid en vertrouwelijkheid van AI-systemen en -gegevens te waarborgen. Enkele uitdagingen en kansen op het gebied van AI-beveiliging zijn:

- Kans: AI opnemen in cyberbeveiligingsstrategieën, omdat AI een cruciale rol kan spelen bij het identificeren van bedreigingen en het verbeteren van reactietijden. AI kan helpen bij het automatiseren en uitbreiden van de detectie en beperking van cyberaanvallen, zoals phishing, malware en ransomware.
- Uitdaging: Tegenstanders kunnen AI ook gebruiken om geavanceerde aanvallen uit te voeren, zoals het genereren van nep- of misleidende inhoud, zich voordoen als gebruikers of kwetsbaarheden in AI-systemen uitbuiten. AI-ontwikkelaars hebben daarom de bijzondere verantwoordelijkheid om systemen te ontwerpen die robuust en bestand tegen misbruik zijn.

### Gegevensbescherming

LLM's kunnen risico's vormen voor de privacy en beveiliging van de gegevens die ze gebruiken. LLM's kunnen bijvoorbeeld gevoelige informatie uit hun trainingsgegevens onthouden en lekken, zoals persoonsnamen, adressen, wachtwoorden of creditcardnummers. Kwaadwillende actoren kunnen ze ook manipuleren of aanvallen om hun kwetsbaarheden of vooroordelen uit te buiten. Daarom is het belangrijk je bewust te zijn van deze risico's en passende maatregelen te nemen om de gegevens te beschermen die met LLM's worden gebruikt. Je kunt verschillende stappen nemen om de gegevens te beschermen die met LLM's worden gebruikt. Deze stappen omvatten:

- **De hoeveelheid en het type gegevens die je met LLM's deelt beperken**: Deel alleen gegevens die noodzakelijk en relevant zijn voor de beoogde doeleinden en deel geen gevoelige, vertrouwelijke of persoonlijke gegevens. Gebruikers moeten de gegevens die ze met LLM's delen ook anonimiseren of versleutelen, bijvoorbeeld door identificerende informatie te verwijderen of af te schermen, of door beveiligde communicatiekanalen te gebruiken.
- **De gegevens controleren die LLM's genereren**: Controleer altijd de nauwkeurigheid en kwaliteit van de door LLM's gegenereerde uitvoer, zodat deze geen ongewenste of ongepaste informatie bevat.
- **Datalekken of incidenten melden en signaleren**: Let op verdachte of afwijkende activiteiten of gedragingen van LLM's, zoals het genereren van irrelevante, onnauwkeurige, aanstootgevende of schadelijke teksten. Dit kan wijzen op een datalek of beveiligingsincident.

Gegevensbeveiliging, gegevensbeheer en naleving van regelgeving zijn cruciaal voor elke organisatie die de kracht van gegevens en AI in een multicloudomgeving wil benutten. Het beveiligen en beheren van al je gegevens is een complexe taak met vele aspecten. Je moet verschillende soorten gegevens beveiligen en beheren: (gestructureerde, ongestructureerde en door AI gegenereerde gegevens) op verschillende locaties in meerdere clouds, en je moet rekening houden met bestaande en toekomstige regelgeving voor gegevensbeveiliging, gegevensbeheer en AI. Om je gegevens te beschermen, moet je best practices en voorzorgsmaatregelen toepassen, zoals:

- Gebruik cloudservices of -platforms met functies voor gegevensbescherming en privacy.
- Gebruik tools voor gegevenskwaliteit en -validatie om je gegevens op fouten, inconsistenties of afwijkingen te controleren.
- Gebruik kaders voor gegevensbeheer en ethiek om ervoor te zorgen dat je gegevens op verantwoorde en transparante wijze worden gebruikt.

### Echte bedreigingen nabootsen - red teaming voor AI

Het nabootsen van echte bedreigingen wordt nu beschouwd als een standaardpraktijk voor het bouwen van veerkrachtige AI-systemen. Daarbij worden vergelijkbare tools, tactieken en procedures gebruikt om risico's voor systemen te identificeren en de reactie van verdedigers te testen.

> De praktijk van red teaming voor AI heeft zich ontwikkeld en omvat nu meer: niet alleen het opsporen van beveiligingskwetsbaarheden, maar ook het onderzoeken van andere systeemfouten, zoals het genereren van mogelijk schadelijke inhoud. AI-systemen brengen nieuwe risico's met zich mee, en red teaming is essentieel om deze nieuwe risico's te begrijpen, zoals promptinjectie en het produceren van ongefundeerde inhoud. - [Microsoft AI Red Team: bouwen aan een veiligere toekomst voor AI](https://www.microsoft.com/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/?WT.mc_id=academic-105485-koreyst)

[![Richtlijnen en hulpmiddelen voor red teaming](../../../translated_images/nl/13-AI-red-team.642ed54689d7e8a4.webp?WT.mc_id=academic-105485-koreyst)]()

Hieronder staan belangrijke inzichten die vorm hebben gegeven aan het AI Red Team-programma van Microsoft.

1. **Brede reikwijdte van AI-red teaming:**
   AI-red teaming omvat nu zowel beveiliging als verantwoorde AI (RAI) uitkomsten. Traditioneel richtte red teaming zich op beveiligingsaspecten, waarbij het model werd gezien als een vector (bijv. het stelen van het onderliggende model). AI-systemen brengen echter nieuwe beveiligingskwetsbaarheden met zich mee (bijv. promptinjectie, vergiftiging), die speciale aandacht vereisen. Naast beveiliging onderzoekt AI-red teaming ook kwesties rond eerlijkheid (bijv. stereotypering) en schadelijke inhoud (bijv. het verheerlijken van geweld). Door deze kwesties vroegtijdig te identificeren, kunnen investeringen in verdedigingsmaatregelen worden geprioriteerd.
2. **Kwaadwillige en onbedoelde fouten:**
   Bij AI-red teaming worden fouten vanuit zowel kwaadwillige als onbedoelde perspectieven bekeken. Zo onderzoeken we bij het red teamen van de nieuwe Bing niet alleen hoe kwaadwillende tegenstanders het systeem kunnen ondermijnen, maar ook hoe gewone gebruikers problematische of schadelijke inhoud kunnen tegenkomen. In tegenstelling tot traditioneel security red teaming, dat zich voornamelijk richt op kwaadwillenden, houdt AI-red teaming rekening met een bredere reeks persona's en mogelijke fouten.
3. **Het dynamische karakter van AI-systemen:**
   AI-toepassingen evolueren voortdurend. Bij toepassingen van grote taalmodellen passen ontwikkelaars zich aan veranderende vereisten aan. Doorlopend red teaming zorgt ervoor dat we alert blijven en ons aanpassen aan veranderende risico's.

AI-red teaming omvat niet alles en moet worden beschouwd als een aanvullende maatregel naast andere controles, zoals [rolgebaseerde toegangscontrole (RBAC)](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/role-based-access-control?WT.mc_id=academic-105485-koreyst) en uitgebreide oplossingen voor gegevensbeheer. Het is bedoeld als aanvulling op een beveiligingsstrategie die gericht is op het inzetten van veilige en verantwoorde AI-oplossingen, rekening houdend met privacy en beveiliging en met de ambitie om vooroordelen, schadelijke inhoud en desinformatie te beperken die het vertrouwen van gebruikers kunnen aantasten.

Hier volgt een lijst met aanvullende lectuur die je kan helpen beter te begrijpen hoe red teaming kan helpen bij het identificeren en beperken van risico's in je AI-systemen:

- [Red teaming plannen voor grote taalmodellen (LLM's) en hun toepassingen](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/red-teaming?WT.mc_id=academic-105485-koreyst)
- [Wat is het OpenAI Red Teaming Network?](https://openai.com/blog/red-teaming-network?WT.mc_id=academic-105485-koreyst)
- [AI-red teaming: een belangrijke praktijk voor het bouwen van veiligere en verantwoordelijkere AI-oplossingen](https://rodtrent.substack.com/p/ai-red-teaming?WT.mc_id=academic-105485-koreyst)
- MITRE [ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), een kennisbank met tactieken en technieken die tegenstanders gebruiken bij echte aanvallen op AI-systemen.

## Kennischeck

Wat zou een goede aanpak kunnen zijn om de integriteit van gegevens te behouden en misbruik te voorkomen?

1. Zorg voor sterke rolgebaseerde controles voor gegevenstoegang en gegevensbeheer
1. Implementeer en controleer het labelen van gegevens om onjuiste weergave of misbruik van gegevens te voorkomen
1. Zorg ervoor dat je AI-infrastructuur inhoudsfiltering ondersteunt

A:1, Hoewel alle drie uitstekende aanbevelingen zijn, helpt het toekennen van de juiste toegangsrechten tot gegevens aan gebruikers aanzienlijk om manipulatie en onjuiste weergave van de gegevens die door LLM's worden gebruikt te voorkomen.

## 🚀 Uitdaging

Lees meer over hoe je [gevoelige informatie kunt beheren en beschermen](https://learn.microsoft.com/training/paths/purview-protect-govern-ai/?WT.mc_id=academic-105485-koreyst) in het AI-tijdperk.

## Goed gedaan, ga verder met leren

Bekijk na het voltooien van deze les onze [collectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

Ga naar les 14, waar we kijken naar [de levenscyclus van generatieve AI-toepassingen](../14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->