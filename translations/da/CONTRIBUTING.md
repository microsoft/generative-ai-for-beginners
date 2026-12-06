# Sådan bidrager du

Dette projekt tager gerne imod bidrag og forslag. De fleste bidrag kræver, at du
accepterer en Contributor License Agreement (CLA), hvor du erklærer, at du har ret til
og faktisk giver os rettighederne til at bruge dit bidrag. Du kan finde flere oplysninger på
<https://cla.microsoft.com>.

> Vigtigt: Når du oversætter tekst i dette repository, skal du sørge for ikke at bruge maskinoversættelse. Vi får oversættelserne kontrolleret af fællesskabet, så meld dig kun til at oversætte til sprog, du behersker.

Når du indsender en pull request, vil en CLA-bot automatisk afgøre, om du skal
indsende en CLA, og markere din PR i overensstemmelse hermed (f.eks. med en etiket eller kommentar). Følg blot
instruktionerne fra botten. Du skal kun gøre dette én gang på tværs af alle repositories, der bruger vores CLA.

## Adfærdskodeks

Dette projekt har tilsluttet sig [Microsofts adfærdskodeks for open source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Du kan finde flere oplysninger i [ofte stillede spørgsmål om adfærdskodekset](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) eller kontakte [opencode@microsoft.com](mailto:opencode@microsoft.com), hvis du har yderligere spørgsmål eller kommentarer.

## Spørgsmål eller problem?

Opret ikke GitHub-issues med generelle supportspørgsmål, da GitHub-listen skal bruges til funktionsønsker og fejlrapporter. På den måde kan vi lettere holde styr på faktiske problemer eller fejl i koden og holde den generelle diskussion adskilt fra selve koden.

## Tastefejl, problemer, fejl og bidrag

Følg disse anbefalinger, når du indsender ændringer til Generative AI for Beginners-repositoriet.

* Lav altid en fork af repositoriet til din egen konto, før du foretager dine ændringer
* Kombiner ikke flere ændringer i én pull request. Indsend for eksempel fejlrettelser og dokumentationsopdateringer i separate PR'er
* Hvis din pull request viser merge-konflikter, skal du sørge for at opdatere din lokale main, så den afspejler indholdet i hovedrepositoriet, før du foretager dine ændringer
* Hvis du indsender en oversættelse, skal du oprette én PR for alle de oversatte filer, da vi ikke accepterer delvise oversættelser af indholdet
* Hvis du indsender en rettelse af en tastefejl eller dokumentation, kan du samle ændringerne i én PR, hvor det er passende

## Redaktionelt omfang og tredjepartsprodukter

Dette undervisningsmateriale fokuserer på Microsoft-teknologier og leverandørneutrale åbne standarder. Bidrag skal have et klart undervisningsformål og må ikke primært have til hensigt at introducere eller promovere et kommercielt tredjepartsprodukt, en hostet tjeneste, en modelrouter, et SDK, en MCP-server eller et andet leverandørspecifikt tilbud.

Der må henvises til open source-software og tredjepartsafhængigheder, når de er nødvendige for at forklare en åben standard eller et interoperabilitetsscenarie, præsenteres neutralt og ikke er centreret om en leverandørs produkt eller hostede endpoint. Hvis dit foreslåede bidrag indeholder et leverandørspecifikt produkt eller en leverandørspecifik tjeneste, skal du oprette et issue og få godkendelse fra en vedligeholder, før du indsender en pull request.

Bidragydere skal oplyse om enhver relevant ansættelse, ethvert ejerskab, sponsorat eller anden tilknytning til et produkt eller en tjeneste, der omtales i deres bidrag. Medtag ikke udokumenterede påstande om priser, ydeevne, sikkerhed eller privatliv eller udokumenterede sammenligninger. Eksempler, der kan køres, må som standard ikke sende deltagerdata eller udføre offentlige handlinger gennem en ekstern tredjepartstjeneste.

## Generelle retningslinjer for skrivning

- Sørg for, at alle dine URL'er er omsluttet af kantede parenteser efterfulgt af en parentes uden ekstra mellemrum omkring eller inde i dem `[]()`.
- Sørg for, at alle relative links (dvs. links til andre filer og mapper i repositoriet) begynder med `./`, som henviser til en fil eller mappe i den aktuelle arbejdsmappe, eller `../`, som henviser til en fil eller mappe i en overordnet arbejdsmappe.
- Sørg for, at alle relative links (dvs. links til andre filer og mapper i repositoriet) har et sporings-ID (dvs. `?` eller `&` efterfulgt af `wt.mc_id=` eller `WT.mc_id=`) til sidst.
- Sørg for, at alle URL'er fra følgende domæner _github.com, microsoft.com, visualstudio.com, aka.ms og azure.com_ har et sporings-ID (dvs. `?` eller `&` efterfulgt af `wt.mc_id=` eller `WT.mc_id=`) til sidst.
- Sørg for, at dine links ikke indeholder en landespecifik landestandard (dvs. `/en-us/` eller `/en/`).
- Sørg for, at alle billeder gemmes i mappen `./images`.
- Sørg for, at billederne har beskrivende navne med engelske bogstaver, tal og bindestreger.

## GitHub-workflows

Se oplysninger om opsætning af PDF-eksport og vedligeholdelse af TypeScript-afhængigheder i
[Værktøjer til repositoriet](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Når du indsender en pull request, udløses fire forskellige workflows, som kontrollerer ovenstående regler.
Følg blot instruktionerne her for at bestå workflowkontrollerne.

- [Kontrol af ugyldige relative stier](#check-broken-relative-paths)
- [Kontrol af sporing i stier](#check-paths-have-tracking)
- [Kontrol af sporing i URL'er](#check-urls-have-tracking)
- [Kontrol af, at URL'er ikke indeholder landestandarder](#check-urls-dont-have-locale)

### Kontrol af ugyldige relative stier

Dette workflow sikrer, at alle relative stier i dine filer fungerer.
Dette repository er udgivet på GitHub Pages, så du skal være meget omhyggelig, når du skriver de links, der binder det hele sammen, så ingen ledes til det forkerte sted.

For at sikre, at dine links fungerer korrekt, kan du blot kontrollere dem i VS Code.

Når du for eksempel holder markøren over et link i dine filer, bliver du bedt om at følge linket ved at trykke på **ctrl + click**

![Skærmbillede af, hvordan links følges i VS Code](../../translated_images/da/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Skærmbillede fra VS Code med en opfordring til at følge et link, når du holder markøren over det.")

Hvis du klikker på et link, og det ikke fungerer lokalt, vil det med sikkerhed udløse workflowet og heller ikke fungere på GitHub.

For at løse problemet kan du prøve at skrive linket med hjælp fra VS Code.

Når du skriver `./` eller `../`, vil VS Code bede dig vælge mellem de tilgængelige muligheder ud fra det, du har skrevet.

![Skærmbillede af valg af relativ sti i VS Code](../../translated_images/da/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Skærmbillede fra VS Code med en opfordring til at vælge en relativ sti fra en pop op-liste.")

Følg stien ved at klikke på den ønskede fil eller mappe, så kan du være sikker på, at din sti ikke er ugyldig.

Når du har tilføjet den korrekte relative sti, gemt og pushet dine ændringer, udløses workflowet igen for at kontrollere dine ændringer.
Hvis du består kontrollen, er du klar til at fortsætte.

### Kontrol af sporing i stier

Dette workflow sikrer, at alle relative stier indeholder sporing.
Dette repository er udgivet på GitHub Pages, så vi skal spore bevægelsen mellem de forskellige filer og mapper.

For at sikre, at dine relative stier indeholder sporing, skal du blot kontrollere, om følgende tekst `?wt.mc_id=` står til sidst i stien.
Hvis den er føjet til dine relative stier, vil du bestå denne kontrol.

Hvis ikke, kan du få følgende fejl.

![Skærmbillede af GitHub-kommentar om manglende sporing i stier](../../translated_images/da/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Skærmbillede af en GitHub-kommentar, der viser manglende sporing i relative stier")

For at løse problemet kan du prøve at åbne filen på den sti, som workflowet fremhævede, og tilføje sporings-ID'et til sidst i de relative stier.

Når du har tilføjet sporings-ID'et, gemt og pushet dine ændringer, udløses workflowet igen for at kontrollere dine ændringer.
Hvis du består kontrollen, er du klar til at fortsætte.

### Kontrol af sporing i URL'er

Dette workflow sikrer, at alle web-URL'er indeholder sporing.
Dette repository er tilgængeligt for alle, så du skal sørge for at spore adgangen for at vide, hvor trafikken kommer fra.

For at sikre, at dine URL'er indeholder sporing, skal du blot kontrollere, om følgende tekst `?wt.mc_id=` står til sidst i URL'en.
Hvis den er føjet til dine URL'er, vil du bestå denne kontrol.

Hvis ikke, kan du få følgende fejl.

![Skærmbillede af GitHub-kommentar om manglende sporing i URL'er](../../translated_images/da/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Skærmbillede af en GitHub-kommentar, der viser manglende sporing i URL'er")

For at løse problemet kan du prøve at åbne filen på den sti, som workflowet fremhævede, og tilføje sporings-ID'et til sidst i URL'erne.

Når du har tilføjet sporings-ID'et, gemt og pushet dine ændringer, udløses workflowet igen for at kontrollere dine ændringer.
Hvis du består kontrollen, er du klar til at fortsætte.

### Kontrol af, at URL'er ikke indeholder landestandarder

Dette workflow sikrer, at ingen web-URL'er indeholder en landespecifik landestandard.
Dette repository er tilgængeligt for alle i hele verden, så du skal sørge for ikke at medtage dit lands landestandard i URL'er.

For at sikre, at dine URL'er ikke indeholder en landestandard, skal du blot kontrollere, om følgende tekst `/en-us/` eller `/en/` eller en anden sproglig landestandard findes et sted i URL'en.
Hvis den ikke findes i dine URL'er, vil du bestå denne kontrol.

Hvis ikke, kan du få følgende fejl.

![Skærmbillede af GitHub-kommentar om landestandard](../../translated_images/da/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Skærmbillede af en GitHub-kommentar, der viser en landestandard tilføjet til URL'er")

For at løse problemet kan du prøve at åbne filen på den sti, som workflowet fremhævede, og fjerne landestandarden fra URL'erne.

Når du har fjernet landestandarden, gemt og pushet dine ændringer, udløses workflowet igen for at kontrollere dine ændringer.
Hvis du består kontrollen, er du klar til at fortsætte.

Tillykke! Vi vender tilbage til dig hurtigst muligt med feedback på dit bidrag.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->