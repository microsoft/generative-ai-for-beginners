# Bijdragen

Dit project verwelkomt bijdragen en suggesties. Voor de meeste bijdragen moet je
akkoord gaan met een Contributor License Agreement (CLA) waarin je verklaart dat je het recht hebt om
en ons daadwerkelijk het recht verleent om je bijdrage te gebruiken. Ga voor meer informatie naar
<https://cla.microsoft.com>.

> Belangrijk: gebruik bij het vertalen van tekst in deze repository geen automatische vertaling. We controleren vertalingen via de community, dus meld je alleen aan voor vertalingen in talen die je goed beheerst.

Wanneer je een pull request indient, bepaalt een CLA-bot automatisch of je
een CLA moet indienen en past het PR dienovereenkomstig aan (bijvoorbeeld met een label of opmerking). Volg gewoon de
instructies van de bot. Je hoeft dit maar één keer te doen voor alle repositories die onze CLA gebruiken.

## Gedragscode

Dit project heeft de [Gedragscode voor opensourcesoftware van Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Lees voor meer informatie de [Veelgestelde vragen over de gedragscode](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) of neem contact op met [opencode@microsoft.com](mailto:opencode@microsoft.com) als je nog vragen of opmerkingen hebt.

## Vraag of probleem?

Open geen GitHub-issues voor algemene ondersteuningsvragen. Gebruik de GitHub-lijst voor functieverzoeken en bugrapporten. Zo kunnen we echte problemen of bugs in de code gemakkelijker bijhouden en de algemene discussie gescheiden houden van de code zelf.

## Typefouten, problemen, bugs en bijdragen

Volg deze aanbevelingen wanneer je wijzigingen indient voor de repository Generative AI for Beginners.

* Fork de repository altijd naar je eigen account voordat je wijzigingen aanbrengt
* Voeg niet meerdere wijzigingen samen in één pull request. Dien bugfixes en updates van de documentatie bijvoorbeeld in afzonderlijke PR's in
* Als je pull request mergeconflicten bevat, zorg er dan voor dat je lokale main overeenkomt met de main in de hoofdrepository voordat je wijzigingen aanbrengt
* Als je een vertaling indient, maak dan één PR voor alle vertaalde bestanden. We accepteren geen gedeeltelijke vertalingen van de inhoud
* Als je een typefout of fout in de documentatie corrigeert, kun je wijzigingen waar dat passend is combineren in één PR

## Redactionele reikwijdte en producten van derden

Deze leergang richt zich op Microsoft-technologieën en leveranciersneutrale open standaarden. Bijdragen moeten een duidelijk educatief doel dienen en mogen niet in de eerste plaats bedoeld zijn om een commercieel product van derden, een gehoste service, een modelrouter, SDK, MCP-server of ander leveranciersspecifiek aanbod te introduceren of te promoten.

Er mag worden verwezen naar opensourcesoftware en afhankelijkheden van derden wanneer die nodig zijn om een open standaard of interoperabiliteitsscenario uit te leggen, neutraal worden gepresenteerd en niet draaien om een product of gehost eindpunt van een leverancier. Als je voorgestelde bijdrage een leveranciersspecifiek product of een leveranciersspecifieke service bevat, open dan een issue en vraag goedkeuring van de beheerders voordat je een pull request indient.

Bijdragers moeten alle relevante dienstverbanden, eigendomsbelangen, sponsoring of andere banden met een product of service waarnaar in hun bijdrage wordt verwezen bekendmaken. Doe geen ongefundeerde uitspraken over prijzen, prestaties, beveiliging, privacy of vergelijkingen. Uitvoerbare voorbeelden mogen standaard geen gegevens van cursisten verzenden of via een externe service van derden openbare acties uitvoeren.

## Algemene richtlijnen voor het schrijven

- Zorg ervoor dat al je URL's tussen vierkante haken staan, gevolgd door haakjes, zonder extra spaties ertussen of erin `[]()`.
- Zorg ervoor dat elke relatieve link (d.w.z. links naar andere bestanden en mappen in de repository) begint met een `./` die verwijst naar een bestand of map in de huidige werkmap, of met een `../` die verwijst naar een bestand of map in een bovenliggende werkmap.
- Zorg ervoor dat elke relatieve link (d.w.z. links naar andere bestanden en mappen in de repository) een tracking-ID heeft (d.w.z. `?` of `&` dan `wt.mc_id=` of `WT.mc_id=`) aan het einde ervan.
- Zorg ervoor dat elke URL van de volgende domeinen _github.com, microsoft.com, visualstudio.com, aka.ms, en azure.com_ een tracking-ID heeft (d.w.z. `?` of `&` dan `wt.mc_id=` of `WT.mc_id=`) aan het einde ervan.
- Zorg ervoor dat je links geen landspecifieke locale bevatten (d.w.z. `/en-us/` of `/en/`).
- Zorg ervoor dat alle afbeeldingen zijn opgeslagen in de map `./images` .
- Zorg ervoor dat afbeeldingen beschrijvende namen hebben die bestaan uit Engelse letters, cijfers en streepjes.

## GitHub-workflows

Zie voor het instellen van PDF-export en het onderhouden van TypeScript-afhankelijkheden
[Hulpmiddelen voor de repository](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Wanneer je een pull request indient, worden vier verschillende workflows gestart om de bovenstaande regels te controleren.
Volg de instructies hier om de workflowcontroles te doorstaan.

- [Controleren op ongeldige relatieve paden](#check-broken-relative-paths)
- [Controleren of paden een tracking-ID hebben](#check-paths-have-tracking)
- [Controleren of URL's een tracking-ID hebben](#check-urls-have-tracking)
- [Controleren of URL's geen locale bevatten](#check-urls-dont-have-locale)

### Controleren op ongeldige relatieve paden

Deze workflow controleert of alle relatieve paden in je bestanden werken.
Deze repository wordt gepubliceerd op GitHub Pages. Let dus goed op wanneer je links invoert die alles met elkaar verbinden, zodat je niemand naar de verkeerde plek verwijst.

Controleer eenvoudig met VS Code of je links goed werken.

Wanneer je bijvoorbeeld de muisaanwijzer boven een link in je bestanden houdt, krijg je de optie om de link te volgen door op **Ctrl + klik**

![Screenshot van het volgen van links in VS Code](../../translated_images/nl/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Als je op een link klikt en die lokaal niet werkt, zal de workflow zeker worden gestart en werkt de link ook niet op GitHub.

Probeer de link met behulp van VS Code in te voeren om dit probleem op te lossen.

Wanneer je `./` of `../` typt, geeft VS Code je de beschikbare opties op basis van wat je hebt ingevoerd.

![Screenshot van het selecteren van een relatief pad in VS Code](../../translated_images/nl/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Volg het pad door op het gewenste bestand of de gewenste map te klikken. Zo weet je zeker dat je pad geldig is.

Sla je wijzigingen op en push ze nadat je het juiste relatieve pad hebt toegevoegd. De workflow wordt dan opnieuw gestart om je wijzigingen te controleren.
Als je de controle doorstaat, ben je klaar.

### Controleren of paden een tracking-ID hebben

Deze workflow controleert of elk relatief pad een tracking-ID bevat.
Deze repository wordt gepubliceerd op GitHub Pages. Daarom moeten we bijhouden hoe bezoekers zich tussen de verschillende bestanden en mappen verplaatsen.

Controleer of je relatieve paden een tracking-ID bevatten door te kijken of de volgende tekst `?wt.mc_id=` aan het einde van het pad staat.
Als deze tekst aan je relatieve paden is toegevoegd, doorsta je deze controle.

Zo niet, dan krijg je mogelijk de volgende foutmelding.

![Screenshot van een GitHub-opmerking over ontbrekende tracking in paden](../../translated_images/nl/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Open het bestandspad dat de workflow heeft gemarkeerd en voeg de tracking-ID aan het einde van de relatieve paden toe om dit probleem op te lossen.

Sla je wijzigingen op en push ze nadat je de tracking-ID hebt toegevoegd. De workflow wordt dan opnieuw gestart om je wijzigingen te controleren.
Als je de controle doorstaat, ben je klaar.

### Controleren of URL's een tracking-ID hebben

Deze workflow controleert of elke web-URL een tracking-ID bevat.
Deze repository is voor iedereen beschikbaar. Zorg er daarom voor dat je het verkeer bijhoudt, zodat je weet waar het vandaan komt.

Controleer of je URL's een tracking-ID bevatten door te kijken of de volgende tekst `?wt.mc_id=` aan het einde van de URL staat.
Als deze tekst aan je URL's is toegevoegd, doorsta je deze controle.

Zo niet, dan krijg je mogelijk de volgende foutmelding.

![Screenshot van een GitHub-opmerking over ontbrekende tracking in URL's](../../translated_images/nl/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Open het bestandspad dat de workflow heeft gemarkeerd en voeg de tracking-ID aan het einde van de URL's toe om dit probleem op te lossen.

Sla je wijzigingen op en push ze nadat je de tracking-ID hebt toegevoegd. De workflow wordt dan opnieuw gestart om je wijzigingen te controleren.
Als je de controle doorstaat, ben je klaar.

### Controleren of URL's geen locale bevatten

Deze workflow controleert of web-URL's geen landspecifieke locale bevatten.
Deze repository is wereldwijd beschikbaar. Zorg er daarom voor dat je de locale van je land niet in URL's opneemt.

Controleer of je URL's geen locale van een land bevatten door te kijken of de volgende tekst `/en-us/` of `/en/` of een andere taal-locale ergens in de URL voorkomt.
Als deze tekst niet in je URL's voorkomt, doorsta je deze controle.

Zo niet, dan krijg je mogelijk de volgende foutmelding.

![Screenshot van een GitHub-opmerking over een toegevoegde landlocale aan URL's](../../translated_images/nl/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Open het bestandspad dat de workflow heeft gemarkeerd en verwijder de landlocale uit de URL's om dit probleem op te lossen.

Sla je wijzigingen op en push ze nadat je de landlocale hebt verwijderd. De workflow wordt dan opnieuw gestart om je wijzigingen te controleren.
Als je de controle doorstaat, ben je klaar.

Gefeliciteerd! We nemen zo snel mogelijk contact met je op met feedback over je bijdrage.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->