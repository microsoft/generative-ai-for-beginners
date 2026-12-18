# Bidra

Det här projektet välkomnar bidrag och förslag. För de flesta bidrag behöver du
godkänna ett avtal om bidragslicens (CLA) och intyga att du har rätt att
och faktiskt ge oss rätt att använda ditt bidrag. Mer information finns på
<https://cla.microsoft.com>.

> Viktigt: När du översätter text i det här kodarkivet ska du inte använda maskinöversättning. Vi kommer att verifiera översättningarna med hjälp av gemenskapen, så anmäl dig bara för att översätta till språk som du behärskar.

När du skickar in en pull request avgör en CLA-bot automatiskt om du behöver
lämna in en CLA och märker PR:en på lämpligt sätt (t.ex. med en etikett eller kommentar). Följ helt enkelt
instruktionerna från boten. Du behöver bara göra detta en gång för alla kodarkiv som använder vår CLA.

## Uppförandekod

Det här projektet har antagit [Microsofts uppförandekod för öppen källkod](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Mer information finns i [Vanliga frågor om uppförandekoden](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) eller kontakta [opencode@microsoft.com](mailto:opencode@microsoft.com) om du har fler frågor eller kommentarer.

## Fråga eller problem?

Skapa inte GitHub-ärenden för allmänna supportfrågor, eftersom GitHub-ärenden ska användas för funktionsförfrågningar och felrapporter. På så sätt kan vi enklare hålla reda på faktiska problem eller fel i koden och hålla den allmänna diskussionen åtskild från själva koden.

## Skrivfel, problem, buggar och bidrag

Följ de här rekommendationerna när du skickar in ändringar till kodarkivet Generative AI for Beginners.

* Skapa alltid en fork av kodarkivet till ditt eget konto innan du gör ändringar
* Kombinera inte flera ändringar i en och samma pull request. Skicka till exempel in felkorrigeringar och dokumentationsuppdateringar i separata PR:er
* Om din pull request innehåller sammanslagningskonflikter ska du se till att uppdatera din lokala main så att den motsvarar innehållet i huvudkodarkivet innan du gör ändringar
* Om du skickar in en översättning ska du skapa en enda PR med alla översatta filer, eftersom vi inte tar emot ofullständiga översättningar av innehållet
* Om du skickar in en korrigering av ett skrivfel eller dokumentationen kan du vid behov samla ändringarna i en enda PR

## Redaktionell omfattning och produkter från tredje part

Den här läroplanen fokuserar på Microsoft-teknik och leverantörsneutrala öppna standarder. Bidrag ska ha ett tydligt utbildningssyfte och får inte främst vara avsedda att introducera eller marknadsföra en kommersiell produkt från tredje part, en värdtjänst, modellrouter, SDK, MCP-server eller annat leverantörsspecifikt erbjudande.

Programvara med öppen källkod och beroenden från tredje part får nämnas när det behövs för att förklara en öppen standard eller ett interoperabilitetsscenario, när de presenteras neutralt och när fokus inte ligger på en leverantörs produkt eller värdtjänst. Om ditt föreslagna bidrag innehåller en leverantörsspecifik produkt eller tjänst ska du skapa ett ärende och få godkännande från en underhållsansvarig innan du skickar in en pull request.

Bidragsgivare måste uppge eventuell relevant anställning, ägande, sponsring eller annan koppling till en produkt eller tjänst som nämns i bidraget. Ta inte med obestyrkta påståenden om pris, prestanda, säkerhet, integritet eller jämförelser. Körbara exempel får som standard inte överföra inlärardata eller utföra offentliga åtgärder via en extern tjänst från tredje part.

## Allmänna riktlinjer för skrivande

- Se till att alla dina URL:er omges av hakparenteser följda av en parentes utan extra blanksteg runt eller inuti dem `[]()`.
- Se till att alla relativa länkar (dvs. länkar till andra filer och mappar i kodarkivet) börjar med `./` som hänvisar till en fil eller mapp i den aktuella arbetskatalogen, eller `../` som hänvisar till en fil eller mapp i en överordnad arbetskatalog.
- Se till att alla relativa länkar (dvs. länkar till andra filer och mappar i kodarkivet) har ett spårnings-ID (dvs. `?` eller `&` därefter `wt.mc_id=` eller `WT.mc_id=`) i slutet. Länkar till den genererade `translations/` katalogen behöver inte ha spårnings-ID:n, men måste fortfarande peka på befintliga filer.
- Se till att alla URL:er från följande domäner _github.com, microsoft.com, visualstudio.com, aka.ms och azure.com_ har ett spårnings-ID (dvs. `?` eller `&` därefter `wt.mc_id=` eller `WT.mc_id=`) i slutet.
- Se till att länkarna inte innehåller landsspecifika språkversioner (dvs. `/en-us/` eller `/en/`).
- Se till att alla bilder finns i mappen `./images` .
- Se till att bilderna har beskrivande namn med engelska tecken, siffror och bindestreck.

## GitHub-arbetsflöden

Information om konfiguration av PDF-export och underhåll av TypeScript-beroenden finns i
[Verktyg för kodarkivet](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

När du skickar in en pull request körs fyra olika arbetsflöden för att validera att reglerna ovan följs.
Följ instruktionerna här för att klara arbetsflödeskontrollerna.

- [Kontrollera brutna relativa sökvägar](#check-broken-relative-paths)
- [Kontrollera att sökvägar har spårning](#check-paths-have-tracking)
- [Kontrollera att URL:er har spårning](#check-urls-have-tracking)
- [Kontrollera att URL:er inte har språkversioner](#check-urls-dont-have-locale)

### Kontrollera brutna relativa sökvägar

Det här arbetsflödet kontrollerar att alla relativa sökvägar i filerna fungerar.
Det här kodarkivet publiceras på GitHub Pages, så var noga med att skriva länkarna som binder samman allt så att de inte leder någon till fel plats.

Kontrollera att länkarna fungerar genom att använda VS Code.

När du till exempel håller pekaren över en länk i filerna får du en uppmaning att följa länken genom att trycka på **Ctrl + klick**

![Skärmbild av hur man följer länkar i VS Code](../../translated_images/sv/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Om du klickar på en länk och den inte fungerar lokalt kommer arbetsflödet säkert att flagga den, och den kommer inte heller att fungera på GitHub.

För att åtgärda problemet kan du skriva länken med hjälp av VS Code.

När du skriver `./` eller `../` uppmanar VS Code dig att välja bland de tillgängliga alternativen utifrån det du har skrivit.

![Skärmbild av hur man väljer en relativ sökväg i VS Code](../../translated_images/sv/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Följ sökvägen genom att klicka på önskad fil eller mapp, så kan du vara säker på att sökvägen inte är bruten.

När du har lagt till rätt relativa sökväg sparar och skickar du in ändringarna. Då körs arbetsflödet igen för att verifiera dem.
Om du klarar kontrollen är allt klart.

### Kontrollera att sökvägar har spårning

Det här arbetsflödet kontrollerar att relativa sökvägar har spårnings-ID:n, förutom länkar till den genererade `translations/` katalogen. Kontrollen av brutna sökvägar verifierar fortfarande dessa översättningsmål.
Det här kodarkivet publiceras på GitHub Pages, så vi måste spåra förflyttningen mellan de olika filerna och mapparna.

Kontrollera att dina relativa sökvägar har spårning genom att leta efter följande text `?wt.mc_id=` i slutet av sökvägen.
Om den har lagts till i dina relativa sökvägar klarar du den här kontrollen.

Annars kan du få följande fel.

![Skärmbild av GitHub-kommentaren om sökvägar som saknar spårning](../../translated_images/sv/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

För att åtgärda problemet öppnar du sökvägen till filen som arbetsflödet markerade och lägger till spårnings-ID:t i slutet av de relativa sökvägarna.

När du har lagt till spårnings-ID:t sparar och skickar du in ändringarna. Då körs arbetsflödet igen för att verifiera dem.
Om du klarar kontrollen är allt klart.

### Kontrollera att URL:er har spårning

Det här arbetsflödet kontrollerar att alla webbadresser innehåller spårning.
Det här kodarkivet är tillgängligt för alla, så du behöver spåra åtkomsten för att ta reda på varifrån trafiken kommer.

Kontrollera att dina URL:er innehåller spårning genom att leta efter följande text `?wt.mc_id=` i slutet av URL:en.
Om den har lagts till i dina URL:er klarar du den här kontrollen.

Annars kan du få följande fel.

![Skärmbild av GitHub-kommentaren om URL:er som saknar spårning](../../translated_images/sv/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

För att åtgärda problemet öppnar du sökvägen till filen som arbetsflödet markerade och lägger till spårnings-ID:t i slutet av URL:erna.

När du har lagt till spårnings-ID:t sparar och skickar du in ändringarna. Då körs arbetsflödet igen för att verifiera dem.
Om du klarar kontrollen är allt klart.

### Kontrollera att URL:er inte har språkversioner

Det här arbetsflödet kontrollerar att webbadresser inte innehåller landsspecifika språkversioner.
Det här kodarkivet är tillgängligt för människor över hela världen, så se till att inte ta med ditt lands språkversion i URL:er.

Kontrollera att dina URL:er inte innehåller landsbaserade språkversioner genom att leta efter följande text `/en-us/` eller `/en/` eller någon annan språkversion någonstans i URL:en.
Om den inte finns i dina URL:er klarar du den här kontrollen.

Annars kan du få följande fel.

![Skärmbild av GitHub-kommentaren om landsbaserade språkversioner](../../translated_images/sv/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

För att åtgärda problemet öppnar du sökvägen till filen som arbetsflödet markerade och tar bort den landsbaserade språkversionen från URL:erna.

När du har tagit bort den landsbaserade språkversionen sparar och skickar du in ändringarna. Då körs arbetsflödet igen för att verifiera dem.
Om du klarar kontrollen är allt klart.

Grattis! Vi återkommer så snart som möjligt med återkoppling om ditt bidrag.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->