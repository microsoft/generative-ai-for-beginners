# Introducere în rețele neuronale. Perceptron multistrat

În secțiunea anterioară, ați învățat despre cel mai simplu model de rețea neuronală: perceptronul cu un singur strat, un model liniar de clasificare în două clase.

În această secțiune vom extinde acest model într-un cadru mai flexibil, care ne permite să:

* efectuăm **clasificare multiclasă** pe lângă clasificarea în două clase
* rezolvăm **probleme de regresie** pe lângă clasificare
* separăm clase care nu sunt separabile liniar

Vom dezvolta, de asemenea, propriul nostru cadru modular în Python, care ne va permite să construim diferite arhitecturi de rețele neuronale.

## Formalizarea învățării automate

Să începem prin formalizarea problemei de învățare automată. Să presupunem că avem un set de date de antrenare **X** cu etichetele **Y**, și trebuie să construim un model *f* care va face predicții cât mai precise. Calitatea predicțiilor este măsurată prin **funcția de pierdere** &lagran;. Sunt folosite adesea următoarele funcții de pierdere:

* Pentru problema de regresie, când trebuie să prezicem un număr, putem folosi **eroarea absolută** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, sau **eroarea pătratică** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Pentru clasificare, folosim **pierderea 0-1** (care este practic același lucru cu **acuratețea** modelului), sau **pierderea logistică**.

Pentru perceptronul cu un singur strat, funcția *f* a fost definită ca o funcție liniară *f(x)=wx+b* (aici *w* este matricea ponderilor, *x* este vectorul caracteristicilor de intrare, iar *b* este vectorul de bias). Pentru diferite arhitecturi de rețele neuronale, această funcție poate avea o formă mai complexă.

> În cazul clasificării, este adesea de dorit ca rețeaua să furnizeze la ieșire probabilitățile claselor corespunzătoare. Pentru a converti numere arbitrare în probabilități (de exemplu, pentru a normaliza ieșirea), folosim adesea **softmax** funcția &sigma;, iar funcția *f* devine *f(x)=&sigma;(wx+b)*

În definiția lui *f* de mai sus, *w* și *b* se numesc **parametri** &theta;=⟨*w,b*⟩. Având setul de date ⟨**X**,**Y**⟩, putem calcula eroarea totală pe întregul set de date ca funcție de parametri &theta;.

> ✅ **Scopul antrenării unei rețele neuronale este să minimizeze eroarea prin modificarea parametrilor &theta;**

## Optimizarea prin coborârea gradientului

Există o metodă binecunoscută de optimizare a funcțiilor, numită **coborârea gradientului**. Ideea este că putem calcula o derivată (numită, în cazul multidimensional, **gradient**) al funcției de pierdere în raport cu parametrii și putem modifica parametrii astfel încât eroarea să scadă. Acest lucru poate fi formalizat astfel:

* Inițializați parametrii w cu valori aleatorii<sup>(0)</sup>, b<sup>(0)</sup>
* Repetați de mai multe ori următorul pas:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

În timpul antrenării, pașii de optimizare ar trebui calculați ținând cont de întregul set de date (rețineți că pierderea se calculează ca sumă pentru toate eșantioanele de antrenare). Totuși, în practică luăm porțiuni mici din setul de date, numite **miniloturi**, și calculăm gradientele pe baza unui subset de date. Deoarece subsetul este selectat aleatoriu de fiecare dată, această metodă se numește **coborâre stocastică a gradientului** (SGD).

## Perceptroni multistrat și propagare înapoi

O rețea cu un singur strat, după cum am văzut mai sus, poate clasifica clase separabile liniar. Pentru a construi un model mai complex, putem combina mai multe straturi ale rețelei. Din punct de vedere matematic, aceasta ar însemna că funcția *f* ar avea o formă mai complexă și s-ar calcula în mai mulți pași:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Aici, &alpha; este o **funcție de activare neliniară**, &sigma; este o funcție softmax, iar parametrii &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritmul de coborâre a gradientului ar rămâne același, dar calcularea gradientelor ar fi mai dificilă. Folosind regula derivării în lanț, putem calcula derivatele astfel:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Regula derivării în lanț este folosită pentru a calcula derivatele funcției de pierdere în raport cu parametrii.

Rețineți că partea cea mai din stânga a tuturor acestor expresii este aceeași și, prin urmare, putem calcula eficient derivatele pornind de la funcția de pierdere și mergând „înapoi” prin graful de calcul. Astfel, metoda de antrenare a unui perceptron multistrat se numește **propagare înapoi**, sau „backprop”.



> TODO: image citation

> ✅ Vom trata propagarea înapoi mult mai detaliat în exemplul din notebook.  

## Concluzie

În această lecție, am construit propria noastră bibliotecă de rețele neuronale și am folosit-o pentru o sarcină simplă de clasificare bidimensională.

## 🚀 Provocare

În notebook-ul însoțitor, veți implementa propriul cadru pentru construirea și antrenarea perceptronilor multistrat. Veți putea vedea în detaliu cum funcționează rețelele neuronale moderne.

Accesați notebook-ul OwnFramework și parcurgeți-l.



## Recapitulare și studiu individual

Propagarea înapoi este un algoritm obișnuit folosit în AI și ML, care merită studiat mai detaliat

## Temă

În acest laborator, vi se cere să utilizați cadrul construit în această lecție pentru a rezolva problema clasificării cifrelor MNIST scrise de mână.

* Instrucțiuni
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->