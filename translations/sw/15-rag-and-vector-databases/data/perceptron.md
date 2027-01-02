# Utangulizi wa Mitandao ya Neva: Perceptron

Mojawapo ya majaribio ya kwanza ya kutekeleza kitu kinachofanana na mtandao wa kisasa wa neva yalifanywa na Frank Rosenblatt kutoka Cornell Aeronautical Laboratory mwaka wa 1957. Ulikuwa utekelezaji wa maunzi ulioitwa "Mark-1", uliobuniwa kutambua maumbo ya msingi ya kijiometri, kama vile pembetatu, miraba na duara.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/sw/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/sw/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Picha kutoka Wikipedia

Picha ya ingizo iliwakilishwa na safu ya seli za picha za 20x20, kwa hiyo mtandao wa neva ulikuwa na ingizo 400 na tokeo moja la jozi. Mtandao rahisi ulikuwa na neuroni moja, inayoitwa pia **kitengo cha mantiki ya kizingiti**. Uzani wa mtandao wa neva ulifanya kazi kama vipima-upinzani vilivyohitaji kurekebishwa kwa mikono wakati wa awamu ya mafunzo.

> ✅ Kipima-upinzani ni kifaa kinachomwezesha mtumiaji kurekebisha upinzani wa saketi.

> The New York Times iliandika kuhusu perceptron wakati huo: *kiinitete cha kompyuta ya kielektroniki ambacho [the Navy] kinatarajiwa kuwa na uwezo wa kutembea, kuzungumza, kuona, kuandika, kujizalisha na kufahamu kuwepo kwake.*

## Muundo wa Perceptron

Tuseme tuna vipengele N katika modeli yetu; katika hali hiyo, vekta ya ingizo itakuwa vekta yenye ukubwa wa N. Perceptron ni modeli ya **uainishaji wa jozi** inayoweza kutofautisha kati ya makundi mawili ya data ya ingizo. Tutachukulia kwamba kwa kila vekta ya ingizo x, tokeo la perceptron yetu litakuwa +1 au -1, kutegemea kundi husika. Tokeo litakokotolewa kwa kutumia fomula:

y(x) = f(w<sup>T</sup>x)

ambapo f ni kitendakazi cha kuwezesha cha hatua

## Kufunza Perceptron

Ili kufunza perceptron, tunahitaji kupata vekta ya uzani w inayoweka kwa usahihi nyingi ya thamani, yaani, inayosababisha **kosa**. Kosa hili hufafanuliwa kwa kutumia **kigezo cha perceptron** kwa namna ifuatayo:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

ambapo:

* jumla inajumuisha tu pointi za data za mafunzo i ambazo husababisha uainishaji usio sahihi
* x<sub>i</sub> ni data ya ingizo, na t<sub>i</sub> ni -1 au +1 kwa mifano hasi na chanya, mtawalia.

Kigezo hiki huchukuliwa kuwa kitendakazi cha uzani w, na tunahitaji kukipunguza. Mara nyingi, mbinu inayoitwa **kushuka kwa gradient** hutumika; tunaanza na uzani wa awali w<sup>(0)</sup>, kisha katika kila hatua tunasasisha uzani kulingana na fomula:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Hapa &eta; ndiyo kinachoitwa **kiwango cha ujifunzaji**, na &nabla;E(w) humaanisha **gradient** ya E. Baada ya kukokotoa gradient, tunapata

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoriti katika Python inaonekana hivi:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Hitimisho

Katika somo hili, umejifunza kuhusu perceptron, ambayo ni modeli ya uainishaji wa jozi, na jinsi ya kuifunza kwa kutumia vekta ya uzani.

## 🚀 Changamoto

Ikiwa ungependa kujaribu kujenga perceptron yako mwenyewe, jaribu zoezi hili la maabara kwenye Microsoft Learn linalotumia mbunifu wa Azure ML


## Mapitio na Kujisomea

Ili kuona jinsi tunavyoweza kutumia perceptron kutatua tatizo dogo na pia matatizo halisi, na kuendelea kujifunza, nenda kwenye daftari la Perceptron.

Pia kuna makala ya kuvutia kuhusu perceptron.

## Zoezi la Nyumbani

Katika somo hili, tumetekeleza perceptron kwa kazi ya uainishaji wa jozi, na tumeitumia kuainisha kati ya tarakimu mbili zilizoandikwa kwa mkono. Katika zoezi hili la maabara, unatakiwa kutatua tatizo la uainishaji wa tarakimu kikamilifu, yaani, kubaini ni tarakimu ipi ambayo ina uwezekano mkubwa zaidi wa kuwakilishwa na picha fulani.

* Maelekezo
* Daftari

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->