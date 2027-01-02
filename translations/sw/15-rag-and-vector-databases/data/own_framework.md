# Utangulizi wa Mitandao ya Neva. Perceptron ya Tabaka Nyingi

Katika sehemu iliyotangulia, ulijifunza kuhusu modeli rahisi zaidi ya mtandao wa neva - perceptron ya tabaka moja, modeli ya uainishaji wa madarasa mawili ya mstari.

Katika sehemu hii tutapanua modeli hii kuwa mfumo unaonyumbulika zaidi, utakaotuwezesha:

* kutekeleza **uainishaji wa madarasa mengi** pamoja na uainishaji wa madarasa mawili
* kutatua **matatizo ya urejeshi** pamoja na uainishaji
* kutenganisha madarasa ambayo hayatenganishiki kwa mstari

Pia tutatengeneza mfumo wetu wa moduli katika Python utakaotuwezesha kujenga usanifu tofauti wa mitandao ya neva.

## Urasimishaji wa Kujifunza kwa Mashine

Tuanze kwa kurasimisha tatizo la Kujifunza kwa Mashine. Tuseme tuna seti ya data ya mafunzo **X** yenye lebo **Y**, na tunahitaji kujenga modeli *f* itakayotoa utabiri sahihi zaidi. Ubora wa utabiri hupimwa kwa **Kazi ya upotevu** &lagran;. Kazi zifuatazo za upotevu hutumiwa mara nyingi:

* Kwa tatizo la urejeshi, tunapohitaji kutabiri nambari, tunaweza kutumia **hitilafu kamili** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|au **hitilafu ya mraba** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Kwa uainishaji, tunatumia **upotevu wa 0-1** (ambao kimsingi ni sawa na **usahihi** wa modeli)au **upotevu wa lojistiki**.

Kwa perceptron ya tabaka moja, kazi *f* ilifafanuliwa kama kazi ya mstari *f(x)=wx+b* (ambapo *w* ni matriksi ya uzani, *x* ni vekta ya vipengele vya ingizo, na *b* ni vekta ya upendeleo). Kwa usanifu tofauti wa mitandao ya neva, kazi hii inaweza kuwa na umbo changamano zaidi.

> Katika hali ya uainishaji, mara nyingi tunataka kupata uwezekano wa madarasa husika kama matokeo ya mtandao. Ili kubadilisha nambari zozote kuwa uwezekano (kwa mfano, kurekebisha matokeo kuwa ya kawaida)mara nyingi tunatumia **softmax** kazi &sigma;na kazi *f* inakuwa *f(x)=&sigma;(wx+b)*

Katika ufafanuzi wa *f* hapo juu, *w* na *b* huitwa **vigezo** &theta;=⟨*w,b*⟩. Kwa kuzingatia seti ya data ⟨**X**,**Y**⟩, tunaweza kukokotoa hitilafu ya jumla kwenye seti nzima ya data kama kazi ya vigezo &theta;.

> ✅ **Lengo la mafunzo ya mtandao wa neva ni kupunguza hitilafu kwa kubadilisha vigezo &theta;**

## Uboreshaji kwa Kushuka kwa Gradient

Kuna mbinu inayojulikana sana ya uboreshaji wa kazi inayoitwa **kushuka kwa gradient**. Wazo ni kwamba tunaweza kukokotoa kiingilio (katika hali ya vipimo vingi huitwa **gradient**) ya kazi ya upotevu kuhusiana na vigezo, na kubadilisha vigezo kwa namna ambayo hitilafu itapungua. Hili linaweza kurasimishwa kama ifuatavyo:

* Anzisha vigezo kwa thamani nasibu za w<sup>(0)</sup>, b<sup>(0)</sup>
* Rudia hatua ifuatayo mara nyingi:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Wakati wa mafunzo, hatua za uboreshaji zinapaswa kukokotolewa kwa kuzingatia seti nzima ya data (kumbuka kwamba upotevu huhesabiwa kama jumla ya sampuli zote za mafunzo). Hata hivyo, katika hali halisi tunachukua sehemu ndogo za seti ya data zinazoitwa **minibatches**, na kukokotoa gradient kwa msingi wa sehemu ndogo ya data. Kwa kuwa sehemu hiyo huchaguliwa bila mpangilio kila mara, mbinu hii huitwa **kushuka kwa gradient kwa kistokastiki** (SGD).

## Perceptron za Tabaka Nyingi na Uenezaji Nyuma

Mtandao wa tabaka moja, kama tulivyoona hapo juu, unaweza kuainisha madarasa yanayotenganishika kwa mstari. Ili kujenga modeli tajiri zaidi, tunaweza kuchanganya tabaka kadhaa za mtandao. Kihisabati, hii itamaanisha kwamba kazi *f* itakuwa na umbo changamano zaidi, na itakokotolewa katika hatua kadhaa:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Hapa, &alpha; ni **kazi ya kuwezesha isiyo ya mstari**, &sigma; ni kazi ya softmax, na vigezo &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoriti ya kushuka kwa gradient itabaki vilevile, lakini itakuwa vigumu zaidi kukokotoa gradient. Kwa kuzingatia kanuni ya utofautishaji wa mnyororo, tunaweza kukokotoa viingilio kama ifuatavyo:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Kanuni ya utofautishaji wa mnyororo hutumika kukokotoa viingilio vya kazi ya upotevu kuhusiana na vigezo.

Kumbuka kwamba sehemu ya kushoto kabisa ya misemo hii yote ni sawa, na hivyo tunaweza kukokotoa viingilio kwa ufanisi kuanzia kazi ya upotevu na kwenda "nyuma" kupitia grafu ya ukokotoaji. Kwa hivyo mbinu ya kufunza perceptron ya tabaka nyingi huitwa **uenezaji wa nyuma**, au 'backprop'.



> TODO: nukuu ya picha

> ✅ Tutajadili backprop kwa undani zaidi katika mfano wa daftari letu.  

## Hitimisho

Katika somo hili, tumeunda maktaba yetu ya mtandao wa neva, na tumeitumia kwa kazi rahisi ya uainishaji wa pande mbili.

## 🚀 Changamoto

Katika daftari linaloambatana na somo hili, utatekeleza mfumo wako mwenyewe wa kujenga na kufunza perceptron za tabaka nyingi. Utaweza kuona kwa undani jinsi mitandao ya neva ya kisasa inavyofanya kazi.

Nenda kwenye daftari la OwnFramework na ulifanyie kazi.



## Mapitio na Kujisomea

Uenezaji wa nyuma ni algoriti ya kawaida inayotumiwa katika AI na ML, na inafaa kujifunza kwa undani zaidi

## Kazi ya Nyumbani

Katika maabara hii, unatakiwa kutumia mfumo uliounda katika somo hili kutatua uainishaji wa tarakimu zilizoandikwa kwa mkono wa MNIST.

* Maelekezo
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->