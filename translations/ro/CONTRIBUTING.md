# Contribuții

Acest proiect acceptă contribuții și sugestii. Majoritatea contribuțiilor necesită să
fiți de acord cu un Acord de Licență pentru Contribuitor (CLA) prin care declarați că aveți dreptul,
și chiar acordați drepturile noastre de a folosi contribuția dumneavoastră. Pentru detalii, vizitați
<https://cla.microsoft.com>.

> Important: atunci când traduceți textul din acest depozit, vă rugăm să vă asigurați că nu folosiți traducerea automată. Vom verifica traducerile prin comunitate, așa că vă rugăm să vă oferiți voluntar pentru traduceri doar în limbile în care sunteți competent.

Când trimiteți o cerere de pull, un bot CLA va determina automat dacă trebuie
să furnizați un CLA și va ajusta PR-ul corespunzător (de exemplu, etichetă, comentariu). Urmați pur și simplu
instrucțiunile oferite de bot. Va trebui să faceți acest lucru o singură dată pentru toate depozitele ce folosesc CLA-ul nostru.

## Cod de Conduită

Acest proiect a adoptat [Codul de Conduită Open Source Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Pentru mai multe informații citiți [FAQ Cod de Conduită](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) sau contactați [opencode@microsoft.com](mailto:opencode@microsoft.com) pentru orice întrebări sau comentarii suplimentare.

## Întrebare sau problemă?

Vă rugăm să nu deschideți probleme GitHub pentru întrebări generale de asistență, deoarece lista GitHub ar trebui folosită pentru cereri de funcționalități și rapoarte de bug-uri. Astfel, putem urmări mai ușor problemele reale sau defectele din cod și păstrăm discuția generală separată de codul efectiv.

## Greșeli de tipar, probleme, bug-uri și contribuții

Ori de câte ori trimiteți modificări în depozitul Generative AI for Beginners, vă rugăm să urmați aceste recomandări.

* Întotdeauna faceți fork la depozit în contul dumneavoastră înainte de a face modificările
* Nu combinați mai multe modificări într-o singură cerere de pull. De exemplu, trimiteți corecturi de bug-uri și actualizări de documentație în PR-uri separate
* Dacă cererea dumneavoastră de pull prezintă conflicte de fuziune, asigurați-vă că actualizați ramura locală main să fie o oglindă a celei din depozitul principal înainte de a face modificările
* Dacă trimiteți o traducere, creați o singură cerere de pull pentru toate fișierele traduse, deoarece nu acceptăm traduceri parțiale pentru conținut
* Dacă trimiteți o corectură de tipar sau documentație, puteți combina modificările într-o singură cerere de pull, acolo unde este potrivit

## Domeniul editorial și produse terțe

Acest curriculum se concentrează pe tehnologiile Microsoft și standardele deschise neutre față de vendor. Contribuțiile trebuie să servească unui scop educațional clar și nu trebuie să fie destinate în primul rând introducerii sau promovării unui produs comercial terț, serviciu găzduit, router de model, SDK, server MCP sau altă ofertă specifică unui vendor.

Software-ul open-source și dependențele terțe pot fi referite atunci când sunt necesare pentru a explica un standard deschis sau un scenariu de interoperabilitate, prezentate neutru și care nu se concentrează pe produsul sau endpoint-ul găzduit al unui vendor. Dacă contribuția propusă include un produs sau serviciu specific unui vendor, deschideți o problemă și obțineți aprobarea întreținătorului înainte de a trimite o cerere de pull.

Contributorii trebuie să dezvăluie orice angajare, proprietate, sponsorizare sau altă afiliere relevantă cu un produs sau serviciu menționat în contribuția lor. Nu includeți afirmații nesusținute despre prețuri, performanță, securitate, confidențialitate sau comparații. Exemplele executabile nu trebuie să transmită date ale cursanților sau să efectueze acțiuni publice printr-un serviciu extern terț implicit.

## Ghid general pentru redactare

- Asigurați-vă că toate URL-urile sunt încadrate între paranteze drepte urmate de paranteze rotunde fără spații suplimentare în jurul sau în interiorul lor `[]()`.
- Asigurați-vă că orice link relativ (adică link-uri către alte fișiere și foldere din depozit) începe cu un `./` referitor la un fișier sau folder situat în directorul curent de lucru sau un `../` referitor la un fișier sau folder aflat într-un director părinte de lucru.
- Asigurați-vă că orice link relativ (adică link-uri către alte fișiere și foldere din depozit) are un ID de urmărire (adică `?` sau `&` apoi `wt.mc_id=` sau `WT.mc_id=`) la sfârșitul său.
- Asigurați-vă că orice URL din următoarele domenii _github.com, microsoft.com, visualstudio.com, aka.ms și azure.com_ are un ID de urmărire (adică `?` sau `&` apoi `wt.mc_id=` sau `WT.mc_id=`) la sfârșitul său.
- Asigurați-vă că link-urile dumneavoastră nu conțin locale specifice unei țări (adică `/en-us/` sau `/en/`).
- Asigurați-vă că toate imaginile sunt stocate în folderul `./images`.
- Asigurați-vă că imaginile au nume descriptive, folosind caractere englezești, numere și cratime în denumirea imaginii.

## Fluxuri de lucru GitHub

Pentru configurarea exportului PDF și întreținerea dependențelor TypeScript, vedeți
[Instrumente de depozit](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Când trimiteți o cerere de pull, vor fi declanșate patru fluxuri de lucru diferite pentru a valida regulile anterioare.
Urmați pur și simplu instrucțiunile listate aici pentru a trece verificările fluxului de lucru.

- [Verifică căile relative rupte](#check-broken-relative-paths)
- [Verifică căile au urmărire](#check-paths-have-tracking)
- [Verifică că URL-urile au urmărire](#check-urls-have-tracking)
- [Verifică că URL-urile nu au localizare](#check-urls-dont-have-locale)

### Verifică căile relative rupte

Acest flux de lucru asigură că orice cale relativă din fișierele dumneavoastră funcționează.
Acest depozit este publicat pe pagini GitHub, așa că trebuie să fiți foarte atenți când tastați link-urile care leagă totul pentru a nu direcționa pe nimeni într-un loc greșit.

Pentru a vă asigura că link-urile funcționează corect, folosiți pur și simplu VS code pentru verificare.

De exemplu, când treceți cu cursorul peste orice link din fișiere, vi se va sugera să urmați link-ul prin apăsarea **ctrl + click**

![Captură de ecran VS code pentru urmărirea linkurilor](../../translated_images/ro/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Captură de ecran din prompt VS code pentru a urma un link când treceți cu cursorul peste link.")

Dacă faceți clic pe un link și nu funcționează local, atunci cu siguranță va declanșa fluxul de lucru și nu va funcționa nici pe GitHub.

Pentru a remedia această problemă, încercați să tastați link-ul cu ajutorul VS code.

Când tastați `./` sau `../`, VS code vă va solicita să alegeți din opțiunile disponibile conform a ceea ce ați tastat.

![Captură de ecran VS code pentru selectarea căii relative](../../translated_images/ro/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Captură de ecran din prompt VS code pentru selectarea căii relative dintr-o listă pop-up.")

Urmați calea făcând clic pe fișierul sau folderul dorit și veți fi sigur că calea dumneavoastră nu este ruptă.

După ce adăugați calea relativă corectă, salvați și împingeți modificările, fluxul de lucru va fi declanșat din nou pentru a verifica modificările.
Dacă treceți verificarea, sunteți gata.

### Verifică căile au urmărire

Acest flux de lucru asigură că orice cale relativă are un cod de urmărire.
Acest depozit este publicat pe pagini GitHub, așa că trebuie să urmărim mișcarea între diferite fișiere și foldere.

Pentru a vă asigura că căile relative conțin urmărirea, verificați simplu pentru textul `?wt.mc_id=` la sfârșitul căii.
Dacă este adăugat la căile relative, veți trece această verificare.

Dacă nu, este posibil să primiți eroarea următoare.

![Captură de ecran comentariu GitHub despre lipsa urmării căilor](../../translated_images/ro/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Captură de ecran din comentariul GitHub care arată lipsa urmării din căile relative")

Pentru a rezolva această problemă, încercați să deschideți calea fișierului evidențiată de fluxul de lucru și adăugați codul de urmărire la sfârșitul căilor relative.

După ce adăugați codul de urmărire, salvați și împingeți modificările, fluxul de lucru va fi declanșat din nou pentru a verifica modificările.
Dacă treceți verificarea, sunteți gata.

### Verifică că URL-urile au urmărire

Acest flux de lucru asigură că orice URL web are un cod de urmărire.
Acest depozit este disponibil pentru toată lumea, așa că trebuie să vă asigurați că urmăriți accesul pentru a ști de unde vine traficul.

Pentru a vă asigura că URL-urile au urmărire, verificați simplu pentru textul `?wt.mc_id=` la sfârșitul URL-ului.
Dacă este atașat la URL-uri, veți trece această verificare.

Dacă nu, este posibil să primiți eroarea următoare.

![Captură de ecran comentariu GitHub despre lipsa urmării URL-urilor](../../translated_images/ro/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Captură de ecran din comentariul GitHub care arată lipsa urmării din URL-uri")

Pentru a rezolva această problemă, încercați să deschideți calea fișierului evidențiată de fluxul de lucru și adăugați codul de urmărire la sfârșitul URL-urilor.

După ce adăugați codul de urmărire, salvați și împingeți modificările, fluxul de lucru va fi declanșat din nou pentru a verifica modificările.
Dacă treceți verificarea, sunteți gata.

### Verifică că URL-urile nu au localizare

Acest flux de lucru asigură că orice URL web nu conține localizare specifică unei țări.
Acest depozit este disponibil pentru toată lumea din întreaga lume, așa că trebuie să vă asigurați să nu includeți localizarea țării dumneavoastră în URL-uri.

Pentru a vă asigura că URL-urile nu conțin localizare de țară, verificați simplu pentru textul `/en-us/` sau `/en/` sau orice altă localizare de limbă oriunde în URL.
Dacă nu prezintă în URL-uri, veți trece această verificare.

Dacă nu, este posibil să primiți eroarea următoare.

![Captură de ecran comentariu GitHub despre localizare țară în URL-uri](../../translated_images/ro/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Captură de ecran din comentariul GitHub care arată localizarea țării adăugată în URL-uri")

Pentru a remedia această problemă, încercați să deschideți calea fișierului evidențiată de fluxul de lucru și să eliminați localizarea țării din URL-uri.

După ce eliminați localizarea țării, salvați și împingeți modificările, fluxul de lucru va fi declanșat din nou pentru a verifica modificările.
Dacă treceți verificarea, sunteți gata.

Felicitări! Vă vom contacta cât mai curând posibil cu feedback despre contribuția dumneavoastră.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->