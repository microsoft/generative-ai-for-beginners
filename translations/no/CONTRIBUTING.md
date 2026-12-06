# Bidra

Dette prosjektet ønsker bidrag og forslag velkommen. De fleste bidrag krever at du
godtar en Contributor License Agreement (CLA) som erklærer at du har rett til å gi oss,
og faktisk gir oss, rettighetene til å bruke bidraget ditt. Du finner mer informasjon på
<https://cla.microsoft.com>.

> Viktig: Når du oversetter tekst i dette repositoriet, må du passe på at du ikke bruker maskinoversettelse. Vi vil få fellesskapet til å kontrollere oversettelsene, så meld deg bare frivillig til å oversette til språk du behersker.

Når du sender inn en pull-forespørsel, vil en CLA-bot automatisk avgjøre om du må
sende inn en CLA, og merke PR-en på riktig måte (f.eks. med en etikett eller kommentar). Bare følg
instruksjonene fra boten. Du trenger bare å gjøre dette én gang for alle repositoriene som bruker CLA-en vår.

## Retningslinjer for god oppførsel

Dette prosjektet har innført [Microsofts retningslinjer for god oppførsel i åpen kildekode](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Hvis du vil ha mer informasjon, kan du lese [vanlige spørsmål om retningslinjene for god oppførsel](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) eller kontakte [opencode@microsoft.com](mailto:opencode@microsoft.com) hvis du har flere spørsmål eller kommentarer.

## Spørsmål eller problem?

Ikke opprett GitHub-saker for generelle spørsmål om brukerstøtte, siden GitHub-listen skal brukes til funksjonsforespørsler og feilrapporter. På denne måten kan vi enklere følge opp faktiske problemer eller feil i koden og holde den generelle diskusjonen atskilt fra selve koden.

## Skrivefeil, problemer, feil og bidrag

Følg disse anbefalingene når du sender inn endringer i repositoriet Generative AI for Beginners.

* Fork alltid repositoriet til din egen konto før du gjør endringer
* Ikke kombiner flere endringer i én pull-forespørsel. Send for eksempel inn feilrettinger og oppdateringer av dokumentasjonen i separate PR-er
* Hvis pull-forespørselen din viser flettekonflikter, må du sørge for å oppdatere den lokale main slik at den speiler innholdet i hovedrepositoriet før du gjør endringer
* Hvis du sender inn en oversettelse, oppretter du én PR for alle de oversatte filene, siden vi ikke godtar delvise oversettelser av innholdet
* Hvis du sender inn en retting av skrivefeil eller dokumentasjon, kan du kombinere endringene i én PR der det passer

## Redaksjonelt omfang og tredjepartsprodukter

Dette pensumet fokuserer på Microsoft-teknologier og åpne standarder som er uavhengige av leverandører. Bidrag bør ha et tydelig pedagogisk formål og må ikke først og fremst være ment å introdusere eller fremme et kommersielt tredjepartsprodukt, en driftet tjeneste, en modellruter, et SDK, en MCP-server eller et annet leverandørspesifikt tilbud.

Det kan henvises til programvare med åpen kildekode og tredjepartsavhengigheter når det er nødvendig for å forklare en åpen standard eller et scenario for samvirking, de presenteres på en nøytral måte, og de ikke fokuserer på et produkt eller et driftet endepunkt fra en bestemt leverandør. Hvis det foreslåtte bidraget ditt omfatter et leverandørspesifikt produkt eller en tjeneste, oppretter du en sak og innhenter godkjenning fra vedlikeholderne før du sender inn en pull-forespørsel.

Bidragsytere må opplyse om relevant ansettelsesforhold, eierskap, sponsing eller andre tilknytninger til produkter eller tjenester som omtales i bidraget. Ikke ta med udokumenterte påstander om pris, ytelse, sikkerhet, personvern eller sammenligninger. Kjørbare eksempler må som standard ikke overføre elevdata eller utføre offentlige handlinger via en ekstern tredjepartstjeneste.

## Generelle skriveråd

- Sørg for at alle nettadressene dine står i hakeparenteser etterfulgt av en parentes, uten ekstra mellomrom rundt dem eller inni dem `[]()`.
- Sørg for at alle relative lenker (dvs. lenker til andre filer og mapper i repositoriet) begynner med en `./` som viser til en fil eller mappe i gjeldende arbeidskatalog, eller en `../` som viser til en fil eller mappe i en overordnet arbeidskatalog.
- Sørg for at alle relative lenker (dvs. lenker til andre filer og mapper i repositoriet) har en sporings-ID (dvs. `?` eller `&` etterfulgt av `wt.mc_id=` eller `WT.mc_id=`) til slutt.
- Sørg for at alle nettadresser fra følgende domener _github.com, microsoft.com, visualstudio.com, aka.ms og azure.com_ har en sporings-ID (dvs. `?` eller `&` etterfulgt av `wt.mc_id=` eller `WT.mc_id=`) til slutt.
- Sørg for at lenkene dine ikke inneholder en landsspesifikk språkinnstilling (dvs. `/en-us/` eller `/en/`).
- Sørg for at alle bilder lagres i mappen `./images`.
- Sørg for at bildene har beskrivende navn med engelske tegn, tall og bindestreker.

## GitHub-arbeidsflyter

Se
[Verktøy for repositoriet](./docs/tooling.md?WT.mc_id=academic-105485-koreyst) for oppsett av PDF-eksport og vedlikehold av TypeScript-avhengigheter.

Når du sender inn en pull-forespørsel, startes fire ulike arbeidsflyter for å validere reglene ovenfor.
Følg instruksjonene her for å bestå kontrollene i arbeidsflytene.

- [Kontroller ødelagte relative baner](#check-broken-relative-paths)
- [Kontroller at baner har sporingsinformasjon](#check-paths-have-tracking)
- [Kontroller at nettadresser har sporingsinformasjon](#check-urls-have-tracking)
- [Kontroller at nettadresser ikke har en språkinnstilling](#check-urls-dont-have-locale)

### Kontroller ødelagte relative baner

Denne arbeidsflyten kontrollerer at alle relative baner i filene dine fungerer.
Dette repositoriet publiseres på GitHub Pages, så du må være svært nøye når du skriver lenkene som kobler alt sammen, slik at de ikke sender noen til feil sted.

Du kan enkelt kontrollere at lenkene fungerer som de skal, ved å bruke VS Code.

Når du holder pekeren over en lenke i filene dine, kan du for eksempel følge lenken ved å trykke på **ctrl + klikk**

![Skjermbilde av hvordan du følger lenker i VS Code](../../translated_images/no/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Skjermbilde av VS Code-ledeteksten for å følge en lenke når du holder pekeren over den.")

Hvis du klikker på en lenke og den ikke fungerer lokalt, vil arbeidsflyten utvilsomt bli startet, og lenken vil heller ikke fungere på GitHub.

For å løse dette problemet kan du prøve å skrive inn lenken ved hjelp av VS Code.

Når du skriver `./` eller `../`, foreslår VS Code tilgjengelige alternativer ut fra det du har skrevet.

![Skjermbilde av hvordan du velger en relativ bane i VS Code](../../translated_images/no/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Skjermbilde av VS Code-ledeteksten for å velge en relativ bane fra en hurtigmeny.")

Følg banen ved å klikke på ønsket fil eller mappe, så kan du være sikker på at banen ikke er ødelagt.

Når du har lagt til riktig relativ bane, lagret og sendt inn endringene, startes arbeidsflyten på nytt for å kontrollere endringene dine.
Hvis kontrollen godkjennes, er alt i orden.

### Kontroller at baner har sporingsinformasjon

Denne arbeidsflyten kontrollerer at alle relative baner har sporingsinformasjon.
Dette repositoriet publiseres på GitHub Pages, så vi må spore navigeringen mellom de ulike filene og mappene.

Kontroller at de relative banene dine har sporingsinformasjon, ved å se etter følgende tekst `?wt.mc_id=` på slutten av banen.
Hvis den er lagt til på de relative banene dine, består du denne kontrollen.

Hvis ikke kan du få følgende feil.

![Skjermbilde av GitHub-kommentar om manglende sporingsinformasjon i baner](../../translated_images/no/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Skjermbilde av en GitHub-kommentar som viser manglende sporingsinformasjon i relative baner")

For å løse dette problemet kan du prøve å åpne filbanen som arbeidsflyten markerte, og legge til sporings-ID-en på slutten av de relative banene.

Når du har lagt til sporings-ID-en, lagret og sendt inn endringene, startes arbeidsflyten på nytt for å kontrollere endringene dine.
Hvis kontrollen godkjennes, er alt i orden.

### Kontroller at nettadresser har sporingsinformasjon

Denne arbeidsflyten kontrollerer at alle nettadresser har sporingsinformasjon.
Dette repositoriet er tilgjengelig for alle, så du må sørge for å spore tilgangen for å vite hvor trafikken kommer fra.

Kontroller at nettadressene dine har sporingsinformasjon, ved å se etter følgende tekst `?wt.mc_id=` på slutten av nettadressen.
Hvis den er lagt til på nettadressene dine, består du denne kontrollen.

Hvis ikke kan du få følgende feil.

![Skjermbilde av GitHub-kommentar om manglende sporingsinformasjon i nettadresser](../../translated_images/no/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Skjermbilde av en GitHub-kommentar som viser manglende sporingsinformasjon i nettadresser")

For å løse dette problemet kan du prøve å åpne filbanen som arbeidsflyten markerte, og legge til sporings-ID-en på slutten av nettadressene.

Når du har lagt til sporings-ID-en, lagret og sendt inn endringene, startes arbeidsflyten på nytt for å kontrollere endringene dine.
Hvis kontrollen godkjennes, er alt i orden.

### Kontroller at nettadresser ikke har en språkinnstilling

Denne arbeidsflyten kontrollerer at nettadressene ikke har en landsspesifikk språkinnstilling.
Dette repositoriet er tilgjengelig for alle i hele verden, så du må passe på at nettadressene ikke inneholder landets språkinnstilling.

Kontroller at nettadressene dine ikke har en landsspesifikk språkinnstilling, ved å se etter følgende tekst `/en-us/` eller `/en/` eller en annen språkinnstilling hvor som helst i nettadressen.
Hvis den ikke finnes i nettadressene dine, består du denne kontrollen.

Hvis ikke kan du få følgende feil.

![Skjermbilde av GitHub-kommentar om landsspesifikk språkinnstilling](../../translated_images/no/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Skjermbilde av en GitHub-kommentar som viser at landsspesifikk språkinnstilling er lagt til i nettadresser")

For å løse dette problemet kan du prøve å åpne filbanen som arbeidsflyten markerte, og fjerne den landsspesifikke språkinnstillingen fra nettadressene.

Når du har fjernet den landsspesifikke språkinnstillingen, lagret og sendt inn endringene, startes arbeidsflyten på nytt for å kontrollere endringene dine.
Hvis kontrollen godkjennes, er alt i orden.

Gratulerer! Vi kommer tilbake til deg så snart som mulig med tilbakemelding om bidraget ditt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->