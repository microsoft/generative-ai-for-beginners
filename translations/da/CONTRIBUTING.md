# Bidrag

Dette projekt byder på bidrag og forslag. De fleste bidrag kræver, at du
accepterer en Contributor License Agreement (CLA) der erklærer, at du har ret til at
og faktisk giver os rettighederne til at bruge dit bidrag. Du kan finde flere oplysninger på
<https://cla.microsoft.com>.

> Vigtigt: Når du oversætter tekst i dette repository, skal du sørge for ikke at bruge maskinoversættelse. Vi verificerer oversættelser via fællesskabet, så meld dig kun til oversættelser på sprog, du behersker.

Når du indsender en pull request, afgør en CLA-bot automatisk, om du skal
indsende en CLA, og markerer PR'en på passende vis (f.eks. med en etiket eller kommentar). Følg blot
botten instruktioner. Du behøver kun at gøre dette én gang på tværs af alle repositories, der bruger vores CLA.

## Adfærdskodeks

Dette projekt har indført [Microsofts adfærdskodeks for open source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Du kan få flere oplysninger ved at læse [ofte stillede spørgsmål om adfærdskodekset](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) eller kontakte [opencode@microsoft.com](mailto:opencode@microsoft.com) med eventuelle yderligere spørgsmål eller kommentarer.

## Spørgsmål eller problem?

Opret ikke GitHub-issues med generelle supportspørgsmål, da GitHub-listen bør bruges til funktionsønsker og fejlrapporter. På den måde kan vi lettere holde styr på faktiske problemer eller fejl i koden og holde den generelle diskussion adskilt fra selve koden.

## Stavefejl, problemer, fejl og bidrag

Følg disse anbefalinger, når du indsender ændringer til repositoryet Generative AI for Beginners.

* Opret altid en fork af repositoryet på din egen konto, før du foretager ændringer
* Kombiner ikke flere ændringer i én pull request. Indsend f.eks. fejlrettelser og dokumentationsopdateringer i separate PR'er
* Hvis din pull request viser mergekonflikter, skal du sørge for at opdatere din lokale main, så den afspejler indholdet i hovedrepositoryets main, før du foretager ændringer
* Hvis du indsender en oversættelse, skal du oprette én PR med alle de oversatte filer, da vi ikke accepterer delvise oversættelser af indholdet
* Hvis du indsender en rettelse af en stavefejl eller i dokumentationen, kan du samle ændringerne i én PR, hvor det er passende

## Redaktionelt omfang og tredjepartsprodukter

Dette pensum fokuserer på Microsoft-teknologier og leverandørneutrale, åbne standarder. Bidrag skal have et tydeligt læringsformål og må ikke primært være beregnet på at introducere eller promovere et kommercielt tredjepartsprodukt, en hostet tjeneste, en modelrouter, et SDK, en MCP-server eller et andet leverandørspecifikt tilbud.

Open source-software og tredjepartsafhængigheder må omtales, når det er nødvendigt for at forklare en åben standard eller et interoperabilitetsscenarie, når de præsenteres neutralt og ikke tager udgangspunkt i en leverandørs produkt eller hostede endpoint. Hvis dit foreslåede bidrag omfatter et leverandørspecifikt produkt eller en tjeneste, skal du oprette et issue og indhente vedligeholdernes godkendelse, før du indsender en pull request.

Bidragydere skal oplyse om relevant ansættelse, ejerskab, sponsorering eller anden tilknytning til et produkt eller en tjeneste, der omtales i deres bidrag. Medtag ikke udokumenterede påstande om priser, ydeevne, sikkerhed, beskyttelse af personlige oplysninger eller sammenligninger. Kørbare eksempler må som standard ikke overføre lærendes data eller udføre offentlige handlinger via en ekstern tredjepartstjeneste.

## Generelle retningslinjer for skrivning

- Sørg for, at alle dine URL'er står i kantede parenteser efterfulgt af parenteser uden ekstra mellemrum omkring eller inden i dem `[]()`.
- Sørg for, at alle relative links (dvs. links til andre filer og mapper i repositoryet) begynder med en `./` der henviser til en fil eller mappe i den aktuelle arbejdsmappe, eller en `../` der henviser til en fil eller mappe i en overordnet arbejdsmappe.
- Sørg for, at alle relative links (dvs. links til andre filer og mapper i repositoryet) har et tracking-id (dvs. `?` eller `&` derefter `wt.mc_id=` eller `WT.mc_id=`) til sidst. Links til den genererede `translations/` mappe er undtaget fra tracking-id'er, men skal stadig pege på eksisterende filer.
- Sørg for, at alle URL'er fra følgende domæner _github.com, microsoft.com, visualstudio.com, aka.ms og azure.com_ har et tracking-id (dvs. `?` eller `&` derefter `wt.mc_id=` eller `WT.mc_id=`) til sidst.
- Sørg for, at dine links ikke indeholder landespecifikke lokaliteter (dvs. `/en-us/` eller `/en/`).
- Sørg for, at alle billeder gemmes i mappen `./images` -mappen.
- Sørg for, at billederne har beskrivende navne, der bruger engelske tegn, tal og bindestreger.

## GitHub-arbejdsforløb

Se
[repositoryværktøjer](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Når du indsender en pull request, aktiveres fire forskellige arbejdsforløb for at kontrollere, at de foregående regler overholdes.
Følg blot instruktionerne her for at bestå kontrollerne i arbejdsforløbene.

- [Kontrollér for ødelagte relative stier](#check-broken-relative-paths)
- [Kontrollér, at stier har tracking](#check-paths-have-tracking)
- [Kontrollér, at URL'er har tracking](#check-urls-have-tracking)
- [Kontrollér, at URL'er ikke har en lokalitet](#check-urls-dont-have-locale)

### Kontrollér for ødelagte relative stier

Dette arbejdsforløb sikrer, at alle relative stier i dine filer fungerer.
Dette repository publiceres på GitHub Pages, så du skal være meget omhyggelig, når du skriver de links, der binder det hele sammen, så du ikke sender nogen det forkerte sted hen.

Du kan nemt kontrollere, at dine links fungerer korrekt, ved at bruge VS Code.

Når du f.eks. holder markøren over et link i dine filer, bliver du bedt om at følge linket ved at trykke på **Ctrl + klik**

![Skærmbillede af VS Code med funktionen Følg links](../../translated_images/da/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Hvis du klikker på et link, og det ikke fungerer lokalt, vil arbejdsforløbet helt sikkert blive aktiveret, og linket vil heller ikke fungere på GitHub.

Prøv at skrive linket ved hjælp af VS Code for at løse problemet.

Når du skriver `./` eller `../` beder VS Code dig om at vælge blandt de tilgængelige muligheder ud fra det, du har skrevet.

![Skærmbillede af VS Code med valg af relativ sti](../../translated_images/da/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Følg stien ved at klikke på den ønskede fil eller mappe, så kan du være sikker på, at stien ikke er ødelagt.

Når du har tilføjet den korrekte relative sti, gemt og sendt dine ændringer, aktiveres arbejdsforløbet igen for at kontrollere dine ændringer.
Hvis kontrollen bestås, er du klar til næste trin.

### Kontrollér, at stier har tracking

Dette arbejdsforløb sikrer, at relative stier har tracking-id'er, undtagen links til den genererede `translations/` mappe. Kontrollér stadig, at mål for oversættelser ikke har ødelagte stier.
Dette repository publiceres på GitHub Pages, så vi skal holde styr på flytninger mellem de forskellige filer og mapper.

Du kan kontrollere, at dine relative stier har tracking, ved at se efter følgende tekst `?wt.mc_id=` til sidst i stien.
Hvis den er tilføjet til dine relative stier, består du denne kontrol.

Hvis ikke, får du muligvis følgende fejl.

![Skærmbillede af GitHub-kommentar om manglende tracking i stier](../../translated_images/da/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Prøv at åbne den filsti, som arbejdsforløbet fremhævede, og tilføj tracking-id'et til slutningen af de relative stier for at løse problemet.

Når du har tilføjet tracking-id'et, gemt og sendt dine ændringer, aktiveres arbejdsforløbet igen for at kontrollere dine ændringer.
Hvis kontrollen bestås, er du klar til næste trin.

### Kontrollér, at URL'er har tracking

Dette arbejdsforløb sikrer, at alle web-URL'er indeholder tracking.
Dette repository er tilgængeligt for alle, så du skal sørge for at spore adgangen, så du kan vide, hvor trafikken kommer fra.

Du kan kontrollere, at dine URL'er indeholder tracking, ved at se efter følgende tekst `?wt.mc_id=` til sidst i URL'en.
Hvis den er tilføjet til dine URL'er, består du denne kontrol.

Hvis ikke, får du muligvis følgende fejl.

![Skærmbillede af GitHub-kommentar om manglende tracking i URL'er](../../translated_images/da/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Prøv at åbne den filsti, som arbejdsforløbet fremhævede, og tilføj tracking-id'et til slutningen af URL'erne for at løse problemet.

Når du har tilføjet tracking-id'et, gemt og sendt dine ændringer, aktiveres arbejdsforløbet igen for at kontrollere dine ændringer.
Hvis kontrollen bestås, er du klar til næste trin.

### Kontrollér, at URL'er ikke har en lokalitet

Dette arbejdsforløb sikrer, at ingen web-URL'er indeholder en landespecifik lokalitet.
Dette repository er tilgængeligt for alle i verden, så du skal sørge for ikke at medtage dit lands lokalitet i URL'er.

Du kan kontrollere, at dine URL'er ikke indeholder en landelokalitet, ved blot at se efter følgende tekst `/en-us/` eller `/en/` eller en lokalitet for et andet sprog et vilkårligt sted i URL'en.
Hvis den ikke findes i dine URL'er, består du denne kontrol.

Hvis ikke, får du muligvis følgende fejl.

![Skærmbillede af GitHub-kommentar om tilføjet landelokalitet i URL'er](../../translated_images/da/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Prøv at åbne den filsti, som arbejdsforløbet fremhævede, og fjern landelokaliteten fra URL'erne for at løse problemet.

Når du har fjernet landelokaliteten, gemt og sendt dine ændringer, aktiveres arbejdsforløbet igen for at kontrollere dine ændringer.
Hvis kontrollen bestås, er du klar til næste trin.

Tillykke! Vi vender tilbage til dig så hurtigt som muligt med feedback om dit bidrag.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->