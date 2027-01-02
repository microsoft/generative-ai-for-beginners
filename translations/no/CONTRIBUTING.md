# Bidra

Dette prosjektet ønsker bidrag og forslag velkommen. De fleste bidrag krever at du
godtar en Contributor License Agreement (CLA) der du erklærer at du har rett til å
og faktisk gir oss rettighetene til å bruke bidraget ditt. Du finner mer informasjon på
<https://cla.microsoft.com>.

> Viktig: Når du oversetter tekst i dette repositoriet, må du passe på at du ikke bruker maskinoversettelse. Vi vil få oversettelsene gjennomgått av fellesskapet, så meld deg bare til oversettelser på språk du behersker.

Når du sender inn en pull request, vil en CLA-bot automatisk avgjøre om du må
levere en CLA og merke PR-en på riktig måte (f.eks. med en etikett eller kommentar). Bare følg
instruksjonene fra boten. Du trenger bare å gjøre dette én gang for alle repositoriene som bruker CLA-en vår.

## Atferdsregler

Dette prosjektet har innført [Microsofts atferdsregler for åpen kildekode](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Hvis du vil ha mer informasjon, kan du lese [vanlige spørsmål om atferdsreglene](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) eller kontakte [opencode@microsoft.com](mailto:opencode@microsoft.com) hvis du har flere spørsmål eller kommentarer.

## Spørsmål eller problem?

Ikke opprett GitHub-saker for generelle spørsmål om brukerstøtte. GitHub-saklisten skal brukes til funksjonsønsker og feilrapporter. På denne måten kan vi enklere holde oversikt over faktiske problemer eller feil i koden og skille den generelle diskusjonen fra diskusjonen om selve koden.

## Skrivefeil, problemer, feil og bidrag

Når du sender inn endringer i repositoriet Generative AI for Beginners, må du følge disse anbefalingene.

* Fork alltid repositoriet til din egen konto før du gjør endringer
* Ikke kombiner flere endringer i én pull request. Send for eksempel inn feilrettinger og dokumentasjonsoppdateringer i separate PR-er
* Hvis pull request-en din viser flettingskonflikter, må du oppdatere den lokale main-grenen slik at den samsvarer med main-grenen i hovedrepositoriet før du gjør endringer
* Hvis du sender inn en oversettelse, må du opprette én PR med alle de oversatte filene, siden vi ikke godtar delvise oversettelser av innholdet
* Hvis du sender inn en retting av en skrivefeil eller dokumentasjon, kan du kombinere endringene i én PR når det passer

## Redaksjonelt omfang og tredjepartsprodukter

Dette læreplanen fokuserer på Microsoft-teknologier og leverandørnøytrale, åpne standarder. Bidrag skal ha et tydelig pedagogisk formål og må ikke først og fremst være ment å introdusere eller fremme et kommersielt tredjepartsprodukt, en driftet tjeneste, en modellruter, et SDK, en MCP-server eller et annet leverandørspesifikt tilbud.

Programvare med åpen kildekode og tredjepartsavhengigheter kan omtales når det er nødvendig for å forklare en åpen standard eller et scenario for samvirking, når omtalen er nøytral, og når den ikke fokuserer på en leverandørs produkt eller driftede endepunkt. Hvis det foreslåtte bidraget ditt omfatter et leverandørspesifikt produkt eller en tjeneste, må du opprette en sak og få godkjenning fra vedlikeholderne før du sender inn en pull request.

Bidragsytere må opplyse om relevant ansettelse, eierskap, sponsing eller annen tilknytning til et produkt eller en tjeneste som omtales i bidraget. Ikke ta med udokumenterte påstander om pris, ytelse, sikkerhet, personvern eller sammenligninger. Kjørbare eksempler må som standard ikke sende elevdata eller utføre offentlige handlinger via en ekstern tredjepartstjeneste.

## Generelle retningslinjer for skriving

- Pass på at alle URL-er står i hakeparenteser etterfulgt av parenteser, uten ekstra mellomrom rundt dem eller inni dem `[]()`.
- Pass på at alle relative lenker (det vil si lenker til andre filer og mapper i repositoriet) begynner med en `./` som viser til en fil eller mappe i gjeldende arbeidsmappe, eller en `../` som viser til en fil eller mappe i en overordnet arbeidsmappe.
- Pass på at alle relative lenker (det vil si lenker til andre filer og mapper i repositoriet) har en sporings-ID (det vil si `?` eller `&` deretter `wt.mc_id=` eller `WT.mc_id=`) på slutten. Lenker til den genererte `translations/` mappen trenger ikke sporings-ID-er, men må fortsatt peke til eksisterende filer.
- Pass på at alle URL-er fra følgende domener _github.com, microsoft.com, visualstudio.com, aka.ms og azure.com_ har en sporings-ID (det vil si `?` eller `&` deretter `wt.mc_id=` eller `WT.mc_id=`) på slutten.
- Pass på at lenkene dine ikke inneholder landsspesifikke språkinnstillinger (det vil si `/en-us/` eller `/en/`).
- Pass på at alle bilder lagres i `./images` mappen.
- Pass på at bildene har beskrivende navn med engelske bokstaver, tall og bindestreker.

## GitHub-arbeidsflyter

Se
[verktøy for repositoriet](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Når du sender inn en pull request, startes fire ulike arbeidsflyter for å kontrollere at de foregående reglene er fulgt.
Følg instruksjonene her for å bestå kontrollene i arbeidsflyten.

- [Kontroller ødelagte relative stier](#check-broken-relative-paths)
- [Kontroller at stier har sporings-ID](#check-paths-have-tracking)
- [Kontroller at URL-er har sporings-ID](#check-urls-have-tracking)
- [Kontroller at URL-er ikke har språkinnstillinger](#check-urls-dont-have-locale)

### Kontroller ødelagte relative stier

Denne arbeidsflyten kontrollerer at alle relative stier i filene dine fungerer.
Dette repositoriet distribueres til GitHub Pages, så du må være svært nøye når du skriver lenkene som binder alt sammen, slik at du ikke sender noen til feil sted.

For å kontrollere at lenkene fungerer som de skal, kan du bruke VS Code.

Når du for eksempel holder pekeren over en lenke i filene dine, får du beskjed om at du kan følge lenken ved å trykke på **Ctrl + klikk**

![Skjermbilde av VS Code med lenkefølging](../../translated_images/no/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Hvis du klikker på en lenke og den ikke fungerer lokalt, vil arbeidsflyten garantert bli utløst, og lenken vil heller ikke fungere på GitHub.

Prøv å skrive inn lenken ved hjelp av VS Code for å løse dette problemet.

Når du skriver inn `./` eller `../` vil VS Code be deg velge blant de tilgjengelige alternativene, basert på det du har skrevet.

![Skjermbilde av valg av relativ sti i VS Code](../../translated_images/no/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Følg stien ved å klikke på ønsket fil eller mappe, så kan du være sikker på at stien ikke er ødelagt.

Når du har lagt til riktig relativ sti, lagrer og sender du inn endringene. Da startes arbeidsflyten på nytt for å kontrollere dem.
Hvis kontrollen består, er alt i orden.

### Kontroller at stier har sporings-ID

Denne arbeidsflyten kontrollerer at relative stier har sporings-ID-er, bortsett fra lenker til den genererte `translations/` mappen. Kontrollen for ødelagte stier validerer fortsatt disse oversettelsesmålene.
Dette repositoriet distribueres til GitHub Pages, så vi må spore trafikken mellom de ulike filene og mappene.

Kontroller at de relative stiene har sporingsinformasjon ved å se etter følgende tekst `?wt.mc_id=` på slutten av stien.
Hvis den er lagt til i de relative stiene, består du denne kontrollen.

Hvis ikke, kan du få følgende feil.

![Skjermbilde av GitHub-kommentar om manglende sporing i stier](../../translated_images/no/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Prøv å åpne filstien som arbeidsflyten markerte, og legg til sporings-ID-en på slutten av de relative stiene for å løse dette problemet.

Når du har lagt til sporings-ID-en, lagrer og sender du inn endringene. Da startes arbeidsflyten på nytt for å kontrollere dem.
Hvis kontrollen består, er alt i orden.

### Kontroller at URL-er har sporings-ID

Denne arbeidsflyten kontrollerer at alle nettadresser inneholder sporingsinformasjon.
Dette repositoriet er tilgjengelig for alle, så du må sørge for å spore tilgangen for å finne ut hvor trafikken kommer fra.

Kontroller at URL-ene inneholder sporingsinformasjon ved å se etter følgende tekst `?wt.mc_id=` på slutten av URL-en.
Hvis den er lagt til i URL-ene, består du denne kontrollen.

Hvis ikke, kan du få følgende feil.

![Skjermbilde av GitHub-kommentar om manglende sporing i URL-er](../../translated_images/no/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Prøv å åpne filstien som arbeidsflyten markerte, og legg til sporings-ID-en på slutten av URL-ene for å løse dette problemet.

Når du har lagt til sporings-ID-en, lagrer og sender du inn endringene. Da startes arbeidsflyten på nytt for å kontrollere dem.
Hvis kontrollen består, er alt i orden.

### Kontroller at URL-er ikke har språkinnstillinger

Denne arbeidsflyten kontrollerer at nettadresser ikke inneholder landsspesifikke språkinnstillinger.
Dette repositoriet er tilgjengelig for alle rundt om i verden, så pass på at URL-er ikke inneholder språkinnstillingene for landet ditt.

Kontroller at URL-ene ikke inneholder landsspesifikke språkinnstillinger ved å se etter følgende tekst `/en-us/` eller `/en/` eller en språkinnstilling for et annet språk noe sted i URL-en.
Hvis teksten ikke finnes i URL-ene, består du denne kontrollen.

Hvis ikke, kan du få følgende feil.

![Skjermbilde av GitHub-kommentar om landsspesifikke språkinnstillinger](../../translated_images/no/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Prøv å åpne filstien som arbeidsflyten markerte, og fjern landsspråkinnstillingene fra URL-ene for å løse dette problemet.

Når du har fjernet landsspråkinnstillingene, lagrer og sender du inn endringene. Da startes arbeidsflyten på nytt for å kontrollere dem.
Hvis kontrollen består, er alt i orden.

Gratulerer! Vi kommer tilbake til deg så snart som mulig med tilbakemelding om bidraget ditt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->