# Contribuții

Acest proiect primește cu bucurie contribuții și sugestii. Pentru majoritatea contribuțiilor este necesar să
fiți de acord cu un Acord de licență pentru contribuabili (CLA) declarând că aveți dreptul să ne acordați și că ne acordați efectiv drepturile de a utiliza contribuția dumneavoastră. Pentru detalii, vizitați
și, de fapt, să ne acordați drepturile de a utiliza contribuția dumneavoastră. Pentru detalii, vizitați
<https://cla.microsoft.com>.

> Important: când traduceți text în acest depozit, asigurați-vă că nu utilizați traducerea automată. Vom verifica traducerile împreună cu comunitatea, așadar înscrieți-vă pentru traduceri numai în limbile pe care le stăpâniți.

Când trimiteți o solicitare de extragere, un CLA-bot va determina automat dacă trebuie să
furnizați un CLA și va marca solicitarea de extragere în mod corespunzător (de exemplu, cu o etichetă sau un comentariu). Urmați pur și simplu
instrucțiunile oferite de bot. Va trebui să faceți acest lucru o singură dată pentru toate depozitele care utilizează CLA-ul nostru.

## Codul de conduită

Acest proiect a adoptat [Codul de conduită pentru Open Source de la Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Pentru mai multe informații, citiți [Întrebările frecvente despre Codul de conduită](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) sau contactați [opencode@microsoft.com](mailto:opencode@microsoft.com) dacă aveți întrebări sau comentarii suplimentare.

## Întrebare sau problemă?

Vă rugăm să nu deschideți probleme GitHub pentru întrebări generale de asistență, deoarece lista GitHub ar trebui folosită pentru solicitări de funcționalități și rapoarte de erori. Astfel, putem urmări mai ușor problemele sau erorile reale din cod și putem păstra discuțiile generale separate de codul propriu-zis.

## Greșeli de tipar, probleme, erori și contribuții

Ori de câte ori trimiteți modificări la depozitul Generative AI for Beginners, urmați aceste recomandări.

* Creați întotdeauna un fork al depozitului în propriul cont înainte de a face modificări
* Nu combinați mai multe modificări într-o singură solicitare de extragere. De exemplu, trimiteți remedierile de erori și actualizările documentației în solicitări de extragere separate
* Dacă solicitarea de extragere indică conflicte de îmbinare, asigurați-vă că actualizați copia locală a ramurii main astfel încât să reflecte conținutul ramurii main din depozitul principal înainte de a face modificări
* Dacă trimiteți o traducere, creați o singură solicitare de extragere pentru toate fișierele traduse, deoarece nu acceptăm traduceri parțiale ale conținutului
* Dacă trimiteți o corectare a unei greșeli de tipar sau a documentației, puteți combina modificările într-o singură solicitare de extragere, atunci când este potrivit

## Domeniul editorial și produsele terților

Această programă se concentrează pe tehnologiile Microsoft și pe standardele deschise neutre față de furnizori. Contribuțiile ar trebui să aibă un scop educațional clar și nu trebuie să urmărească în principal introducerea sau promovarea unui produs comercial, serviciu găzduit, router de modele, SDK, server MCP sau a unei alte oferte specifice unui furnizor terț.

Software-ul cu sursă deschisă și dependențele terților pot fi menționate atunci când sunt necesare pentru a explica un standard deschis sau un scenariu de interoperabilitate, sunt prezentate într-un mod neutru și nu se concentrează pe produsul sau punctul final găzduit al unui furnizor. Dacă propunerea dumneavoastră de contribuție include un produs sau serviciu specific unui furnizor, deschideți o problemă și obțineți aprobarea administratorilor înainte de a trimite o solicitare de extragere.

Contribuitorii trebuie să declare orice raport de muncă, drept de proprietate, sponsorizare sau altă afiliere relevantă cu un produs sau servici menționat în contribuția lor. Nu includeți afirmații nesusținute despre prețuri, performanță, securitate, confidențialitate sau comparații. Exemplele care pot fi rulate nu trebuie să transmită datele cursanților sau să efectueze implicit acțiuni publice prin intermediul unui serviciu extern al unei terțe părți.

## Îndrumări generale de redactare

- Asigurați-vă că toate URL-urile sunt încadrate între paranteze drepte, urmate de paranteze rotunde, fără spații suplimentare în jurul lor sau în interiorul lor `[]()`.
- Asigurați-vă că orice link relativ (adică linkuri către alte fișiere și foldere din depozit) începe cu `./` care indică un fișier sau un folder din directorul de lucru curent ori cu `../` care indică un fișier sau un folder dintr-un director de lucru părinte.
- Asigurați-vă că orice link relativ (adică linkuri către alte fișiere și foldere din depozit) are un ID de urmărire (adică `?` sau `&` apoi `wt.mc_id=` sau `WT.mc_id=`) la final. Linkurile către directorul generat `translations/` sunt exceptate de la cerința privind ID-urile de urmărire, dar trebuie totuși să indice fișiere existente.
- Asigurați-vă că orice URL din următoarele domenii _github.com, microsoft.com, visualstudio.com, aka.ms și azure.com_ are un ID de urmărire (adică `?` sau `&` apoi `wt.mc_id=` sau `WT.mc_id=`) la final.
- Asigurați-vă că linkurile nu includ o setare regională specifică unei țări (adică `/en-us/` sau `/en/`).
- Asigurați-vă că toate imaginile sunt stocate în folderul `./images` folderul.
- Asigurați-vă că imaginile au nume descriptive, folosind caractere englezești, numere și cratime în numele imaginii.

## Fluxuri de lucru GitHub

Pentru configurarea exportului în PDF și mentenanța dependențelor TypeScript, consultați
[Instrumentele depozitului](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Când trimiteți o solicitare de extragere, se vor declanșa patru fluxuri de lucru diferite pentru a valida regulile de mai sus.
Urmați pur și simplu instrucțiunile de aici pentru a trece verificările fluxului de lucru.

- [Verificarea linkurilor relative invalide](#check-broken-relative-paths)
- [Verificarea ID-urilor de urmărire în căi](#check-paths-have-tracking)
- [Verificarea ID-urilor de urmărire în URL-uri](#check-urls-have-tracking)
- [Verificarea absenței setărilor regionale în URL-uri](#check-urls-dont-have-locale)

### Verificarea linkurilor relative invalide

Acest flux de lucru verifică dacă toate căile relative din fișierele dumneavoastră funcționează.
Acest depozit este publicat pe GitHub Pages, așa că trebuie să fiți foarte atenți când introduceți linkurile care conectează totul, pentru a nu direcționa pe nimeni către locul greșit.

Pentru a vă asigura că linkurile funcționează corect, verificați-le pur și simplu cu VS Code.

De exemplu, când treceți cu cursorul peste orice link din fișiere, vi se va solicita să îl deschideți apăsând **ctrl + clic**

![Captură de ecran cu urmărirea linkurilor în VS Code](../../translated_images/ro/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Dacă faceți clic pe un link și acesta nu funcționează local, cu siguranță va declanșa fluxul de lucru și nu va funcționa pe GitHub.

Pentru a remedia această problemă, încercați să introduceți linkul cu ajutorul VS Code.

Când introduceți `./` sau `../` VS Code vă va solicita să alegeți dintre opțiunile disponibile, în funcție de ceea ce ați introdus.

![Captură de ecran cu selectarea unei căi relative în VS Code](../../translated_images/ro/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Urmați calea făcând clic pe fișierul sau folderul dorit și veți avea certitudinea că aceasta nu este invalidă.

După ce adăugați calea relativă corectă, salvați și trimiteți modificările, fluxul de lucru se va declanșa din nou pentru a le verifica.
Dacă treceți verificarea, totul este în regulă.

### Verificarea ID-urilor de urmărire în căi

Acest flux de lucru se asigură căile relative au ID-uri de urmărire, cu excepția linkurilor către directorul generat `translations/` Directorul. Verificarea căilor invalide continuă să valideze aceste destinații de traducere.
Acest depozit este publicat pe GitHub Pages, așa că trebuie să urmărim navigarea între diferitele fișiere și foldere.

Pentru a vă asigura căile relative includ ID-uri de urmărire, verificați pur și simplu dacă textul următor apare `?wt.mc_id=` la finalul căii.
Dacă este adăugat la căile relative, veți trece această verificare.

În caz contrar, este posibil să primiți următoarea eroare.

![Captură de ecran cu comentariul verificării GitHub privind căile cărora le lipsesc ID-urile de urmărire](../../translated_images/ro/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Pentru a remedia această problemă, încercați să deschideți calea fișierului evidențiată de fluxul de lucru și să adăugați ID-ul de urmărire la finalul căilor relative.

După ce adăugați ID-ul de urmărire, salvați și trimiteți modificările, iar fluxul de lucru se va declanșa din nou pentru a le verifica.
Dacă treceți verificarea, totul este în regulă.

### Verificarea ID-urilor de urmărire în URL-uri

Acest flux de lucru se asigură că toate URL-urile web includ informații de urmărire.
Acest depozit este disponibil tuturor, așa că trebuie să vă asigurați că accesările sunt urmărite pentru a afla de unde provine traficul.

Pentru a vă asigura că URL-urile includ informații de urmărire, verificați pur și simplu dacă textul următor apare `?wt.mc_id=` la finalul URL-ului.
Dacă este adăugat la URL-urile dumneavoastră, veți trece această verificare.

În caz contrar, este posibil să primiți următoarea eroare.

![Captură de ecran cu comentariul verificării GitHub privind URL-urile cărora le lipsesc ID-urile de urmărire](../../translated_images/ro/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Pentru a remedia această problemă, încercați să deschideți calea fișierului evidențiată de fluxul de lucru și să adăugați ID-ul de urmărire la finalul URL-urilor.

După ce adăugați ID-ul de urmărire, salvați și trimiteți modificările, iar fluxul de lucru se va declanșa din nou pentru a le verifica.
Dacă treceți verificarea, totul este în regulă.

### Verificarea absenței setărilor regionale în URL-uri

Acest flux de lucru se asigură că niciun URL web nu include o setare regională specifică unei țări.
Acest depozit este disponibil oamenilor din întreaga lume, așa că trebuie să vă asigurați că nu includeți setarea regională a țării dumneavoastră în URL-uri.

Pentru a vă asigura că URL-urile nu includ setarea regională a unei țări, verificați pur și simplu dacă apare textul următor `/en-us/` sau `/en/` sau orice altă setare regională lingvistică oriunde în URL.
Dacă nu apare în URL-uri, veți trece această verificare.

În caz contrar, este posibil să primiți următoarea eroare.

![Captură de ecran cu comentariul verificării GitHub privind setarea regională a țării în URL-uri](../../translated_images/ro/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Pentru a remedia această problemă, încercați să deschideți calea fișierului evidențiată de fluxul de lucru și să eliminați setarea regională a țării din URL-uri.

După ce eliminați setarea regională a țării, salvați și trimiteți modificările, iar fluxul de lucru se va declanșa din nou pentru a le verifica.
Dacă treceți verificarea, totul este în regulă.

Felicitări! Vă vom contacta cât mai curând posibil cu feedback despre contribuția dumneavoastră.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->