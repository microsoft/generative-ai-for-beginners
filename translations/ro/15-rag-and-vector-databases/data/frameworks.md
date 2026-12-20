# Cadre de lucru pentru rețele neuronale

După cum am învățat deja, pentru a putea antrena eficient rețele neuronale, trebuie să facem două lucruri:

* Să efectuăm operații asupra tensorilor, de exemplu înmulțiri, adunări și calculul unor funcții precum sigmoid sau softmax
* Să calculăm gradientele tuturor expresiilor, pentru a efectua optimizarea prin coborâre de gradient



Deși `numpy` biblioteca poate face prima parte, avem nevoie de un mecanism pentru calcularea gradientelor. În cadrul nostru de lucru, pe care l-am dezvoltat în secțiunea precedentă, a trebuit să programăm manual toate funcțiile derivate în interiorul `backward` metodei, care efectuează propagarea înapoi. În mod ideal, un cadru de lucru ar trebui să ne ofere posibilitatea de a calcula gradienții pentru *orice expresie* pe care o putem defini.

Un alt aspect important este posibilitatea de a efectua calcule pe GPU sau pe orice altă unitate de calcul specializată, precum TPU. Antrenarea rețelelor neuronale profunde necesită *foarte multe* calcule, iar posibilitatea de a le paraleliza pe GPU-uri este foarte importantă.

> ✅ Termenul „paralelizare” înseamnă distribuirea calculelor pe mai multe dispozitive.

În prezent, cele mai populare două cadre de lucru pentru rețele neuronale sunt TensorFlow și PyTorch. Ambele oferă un API de nivel scăzut pentru operații cu tensori atât pe CPU, cât și pe GPU. Pe lângă API-ul de nivel scăzut, există și un API de nivel superior, numit Keras, respectiv PyTorch Lightning.

API de nivel scăzut | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
API de nivel superior| Keras| Pytorch

**API-urile de nivel scăzut** din ambele cadre de lucru vă permit să construiți așa-numitele **grafuri de calcul**. Acest graf definește modul de calculare a rezultatului (de obicei, funcția de pierdere) pentru parametrii de intrare dați și poate fi transmis pentru calculare pe GPU, dacă acesta este disponibil. Există funcții pentru derivarea acestui graf de calcul și calcularea gradienților, care pot fi apoi folosiți pentru optimizarea parametrilor modelului.

**API-urile de nivel superior** consideră, în mare parte, rețelele neuronale drept o **succesiune de straturi**, și facilitează mult construirea majorității rețelelor neuronale. Antrenarea modelului necesită, de obicei, pregătirea datelor, apoi apelarea unei `fit` funcții care să facă treaba.

API-ul de nivel superior vă permite să construiți foarte rapid rețele neuronale obișnuite, fără să vă preocupați de multe detalii. În același timp, API-ul de nivel scăzut oferă mult mai mult control asupra procesului de antrenare și, prin urmare, este folosit frecvent în cercetare, când lucrați cu arhitecturi noi de rețele neuronale.

De asemenea, este important să înțelegeți că puteți folosi ambele API-uri împreună. De exemplu, vă puteți dezvolta propria arhitectură de strat de rețea folosind API-ul de nivel scăzut, apoi o puteți folosi în interiorul unei rețele mai mari, construite și antrenate cu API-ul de nivel superior. Sau puteți defini o rețea cu API-ul de nivel superior, ca o succesiune de straturi, și apoi puteți folosi propria buclă de antrenare de nivel scăzut pentru a efectua optimizarea. Ambele API-uri folosesc aceleași concepte fundamentale și sunt concepute să funcționeze bine împreună.

## Învățare

În acest curs, oferim cea mai mare parte a conținutului atât pentru PyTorch, cât și pentru TensorFlow. Puteți alege cadrul de lucru preferat și parcurge doar caietele corespunzătoare. Dacă nu sunteți sigur ce cadru de lucru să alegeți, citiți câteva discuții de pe internet despre **PyTorch versus TensorFlow**. De asemenea, puteți încerca ambele cadre de lucru pentru a le înțelege mai bine.

Pe cât posibil, vom folosi API-uri de nivel superior, pentru simplitate. Totuși, credem că este important să înțelegeți cum funcționează rețelele neuronale de la bază, așa că la început vom lucra cu API-ul de nivel scăzut și cu tensorii. Dacă însă doriți să începeți rapid și nu vreți să petreceți mult timp învățând aceste detalii, le puteți omite și trece direct la caietele despre API-ul de nivel superior.

## ✍️ Exerciții: cadre de lucru

Continuați să învățați folosind următoarele caiete:

API de nivel scăzut | Caiet TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
API de nivel superior| Keras | *PyTorch Lightning*

După ce stăpâniți cadrele de lucru, să recapitulăm noțiunea de supraînvățare.

# Supraînvățare

Supraînvățarea este un concept extrem de important în învățarea automată și este esențial să îl înțelegem corect!

Să analizăm următoarea problemă: aproximarea a 5 puncte (reprezentate prin `x` în graficele de mai jos):

!liniar | supraînvățat
-------------------------|--------------------------
**Model liniar, 2 parametri** | **Model neliniar, 7 parametri**
Eroare de antrenare = 5,3 | Eroare de antrenare = 0
Eroare de validare = 5,1 | Eroare de validare = 20

* În stânga, vedem o aproximare bună, cu o linie dreaptă. Deoarece numărul de parametri este adecvat, modelul surprinde corect distribuția punctelor.
* În dreapta, modelul este prea puternic. Deoarece avem doar 5 puncte, iar modelul are 7 parametri, acesta se poate ajusta astfel încât să treacă prin toate punctele, reducând eroarea de antrenare la 0. Totuși, acest lucru împiedică modelul să înțeleagă tiparul real din date, astfel că eroarea de validare este foarte mare.

Este foarte important să găsim echilibrul potrivit între complexitatea modelului (numărul de parametri) și numărul de exemple de antrenare.

## De ce apare supraînvățarea

  * Date de antrenare insuficiente
  * Model prea puternic
  * Prea mult zgomot în datele de intrare

## Cum detectăm supraînvățarea

După cum puteți vedea în graficul de mai sus, supraînvățarea poate fi detectată printr-o eroare de antrenare foarte mică și o eroare de validare mare. În mod normal, în timpul antrenării vom vedea că atât eroarea de antrenare, cât și cea de validare încep să scadă, iar apoi, la un moment dat, eroarea de validare s-ar putea să nu mai scadă și să înceapă să crească. Acesta este un semn de supraînvățare și indică faptul că probabil ar trebui să oprim antrenarea în acel moment (sau cel puțin să salvăm o copie a modelului).

supraînvățare

## Cum prevenim supraînvățarea

Dacă observați că apare supraînvățarea, puteți face unul dintre următoarele lucruri:

 * Măriți cantitatea de date de antrenare
 * Reduceți complexitatea modelului
 * Folosiți o tehnică de regularizare, precum Dropout, pe care o vom analiza mai târziu.

## Supraînvățarea și compromisul bias-varianță

Supraînvățarea este, de fapt, un caz al unei probleme mai generale din statistică, numită compromisul bias-varianță. Dacă analizăm posibilele surse de eroare din modelul nostru, putem distinge două tipuri de erori:

* **Erorile de bias** apar atunci când algoritmul nostru nu reușește să surprindă corect relația din datele de antrenare. Acestea pot apărea deoarece modelul nostru nu este suficient de puternic (**subînvățare**).
* **Erorile de varianță**, apar atunci când modelul aproximează zgomotul din datele de intrare în locul unei relații semnificative (**supraînvățare**).

În timpul antrenării, eroarea de bias scade (pe măsură ce modelul nostru învață să aproximeze datele), iar eroarea de varianță crește. Este important să oprim antrenarea — fie manual (când detectăm supraînvățarea) fie automat (prin introducerea regularizării) — pentru a preveni supraînvățarea.

## Concluzie

În această lecție, ați aflat despre diferențele dintre diversele API-uri pentru cele mai populare două cadre de lucru pentru inteligență artificială, TensorFlow și PyTorch. În plus, ați învățat despre un subiect foarte important: supraînvățarea.

## 🚀 Provocare

În caietele însoțitoare, veți găsi „sarcini” la final; parcurgeți caietele și rezolvați sarcinile.

## Recapitulare și studiu individual

Documentați-vă despre următoarele subiecte:

- TensorFlow
- PyTorch
- Supraînvățarea

Puneți-vă următoarele întrebări:

- Care este diferența dintre TensorFlow și PyTorch?
- Care este diferența dintre supraînvățare și subînvățare?

## Temă

În această lucrare de laborator, vi se cere să rezolvați două probleme de clasificare folosind rețele complet conectate cu unul și mai multe straturi, în PyTorch sau TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->