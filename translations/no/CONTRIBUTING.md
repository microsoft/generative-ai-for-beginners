# Bidra

Dette prosjektet ønsker bidrag og forslag velkommen. De fleste bidrag krever at du
godtar en bidragsyterlisensavtale (CLA) der du erklærer at du har rett til å
og faktisk gir oss rettighetene til å bruke bidraget ditt. Du finner mer informasjon på
<https://cla.microsoft.com>.

> Viktig: Når du oversetter tekst i dette repositoriet, må du passe på at du ikke bruker maskinoversettelse. Vi vil kontrollere oversettelsene gjennom fellesskapet, så meld deg bare til å oversette til språk du behersker godt.

Når du sender inn en pull request, vil en CLA-bot automatisk avgjøre om du må
oppgi en CLA, og merke PR-en på riktig måte (f.eks. etikett, kommentar). Bare følg
instruksjonene fra boten. Du trenger bare å gjøre dette én gang for alle repositorier som bruker CLA-en vår.

## Atferdsregler

Dette prosjektet har tatt i bruk [Microsofts regler for god oppførsel for åpen kildekode](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Hvis du vil ha mer informasjon, kan du lese [vanlige spørsmål om atferdsreglene](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) eller kontakte [opencode@microsoft.com](mailto:opencode@microsoft.com) hvis du har flere spørsmål eller kommentarer.

## Spørsmål eller problemer?

Ikke opprett GitHub-saker for generelle spørsmål om brukerstøtte. GitHub-sakssystemet skal brukes til funksjonsforespørsler og feilrapporter. Slik kan vi enklere spore faktiske problemer eller feil i koden og holde den generelle diskusjonen atskilt fra selve koden.

## Skrivefeil, problemer, feil og bidrag

Følg disse anbefalingene når du sender inn endringer i repositoriet Generative AI for Beginners.

* Fork alltid repositoriet til din egen konto før du gjør endringer
* Ikke kombiner flere endringer i én pull request. Send for eksempel inn feilrettinger og dokumentasjonsoppdateringer i separate PR-er
* Hvis pull request-en din viser sammenslåingskonflikter, må du sørge for å oppdatere den lokale main-grenen slik at den speiler innholdet i hovedrepositoriet før du gjør endringer
* Hvis du sender inn en oversettelse, oppretter du én PR med alle de oversatte filene, siden vi ikke godtar delvise oversettelser av innholdet
* Hvis du sender inn en retting av en skrivefeil eller dokumentasjon, kan du samle endringene i én PR når det passer

## Redaksjonelt omfang og tredjepartsprodukter

Dette læreplanopplegget fokuserer på Microsoft-teknologier og leverandørnøytrale, åpne standarder. Bidrag bør ha et tydelig pedagogisk formål og må ikke primært være ment å introdusere eller markedsføre et kommersielt tredjepartsprodukt, en driftet tjeneste, en modellruter, et SDK, en MCP-server eller et annet leverandørspesifikt tilbud.

Programvare med åpen kildekode og tredjepartsavhengigheter kan omtales når det er nødvendig for å forklare en åpen standard eller et scenario for samvirkingsevne, presenteres på en nøytral måte og ikke er sentrert rundt en leverandørs produkt eller driftede endepunkt. Hvis det foreslåtte bidraget ditt omfatter et leverandørspesifikt produkt eller en tjeneste, oppretter du en sak og innhenter godkjenning fra vedlikeholderne før du sender inn en pull request.

Bidragsytere må opplyse om relevant ansettelsesforhold, eierskap, sponsing eller annen tilknytning til et produkt eller en tjeneste som omtales i bidraget. Ikke ta med udokumenterte påstander om pris, ytelse, sikkerhet, personvern eller sammenligninger. Kjørbare eksempler må som standard ikke overføre læringsdata eller utføre offentlige handlinger gjennom en ekstern tredjepartstjeneste.

## Generelle retningslinjer for skriving

- Sørg for at alle nettadressene dine står i hakeparenteser etterfulgt av parenteser, uten ekstra mellomrom rundt eller inni dem `[]()`.
- Sørg for at alle relative lenker (det vil si lenker til andre filer og mapper i repositoriet) starter med en `./` som viser til en fil eller mappe i den gjeldende arbeidskatalogen, eller en `../` som viser til en fil eller mappe i en overordnet arbeidskatalog.
- Sørg for at alle relative lenker (det vil si lenker til andre filer og mapper i repositoriet) har en sporings-ID (det vil si `?` eller `&` deretter `wt.mc_id=` eller `WT.mc_id=`) på slutten. Lenker til den genererte `translations/` katalogen er unntatt fra kravet om sporings-ID, men må fortsatt peke til eksisterende filer.
- Sørg for at alle nettadresser fra følgende domener _github.com, microsoft.com, visualstudio.com, aka.ms og azure.com_ har en sporings-ID (det vil si `?` eller `&` deretter `wt.mc_id=` eller `WT.mc_id=`) på slutten.
- Sørg for at lenkene dine ikke inneholder landspesifikke lokalitetsinnstillinger (det vil si `/en-us/` eller `/en/`).
- Sørg for at alle bilder lagres i `./images` mappen.
- Sørg for at bildene har beskrivende navn med engelske bokstaver, tall og bindestreker.

## GitHub-arbeidsflyter

Se
[verktøy for repositoriet](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Når du sender inn en pull request, utløses fire ulike arbeidsflyter for å kontrollere at de foregående reglene er fulgt.
Følg instruksjonene her for å bestå kontrollene i arbeidsflyten.

- [Kontroller ødelagte relative baner](#check-broken-relative-paths)
- [Kontroller at baner har sporings-ID](#check-paths-have-tracking)
- [Kontroller at nettadresser har sporings-ID](#check-urls-have-tracking)
- [Kontroller at nettadresser ikke har lokalitetsinnstillinger](#check-urls-dont-have-locale)

### Kontroller ødelagte relative baner

Denne arbeidsflyten kontrollerer at alle relative baner i filene dine fungerer.
Dette repositoriet publiseres på GitHub Pages, så du må være svært nøye når du skriver lenkene som binder alt sammen, slik at du ikke sender noen til feil sted.

For å kontrollere at lenkene fungerer som de skal, kan du bruke VS Code.

Når du for eksempel holder markøren over en lenke i filene dine, får du beskjed om at du kan følge lenken ved å trykke på **Ctrl + klikk**

![Skjermbilde av «følg lenker» i VS Code](../../translated_images/no/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Hvis du klikker på en lenke og den ikke fungerer lokalt, vil den helt sikkert utløse arbeidsflyten og heller ikke fungere på GitHub.

For å løse dette problemet kan du prøve å skrive inn lenken ved hjelp av VS Code.

Når du skriver `./` eller `../` vil VS Code be deg velge blant de tilgjengelige alternativene basert på det du skrev inn.

![Skjermbilde av valg av relativ bane i VS Code](../../translated_images/no/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Følg banen ved å klikke på ønsket fil eller mappe, så kan du være sikker på at banen ikke er ødelagt.

Når du har lagt til riktig relativ bane, lagret og sendt inn endringene, utløses arbeidsflyten på nytt for å kontrollere dem.
Hvis kontrollen godkjennes, er alt i orden.

### Kontroller at baner har sporings-ID

Denne arbeidsflyten kontrollerer at relative baner har sporings-ID-er, med unntak av lenker til den genererte `translations/` katalogen. Kontrollen av ødelagte baner validerer fortsatt disse oversettelsesmålene.
Dette repositoriet publiseres på GitHub Pages, så vi må spore navigasjonen mellom de ulike filene og mappene.

For å kontrollere at de relative banene dine har sporingsinformasjon, ser du etter følgende tekst `?wt.mc_id=` på slutten av banen.
Hvis dette er lagt til på de relative banene dine, består du denne kontrollen.

Hvis ikke, kan du få følgende feil.

![Skjermbilde av GitHub-kommentar om manglende sporing for baner](../../translated_images/no/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

For å løse dette problemet kan du åpne filbanen som arbeidsflyten fremhevet, og legge til sporings-ID-en på slutten av de relative banene.

Når du har lagt til sporings-ID-en, lagret og sendt inn endringene, utløses arbeidsflyten på nytt for å kontrollere dem.
Hvis kontrollen godkjennes, er alt i orden.

### Kontroller at nettadresser har sporings-ID

Denne arbeidsflyten kontrollerer at alle nettadresser inneholder sporingsinformasjon.
Dette repositoriet er tilgjengelig for alle, så du må sørge for å spore tilgangen for å vite hvor trafikken kommer fra.

For å kontrollere at nettadressene dine inneholder sporingsinformasjon, ser du etter følgende tekst `?wt.mc_id=` på slutten av nettadressen.
Hvis dette er lagt til i nettadressene dine, består du denne kontrollen.

Hvis ikke, kan du få følgende feil.

![Skjermbilde av GitHub-kommentar om manglende sporing for nettadresser](../../translated_images/no/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

For å løse dette problemet kan du åpne filbanen som arbeidsflyten fremhevet, og legge til sporings-ID-en på slutten av nettadressene.

Når du har lagt til sporings-ID-en, lagret og sendt inn endringene, utløses arbeidsflyten på nytt for å kontrollere dem.
Hvis kontrollen godkjennes, er alt i orden.

### Kontroller at nettadresser ikke har lokalitetsinnstillinger

Denne arbeidsflyten kontrollerer at nettadresser ikke inneholder landspesifikke lokalitetsinnstillinger.
Dette repositoriet er tilgjengelig for alle i hele verden, så du må passe på at nettadressene ikke inneholder lokalitetsinnstillingene for landet ditt.

For å kontrollere at nettadressene dine ikke inneholder landets lokalitetsinnstillinger, ser du etter følgende tekst `/en-us/` eller `/en/` eller en annen språkinnstilling noe sted i nettadressen.
Hvis dette ikke forekommer i nettadressene dine, består du denne kontrollen.

Hvis ikke, kan du få følgende feil.

![Skjermbilde av GitHub-kommentar om landspesifikke lokalitetsinnstillinger](../../translated_images/no/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

For å løse dette problemet kan du åpne filbanen som arbeidsflyten fremhevet, og fjerne landets lokalitetsinnstilling fra nettadressene.

Når du har fjernet landets lokalitetsinnstilling, lagret og sendt inn endringene, utløses arbeidsflyten på nytt for å kontrollere dem.
Hvis kontrollen godkjennes, er alt i orden.

Gratulerer! Vi kommer tilbake til deg så snart som mulig med tilbakemeldinger om bidraget ditt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->