# AI-toepassingen met weinig code bouwen

[![AI-toepassingen met weinig code bouwen](../../../translated_images/nl/10-lesson-banner.a01ac8fe3fd86310.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/1vzq3Nd8GBA?si=h6LHWJXdmqf6mhDg)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

## Inleiding

Nu we hebben geleerd hoe we toepassingen kunnen bouwen die afbeeldingen genereren, gaan we het hebben over ontwikkeling met weinig code. Generatieve AI kan op allerlei gebieden worden gebruikt, waaronder ontwikkeling met weinig code. Maar wat houdt ontwikkeling met weinig code in en hoe kunnen we er AI aan toevoegen?

Dankzij Low Code Development Platforms is het bouwen van apps en oplossingen eenvoudiger geworden voor zowel traditionele ontwikkelaars als niet-ontwikkelaars. Met Low Code Development Platforms kun je apps en oplossingen bouwen met weinig of geen code. Dit wordt mogelijk gemaakt door een visuele ontwikkelomgeving waarin je componenten kunt slepen en neerzetten om apps en oplossingen te bouwen. Zo kun je sneller apps en oplossingen bouwen met minder middelen. In deze les gaan we dieper in op het gebruik van ontwikkeling met weinig code en op het verbeteren ervan met AI via Power Platform.

Power Platform biedt organisaties de mogelijkheid om hun teams in staat te stellen zelf oplossingen te bouwen in een intuïtieve omgeving met weinig of geen code. Deze omgeving helpt het proces van oplossingen bouwen te vereenvoudigen. Met Power Platform kunnen oplossingen in dagen of weken worden gebouwd in plaats van maanden of jaren. Power Platform bestaat uit vijf belangrijke producten: Power Apps, Power Automate, Power BI, Power Pages en Copilot Studio.

Deze les behandelt:

- Inleiding tot generatieve AI in Power Platform
- Inleiding tot Copilot en het gebruik ervan
- Generatieve AI gebruiken om apps en flows te bouwen in Power Platform
- De AI-modellen in Power Platform begrijpen met AI Builder
- Intelligente agents bouwen met Microsoft Copilot Studio

## Leerdoelen

Na afloop van deze les kun je:

- Begrijpen hoe Copilot werkt in Power Platform.

- Een app voor het bijhouden van studentopdrachten bouwen voor onze onderwijsstartup.

- Een factuurverwerkingsflow bouwen die AI gebruikt om informatie uit facturen te halen.

- Best practices toepassen bij het gebruik van het AI-model Create Text with GPT.

- Begrijpen wat Microsoft Copilot Studio is en hoe je er intelligente agents mee bouwt.

De tools en technologieën die je in deze les gebruikt, zijn:

- **Power Apps**, voor de app voor het bijhouden van studentopdrachten, die een ontwikkelomgeving met weinig code biedt voor het bouwen van apps waarmee gegevens kunnen worden bijgehouden, beheerd en gebruikt.

- **Dataverse**, voor het opslaan van de gegevens van de app voor het bijhouden van studentopdrachten. Dataverse biedt een gegevensplatform met weinig code voor het opslaan van de appgegevens.

- **Power Automate**, voor de factuurverwerkingsflow, waarvoor je een ontwikkelomgeving met weinig code gebruikt om workflows te bouwen die het factuurverwerkingsproces automatiseren.

- **AI Builder**, voor het AI-model voor factuurverwerking, waarin je vooraf gebouwde AI-modellen gebruikt om de facturen van onze startup te verwerken.

## Generatieve AI in Power Platform

Het verbeteren van ontwikkeling en toepassingen met weinig code via generatieve AI is een belangrijk aandachtspunt voor Power Platform. Het doel is iedereen in staat te stellen AI-aangedreven apps, sites en dashboards te bouwen en processen met AI te automatiseren, _zonder expertise op het gebied van datawetenschap te vereisen_. Dit doel wordt bereikt door generatieve AI te integreren in de ontwikkelervaring met weinig code in Power Platform, in de vorm van Copilot en AI Builder.

### Hoe werkt dit?

Copilot is een AI-assistent waarmee je Power Platform-oplossingen kunt bouwen door je vereisten in een reeks gespreksstappen in natuurlijke taal te beschrijven. Je kunt bijvoorbeeld je AI-assistent vertellen welke velden je app moet gebruiken. Vervolgens maakt die zowel de app als het onderliggende gegevensmodel. Je kunt ook aangeven hoe je een flow in Power Automate wilt instellen.

Je kunt functionaliteit op basis van Copilot gebruiken als functie in de schermen van je app, zodat gebruikers via gesprekken inzichten kunnen ontdekken.

AI Builder is een AI-mogelijkheid met weinig code in Power Platform waarmee je AI-modellen kunt gebruiken om processen te automatiseren en uitkomsten te voorspellen. Met AI Builder kun je AI toevoegen aan je apps en flows die verbinding maken met gegevens in Dataverse of in verschillende cloudgegevensbronnen, zoals SharePoint, OneDrive of Azure.

Copilot is beschikbaar in alle producten van Power Platform: Power Apps, Power Automate, Power BI, Power Pages en Copilot Studio (voorheen Power Virtual Agents). AI Builder is beschikbaar in Power Apps en Power Automate. In deze les richten we ons op het gebruik van Copilot en AI Builder in Power Apps en Power Automate om een oplossing voor onze onderwijsstartup te bouwen.

### Copilot in Power Apps

Als onderdeel van Power Platform biedt Power Apps een ontwikkelomgeving met weinig code voor het bouwen van apps waarmee gegevens kunnen worden bijgehouden, beheerd en gebruikt. Het is een suite met services voor appontwikkeling, een schaalbaar gegevensplatform en de mogelijkheid om verbinding te maken met cloudservices en on-premises gegevens. Met Power Apps kun je apps bouwen die in browsers, op tablets en op telefoons werken en die je met collega's kunt delen. Power Apps maakt appontwikkeling toegankelijk voor gebruikers met een eenvoudige interface, zodat elke zakelijke gebruiker of professionele ontwikkelaar aangepaste apps kan bouwen. De appontwikkelervaring wordt ook verbeterd met generatieve AI via Copilot.

Met de AI-assistentfunctie Copilot in Power Apps kun je beschrijven wat voor app je nodig hebt en welke informatie je app moet bijhouden, verzamelen of weergeven. Copilot genereert vervolgens op basis van je beschrijving een responsieve Canvas-app. Daarna kun je de app aanpassen aan je behoeften. De AI-assistent Copilot genereert ook een Dataverse-tabel met de velden die je nodig hebt om de gegevens op te slaan die je wilt bijhouden, plus enkele voorbeeldgegevens, en stelt deze voor. Later in deze les bekijken we wat Dataverse is en hoe je het in Power Apps kunt gebruiken. Vervolgens kun je de tabel via gespreksstappen aanpassen aan je behoeften met de AI-assistentfunctie Copilot. Deze functie is direct beschikbaar op het startscherm van Power Apps.

### Copilot in Power Automate

Als onderdeel van Power Platform kunnen gebruikers met Power Automate geautomatiseerde workflows tussen toepassingen en services maken. Het helpt bij het automatiseren van repetitieve bedrijfsprocessen, zoals communicatie, gegevensverzameling en goedkeuringen. Dankzij de eenvoudige interface kunnen gebruikers met elke mate van technische vaardigheid (van beginners tot ervaren ontwikkelaars) werkzaamheden automatiseren. De workflowontwikkelervaring wordt ook verbeterd met generatieve AI via Copilot.

Met de AI-assistentfunctie Copilot in Power Automate kun je beschrijven wat voor flow je nodig hebt en welke acties je flow moet uitvoeren. Copilot genereert vervolgens een flow op basis van je beschrijving. Daarna kun je de flow aanpassen aan je behoeften. De AI-assistent Copilot genereert ook de acties die nodig zijn om de taak te automatiseren en stelt deze voor. Later in deze les bekijken we wat flows zijn en hoe je ze in Power Automate kunt gebruiken. Vervolgens kun je de acties via gespreksstappen aanpassen aan je behoeften met de AI-assistentfunctie Copilot. Deze functie is direct beschikbaar op het startscherm van Power Automate.

## Intelligente agents bouwen met Microsoft Copilot Studio

[Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio?WT.mc_id=academic-105485-koreyst) (voorheen Power Virtual Agents) is het low-codeproduct van Power Platform voor het bouwen van **AI-agents** — conversationele copilots die vragen kunnen beantwoorden, acties kunnen uitvoeren en taken namens je gebruikers kunnen automatiseren. Net als bij de rest van Power Platform bouw je deze agents in een visuele omgeving waarin natuurlijke taal vooropstaat: je beschrijft wat je wilt dat de agent doet en Copilot Studio helpt bij het opstellen van de instructies, kennis en acties.

Voor onze onderwijsstartup zou je een agent kunnen bouwen die vragen van studenten over cursussen beantwoordt, deadlines voor opdrachten controleert en zelfs een docent e-mailt — allemaal zonder code te schrijven.

Dit zijn enkele van de nieuwste mogelijkheden die Copilot Studio krachtig maken:

- **Generatieve antwoorden op basis van je kennis**. In plaats van elk gesprek handmatig op te stellen, kun je **kennisbronnen** koppelen — openbare websites, SharePoint, OneDrive, Dataverse, geüploade bestanden of bedrijfsgegevens via connectors — waarna de agent antwoorden genereert die op deze bronnen zijn gebaseerd.

- **Generatieve orkestratie**. In plaats van te vertrouwen op vaste triggerzinnen gebruikt de agent AI om een verzoek te begrijpen en dynamisch te bepalen welke kennis, onderwerpen en acties moeten worden gecombineerd om eraan te voldoen, waaronder het achtereenvolgens uitvoeren van meerdere stappen.

- **Acties en connectors**. Agents kunnen *dingen* doen, niet alleen chatten. Je kunt een agent acties geven die worden ondersteund door de meer dan 1.500 vooraf gebouwde connectors van Power Platform, Power Automate-flows, aangepaste REST API's, prompts of **Model Context Protocol (MCP-)** servers.

- **Autonome agents**. Agents zijn niet beperkt tot antwoorden in een chatvenster. Je kunt **autonome agents** bouwen die worden geactiveerd door gebeurtenissen — zoals een nieuwe e-mail, een nieuw record in Dataverse of een geüpload bestand — en vervolgens op de achtergrond handelen om een taak te voltooien.

- **Orkestratie van meerdere agents**. Agents kunnen andere agents aanroepen. Een Copilot Studio-agent kan taken overdragen aan andere agents of ermee worden uitgebreid, waaronder agents die zijn gepubliceerd naar Microsoft 365 Copilot en agents die zijn gebouwd in Microsoft Foundry.

- **Modelkeuze**. Naast de ingebouwde modellen kun je modellen uit de modelcatalogus van Microsoft Foundry gebruiken om aan te passen hoe je agent redeneert en reageert.

- **Overal publiceren**. Een gebouwde agent kan naar meerdere kanalen worden gepubliceerd — Microsoft Teams, Microsoft 365 Copilot, een website of aangepaste app en meer — waarbij beveiliging, verificatie en analyse worden beheerd via de beheeromgeving van Power Platform.

Je kunt beginnen met het bouwen van je eerste agent op [copilotstudio.microsoft.com](https://copilotstudio.microsoft.com?WT.mc_id=academic-105485-koreyst) en meer lezen in de [documentatie van Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/?WT.mc_id=academic-105485-koreyst).

## Opdracht: beheer studentopdrachten en facturen voor onze startup met Copilot

Onze startup biedt online cursussen aan studenten. De startup is snel gegroeid en heeft nu moeite om aan de vraag naar cursussen te voldoen. De startup heeft jou als Power Platform-ontwikkelaar aangenomen om een oplossing met weinig code te bouwen waarmee ze studentopdrachten en facturen kunnen beheren. De oplossing moet hen helpen studentopdrachten via een app bij te houden en te beheren en het factuurverwerkingsproces via een workflow te automatiseren. Je hebt de opdracht gekregen om generatieve AI te gebruiken om de oplossing te ontwikkelen.

Wanneer je Copilot gaat gebruiken, kun je de [Promptbibliotheek voor Copilot in Power Platform](https://github.com/pnp/powerplatform-prompts?WT.mc_id=academic-109639-somelezediko) gebruiken om aan de slag te gaan met prompts. Deze bibliotheek bevat een lijst met prompts waarmee je apps en flows kunt bouwen met Copilot. Je kunt de prompts in de bibliotheek ook gebruiken om te zien hoe je je vereisten aan Copilot kunt beschrijven.

### Bouw een app voor het bijhouden van studentopdrachten voor onze startup

De docenten van onze startup hebben moeite om studentopdrachten bij te houden. Ze gebruikten een spreadsheet om de opdrachten bij te houden, maar nu het aantal studenten is toegenomen, is dit moeilijk te beheren. Ze hebben je gevraagd een app te bouwen waarmee ze studentopdrachten kunnen bijhouden en beheren. Met de app moeten ze opdrachten kunnen toevoegen, bekijken, bijwerken en verwijderen. De app moet docenten en studenten ook in staat stellen om opdrachten te bekijken die wel en niet zijn beoordeeld.

Je bouwt de app met Copilot in Power Apps volgens de onderstaande stappen:

1. Ga naar het [Power Apps-](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) startscherm.

1. Beschrijf in het tekstvak op het startscherm de app die je wilt bouwen. Bijvoorbeeld: **_Ik wil een app bouwen om studentopdrachten bij te houden en te beheren_**. Klik op de knop **Verzenden** om de prompt naar de AI-assistent Copilot te sturen.

![Beschrijf de app die je wilt bouwen](../../../translated_images/nl/copilot-chat-prompt-powerapps.84250f341d060830.webp?WT.mc_id=academic-105485-koreyst)

1. De AI-assistent Copilot stelt een Dataverse-tabel voor met de velden die je nodig hebt om de gegevens op te slaan die je wilt bijhouden, plus enkele voorbeeldgegevens. Vervolgens kun je de tabel via gespreksstappen aanpassen aan je behoeften met de AI-assistentfunctie Copilot.

   > **Belangrijk**: Dataverse is het onderliggende gegevensplatform voor Power Platform. Het is een gegevensplatform met weinig code voor het opslaan van appgegevens. Het is een volledig beheerde service die gegevens veilig opslaat in de Microsoft Cloud en wordt ingericht binnen je Power Platform-omgeving. De service heeft ingebouwde mogelijkheden voor gegevensbeheer, zoals gegevensclassificatie, gegevensherkomst, fijnmazige toegangscontrole en meer. Je kunt hier meer lezen over Dataverse [hier](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

   ![Voorgestelde velden in je nieuwe tabel](../../../translated_images/nl/copilot-dataverse-table-powerapps.f4cc07b5d5f9327b.webp?WT.mc_id=academic-105485-koreyst)

1. Docenten willen e-mails sturen naar studenten die hun opdrachten hebben ingeleverd om hen op de hoogte te houden van de voortgang van hun opdrachten. Je kunt Copilot gebruiken om een nieuw veld aan de tabel toe te voegen waarin het e-mailadres van de student wordt opgeslagen. Je kunt bijvoorbeeld de volgende prompt gebruiken om een nieuw veld aan de tabel toe te voegen: **_Ik wil een kolom toevoegen om het e-mailadres van de student op te slaan_**. Klik op de knop **Verzenden** om de prompt naar de AI-assistent Copilot te sturen.

![Een nieuw veld toevoegen](../../../translated_images/nl/copilot-new-column.35e15ff21acaf274.webp?WT.mc_id=academic-105485-koreyst)

1. De AI-assistent Copilot genereert een nieuw veld, dat je vervolgens aan je behoeften kunt aanpassen.

1. Klik op **App maken** wanneer je klaar bent met de tabel om de app te maken.

1. De AI-assistent Copilot genereert op basis van je beschrijving een responsieve Canvas-app. Daarna kun je de app aanpassen aan je behoeften.

1. Om docenten e-mails naar studenten te laten sturen, kun je Copilot gebruiken om een nieuw scherm aan de app toe te voegen. Je kunt bijvoorbeeld de volgende prompt gebruiken om een nieuw scherm aan de app toe te voegen: **_Ik wil een scherm toevoegen om e-mails naar studenten te sturen_**. Klik op de knop **Verzenden** om de prompt naar de AI-assistent Copilot te sturen.

![Een nieuw scherm toevoegen met een promptinstructie](../../../translated_images/nl/copilot-new-screen.2e0bef7132a17392.webp?WT.mc_id=academic-105485-koreyst)

1. De AI-assistent Copilot genereert een nieuw scherm, dat je vervolgens aan je behoeften kunt aanpassen.

1. Wanneer u klaar bent met de app, klikt u op de **Save** knop om de app op te slaan.

1. Als u de app wilt delen met de docenten, klikt u op de **Share** knop en klikt u vervolgens opnieuw op de **Share** knop. U kunt de app daarna met de docenten delen door hun e-mailadressen in te voeren.

> **Uw huiswerk**: De app die u zojuist hebt gebouwd is een goed begin, maar kan worden verbeterd. Met de e-mailfunctie kunnen docenten alleen handmatig e-mails naar studenten sturen door hun e-mailadressen in te typen. Kunt u Copilot gebruiken om een automatisering te bouwen waarmee docenten automatisch e-mails naar studenten kunnen sturen wanneer zij hun opdrachten inleveren? De hint is dat u met de juiste prompt Copilot in Power Automate kunt gebruiken om dit te bouwen.

### Een tabel met factuurgegevens bouwen voor onze startup

Het financiële team van onze startup heeft moeite om facturen bij te houden. Ze gebruiken een spreadsheet om de facturen te volgen, maar nu het aantal facturen is toegenomen, is dit moeilijk te beheren geworden. Ze hebben u gevraagd een tabel te bouwen waarmee ze gegevens van ontvangen facturen kunnen opslaan, volgen en beheren. De tabel moet worden gebruikt om een automatisering te bouwen die alle factuurgegevens extraheert en in de tabel opslaat. De tabel moet het financiële team ook in staat stellen om te zien welke facturen betaald zijn en welke niet.

Het Power Platform heeft een onderliggend gegevensplatform genaamd Dataverse, waarmee u gegevens voor uw apps en oplossingen kunt opslaan. Dataverse biedt een low-codegegevensplatform voor het opslaan van appgegevens. Het is een volledig beheerde service die gegevens veilig opslaat in de Microsoft Cloud en wordt ingericht binnen uw Power Platform-omgeving. De service bevat ingebouwde mogelijkheden voor gegevensbeheer, zoals gegevensclassificatie, gegevensherkomst, fijnmazige toegangsbeheer en meer. U kunt meer lezen [over Dataverse hier](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

Waarom zouden we Dataverse gebruiken voor onze startup? De standaard- en aangepaste tabellen in Dataverse bieden een veilige, cloudgebaseerde opslagmogelijkheid voor uw gegevens. Met tabellen kunt u verschillende soorten gegevens opslaan, vergelijkbaar met het gebruik van meerdere werkbladen in één Excel-werkmap. U kunt tabellen gebruiken om gegevens op te slaan die specifiek zijn voor de behoeften van uw organisatie of bedrijf. Enkele voordelen van Dataverse voor onze startup zijn onder andere:

- **Eenvoudig te beheren**: Zowel de metagegevens als de gegevens worden in de cloud opgeslagen, dus u hoeft zich geen zorgen te maken over de details van hoe ze worden opgeslagen of beheerd. U kunt zich richten op het bouwen van uw apps en oplossingen.

- **Veilig**: Dataverse biedt een veilige, cloudgebaseerde opslagmogelijkheid voor uw gegevens. U kunt met beveiliging op basis van rollen bepalen wie toegang heeft tot de gegevens in uw tabellen en hoe zij daar toegang toe hebben.

- **Uitgebreide metagegevens**: Gegevenstypen en relaties worden rechtstreeks in Power Apps gebruikt

- **Logica en validatie**: U kunt bedrijfsregels, berekende velden en validatieregels gebruiken om bedrijfslogica af te dwingen en de nauwkeurigheid van gegevens te waarborgen.

Nu u weet wat Dataverse is en waarom u het zou moeten gebruiken, bekijken we hoe u Copilot kunt gebruiken om een tabel in Dataverse te maken die voldoet aan de vereisten van ons financiële team.

> **Opmerking** : U gebruikt deze tabel in het volgende gedeelte om een automatisering te bouwen die alle factuurgegevens extraheert en in de tabel opslaat.

Volg de onderstaande stappen om met Copilot een tabel in Dataverse te maken:

1. Ga naar het [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) startscherm.

2. Selecteer in de linkernavigatiebalk **Tables** en klik vervolgens op **Describe the new Table**.

![Nieuwe tabel selecteren](../../../translated_images/nl/describe-new-table.0792373eb757281e.webp?WT.mc_id=academic-105485-koreyst)

1. Gebruik op het scherm **Describe the new Table** het tekstvak om de tabel te beschrijven die u wilt maken. Bijvoorbeeld: **_Ik wil een tabel maken om factuurgegevens op te slaan_**. Klik op de knop **Send** om de prompt naar AI Copilot te verzenden.

![De tabel beschrijven](../../../translated_images/nl/copilot-chat-prompt-dataverse.feb2f81e5872b9d2.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot stelt een Dataverse-tabel voor met de velden die u nodig hebt om de gegevens bij te houden die u wilt beheren, plus enkele voorbeeldgegevens. U kunt de tabel vervolgens aanpassen aan uw behoeften met de assistentfunctie van AI Copilot, aan de hand van conversatiestappen.

![Voorgestelde Dataverse-tabel](../../../translated_images/nl/copilot-dataverse-table.b3bc936091324d9d.webp?WT.mc_id=academic-105485-koreyst)

1. Het financiële team wil de leverancier een e-mail sturen om deze op de hoogte te brengen van de huidige status van de factuur. U kunt Copilot gebruiken om een nieuw veld aan de tabel toe te voegen voor het e-mailadres van de leverancier. U kunt bijvoorbeeld de volgende prompt gebruiken om een nieuw veld aan de tabel toe te voegen: **_Ik wil een kolom toevoegen om het e-mailadres van de leverancier op te slaan_**. Klik op de knop **Send** om de prompt naar AI Copilot te verzenden.

1. AI Copilot maakt een nieuw veld aan, dat u vervolgens aan uw behoeften kunt aanpassen.

1. Klik op de knop **Create** om de tabel te maken wanneer u klaar bent met de tabel.

## AI-modellen in Power Platform met AI Builder

AI Builder is een AI-mogelijkheid met weinig code in Power Platform waarmee u AI-modellen kunt gebruiken om processen te automatiseren en uitkomsten te voorspellen. Met AI Builder kunt u AI toevoegen aan uw apps en flows die verbinding maken met uw gegevens in Dataverse of in verschillende cloudgegevensbronnen, zoals SharePoint, OneDrive of Azure.

## Vooraf gebouwde AI-modellen versus aangepaste AI-modellen

AI Builder biedt twee typen AI-modellen: vooraf gebouwde AI-modellen en aangepaste AI-modellen. Vooraf gebouwde AI-modellen zijn kant-en-klare AI-modellen die door Microsoft zijn getraind en beschikbaar zijn in Power Platform. Hiermee kunt u intelligentie toevoegen aan uw apps en flows zonder gegevens te hoeven verzamelen en vervolgens zelf modellen te bouwen, trainen en publiceren. U kunt deze modellen gebruiken om processen te automatiseren en uitkomsten te voorspellen.

Enkele vooraf gebouwde AI-modellen die beschikbaar zijn in Power Platform zijn:

- **Extractie van sleuteltermen**: Dit model haalt sleuteltermen uit tekst.
- **Taaldetectie**: Dit model detecteert de taal van een tekst.
- **Sentimentanalyse**: Dit model detecteert een positief, negatief, neutraal of gemengd sentiment in tekst.
- **Visitekaartlezer**: Dit model haalt gegevens uit visitekaartjes.
- **Tekstherkenning**: Dit model haalt tekst uit afbeeldingen.
- **Objectdetectie**: Dit model detecteert en haalt objecten uit afbeeldingen.
- **Documentverwerking**: Dit model haalt gegevens uit formulieren.
- **Factuurverwerking**: Dit model haalt gegevens uit facturen.

Met aangepaste AI-modellen kunt u uw eigen model toevoegen aan AI Builder, zodat het werkt als een aangepast AI Builder-model en u het met uw eigen gegevens kunt trainen. U kunt deze modellen gebruiken om processen te automatiseren en uitkomsten te voorspellen in zowel Power Apps als Power Automate. Er gelden beperkingen wanneer u uw eigen model gebruikt. Lees meer over deze [beperkingen](https://learn.microsoft.com/ai-builder/byo-model#limitations?WT.mc_id=academic-105485-koreyst).

![AI Builder-modellen](../../../translated_images/nl/ai-builder-models.8069423b84cfc47f.webp?WT.mc_id=academic-105485-koreyst)

## Opdracht #2 - Een factuurverwerkingsflow bouwen voor onze startup

Het financiële team heeft moeite met het verwerken van facturen. Ze gebruiken een spreadsheet om de facturen bij te houden, maar nu het aantal facturen is toegenomen, is dit moeilijk te beheren geworden. Ze hebben u gevraagd een workflow te bouwen waarmee ze facturen met AI kunnen verwerken. Met de workflow moeten ze gegevens uit facturen kunnen halen en deze gegevens in een Dataverse-tabel opslaan. De workflow moet het team ook een e-mail met de geëxtraheerde gegevens kunnen sturen.

Nu u weet wat AI Builder is en waarom u het zou moeten gebruiken, bekijken we hoe u het eerder besproken AI-model voor factuurverwerking in AI Builder kunt gebruiken om een workflow te bouwen waarmee het financiële team facturen kan verwerken.

Volg de onderstaande stappen om een workflow te bouwen waarmee het financiële team facturen kan verwerken met het AI-model voor factuurverwerking in AI Builder:

1. Ga naar het [Power Automate](https://make.powerautomate.com?WT.mc_id=academic-105485-koreyst) startscherm.

2. Gebruik het tekstvak op het startscherm om de workflow te beschrijven die u wilt bouwen. Bijvoorbeeld: **_Een factuur verwerken wanneer deze in mijn postvak binnenkomt_**. Klik op de knop **Send** om de prompt naar AI Copilot te verzenden.

   ![Copilot in Power Automate](../../../translated_images/nl/copilot-chat-prompt-powerautomate.f377e478cc8412de.webp?WT.mc_id=academic-105485-koreyst)

3. AI Copilot stelt de acties voor die u nodig hebt om de taak die u wilt automatiseren uit te voeren. U kunt op de knop **Next** klikken om de volgende stappen te doorlopen.

4. In de volgende stap vraagt Power Automate u de verbindingen in te stellen die nodig zijn voor de flow. Klik op de knop **Create flow** wanneer u klaar bent om de flow te maken.

5. AI Copilot genereert een flow, die u vervolgens aan uw behoeften kunt aanpassen.

6. Werk de trigger van de flow bij en stel de **Folder** in op de map waarin de facturen worden opgeslagen. U kunt de map bijvoorbeeld instellen op **Inbox**. Klik op **Show advanced options** en stel **Only with Attachments** in op **Yes**. Zo wordt ervoor gezorgd dat de flow alleen wordt uitgevoerd wanneer er een e-mail met een bijlage in de map binnenkomt.

7. Verwijder de volgende acties uit de flow: **HTML to text**, **Compose**, **Compose 2**, **Compose 3** en **Compose 4** omdat u ze niet gaat gebruiken.

8. Verwijder de actie **Condition** uit de flow, omdat u deze niet gaat gebruiken. De flow moet eruitzien zoals in de volgende schermafbeelding:

   ![Power Automate, acties verwijderen](../../../translated_images/nl/powerautomate-remove-actions.7216392fe684ceba.webp?WT.mc_id=academic-105485-koreyst)

9. Klik op de knop **Add an action** en zoek naar **Dataverse**. Selecteer de actie **Add a new row** .

10. Werk bij de actie **Extract Information from invoices** de **Invoice File** bij zodat deze verwijst naar de **Attachment Content** uit de e-mail. Zo wordt ervoor gezorgd dat de flow gegevens uit de factuurbijlage haalt.

11. Selecteer de **Table** die u eerder hebt gemaakt. U kunt bijvoorbeeld de tabel **Invoice Information** selecteren. Kies dynamische inhoud uit de vorige actie om de volgende velden in te vullen:

    - ID
    - Bedrag
    - Datum
    - Naam
    - Status - Stel de **Status** in op **Pending**.
    - E-mailadres leverancier - Gebruik de dynamische inhoud **From** uit de trigger **When a new email arrives** .

    ![Power Automate: rij toevoegen](../../../translated_images/nl/powerautomate-add-row.5edce45e5dd3d51e.webp?WT.mc_id=academic-105485-koreyst)

12. Klik op de knop **Save** om de flow op te slaan wanneer u klaar bent met de flow. U kunt de flow vervolgens testen door een e-mail met een factuur te sturen naar de map die u in de trigger hebt opgegeven.

> **Uw huiswerk**: De flow die u zojuist hebt gebouwd is een goed begin. Bedenk nu hoe u een automatisering kunt bouwen waarmee ons financiële team de leverancier een e-mail kan sturen om deze op de hoogte te brengen van de huidige status van de factuur. Hint: de flow moet worden uitgevoerd wanneer de status van de factuur verandert.

## Een AI-model voor tekstgeneratie gebruiken in Power Automate

Met het AI-model Create Text with GPT in AI Builder kunt u tekst genereren op basis van een prompt. Het model wordt aangedreven door de Microsoft Azure OpenAI Service. Met deze mogelijkheid kunt u GPT-technologie (Generative Pre-Trained Transformer) in uw apps en flows integreren om uiteenlopende geautomatiseerde flows en inzichtelijke toepassingen te bouwen.

GPT-modellen worden uitgebreid getraind met grote hoeveelheden gegevens. Hierdoor kunnen ze, wanneer ze een prompt krijgen, tekst produceren die sterk op menselijke taal lijkt. Wanneer AI-modellen zoals GPT worden geïntegreerd met workflowautomatisering, kunt u ze inzetten om uiteenlopende taken te stroomlijnen en te automatiseren.

U kunt bijvoorbeeld flows bouwen die automatisch tekst genereren voor allerlei toepassingen, zoals concepten voor e-mails, productbeschrijvingen en meer. U kunt het model ook gebruiken om tekst te genereren voor verschillende apps, zoals chatbots en klantenservice-apps waarmee medewerkers van de klantenservice efficiënt en effectief op vragen van klanten kunnen reageren.

![een prompt maken](../../../translated_images/nl/create-prompt-gpt.69d429300c2e870a.webp?WT.mc_id=academic-105485-koreyst)

Bekijk de module [Intelligentie toevoegen met AI Builder en GPT](https://learn.microsoft.com/training/modules/ai-builder-text-generation/?WT.mc_id=academic-109639-somelezediko) om te leren hoe u dit AI-model in Power Automate gebruikt.

## Goed gedaan! Ga verder met leren

Bekijk na het voltooien van deze les onze [leercollectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om uw kennis van generatieve AI verder uit te breiden!

Wilt u Copilot aanpassen en er meer uithalen? Ontdek [Awesome Copilot](https://github.com/github/awesome-copilot?WT.mc_id=academic-105485-koreyst) — een door de community samengestelde verzameling instructies, agents, vaardigheden en configuraties waarmee u GitHub Copilot optimaal kunt benutten.

Ga naar les 11, waar we bekijken hoe u [generatieve AI integreert met Function Calling](../11-integrating-with-function-calling/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->