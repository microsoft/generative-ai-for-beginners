# Contribuții

Acest proiect încurajează contribuțiile și sugestiile. Pentru majoritatea contribuțiilor este necesar să
fiți de acord cu un Acord de licență pentru contribuabili (CLA) declarând că aveți dreptul să
ne acordați efectiv drepturile de a vă folosi contribuția. Pentru detalii, vizitați
<https://cla.microsoft.com>.

> Important: când traduceți texte în acest depozit, nu folosiți traducerea automată. Vom verifica traducerile cu ajutorul comunității, așadar oferiți-vă voluntari doar pentru limbile pe care le stăpâniți.

Când trimiteți o solicitare de tragere, un CLA-bot va determina automat dacă trebuie
să furnizați un CLA și va eticheta solicitarea de tragere în mod corespunzător (de exemplu, etichetă, comentariu). Trebuie doar să urmați
instrucțiunile furnizate de bot. Va trebui să faceți acest lucru o singură dată pentru toate depozitele noastre care folosesc CLA.

## Codul de conduită

Acest proiect a adoptat [Codul de conduită Open Source Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Pentru mai multe informații, citiți [Întrebări frecvente despre Codul de conduită](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) sau contactați [opencode@microsoft.com](mailto:opencode@microsoft.com) dacă aveți întrebări sau comentarii suplimentare.

## Întrebare sau problemă?

Vă rugăm să nu deschideți probleme GitHub pentru întrebări generale de asistență, deoarece lista GitHub trebuie folosită pentru solicitări de funcționalități și rapoarte de erori. Astfel, putem urmări mai ușor problemele sau erorile reale din cod și putem păstra discuțiile generale separate de codul propriu-zis.

## Greșeli de tipar, probleme, erori și contribuții

Ori de câte ori trimiteți modificări la depozitul Generative AI for Beginners, urmați aceste recomandări.

* Creați întotdeauna o bifurcare a depozitului în propriul cont înainte de a face modificări
* Nu combinați mai multe modificări într-o singură solicitare de tragere. De exemplu, trimiteți separat, prin solicitări de tragere distincte, corectările de erori și actualizările documentației
* Dacă solicitarea de tragere indică conflicte de îmbinare, asigurați-vă că actualizați ramura main locală astfel încât să reflecte conținutul ramurii main din depozitul principal, înainte de a face modificări
* Dacă trimiteți o traducere, creați o singură solicitare de tragere pentru toate fișierele traduse, deoarece nu acceptăm traduceri parțiale ale conținutului
* Dacă trimiteți o corectare a unei greșeli de tipar sau a documentației, puteți combina modificările într-o singură solicitare de tragere, dacă este potrivit

## Domeniul editorial și produsele terților

Această programă se concentrează pe tehnologiile Microsoft și pe standardele deschise neutre față de furnizori. Contribuțiile trebuie să aibă un scop educațional clar și nu trebuie să urmărească în principal introducerea sau promovarea unui produs comercial, serviciu găzduit, router de modele, SDK, server MCP sau a unei alte oferte specifice unui furnizor.

Software-ul cu sursă deschisă și dependențele terților pot fi menționate atunci când sunt necesare pentru a explica un standard deschis sau un scenariu de interoperabilitate, sunt prezentate într-un mod neutru și nu se concentrează pe produsul sau punctul final găzduit al unui furnizor. Dacă propunerea de contribuție include un produs sau serviciu specific unui furnizor, deschideți o problemă și obțineți aprobarea responsabililor de întreținere înainte de a trimite o solicitare de tragere.

Contribuitorii trebuie să declare orice relație relevantă de angajare, proprietate, sponsorizare sau altă afiliere cu un produs sau serviciu menționat în contribuția lor. Nu includeți afirmații nejustificate despre prețuri, performanță, securitate, confidențialitate sau comparații. Exemplele care pot fi executate nu trebuie să transmită datele cursanților și nici să efectueze implicit acțiuni publice prin intermediul unui serviciu extern al unui terț.

## Recomandări generale pentru redactare

- Asigurați-vă că toate URL-urile sunt încadrate între paranteze drepte, urmate de paranteze rotunde, fără spații suplimentare în jurul lor sau în interiorul lor `[]()`.
- Asigurați-vă că orice link relativ (adică linkuri către alte fișiere și foldere din depozit) începe cu `./` care se referă la un fișier sau un folder din directorul de lucru curent sau cu `../` care se referă la un fișier sau un folder dintr-un director de lucru părinte.
- Asigurați-vă că orice link relativ (adică linkuri către alte fișiere și foldere din depozit) are un ID de urmărire (adică `?` sau `&` apoi `wt.mc_id=` sau `WT.mc_id=`) la sfârșitul lui. Linkurile către directorul generat `translations/` sunt exceptate de la cerința privind ID-urile de urmărire, dar trebuie totuși să indice către fișiere existente.
- Asigurați-vă că orice URL din următoarele domenii _github.com, microsoft.com, visualstudio.com, aka.ms și azure.com_ are un ID de urmărire (adică `?` sau `&` apoi `wt.mc_id=` sau `WT.mc_id=`) la sfârșitul lui.
- Asigurați-vă că linkurile nu conțin setări regionale specifice unei țări (adică `/en-us/` sau `/en/`).
- Asigurați-vă că toate imaginile sunt stocate în folderul `./images` .
- Asigurați-vă că imaginile au nume descriptive, alcătuite din caractere englezești, cifre și cratime.

## Fluxuri de lucru GitHub

Pentru configurarea exportului PDF și întreținerea dependențelor TypeScript, consultați
[Instrumentele depozitului](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Când trimiteți o solicitare de tragere, vor fi declanșate patru fluxuri de lucru diferite pentru a verifica respectarea regulilor de mai sus.
Urmați instrucțiunile de aici pentru a trece verificările fluxurilor de lucru.

- [Verificarea linkurilor relative invalide](#check-broken-relative-paths)
- [Verificarea existenței ID-urilor de urmărire în căi](#check-paths-have-tracking)
- [Verificarea existenței ID-urilor de urmărire în URL-uri](#check-urls-have-tracking)
- [Verificarea absenței setărilor regionale în URL-uri](#check-urls-dont-have-locale)

### Verificarea linkurilor relative invalide

Acest flux de lucru verifică dacă toate căile relative din fișierele dvs. funcționează.
Acest depozit este publicat pe GitHub Pages, așa că trebuie să fiți foarte atenți când introduceți linkuri care conectează diferite elemente, pentru a nu trimite pe nimeni în locul greșit.

Pentru a vă asigura că linkurile funcționează corect, folosiți VS Code pentru a le verifica.

De exemplu, când treceți cursorul peste orice link din fișierele dvs., vi se va solicita să deschideți linkul apăsând **ctrl + clic**

![Captură de ecran cu deschiderea linkurilor în VS Code](../../translated_images/ro/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Dacă faceți clic pe un link și acesta nu funcționează local, cu siguranță va declanșa fluxul de lucru și nu va funcționa nici pe GitHub.

Pentru a remedia această problemă, încercați să introduceți linkul cu ajutorul VS Code.

Când introduceți `./` sau `../` VS Code vă va solicita să alegeți dintre opțiunile disponibile, în funcție de textul introdus.

![Captură de ecran cu selectarea unei căi relative în VS Code](../../translated_images/ro/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Accesați calea făcând clic pe fișierul sau folderul dorit și veți ști că aceasta nu este invalidă.

După ce adăugați calea relativă corectă, salvați și încărcați modificările; fluxul de lucru va fi declanșat din nou pentru a le verifica.
Dacă treceți verificarea, totul este în regulă.

### Verificarea existenței ID-urilor de urmărire în căi

Acest flux de lucru verifică dacă există ID-uri de urmărire în căile relative, cu excepția linkurilor către directorul generat `translations/` . Verificarea căilor invalide validează în continuare aceste destinații de traducere.
Acest depozit este publicat pe GitHub Pages, așa că trebuie să urmărim navigarea între diferitele fișiere și foldere.

Pentru a vă asigura că există ID-uri de urmărire în căile relative, verificați dacă la sfârșitul căii apare următorul text `?wt.mc_id=` la sfârșitul căii.
Dacă este adăugat la căile relative, veți trece această verificare.

În caz contrar, este posibil să primiți următoarea eroare.

![Captură de ecran a comentariului GitHub privind lipsa ID-urilor de urmărire în căi](../../translated_images/ro/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Pentru a remedia această problemă, încercați să deschideți calea fișierului indicată de fluxul de lucru și să adăugați ID-ul de urmărire la sfârșitul căilor relative.

După ce adăugați ID-ul de urmărire, salvați și încărcați modificările; fluxul de lucru va fi declanșat din nou pentru a le verifica.
Dacă treceți verificarea, totul este în regulă.

### Verificarea existenței ID-urilor de urmărire în URL-uri

Acest flux de lucru verifică dacă toate URL-urile web conțin un ID de urmărire.
Acest depozit este disponibil pentru toată lumea, așa că trebuie să urmăriți accesările pentru a afla de unde provine traficul.

Pentru a vă asigura că URL-urile conțin ID-uri de urmărire, verificați dacă la sfârșitul URL-ului apare următorul text `?wt.mc_id=` la sfârșitul URL-ului.
Dacă este adăugat la URL-uri, veți trece această verificare.

În caz contrar, este posibil să primiți următoarea eroare.

![Captură de ecran a comentariului GitHub privind lipsa ID-urilor de urmărire în URL-uri](../../translated_images/ro/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Pentru a remedia această problemă, încercați să deschideți calea fișierului indicată de fluxul de lucru și să adăugați ID-ul de urmărire la sfârșitul URL-urilor.

După ce adăugați ID-ul de urmărire, salvați și încărcați modificările; fluxul de lucru va fi declanșat din nou pentru a le verifica.
Dacă treceți verificarea, totul este în regulă.

### Verificarea absenței setărilor regionale în URL-uri

Acest flux de lucru verifică dacă URL-urile web nu conțin setări regionale specifice unei țări.
Acest depozit este disponibil în întreaga lume, așa că asigurați-vă că nu includeți în URL-uri setarea regională a țării dvs.

Pentru a vă asigura că URL-urile nu conțin setări regionale specifice unei țări, verificați dacă includ următorul text `/en-us/` sau `/en/` sau orice altă setare regională lingvistică oriunde în URL.
Dacă textul nu este prezent în URL-uri, veți trece această verificare.

În caz contrar, este posibil să primiți următoarea eroare.

![Captură de ecran a comentariului GitHub privind setarea regională a țării în URL-uri](../../translated_images/ro/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Pentru a remedia această problemă, încercați să deschideți calea fișierului indicată de fluxul de lucru și să eliminați setarea regională a țării din URL-uri.

După ce eliminați setarea regională a țării, salvați și încărcați modificările; fluxul de lucru va fi declanșat din nou pentru a le verifica.
Dacă treceți verificarea, totul este în regulă.

Felicitări! Vă vom răspunde cât mai curând posibil cu feedback despre contribuția dvs.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->