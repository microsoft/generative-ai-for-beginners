# Mifumo ya Mfumo wa Mitandao ya Neva

Kama tulivyojifunza tayari, ili kuweza kufundisha mitandao ya neva kwa ufanisi tunahitaji kufanya mambo mawili:

* Kufanya kazi na tenzori, kwa mfano kuzidisha, kujumlisha na kukokotoa baadhi ya vitendaji kama sigmoid au softmax
* Kukokotoa gradienti za misemo yote, ili kutekeleza uboreshaji kwa kushuka kwa gradienti



Ingawa `numpy` inaweza kufanya sehemu ya kwanza, tunahitaji utaratibu fulani wa kukokotoa gradienti. Katika mfumo wetu tuliouunda katika sehemu iliyotangulia, tulilazimika kupanga kwa mikono vitendaji vyote vya viingilio ndani ya `backward` mbinu, inayotekeleza uenezaji wa nyuma. Kwa hakika, mfumo unapaswa kutupa uwezo wa kukokotoa gradienti za *usemi wowote* tunaoweza kufafanua.

Jambo jingine muhimu ni kuweza kufanya ukokotoaji kwenye GPU, au vitengo vingine maalumu vya ukokotoaji kama TPU. Kufundisha mitandao ya neva ya kina kunahitaji ukokotoaji *mwingi* , na kuweza kusambaza ukokotoaji huo sambamba kwenye GPU ni muhimu sana.

> ✅ Neno 'kusambaza sambamba' linamaanisha kugawa ukokotoaji kwenye vifaa vingi.

Kwa sasa, mifumo miwili maarufu zaidi ya mitandao ya neva ni TensorFlow na PyTorch. Yote hutoa API ya kiwango cha chini ya kufanya kazi na tenzori kwenye CPU na GPU. Juu ya API ya kiwango cha chini, pia kuna API ya kiwango cha juu, zinazoitwa Keras na PyTorch Lightning mtawalia.

API ya Kiwango cha Chini | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
API ya Kiwango cha Juu| Keras| PyTorch

**API za kiwango cha chini** katika mifumo yote miwili hukuruhusu kuunda kinachoitwa **grafu za ukokotoaji**. Grafu hii hufafanua jinsi ya kukokotoa matokeo (kwa kawaida chaguo za kukokotoa za hasara) kwa kutumia vigezo vya ingizo vilivyotolewa, na inaweza kutumwa kukokotolewa kwenye GPU, ikiwa inapatikana. Kuna vitendaji vya kutofautisha grafu hii ya ukokotoaji na kukokotoa gradienti, ambazo zinaweza kutumiwa kuboresha vigezo vya modeli.

**API za kiwango cha juu** kimsingi huchukulia mitandao ya neva kama **mfuatano wa tabaka**, na hurahisisha sana ujenzi wa mitandao mingi ya neva. Kufundisha modeli kwa kawaida kunahitaji kuandaa data kisha kuita `fit` kitendaji ili kufanya kazi hiyo.

API ya kiwango cha juu hukuwezesha kuunda mitandao ya kawaida ya neva haraka sana bila kuhangaikia maelezo mengi. Wakati huohuo, API ya kiwango cha chini hutoa udhibiti mkubwa zaidi wa mchakato wa mafunzo, na kwa hiyo hutumiwa sana katika utafiti, unaposhughulikia usanifu mpya wa mitandao ya neva.

Ni muhimu pia kuelewa kwamba unaweza kutumia API zote mbili pamoja; kwa mfano, unaweza kutengeneza usanifu wako wa tabaka la mtandao kwa kutumia API ya kiwango cha chini, kisha ukautumia ndani ya mtandao mkubwa zaidi uliojengwa na kufundishwa kwa API ya kiwango cha juu. Au unaweza kufafanua mtandao kwa kutumia API ya kiwango cha juu kama mfuatano wa tabaka, kisha utumie kitanzi chako cha mafunzo cha kiwango cha chini kutekeleza uboreshaji. API zote mbili hutumia dhana zilezile za msingi, na zimeundwa kufanya kazi vizuri pamoja.

## Kujifunza

Katika kozi hii, tunatoa maudhui mengi kwa PyTorch na TensorFlow. Unaweza kuchagua mfumo unaoupendelea na kupitia daftari zinazohusika tu. Ikiwa huna uhakika ni mfumo upi wa kuchagua, soma mijadala kadhaa kwenye intaneti kuhusu **PyTorch dhidi ya TensorFlow**. Unaweza pia kuangalia mifumo yote miwili ili kuielewa vyema zaidi.

Inapowezekana, tutatumia API za Kiwango cha Juu kwa ajili ya urahisi. Hata hivyo, tunaamini ni muhimu kuelewa jinsi mitandao ya neva inavyofanya kazi kuanzia misingi yake, kwa hiyo mwanzoni tunaanza kwa kutumia API ya kiwango cha chini na tenzori. Lakini, ikiwa unataka kuanza haraka na hutaki kutumia muda mwingi kujifunza maelezo haya, unaweza kuruka sehemu hizo na kwenda moja kwa moja kwenye daftari za API ya kiwango cha juu.

## ✍️ Mazoezi: Mifumo

Endelea kujifunza kupitia daftari zifuatazo:

API ya Kiwango cha Chini | Daftari la TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
API ya Kiwango cha Juu| Keras | *PyTorch Lightning*

Baada ya kuifahamu mifumo hii, hebu tukumbuke dhana ya ufitishaji kupita kiasi.

# Ufitishaji kupita kiasi

Ufitishaji kupita kiasi ni dhana muhimu sana katika ujifunzaji wa mashine, na ni muhimu sana kuielewa kwa usahihi!

Fikiria tatizo lifuatalo la kukadiria nukta 5 (zinazowakilishwa na `x` kwenye grafu zilizo hapa chini):

!mstari | ufitishaji kupita kiasi
-------------------------|--------------------------
**Modeli ya mstari, vigezo 2** | **Modeli isiyo ya mstari, vigezo 7**
Hitilafu ya mafunzo = 5.3 | Hitilafu ya mafunzo = 0
Hitilafu ya uthibitishaji = 5.1 | Hitilafu ya uthibitishaji = 20

* Upande wa kushoto, tunaona makadirio mazuri ya mstari ulionyooka. Kwa kuwa idadi ya vigezo inafaa, modeli inaelewa vizuri mgawanyo wa nukta.
* Upande wa kulia, modeli ina uwezo mkubwa kupita kiasi. Kwa kuwa tuna nukta 5 tu na modeli ina vigezo 7, inaweza kujirekebisha ili ipitie kwenye nukta zote, na hivyo kufanya hitilafu ya mafunzo iwe 0. Hata hivyo, hili linaizuia modeli kuelewa muundo sahihi ulio katika data, kwa hiyo hitilafu ya uthibitishaji ni kubwa sana.

Ni muhimu sana kuweka uwiano sahihi kati ya utajiri wa modeli (idadi ya vigezo) na idadi ya sampuli za mafunzo.

## Kwa nini ufitishaji kupita kiasi hutokea

  * Data ya mafunzo haitoshi
  * Modeli yenye uwezo mkubwa kupita kiasi
  * Kelele nyingi mno katika data ya ingizo

## Jinsi ya kutambua ufitishaji kupita kiasi

Kama unavyoona kwenye grafu iliyo hapo juu, ufitishaji kupita kiasi unaweza kutambuliwa kwa hitilafu ndogo sana ya mafunzo na hitilafu kubwa ya uthibitishaji. Kwa kawaida wakati wa mafunzo tutaona hitilafu za mafunzo na uthibitishaji zikianza kupungua, kisha wakati fulani hitilafu ya uthibitishaji inaweza kuacha kupungua na kuanza kuongezeka. Hii itakuwa ishara ya ufitishaji kupita kiasi, na kiashiria kwamba huenda tunapaswa kusimamisha mafunzo wakati huo (au angalau kuhifadhi nakala ya modeli).

ufitishaji kupita kiasi

## Jinsi ya kuzuia ufitishaji kupita kiasi

Ukiona kwamba ufitishaji kupita kiasi unatokea, unaweza kufanya mojawapo ya yafuatayo:

 * Ongeza kiasi cha data ya mafunzo
 * Punguza ugumu wa modeli
 * Tumia mbinu fulani ya uratibishaji, kama vile Dropout, ambayo tutaijadili baadaye.

## Ufitishaji Kupita Kiasi na Uwiano wa Upendeleo na Tofauti

Ufitishaji kupita kiasi kwa hakika ni mfano wa tatizo pana zaidi katika takwimu linaloitwa Uwiano wa Upendeleo na Tofauti. Tukizingatia vyanzo vinavyowezekana vya hitilafu katika modeli yetu, tunaweza kuona aina mbili za hitilafu:

* **Hitilafu za upendeleo** husababishwa na algoriti yetu kushindwa kunasa kwa usahihi uhusiano uliopo kwenye data ya mafunzo. Hili linaweza kutokana na modeli yetu kutokuwa na uwezo wa kutosha (**ufitishaji pungufu**).
* **Hitilafu za tofauti**, ambazo husababishwa na modeli kukadiria kelele katika data ya ingizo badala ya uhusiano wenye maana (**ufitishaji kupita kiasi**).

Wakati wa mafunzo, hitilafu ya upendeleo hupungua (kadiri modeli yetu inavyojifunza kukadiria data), na hitilafu ya tofauti huongezeka. Ni muhimu kusimamisha mafunzo—kwa mikono (tunapotambua ufitishaji kupita kiasi) au kiotomatiki (kwa kuanzisha uratibishaji) —ili kuzuia ufitishaji kupita kiasi.

## Hitimisho

Katika somo hili, umejifunza kuhusu tofauti kati ya API mbalimbali za mifumo miwili maarufu zaidi ya AI, TensorFlow na PyTorch. Zaidi ya hayo, umejifunza kuhusu mada muhimu sana ya ufitishaji kupita kiasi.

## 🚀 Changamoto

Katika daftari zinazoambatana na somo hili, utapata 'kazi' mwishoni; pitia daftari hizo na ukamilishe kazi hizo.

## Mapitio na Kujisomea

Fanya utafiti kuhusu mada zifuatazo:

- TensorFlow
- PyTorch
- Ufitishaji kupita kiasi

Jiulize maswali yafuatayo:

- Kuna tofauti gani kati ya TensorFlow na PyTorch?
- Kuna tofauti gani kati ya ufitishaji kupita kiasi na ufitishaji pungufu?

## Kazi ya Nyumbani

Katika maabara hii, unatakiwa kutatua matatizo mawili ya uainishaji kwa kutumia mitandao iliyounganishwa kikamilifu yenye tabaka moja na tabaka nyingi, kwa kutumia PyTorch au TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->