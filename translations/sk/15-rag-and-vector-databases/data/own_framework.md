# Úvod do neurónových sietí. Viacvrstvový perceptrón

V predchádzajúcej časti ste sa oboznámili s najjednoduchším modelom neurónovej siete – jednovrstvovým perceptrónom, lineárnym modelom klasifikácie dvoch tried.

V tejto časti tento model rozšírime na flexibilnejší rámec, ktorý nám umožní:

* vykonávať **klasifikáciu viacerých tried** okrem klasifikácie dvoch tried
* riešiť **regresné úlohy** okrem klasifikácie
* oddeľovať triedy, ktoré nie sú lineárne separovateľné

Vyvineme tiež vlastný modulárny rámec v Pythone, ktorý nám umožní vytvárať rôzne architektúry neurónových sietí.

## Formalizácia strojového učenia

Začnime formalizáciou úlohy strojového učenia. Predpokladajme, že máme trénovaciu množinu údajov **X** s označeniami **Y**, a potrebujeme vytvoriť model *f* ktorý bude robiť čo najpresnejšie predikcie. Kvalita predikcií sa meria pomocou **stratovej funkcie** &lagran;. Často sa používajú tieto stratové funkcie:

* Pri regresnej úlohe, keď potrebujeme predpovedať číslo, môžeme použiť **absolútnu chybu** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|alebo **kvadratickú chybu** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Pri klasifikácii používame **stratu 0-1** (ktorá je v podstate rovnaká ako **presnosť** modelu), alebo **logistickú stratu**.

Pri jednovrstvovom perceptróne bola funkcia *f* definovaná ako lineárna funkcia *f(x)=wx+b* (kde *w* je matica váh, *x* je vektor vstupných príznakov a *b* je vektor posunu). Pri rôznych architektúrach neurónových sietí môže mať táto funkcia zložitejší tvar.

> V prípade klasifikácie je často žiaduce, aby výstupom siete boli pravdepodobnosti príslušných tried. Na prevod ľubovoľných čísel na pravdepodobnosti (napr. na normalizáciu výstupu)často používame **softmax** funkciu &sigma;a funkcia *f* sa zmení na *f(x)=&sigma;(wx+b)*

V definícii *f* vyššie *w* a *b* sa nazývajú **parametre** &theta;=⟨*w,b*⟩. Vzhľadom na množinu údajov ⟨**X**,**Y**⟩, môžeme vypočítať celkovú chybu na celej množine údajov ako funkciu parametrov &theta;.

> ✅ **Cieľom trénovania neurónovej siete je minimalizovať chybu zmenou parametrov &theta;**

## Optimalizácia metódou gradientného zostupu

Existuje známa metóda optimalizácie funkcie s názvom **gradientný zostup**. Myšlienka spočíva v tom, že môžeme vypočítať deriváciu (v prípade viacerých rozmerov nazývanú **gradient**) stratovej funkcie vzhľadom na parametre a meniť parametre tak, aby sa chyba zmenšovala. Možno to formalizovať takto:

* Inicializujte parametre náhodnými hodnotami w<sup>(0)</sup>, b<sup>(0)</sup>
* Opakujte mnohokrát nasledujúci krok:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Počas trénovania sa optimalizačné kroky majú počítať s ohľadom na celú množinu údajov (nezabudnite, že strata sa počíta ako súčet cez všetky trénovacie vzorky). V praxi však používame malé časti množiny údajov, ktoré sa nazývajú **minidávky**, a gradienty počítame na základe podmnožiny údajov. Keďže sa podmnožina zakaždým vyberá náhodne, táto metóda sa nazýva **stochastický gradientný zostup** (SGD).

## Viacvrstvové perceptróny a spätné šírenie

Jednovrstvová sieť, ako sme videli vyššie, dokáže klasifikovať lineárne separovateľné triedy. Na vytvorenie bohatšieho modelu môžeme skombinovať niekoľko vrstiev siete. Matematicky by to znamenalo, že funkcia *f* by mala zložitejší tvar a počítala by sa v niekoľkých krokoch:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Tu &alpha; je **nelineárna aktivačná funkcia**, &sigma; je softmax funkcia a parametre &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritmus gradientného zostupu by zostal rovnaký, ale výpočet gradientov by bol náročnejší. Pomocou pravidla derivovania zloženej funkcie môžeme vypočítať derivácie takto:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Pravidlo derivovania zloženej funkcie sa používa na výpočet derivácií stratovej funkcie vzhľadom na parametre.

Všimnite si, že najľavejšia časť všetkých týchto výrazov je rovnaká, a preto môžeme efektívne počítať derivácie od stratovej funkcie a postupovať „späť“ cez výpočtový graf. Preto sa metóda trénovania viacvrstvového perceptrónu nazýva **spätné šírenie**, alebo „backprop“.



> TODO: citácia obrázka

> ✅ Spätné šírenie si podrobnejšie preberieme v príklade v našom notebooku.  

## Záver

V tejto lekcii sme vytvorili vlastnú knižnicu neurónových sietí a použili sme ju na jednoduchú dvojrozmernú klasifikačnú úlohu.

## 🚀 Výzva

V sprievodnom notebooku implementujete vlastný rámec na vytváranie a trénovanie viacvrstvových perceptrónov. Budete si môcť podrobne pozrieť, ako fungujú moderné neurónové siete.

Prejdite do notebooku OwnFramework a vykonajte jeho cvičenia.



## Opakovanie a samoštúdium

Spätné šírenie je bežný algoritmus používaný v AI a ML, ktorý sa oplatí podrobnejšie preštudovať

## Zadanie

V tomto laboratórnom cvičení máte použiť rámec, ktorý ste vytvorili v tejto lekcii, na riešenie úlohy klasifikácie ručne písaných číslic MNIST.

* Pokyny
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->