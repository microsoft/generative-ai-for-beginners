# Bidra

Det här projektet välkomnar bidrag och förslag. De flesta bidrag kräver att du
godkänner ett Contributor License Agreement (CLA) där du intygar att du har rätt att
och faktiskt ger oss rätt att använda ditt bidrag. Mer information finns på
<https://cla.microsoft.com>.

> Viktigt: när du översätter text i det här repot ska du se till att inte använda maskinöversättning. Vi verifierar översättningarna via communityn, så anmäl dig bara som frivillig för översättningar till språk du behärskar.

När du skickar en pull-begäran avgör en CLA-bot automatiskt om du behöver
tillhandahålla ett CLA och märker upp PR:en på lämpligt sätt (t.ex. med en etikett eller kommentar). Följ bara
instruktionerna från boten. Du behöver bara göra detta en gång för alla repor som använder vårt CLA.

## Uppförandekod

Det här projektet har antagit [Microsofts uppförandekod för öppen källkod](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Mer information finns i [vanliga frågor om uppförandekoden](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst), eller kontakta [opencode@microsoft.com](mailto:opencode@microsoft.com) om du har ytterligare frågor eller kommentarer.

## Frågor eller problem?

Skapa inte GitHub-ärenden för allmänna supportfrågor, eftersom GitHub-listan ska användas för funktionsförfrågningar och felrapporter. På så sätt kan vi enklare hålla reda på faktiska problem eller buggar i koden och hålla den allmänna diskussionen åtskild från själva koden.

## Skrivfel, problem, buggar och bidrag

När du skickar in ändringar i repot Generative AI for Beginners ska du följa de här rekommendationerna.

* Gör alltid en fork av repot till ditt eget konto innan du gör ändringar
* Kombinera inte flera ändringar i en och samma pull-begäran. Skicka till exempel in eventuella felrättningar och dokumentationsuppdateringar i separata PR:er
* Om din pull-begäran visar mergekonflikter ska du se till att uppdatera din lokala main så att den speglar innehållet i huvudrepot innan du gör ändringar
* Om du skickar in en översättning ska du skapa en PR med alla översatta filer, eftersom vi inte tar emot ofullständiga översättningar av innehållet
* Om du skickar in en rättning av ett skrivfel eller dokumentation kan du vid behov kombinera ändringarna i en och samma PR

## Redaktionell omfattning och produkter från tredje part

Den här läroplanen fokuserar på Microsoft-teknik och leverantörsneutrala öppna standarder. Bidrag ska ha ett tydligt utbildningssyfte och får inte i första hand vara avsedda att introducera eller marknadsföra en kommersiell produkt från tredje part, en värdtjänst, en modellrouter, ett SDK, en MCP-server eller något annat leverantörsspecifikt erbjudande.

Programvara med öppen källkod och beroenden från tredje part får nämnas när det behövs för att förklara en öppen standard eller ett interoperabilitetsscenario, presenteras neutralt och inte står i centrum för en leverantörs produkt eller värdbaserade slutpunkt. Om ditt föreslagna bidrag omfattar en leverantörsspecifik produkt eller tjänst ska du skapa ett ärende och få godkännande från projektets ansvariga innan du skickar in en pull-begäran.

Bidragsgivare måste uppge eventuell relevant anställning, ägande, sponsring eller annan anknytning till en produkt eller tjänst som nämns i bidraget. Ta inte med obestyrkta påståenden om pris, prestanda, säkerhet, integritet eller jämförelser. Körbara exempel får inte överföra elevdata eller utföra offentliga åtgärder via en extern tredjepartstjänst som standard.

## Allmänna skrivråd

- Se till att alla URL:er omges av hakparenteser följda av parenteser, utan extra mellanslag runt eller inuti dem `[]()`.
- Se till att alla relativa länkar (dvs. länkar till andra filer och mappar i repot) börjar med `./` som hänvisar till en fil eller mapp i den aktuella arbetskatalogen, eller `../` som hänvisar till en fil eller mapp i en överordnad arbetskatalog.
- Se till att alla relativa länkar (dvs. länkar till andra filer och mappar i repot) har ett spårnings-ID (dvs. `?` eller `&` följt av `wt.mc_id=` eller `WT.mc_id=`) i slutet.
- Se till att alla URL:er från följande domäner _github.com, microsoft.com, visualstudio.com, aka.ms och azure.com_ har ett spårnings-ID (dvs. `?` eller `&` följt av `wt.mc_id=` eller `WT.mc_id=`) i slutet.
- Se till att länkarna inte innehåller landspecifika språkversioner (dvs. `/en-us/` eller `/en/`).
- Se till att alla bilder lagras i mappen `./images`.
- Se till att bilderna har beskrivande namn som använder engelska tecken, siffror och bindestreck.

## GitHub-arbetsflöden

Information om konfiguration av PDF-export och underhåll av TypeScript-beroenden finns i
[Verktyg för repot](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

När du skickar en pull-begäran körs fyra olika arbetsflöden för att kontrollera att de tidigare reglerna följs.
Följ bara instruktionerna här för att klara arbetsflödeskontrollerna.

- [Kontrollera trasiga relativa sökvägar](#check-broken-relative-paths)
- [Kontrollera att sökvägar har spårning](#check-paths-have-tracking)
- [Kontrollera att URL:er har spårning](#check-urls-have-tracking)
- [Kontrollera att URL:er inte har språkversion](#check-urls-dont-have-locale)

### Kontrollera trasiga relativa sökvägar

Det här arbetsflödet säkerställer att alla relativa sökvägar i dina filer fungerar.
Det här repot publiceras på GitHub Pages, så du måste vara mycket noggrann när du skriver länkar som kopplar ihop allt, så att du inte leder någon till fel plats.

Kontrollera enkelt att länkarna fungerar som de ska med VS Code.

När du till exempel hovrar över en länk i dina filer får du möjlighet att följa länken genom att trycka på **ctrl + klick**

![Skärmbild av hur du följer länkar i VS Code](../../translated_images/sv/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Skärmbild av VS Code-fönstret som uppmanar dig att följa en länk när du hovrar över den.")

Om du klickar på en länk och den inte fungerar lokalt kommer arbetsflödet med all säkerhet att köras och länken kommer inte att fungera på GitHub.

För att lösa problemet kan du skriva länken med hjälp av VS Code.

När du skriver `./` eller `../` uppmanar VS Code dig att välja bland tillgängliga alternativ som motsvarar det du har skrivit.

![Skärmbild av hur du väljer en relativ sökväg i VS Code](../../translated_images/sv/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Skärmbild av VS Code-fönstret där du väljer en relativ sökväg från en popup-lista.")

Följ sökvägen genom att klicka på önskad fil eller mapp, så kan du vara säker på att sökvägen inte är trasig.

När du har lagt till rätt relativ sökväg sparar och skickar du dina ändringar, så körs arbetsflödet igen för att verifiera dem.
Om kontrollen godkänns är allt klart.

### Kontrollera att sökvägar har spårning

Det här arbetsflödet säkerställer att alla relativa sökvägar innehåller spårning.
Det här repot publiceras på GitHub Pages, så vi behöver spåra förflyttningen mellan olika filer och mappar.

Kontrollera att dina relativa sökvägar innehåller spårning genom att leta efter följande text `?wt.mc_id=` i slutet av sökvägen.
Om den har lagts till i dina relativa sökvägar klarar du kontrollen.

Om inte kan du få följande fel.

![Skärmbild av en GitHub-kommentar om sökvägar som saknar spårning](../../translated_images/sv/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Skärmbild av en GitHub-kommentar som visar att relativa sökvägar saknar spårning")

Öppna filsökvägen som arbetsflödet markerade och lägg till spårnings-ID:t i slutet av de relativa sökvägarna för att lösa problemet.

När du har lagt till spårnings-ID:t sparar och skickar du dina ändringar, så körs arbetsflödet igen för att verifiera dem.
Om kontrollen godkänns är allt klart.

### Kontrollera att URL:er har spårning

Det här arbetsflödet säkerställer att alla webbadresser innehåller spårning.
Det här repot är tillgängligt för alla, så du måste se till att åtkomsten spåras för att kunna ta reda på varifrån trafiken kommer.

Kontrollera att dina URL:er innehåller spårning genom att leta efter följande text `?wt.mc_id=` i slutet av URL:en.
Om den har lagts till i dina URL:er klarar du kontrollen.

Om inte kan du få följande fel.

![Skärmbild av en GitHub-kommentar om URL:er som saknar spårning](../../translated_images/sv/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Skärmbild av en GitHub-kommentar som visar att URL:er saknar spårning")

Öppna filsökvägen som arbetsflödet markerade och lägg till spårnings-ID:t i slutet av URL:erna för att lösa problemet.

När du har lagt till spårnings-ID:t sparar och skickar du dina ändringar, så körs arbetsflödet igen för att verifiera dem.
Om kontrollen godkänns är allt klart.

### Kontrollera att URL:er inte har språkversion

Det här arbetsflödet säkerställer att webbadresser inte innehåller landspecifika språkversioner.
Det här repot är tillgängligt för alla i världen, så du måste se till att inte inkludera ditt lands språkversion i URL:er.

Kontrollera att dina URL:er inte innehåller landspecifika språkversioner genom att leta efter följande text `/en-us/` eller `/en/` eller någon annan språkversion någonstans i URL:en.
Om den inte finns i dina URL:er klarar du kontrollen.

Om inte kan du få följande fel.

![Skärmbild av en GitHub-kommentar om landspecifik språkversion](../../translated_images/sv/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Skärmbild av en GitHub-kommentar som visar att URL:er har fått en landspecifik språkversion")

Öppna filsökvägen som arbetsflödet markerade och ta bort den landspecifika språkversionen från URL:erna för att lösa problemet.

När du har tagit bort den landspecifika språkversionen sparar och skickar du dina ändringar, så körs arbetsflödet igen för att verifiera dem.
Om kontrollen godkänns är allt klart.

Grattis! Vi återkommer så snart som möjligt med återkoppling om ditt bidrag.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->