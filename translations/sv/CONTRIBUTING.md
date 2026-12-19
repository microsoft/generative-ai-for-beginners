# Bidra

Det här projektet välkomnar bidrag och förslag. De flesta bidrag kräver att du
godkänner ett Contributor License Agreement (CLA) där du intygar att du har rätt att,
och faktiskt ger oss rätt att använda ditt bidrag. Mer information finns på
<https://cla.microsoft.com>.

> Viktigt: när du översätter text i det här kodarkivet ska du se till att inte använda maskinöversättning. Vi kommer att granska översättningarna tillsammans med communityn, så anmäl dig bara för att översätta till språk som du behärskar.

När du skickar in en pull request avgör en CLA-bot automatiskt om du behöver
lämna in ett CLA och märker PR:en på lämpligt sätt (t.ex. etikett, kommentar). Följ bara
instruktionerna från boten. Du behöver bara göra detta en gång för alla kodarkiv som använder vårt CLA.

## Uppförandekod

Det här projektet har antagit [Microsofts uppförandekod för öppen källkod](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Mer information finns i [vanliga frågor om uppförandekoden](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) eller kontakta [opencode@microsoft.com](mailto:opencode@microsoft.com) om du har fler frågor eller kommentarer.

## Fråga eller problem?

Skapa inte GitHub-ärenden för allmänna supportfrågor. GitHub-ärenden ska användas för funktionsförfrågningar och felrapporter. På så sätt kan vi lättare hålla reda på faktiska problem eller buggar i koden och hålla den allmänna diskussionen åtskild från själva koden.

## Skrivfel, problem, buggar och bidrag

Följ de här rekommendationerna när du skickar in ändringar till kodarkivet Generative AI for Beginners.

* Skapa alltid en fork av kodarkivet till ditt eget konto innan du gör ändringar
* Kombinera inte flera ändringar i en och samma pull request. Skicka till exempel in felkorrigeringar och dokumentationsuppdateringar i separata PR:er
* Om din pull request visar sammanslagningskonflikter ska du se till att uppdatera din lokala main så att den speglar innehållet i huvudkodarkivet innan du gör ändringar
* Om du skickar in en översättning ska du skapa en PR med alla översatta filer, eftersom vi inte godkänner ofullständiga översättningar av innehållet
* Om du skickar in en korrigering av ett skrivfel eller dokumentationen kan du vid behov samla ändringarna i en enda PR

## Redaktionell omfattning och produkter från tredje part

Den här läroplanen fokuserar på Microsoft-teknik och leverantörsneutrala öppna standarder. Bidrag ska ha ett tydligt utbildningssyfte och får inte främst syfta till att introducera eller marknadsföra en kommersiell produkt från tredje part, en värdtjänst, en modellrouter, ett SDK, en MCP-server eller något annat leverantörsspecifikt erbjudande.

Programvara med öppen källkod och beroenden från tredje part får nämnas när de behövs för att förklara en öppen standard eller ett interoperabilitetsscenario, presenteras neutralt och inte står i centrum som en leverantörs produkt eller värdbaserade slutpunkt. Om ditt föreslagna bidrag innehåller en leverantörsspecifik produkt eller tjänst ska du skapa ett ärende och få godkännande från projektansvariga innan du skickar in en pull request.

Bidragsgivare måste uppge eventuell relevant anställning, ägande, sponsring eller annan koppling till en produkt eller tjänst som nämns i bidraget. Ta inte med påståenden om priser, prestanda, säkerhet, integritet eller jämförelser som saknar stöd. Körbara exempel får som standard inte överföra deltagares data eller utföra offentliga åtgärder via en extern tjänst från tredje part.

## Allmänna skrivråd

- Se till att alla URL:er omges av hakparenteser följda av parenteser, utan extra blanksteg runt eller inuti dem `[]()`.
- Se till att alla relativa länkar (det vill säga länkar till andra filer och mappar i kodarkivet) börjar med en `./` som hänvisar till en fil eller mapp i den aktuella arbetskatalogen eller en `../` som hänvisar till en fil eller mapp i en överordnad arbetskatalog.
- Se till att alla relativa länkar (det vill säga länkar till andra filer och mappar i kodarkivet) har ett spårnings-ID (dvs. `?` eller `&` sedan `wt.mc_id=` eller `WT.mc_id=`) i slutet. Länkar till den genererade `translations/` katalogen behöver inte ha spårnings-ID:n, men måste ändå peka på befintliga filer.
- Se till att alla URL:er från följande domäner _github.com, microsoft.com, visualstudio.com, aka.ms och azure.com_ har ett spårnings-ID (dvs. `?` eller `&` sedan `wt.mc_id=` eller `WT.mc_id=`) i slutet.
- Se till att länkarna inte innehåller en landsspecifik språkversion (dvs. `/en-us/` eller `/en/`).
- Se till att alla bilder lagras i `./images` mappen.
- Se till att bilderna har beskrivande namn med engelska tecken, siffror och bindestreck.

## GitHub-arbetsflöden

Information om konfiguration av PDF-export och underhåll av TypeScript-beroenden finns i
[Verktyg för kodarkivet](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

När du skickar in en pull request aktiveras fyra olika arbetsflöden för att kontrollera att reglerna ovan följs.
Följ instruktionerna här för att klara arbetsflödeskontrollerna.

- [Kontrollera att relativa sökvägar fungerar](#check-broken-relative-paths)
- [Kontrollera att sökvägar har spårning](#check-paths-have-tracking)
- [Kontrollera att URL:er har spårning](#check-urls-have-tracking)
- [Kontrollera att URL:er saknar språkversion](#check-urls-dont-have-locale)

### Kontrollera att relativa sökvägar fungerar

Det här arbetsflödet säkerställer att alla relativa sökvägar i dina filer fungerar.
Det här kodarkivet publiceras på GitHub Pages, så var noggrann när du skriver länkarna som binder ihop allt. Se till att de inte leder någon till fel ställe.

Kontrollera enkelt att länkarna fungerar som de ska genom att använda VS Code.

När du till exempel håller pekaren över en länk i dina filer får du en uppmaning om att följa länken genom att trycka på **Ctrl + klick**

![Skärmbild av hur man följer länkar i VS Code](../../translated_images/sv/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Om du klickar på en länk och den inte fungerar lokalt kommer arbetsflödet helt säkert att aktiveras, och länken kommer inte heller att fungera på GitHub.

För att åtgärda problemet kan du skriva länken med hjälp av VS Code.

När du skriver `./` eller `../` föreslår VS Code alternativ utifrån det du har skrivit.

![Skärmbild av hur man väljer en relativ sökväg i VS Code](../../translated_images/sv/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Följ sökvägen genom att klicka på önskad fil eller mapp, så kan du vara säker på att sökvägen fungerar.

När du har lagt till rätt relativa sökväg sparar och pushar du ändringarna. Då aktiveras arbetsflödet igen för att verifiera dem.
Om kontrollen godkänns är du klar.

### Kontrollera att sökvägar har spårning

Det här arbetsflödet ser till att relativa sökvägar har spårnings-ID:n, med undantag för länkar till den genererade `translations/` katalogen. Kontrollen av trasiga sökvägar validerar fortfarande dessa översättningsmål.
Det här kodarkivet publiceras på GitHub Pages, så vi behöver spåra förflyttningen mellan olika filer och mappar.

Kontrollera att dina relativa sökvägar har spårning genom att leta efter följande text `?wt.mc_id=` i slutet av sökvägen.
Om den har lagts till i dina relativa sökvägar klarar du den här kontrollen.

Annars kan du få följande fel.

![Skärmbild av GitHub-kommentar om sökvägar som saknar spårning](../../translated_images/sv/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Åtgärda problemet genom att öppna sökvägen till filen som arbetsflödet markerade och lägga till spårnings-ID:t i slutet av de relativa sökvägarna.

När du har lagt till spårnings-ID:t sparar och pushar du ändringarna. Då aktiveras arbetsflödet igen för att verifiera dem.
Om kontrollen godkänns är du klar.

### Kontrollera att URL:er har spårning

Det här arbetsflödet säkerställer att alla webbadresser innehåller spårning.
Det här kodarkivet är tillgängligt för alla, så spårningen behövs för att vi ska kunna se varifrån trafiken kommer.

Kontrollera att dina URL:er har spårning genom att leta efter följande text `?wt.mc_id=` i slutet av URL:en.
Om den har lagts till i dina URL:er klarar du den här kontrollen.

Annars kan du få följande fel.

![Skärmbild av GitHub-kommentar om URL:er som saknar spårning](../../translated_images/sv/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Åtgärda problemet genom att öppna sökvägen till filen som arbetsflödet markerade och lägga till spårnings-ID:t i slutet av URL:erna.

När du har lagt till spårnings-ID:t sparar och pushar du ändringarna. Då aktiveras arbetsflödet igen för att verifiera dem.
Om kontrollen godkänns är du klar.

### Kontrollera att URL:er saknar språkversion

Det här arbetsflödet säkerställer att webbadresser inte innehåller en landsspecifik språkversion.
Det här kodarkivet är tillgängligt för människor över hela världen, så se till att inte ta med ditt lands språkversion i URL:er.

Kontrollera att dina URL:er inte innehåller en landsspecifik språkversion genom att leta efter följande text `/en-us/` eller `/en/` eller någon annan språkversion någonstans i URL:en.
Om den inte finns i dina URL:er klarar du den här kontrollen.

Annars kan du få följande fel.

![Skärmbild av GitHub-kommentar om tillagd landspecifik språkversion i URL:er](../../translated_images/sv/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Åtgärda problemet genom att öppna sökvägen till filen som arbetsflödet markerade och ta bort den landsspecifika språkversionen från URL:erna.

När du har tagit bort den landsspecifika språkversionen sparar och pushar du ändringarna. Då aktiveras arbetsflödet igen för att verifiera dem.
Om kontrollen godkänns är du klar.

Grattis! Vi återkommer så snart som möjligt med återkoppling om ditt bidrag.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->