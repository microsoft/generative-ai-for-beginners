# Bidrag

Dette projekt byder bidrag og forslag velkommen. De fleste bidrag kræver, at du
indgår en Contributor License Agreement (CLA) og erklærer, at du har ret til at
og faktisk giver os rettighederne til at bruge dit bidrag. Du kan få flere oplysninger på
<https://cla.microsoft.com>.

> Vigtigt: Når du oversætter tekst i dette repo, skal du sørge for ikke at bruge maskinoversættelse. Vi verificerer oversættelser gennem fællesskabet, så meld dig kun til oversættelser på sprog, du behersker.

Når du indsender en pull request, afgør en CLA-bot automatisk, om du skal
indsende en CLA, og mærker PR'en korrekt (f.eks. med en etiket eller kommentar). Du skal blot følge
instruktionerne fra botten. Du behøver kun at gøre dette én gang på tværs af alle repositories, der bruger vores CLA.

## Adfærdskodeks

Dette projekt har vedtaget [Microsofts adfærdskodeks for open source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Du kan få flere oplysninger ved at læse [Ofte stillede spørgsmål om adfærdskodekset](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) eller kontakte [opencode@microsoft.com](mailto:opencode@microsoft.com) med eventuelle yderligere spørgsmål eller kommentarer.

## Spørgsmål eller problem?

Opret ikke GitHub-issues med generelle supportspørgsmål, da GitHub-listen bør bruges til funktionsønsker og fejlrapporter. På den måde kan vi nemmere holde styr på faktiske problemer eller fejl i koden og holde den generelle diskussion adskilt fra selve koden.

## Tastefejl, problemer, fejl og bidrag

Når du indsender ændringer til Generative AI for Beginners-repositoriet, skal du følge disse anbefalinger.

* Opret altid en fork af repositoriet på din egen konto, før du foretager ændringer
* Kombinér ikke flere ændringer i én pull request. Indsend for eksempel fejlrettelser og dokumentationsopdateringer i separate PR'er
* Hvis din pull request viser flettekonflikter, skal du sørge for at opdatere din lokale main, så den afspejler indholdet i hovedrepositoriet, før du foretager ændringer
* Hvis du indsender en oversættelse, skal du oprette én PR med alle de oversatte filer, da vi ikke accepterer delvise oversættelser af indholdet
* Hvis du indsender en rettelse af en tastefejl eller dokumentation, kan du efter behov samle ændringerne i én PR

## Redaktionelt fokus og tredjepartsprodukter

Dette pensum fokuserer på Microsoft-teknologier og leverandørneutrale åbne standarder. Bidrag skal have et tydeligt læringsformål og må ikke primært være beregnet på at introducere eller promovere et kommercielt tredjepartsprodukt, en hostet tjeneste, en modelrouter, et SDK, en MCP-server eller et andet leverandørspecifikt tilbud.

Open source-software og tredjepartsafhængigheder må omtales, når det er nødvendigt for at forklare en åben standard eller et interoperabilitetsscenarie, de præsenteres neutralt og ikke fokuserer på en leverandørs produkt eller hostede endpoint. Hvis dit foreslåede bidrag omfatter et leverandørspecifikt produkt eller en tjeneste, skal du oprette et issue og få godkendelse fra vedligeholderne, før du indsender en pull request.

Bidragydere skal oplyse om relevant ansættelse, ejerskab, sponsorering eller anden tilknytning til et produkt eller en tjeneste, der omtales i deres bidrag. Medtag ikke udokumenterede påstande om pris, ydeevne, sikkerhed, beskyttelse af personlige oplysninger eller sammenligninger. Eksempler, der kan køres, må som standard ikke sende elevdata eller udføre offentlige handlinger via en ekstern tredjepartstjeneste.

## Generelle retningslinjer for skrivning

- Sørg for, at alle dine URL'er er omgivet af kantede parenteser efterfulgt af en parentes uden ekstra mellemrum omkring eller inden i dem `[]()`.
- Sørg for, at alle relative links (dvs. links til andre filer og mapper i repositoriet) begynder med en `./` der henviser til en fil eller mappe i den aktuelle arbejdsmappe, eller en `../` der henviser til en fil eller mappe i en overordnet arbejdsmappe.
- Sørg for, at alle relative links (dvs. links til andre filer og mapper i repositoriet) har et sporings-id (dvs. `?` eller `&` derefter `wt.mc_id=` eller `WT.mc_id=`) til sidst. Links til den genererede `translations/` mappe er undtaget fra sporings-id'er, men skal stadig pege på eksisterende filer.
- Sørg for, at alle URL'er fra følgende domæner _github.com, microsoft.com, visualstudio.com, aka.ms og azure.com_ har et sporings-id (dvs. `?` eller `&` derefter `wt.mc_id=` eller `WT.mc_id=`) til sidst.
- Sørg for, at dine links ikke indeholder en landespecifik lokalitet (dvs. `/en-us/` eller `/en/`).
- Sørg for, at alle billeder gemmes i mappen `./images` -mappen.
- Sørg for, at billederne har beskrivende navne, der kun bruger engelske tegn, tal og bindestreger.

## GitHub-workflows

Se
[værktøjer til repositoriet](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Når du indsender en pull request, aktiveres fire forskellige workflows for at kontrollere, at de foregående regler er overholdt.
Følg blot instruktionerne her for at bestå workflow-kontrollerne.

- [Kontrollér for ødelagte relative stier](#check-broken-relative-paths)
- [Kontrollér, at stier har sporings-id](#check-paths-have-tracking)
- [Kontrollér, at URL'er har sporings-id](#check-urls-have-tracking)
- [Kontrollér, at URL'er ikke indeholder lokalitet](#check-urls-dont-have-locale)

### Kontrollér for ødelagte relative stier

Dette workflow sikrer, at alle relative stier i dine filer fungerer.
Dette repository er publiceret på GitHub Pages, så du skal være meget omhyggelig, når du angiver links, der forbinder det hele, så du ikke sender nogen det forkerte sted hen.

Du kan nemt kontrollere, at dine links fungerer korrekt, ved at bruge VS Code.

Når du f.eks. holder markøren over et link i dine filer, får du mulighed for at følge linket ved at trykke på **ctrl + klik**

![Skærmbillede af VS Code, der viser Følg links](../../translated_images/da/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Hvis du klikker på et link, og det ikke fungerer lokalt, vil workflowet helt sikkert blive udløst, og linket vil ikke fungere på GitHub.

Prøv at skrive linket ved hjælp af VS Code for at løse problemet.

Når du skriver `./` eller `../` vil VS Code bede dig om at vælge mellem de tilgængelige muligheder ud fra det, du skrev.

![Skærmbillede af VS Code, der viser valg af relativ sti](../../translated_images/da/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Følg stien ved at klikke på den ønskede fil eller mappe, så kan du være sikker på, at stien ikke er ødelagt.

Når du har tilføjet den korrekte relative sti, skal du gemme og pushe dine ændringer. Derefter udløses workflowet igen for at kontrollere ændringerne.
Hvis kontrollen består, er du klar til at fortsætte.

### Kontrollér, at stier har sporings-id

Dette workflow sikrer, at relative stier har sporings-id'er, med undtagelse af links til den genererede `translations/` mappe. Kontrollen for ødelagte stier validerer stadig disse oversættelsesmål.
Dette repository er publiceret på GitHub Pages, så vi skal spore bevægelserne mellem de forskellige filer og mapper.

Du kan kontrollere, at dine relative stier har sporings-id, ved at se efter følgende tekst `?wt.mc_id=` til sidst i stien.
Hvis den er føjet til dine relative stier, består du denne kontrol.

Ellers får du muligvis følgende fejl.

![Skærmbillede af GitHub-kommentar, der viser manglende sporing af stier](../../translated_images/da/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Prøv at åbne den filsti, som workflowet fremhævede, og føj sporings-id'et til sidst i de relative stier for at løse problemet.

Når du har tilføjet sporings-id'et, skal du gemme og pushe dine ændringer. Derefter udløses workflowet igen for at kontrollere ændringerne.
Hvis kontrollen består, er du klar til at fortsætte.

### Kontrollér, at URL'er har sporings-id

Dette workflow sikrer, at alle web-URL'er indeholder sporingsoplysninger.
Dette repository er tilgængeligt for alle, så du skal sikre, at adgangen spores, så du kan se, hvor trafikken kommer fra.

Du kan kontrollere, at dine URL'er indeholder sporingsoplysninger, ved at se efter følgende tekst `?wt.mc_id=` til sidst i URL'en.
Hvis den er føjet til dine URL'er, består du denne kontrol.

Ellers får du muligvis følgende fejl.

![Skærmbillede af GitHub-kommentar, der viser manglende sporing af URL'er](../../translated_images/da/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Prøv at åbne den filsti, som workflowet fremhævede, og føj sporings-id'et til sidst i URL'erne for at løse problemet.

Når du har tilføjet sporings-id'et, skal du gemme og pushe dine ændringer. Derefter udløses workflowet igen for at kontrollere ændringerne.
Hvis kontrollen består, er du klar til at fortsætte.

### Kontrollér, at URL'er ikke indeholder lokalitet

Dette workflow sikrer, at web-URL'er ikke indeholder landespecifikke lokaliteter.
Dette repository er tilgængeligt for alle i hele verden, så du skal sørge for ikke at medtage dit lands lokalitet i URL'er.

Du kan kontrollere, at dine URL'er ikke indeholder en landelokalitet, ved at se efter følgende tekst `/en-us/` eller `/en/` eller en anden sproglokalitet noget sted i URL'en.
Hvis den ikke findes i dine URL'er, består du denne kontrol.

Ellers får du muligvis følgende fejl.

![Skærmbillede af GitHub-kommentar, der viser tilføjelse af landelokalitet til URL'er](../../translated_images/da/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Prøv at åbne den filsti, som workflowet fremhævede, og fjern landelokaliteten fra URL'erne for at løse problemet.

Når du har fjernet landelokaliteten, skal du gemme og pushe dine ændringer. Derefter udløses workflowet igen for at kontrollere ændringerne.
Hvis kontrollen består, er du klar til at fortsætte.

Tillykke! Vi vender tilbage til dig så hurtigt som muligt med feedback om dit bidrag.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->