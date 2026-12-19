# Bijdragen

Dit project verwelkomt bijdragen en suggesties. Voor de meeste bijdragen moet je
akkoord gaan met een Contributor License Agreement (CLA) waarin je verklaart dat je het recht hebt om
en ons daadwerkelijk het recht verleent om je bijdrage te gebruiken. Ga voor meer informatie naar
<https://cla.microsoft.com>.

> Belangrijk: gebruik bij het vertalen van tekst in deze repository geen automatische vertaling. We laten vertalingen controleren door de community. Meld je daarom alleen aan om te vertalen naar talen die je goed beheerst.

Wanneer je een pull request indient, bepaalt een CLA-bot automatisch of je
een CLA moet aanleveren en voorziet het PR van de juiste aanduiding (bijvoorbeeld een label of opmerking). Volg gewoon de
instructies van de bot. Dit hoef je maar één keer te doen voor alle repositories die onze CLA gebruiken.

## Gedragscode

Dit project heeft de [Gedragscode voor opensourcesoftware van Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Lees voor meer informatie de [Veelgestelde vragen over de gedragscode](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) of neem contact op met [opencode@microsoft.com](mailto:opencode@microsoft.com) als je nog vragen of opmerkingen hebt.

## Vraag of probleem?

Open geen GitHub-issues voor algemene ondersteuningsvragen. Gebruik de GitHub-lijst voor functieverzoeken en bugrapporten. Zo kunnen we daadwerkelijke problemen of bugs in de code gemakkelijker bijhouden en de algemene discussie gescheiden houden van de code zelf.

## Typefouten, problemen, bugs en bijdragen

Volg deze aanbevelingen wanneer je wijzigingen indient voor de repository Generative AI for Beginners.

* Fork de repository altijd naar je eigen account voordat je wijzigingen aanbrengt
* Combineer niet meerdere wijzigingen in één pull request. Dien bijvoorbeeld bugfixes en documentatie-updates in als afzonderlijke PR's
* Als je pull request mergeconflicten bevat, werk dan eerst je lokale main bij zodat deze overeenkomt met de main in de hoofdrepository voordat je wijzigingen aanbrengt
* Maak bij het indienen van een vertaling één PR aan met alle vertaalde bestanden. We accepteren geen gedeeltelijke vertalingen van de inhoud
* Als je een typefout of documentatiefout herstelt, kun je waar passend meerdere wijzigingen combineren in één PR

## Redactionele reikwijdte en producten van derden

Deze lesstof richt zich op Microsoft-technologieën en leveranciersneutrale open standaarden. Bijdragen moeten een duidelijk educatief doel dienen en mogen niet hoofdzakelijk bedoeld zijn om een commercieel product van derden, een gehoste service, modelrouter, SDK, MCP-server of ander leveranciersspecifiek aanbod te introduceren of te promoten.

Er mag naar opensourcesoftware en afhankelijkheden van derden worden verwezen als die nodig zijn om een open standaard of interoperabiliteitsscenario uit te leggen, neutraal worden gepresenteerd en niet draaien om het product of gehoste eindpunt van een leverancier. Bevat je voorgestelde bijdrage een leveranciersspecifiek product of een specifieke dienst, open dan een issue en vraag goedkeuring van de beheerders voordat je een pull request indient.

Bijdragers moeten relevante dienstverbanden, eigendomsbelangen, sponsoring of andere banden met een product of dienst waarnaar in hun bijdrage wordt verwezen, bekendmaken. Doe geen ongefundeerde uitspraken over prijzen, prestaties, beveiliging, privacy of vergelijkingen. Uitvoerbare voorbeelden mogen niet standaard leerdergegevens versturen of via een externe dienst van derden openbare acties uitvoeren.

## Algemene richtlijnen voor schrijven

- Zorg ervoor dat alle URL's tussen vierkante haken staan, gevolgd door haakjes, zonder extra spaties eromheen of erin `[]()`.
- Zorg ervoor dat elke relatieve link (d.w.z. links naar andere bestanden en mappen in de repository) begint met een `./` die verwijst naar een bestand of map in de huidige werkmap, of een `../` die verwijst naar een bestand of map in een bovenliggende werkmap.
- Zorg ervoor dat elke relatieve link (d.w.z. links naar andere bestanden en mappen in de repository) een tracking-ID heeft (d.w.z. `?` of `&` dan `wt.mc_id=` of `WT.mc_id=`) aan het einde ervan. Voor links naar de gegenereerde `translations/` map zijn tracking-ID's niet nodig, maar ze moeten wel naar bestaande bestanden verwijzen.
- Zorg ervoor dat elke URL van de volgende domeinen _github.com, microsoft.com, visualstudio.com, aka.ms en azure.com_ een tracking-ID heeft (d.w.z. `?` of `&` dan `wt.mc_id=` of `WT.mc_id=`) aan het einde ervan.
- Zorg ervoor dat je links geen landgebonden taalinstelling bevatten (d.w.z. `/en-us/` of `/en/`).
- Zorg ervoor dat alle afbeeldingen zijn opgeslagen in de `./images` map.
- Zorg ervoor dat afbeeldingen beschrijvende namen hebben die bestaan uit Engelse letters, cijfers en streepjes.

## GitHub-workflows

Zie voor het instellen van PDF-export en het onderhouden van TypeScript-afhankelijkheden
[Hulpmiddelen voor de repository](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Wanneer je een pull request indient, worden vier verschillende workflows gestart om te controleren of aan de bovenstaande regels wordt voldaan.
Volg de instructies hier om de workflowcontroles te doorstaan.

- [Controleren op ongeldige relatieve paden](#check-broken-relative-paths)
- [Controleren of paden tracking bevatten](#check-paths-have-tracking)
- [Controleren of URL's tracking bevatten](#check-urls-have-tracking)
- [Controleren of URL's geen taalinstelling bevatten](#check-urls-dont-have-locale)

### Controleren op ongeldige relatieve paden

Deze workflow controleert of alle relatieve paden in je bestanden werken.
Deze repository wordt gepubliceerd op GitHub Pages. Let daarom goed op wanneer je links invoert die alles met elkaar verbinden, zodat je niemand naar de verkeerde plek verwijst.

Controleer eenvoudig met VS Code of je links goed werken.

Als je bijvoorbeeld de muisaanwijzer boven een link in je bestanden houdt, krijg je de optie om de link te volgen door op **Ctrl + klikken**

![Schermafbeelding van links volgen in VS Code](../../translated_images/nl/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Als je op een link klikt en die lokaal niet werkt, zal de workflow zeker mislukken en werkt de link ook niet op GitHub.

Probeer de link met behulp van VS Code in te voeren om dit probleem op te lossen.

Wanneer je `./` of `../` invoert, vraagt VS Code je om een van de beschikbare opties te kiezen die overeenkomt met wat je hebt getypt.

![Schermafbeelding van een relatief pad selecteren in VS Code](../../translated_images/nl/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Volg het pad door op het gewenste bestand of de gewenste map te klikken. Zo weet je zeker dat je pad geldig is.

Nadat je het juiste relatieve pad hebt toegevoegd, sla je je wijzigingen op en push je ze. De workflow wordt dan opnieuw gestart om je wijzigingen te controleren.
Als je de controle doorstaat, ben je klaar.

### Controleren of paden tracking bevatten

Deze workflow controleert of relatieve paden tracking-ID's bevatten, behalve links naar de gegenereerde `translations/` map. De controle op ongeldige paden controleert deze vertaaldoelen nog steeds.
Deze repository wordt gepubliceerd op GitHub Pages. Daarom moeten we bijhouden hoe bezoekers tussen de verschillende bestanden en mappen navigeren.

Controleer eenvoudig of je relatieve paden tracking bevatten door te kijken of de volgende tekst `?wt.mc_id=` aan het einde van het pad staat.
Als deze tekst aan je relatieve paden is toegevoegd, slaag je voor deze controle.

Zo niet, dan krijg je mogelijk de volgende foutmelding.

![Schermafbeelding van een GitHub-opmerking over ontbrekende tracking in paden](../../translated_images/nl/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Open het bestandspad dat in de workflow wordt aangegeven en voeg de tracking-ID toe aan het einde van de relatieve paden om dit probleem op te lossen.

Nadat je de tracking-ID hebt toegevoegd, sla je je wijzigingen op en push je ze. De workflow wordt dan opnieuw gestart om je wijzigingen te controleren.
Als je de controle doorstaat, ben je klaar.

### Controleren of URL's tracking bevatten

Deze workflow controleert of alle web-URL's tracking bevatten.
Deze repository is voor iedereen beschikbaar. Zorg er daarom voor dat het bezoek wordt bijgehouden, zodat we weten waar het verkeer vandaan komt.

Controleer eenvoudig of je URL's tracking bevatten door te kijken of de volgende tekst `?wt.mc_id=` aan het einde van de URL staat.
Als deze tekst aan je URL's is toegevoegd, slaag je voor deze controle.

Zo niet, dan krijg je mogelijk de volgende foutmelding.

![Schermafbeelding van een GitHub-opmerking over ontbrekende tracking in URL's](../../translated_images/nl/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Open het bestandspad dat in de workflow wordt aangegeven en voeg de tracking-ID toe aan het einde van de URL's om dit probleem op te lossen.

Nadat je de tracking-ID hebt toegevoegd, sla je je wijzigingen op en push je ze. De workflow wordt dan opnieuw gestart om je wijzigingen te controleren.
Als je de controle doorstaat, ben je klaar.

### Controleren of URL's geen taalinstelling bevatten

Deze workflow controleert of web-URL's geen landgebonden taalinstelling bevatten.
Deze repository is overal ter wereld beschikbaar. Zorg er daarom voor dat je de taalinstelling van je land niet opneemt in URL's.

Controleer eenvoudig of je URL's geen landgebonden taalinstelling bevatten door te kijken of de volgende tekst `/en-us/` of `/en/` of een andere taalinstelling ergens in de URL voorkomt.
Als deze niet in je URL's voorkomt, slaag je voor deze controle.

Zo niet, dan krijg je mogelijk de volgende foutmelding.

![Schermafbeelding van een GitHub-opmerking over een landgebonden taalinstelling](../../translated_images/nl/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Open het bestandspad dat in de workflow wordt aangegeven en verwijder de landgebonden taalinstelling uit de URL's om dit probleem op te lossen.

Nadat je de landgebonden taalinstelling hebt verwijderd, sla je je wijzigingen op en push je ze. De workflow wordt dan opnieuw gestart om je wijzigingen te controleren.
Als je de controle doorstaat, ben je klaar.

Gefeliciteerd! We nemen zo snel mogelijk contact met je op met feedback over je bijdrage.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->