# Pengenalan kepada Model Bahasa Kecil untuk AI Generatif bagi Pemula
AI generatif ialah bidang kecerdasan buatan yang menarik, yang memfokuskan pada penciptaan sistem yang mampu menghasilkan kandungan baharu. Kandungan ini boleh merangkumi teks dan imej, hinggalah muzik serta persekitaran maya yang lengkap. Salah satu aplikasi AI generatif yang paling mengujakan ialah dalam bidang model bahasa.

## Apakah Model Bahasa Kecil?

Model Bahasa Kecil (SLM) merupakan varian model bahasa besar yang diperkecil (LLM), yang memanfaatkan banyak prinsip dan teknik seni bina LLM, sambil menggunakan sumber pengkomputeran yang jauh lebih sedikit. 

SLM ialah subset model bahasa yang direka untuk menjana teks seperti tulisan manusia. Tidak seperti model yang lebih besar, seperti GPT-4, SLM lebih padat dan cekap, menjadikannya ideal untuk aplikasi dengan sumber pengkomputeran yang terhad. Walaupun bersaiz lebih kecil, model ini masih boleh melaksanakan pelbagai tugas. Biasanya, SLM dibina dengan memampatkan atau menyuling LLM, dengan tujuan mengekalkan sebahagian besar fungsi dan keupayaan linguistik model asal. Pengurangan saiz model ini mengurangkan kerumitan keseluruhan, menjadikan SLM lebih cekap dari segi penggunaan memori dan keperluan pengkomputeran. Walaupun telah dioptimumkan sedemikian, SLM masih boleh melaksanakan pelbagai tugas pemprosesan bahasa semula jadi (NLP) seperti:

- Penjanaan Teks: Menghasilkan ayat atau perenggan yang koheren dan relevan mengikut konteks.
- Pelengkapan Teks: Meramalkan dan melengkapkan ayat berdasarkan gesaan yang diberikan.
- Penterjemahan: Menukar teks daripada satu bahasa kepada bahasa lain.
- Peringkasan: Memadatkan teks yang panjang menjadi ringkasan yang lebih pendek dan mudah difahami.

Walaupun terdapat sedikit kompromi dari segi prestasi atau kedalaman pemahaman berbanding model yang lebih besar. 

## Bagaimanakah Model Bahasa Kecil Berfungsi?
SLM dilatih menggunakan sejumlah besar data teks. Semasa latihan, model ini mempelajari corak dan struktur bahasa, lalu membolehkannya menjana teks yang betul dari segi tatabahasa dan sesuai mengikut konteks. Proses latihan melibatkan:

- Pengumpulan Data: Mengumpulkan set data teks yang besar daripada pelbagai sumber.
- Prapemprosesan: Membersihkan dan menyusun data supaya sesuai untuk latihan.
- Latihan: Menggunakan algoritma pembelajaran mesin untuk mengajar model memahami dan menjana teks.
- Penalaan Halus: Melaraskan model untuk meningkatkan prestasinya bagi tugas tertentu.

Pembangunan SLM selaras dengan keperluan yang semakin meningkat terhadap model yang boleh digunakan dalam persekitaran dengan sumber terhad, seperti peranti mudah alih atau platform pengkomputeran pinggir, yang mungkin tidak praktikal untuk menggunakan LLM berskala penuh kerana keperluan sumbernya yang tinggi. Dengan menumpukan pada kecekapan, SLM mengimbangi prestasi dengan kebolehcapaian, sekali gus membolehkan penggunaannya yang lebih meluas dalam pelbagai bidang.

![slm](../../../translated_images/ms/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Objektif Pembelajaran

Dalam pelajaran ini, kami berharap dapat memperkenalkan pengetahuan tentang SLM dan menggabungkannya dengan Microsoft Phi-3 untuk mempelajari pelbagai senario teks, penglihatan dan MoE.

Pada akhir pelajaran ini, anda seharusnya dapat menjawab soalan berikut:

- Apakah itu SLM?
- Apakah perbezaan antara SLM dengan LLM?
- Apakah Microsoft Phi-3/Keluarga 3.5?
- Bagaimanakah cara menjalankan inferens dengan Microsoft Phi-3/Keluarga 3.5?

Bersedia? Mari kita mulakan. Perbandingan Phi-3/3.5 di bawah kekal sebagai objektif pembelajaran pelajaran ini.
Objektif pembelajaran. Diagnostik teks [Foundry Local](#foundry-local-text-diagnostic)
menyemak model Phi lain yang dicache secara berasingan; ia tidak melengkapkan latihan penglihatan atau
campuran pakar.

## Perbezaan antara Model Bahasa Besar (LLM) dengan Model Bahasa Kecil (SLM)

LLM dan SLM kedua-duanya berasaskan prinsip asas pembelajaran mesin kebarangkalian, dengan pendekatan yang serupa dalam reka bentuk seni bina, metodologi latihan, proses penjanaan data dan teknik penilaian model. Namun begitu, beberapa faktor utama membezakan kedua-dua jenis model ini.

## Aplikasi Model Bahasa Kecil

SLM mempunyai pelbagai aplikasi, termasuk:

- Chatbot: Menyediakan sokongan pelanggan dan berinteraksi dengan pengguna secara perbualan.
- Penciptaan Kandungan: Membantu penulis menjana idea atau malah merangka keseluruhan artikel.
- Pendidikan: Membantu pelajar dengan tugasan penulisan atau pembelajaran bahasa baharu.
- Kebolehcapaian: Mencipta alat untuk individu kurang upaya, seperti sistem teks kepada pertuturan.

**Saiz**
  
Perbezaan utama antara LLM dengan SLM ialah skala model. LLM seperti ChatGPT (GPT-4)boleh mempunyai anggaran 1.76 trilion parameter, manakala SLM sumber terbuka seperti Mistral 7B direka dengan parameter yang jauh lebih sedikit—kira-kira 7 bilion. Jurang ini terutamanya disebabkan oleh perbezaan seni bina model dan proses latihan. Contohnya, ChatGPT menggunakan mekanisme perhatian kendiri dalam rangka kerja pengekod-penyahkod, manakala Mistral 7B menggunakan perhatian tetingkap gelongsor, yang membolehkan latihan lebih cekap dalam model penyahkod sahaja. Perbezaan seni bina ini memberi kesan besar terhadap kerumitan dan prestasi model tersebut.

**Pemahaman**

SLM biasanya dioptimumkan untuk prestasi dalam domain tertentu, menjadikannya sangat khusus tetapi berpotensi terhad dalam keupayaannya memberikan pemahaman konteks yang luas merentas pelbagai bidang pengetahuan. Sebaliknya, LLM bertujuan meniru kecerdasan seperti manusia pada tahap yang lebih menyeluruh. Dilatih menggunakan set data yang besar dan pelbagai, LLM direka untuk berprestasi baik merentas pelbagai domain, dengan menawarkan kepelbagaian dan kebolehsuaian yang lebih tinggi. Oleh itu, LLM lebih sesuai untuk julat tugas hiliran yang lebih luas, seperti pemprosesan bahasa semula jadi dan pengaturcaraan.

**Pengkomputeran**

Latihan dan penggunaan LLM memerlukan sumber yang banyak, dan sering memerlukan infrastruktur pengkomputeran yang besar, termasuk kelompok GPU berskala besar. Contohnya, melatih model seperti ChatGPT dari awal mungkin memerlukan ribuan GPU untuk tempoh yang panjang. Sebaliknya, SLM dengan bilangan parameter yang lebih kecil lebih mudah dicapai dari segi sumber pengkomputeran. Model seperti Mistral 7B boleh dilatih dan dijalankan pada mesin tempatan yang dilengkapi keupayaan GPU sederhana, walaupun latihan masih memerlukan beberapa jam menggunakan berbilang GPU.

**Bias**

Bias ialah isu yang diketahui dalam LLM, terutamanya disebabkan oleh sifat data latihan. Model ini sering bergantung pada data mentah yang tersedia secara terbuka di internet, yang mungkin kurang mewakili atau menyalahtampilkan kumpulan tertentu, memperkenalkan pelabelan yang salah, atau mencerminkan bias linguistik yang dipengaruhi oleh dialek, perbezaan geografi dan peraturan tatabahasa. Selain itu, kerumitan seni bina LLM boleh memburukkan bias secara tidak sengaja, dan perkara ini mungkin tidak disedari tanpa penalaan halus yang teliti. Sebaliknya, SLM yang dilatih menggunakan set data khusus domain yang lebih terhad secara semula jadi kurang terdedah kepada bias sedemikian, walaupun tidak terkecuali daripadanya.

**Inferens**

Saiz SLM yang lebih kecil memberikan kelebihan besar dari segi kelajuan inferens, membolehkannya menjana output dengan cekap pada perkakasan tempatan tanpa memerlukan pemprosesan selari yang meluas. Sebaliknya, LLM sering memerlukan sumber pengkomputeran selari yang besar untuk mencapai masa inferens yang memuaskan kerana saiz dan kerumitannya. Kehadiran ramai pengguna serentak turut memperlahankan masa respons LLM, terutamanya apabila digunakan secara berskala besar.

Ringkasnya, walaupun LLM dan SLM sama-sama berasaskan pembelajaran mesin, kedua-duanya berbeza dengan ketara dari segi saiz model, keperluan sumber, pemahaman konteks, kerentanan terhadap bias dan kelajuan inferens. Perbezaan ini mencerminkan kesesuaian masing-masing untuk kegunaan yang berbeza: LLM lebih serba boleh tetapi memerlukan banyak sumber, manakala SLM menawarkan kecekapan yang lebih khusus domain dengan keperluan pengkomputeran yang lebih rendah.

***Nota: Dalam pelajaran ini, kami akan memperkenalkan SLM menggunakan Microsoft Phi-3 / 3.5 sebagai contoh.***

## Pengenalan kepada Phi-3 / Keluarga Phi-3.5

Phi-3 / Keluarga 3.5 menyasarkan terutamanya senario aplikasi teks, penglihatan dan Ejen (MoE) :

### Phi-3 / 3.5 Instruct

Terutamanya untuk penjanaan teks, pelengkapan perbualan dan pengekstrakan maklumat kandungan, dan sebagainya.

**Phi-3-mini**

Model bahasa 3.8B ini ditawarkan di Microsoft Foundry dan diedarkan melalui Hugging Face dan Ollama. Tawaran yang dihoskan oleh Microsoft kini telah dihentikan; ketersediaan pemberat yang boleh dimuat turun dan masa jalan tempatan perlu disemak secara berasingan. Model Phi-3 mengatasi model bahasa bersaiz sama dan lebih besar dengan ketara dalam penanda aras utama (lihat angka penanda aras di bawah; angka lebih tinggi adalah lebih baik). Phi-3-mini mengatasi model yang saiznya dua kali ganda, manakala Phi-3-small dan Phi-3-medium mengatasi model yang lebih besar, termasuk GPT-3.5.

**Phi-3-small & medium**

Dengan hanya 7B parameter, Phi-3-small mengatasi GPT-3.5T dalam pelbagai penanda aras bahasa, penaakulan, pengekodan dan matematik.

Phi-3-medium dengan 14B parameter meneruskan trend ini dan mengatasi Gemini 1.0 Pro.

**Phi-3.5-mini**

Kita boleh menganggapnya sebagai peningkatan kepada Phi-3-mini. Walaupun bilangannya kekal sama, model ini meningkatkan keupayaan untuk menyokong berbilang bahasa (menyokong lebih daripada 20 bahasa: Arab, Cina, Czech, Denmark, Belanda, Inggeris, Finland, Perancis, Jerman, Ibrani, Hungary, Itali, Jepun, Korea, Norway, Poland, Portugis, Rusia, Sepanyol, Sweden, Thai, Turki, Ukraine) ​​serta menambah sokongan yang lebih baik untuk konteks panjang.

Phi-3.5-mini dengan 3.8B parameter mengatasi model bahasa yang sama saiz dan setanding dengan model yang saiznya dua kali ganda.

### Phi-3 / 3.5 Vision

Kita boleh menganggap model Instruct Phi-3/3.5 sebagai keupayaan Phi untuk memahami, manakala Vision memberikan Phi mata untuk memahami dunia.


**Phi-3-Vision**

Phi-3-vision, dengan hanya 4.2B parameter, meneruskan trend ini dan mengatasi model yang lebih besar seperti Claude-3 Haiku dan Gemini 1.0 Pro V dalam tugas penaakulan visual umum, OCR serta pemahaman jadual dan rajah.


**Phi-3.5-Vision**

Phi-3.5-Vision juga merupakan peningkatan kepada Phi-3-Vision dengan sokongan tambahan untuk berbilang imej. Anggaplah ia sebagai peningkatan keupayaan penglihatan: model ini bukan sahaja boleh melihat gambar, malah video.

Phi-3.5-vision mengatasi model yang lebih besar seperti Claude-3.5 Sonnet dan Gemini 1.5 Flash dalam tugas OCR, pemahaman jadual dan carta, serta setanding dalam tugas penaakulan pengetahuan visual umum. Menyokong input berbilang bingkai, iaitu penaakulan terhadap berbilang imej input


### Phi-3.5-MoE

***Campuran Pakar(MoE)*** membolehkan model dipraplatih dengan pengiraan yang jauh lebih sedikit, yang bermaksud anda boleh meningkatkan skala model atau saiz set data dengan ketara menggunakan belanjawan pengiraan yang sama seperti model padat. Secara khusus, model MoE sepatutnya mencapai kualiti yang sama seperti model padat setara dengan lebih pantas semasa pralatihan.

Phi-3.5-MoE terdiri daripada modul pakar 16x3.8B. Dengan hanya 6.6B parameter aktif, Phi-3.5-MoE mencapai tahap penaakulan, pemahaman bahasa dan matematik yang setanding dengan model yang jauh lebih besar

Kita boleh menggunakan model Keluarga Phi-3/3.5 berdasarkan senario yang berbeza. Tidak seperti LLM, anda boleh menggunakan Phi-3/3.5-mini atau Phi-3/3.5-Vision pada peranti pinggir.


## Cara menggunakan model Keluarga Phi-3/3.5

Kami berharap dapat menggunakan Phi-3/3.5 dalam pelbagai senario. Seterusnya, kita akan menggunakan Phi-3/3.5 berdasarkan senario yang berbeza.

![phi3](../../../translated_images/ms/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferens melalui API Awan

**Model Microsoft Foundry**

> **Nota:** GitHub Models telah dihentikan pada penghujung Julai 2026. [Model Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ialah pengganti langsungnya.

> **Halangan kitar hayat (disemak pada 11 Disember 2026):** Tawaran Phi-3/3.5 yang dihoskan telah dihentikan daripada Microsoft Foundry. Tawaran Phi-4 yang dihoskan akan dihentikan pada **17 Januari 2027**, maka tawaran itu tidak memenuhi tarikh akhir semakan kursus pada **11 Jun 2027** . Jangan sediakan tawaran tersebut sebagai pengganti untuk enam bulan. Lihat [semakan kitar hayat penyedia](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Perbandingan di bawah menunjukkan senario pengajaran asal, bukannya saranan penggunaan
semasa. Pemberat yang boleh dimuat turun, masa jalan tempatan dan pengehosan pihak ketiga
mempunyai lesen dan dasar sokongan yang berasingan; tiada satu pun yang disahkan oleh
tarikh penamatan tawaran yang dihoskan oleh Microsoft.

- Demo: Perbandingan kesan Phi-3-mini dan Phi-3.5-mini dalam senario bahasa Cina

![phi3](../../../translated_images/ms/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/ms/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Latihan awan untuk teks, penglihatan dan MoE kekal terhalang sehingga laluan pengehosan Phi yang disokong
disahkan untuk tempoh pembelajaran yang diperlukan. Model teks sahaja
tidak boleh menggantikan model penglihatan, dan inferens model padat tidak menunjukkan
MoE. Buku masakan [Phi](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
menyediakan latar belakang pelaksanaan, tetapi contohnya juga memerlukan semakan kitar hayat
dan keupayaan di atas.


**NVIDIA NIM**

Selain katalog Model Microsoft Foundry berasaskan awan, anda juga boleh menggunakan [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) untuk melengkapkan panggilan berkaitan. Anda boleh melawati NVIDIA NIM untuk membuat panggilan API bagi Keluarga Phi-3/3.5. NVIDIA NIM (Perkhidmatan Mikro Inferens NVIDIA) ialah set perkhidmatan mikro inferens dipercepat yang direka untuk membantu pembangun menggunakan model AI dengan cekap merentas pelbagai persekitaran, termasuk awan, pusat data dan stesen kerja.

Berikut ialah beberapa ciri utama NVIDIA NIM:

- **Kemudahan Pelaksanaan:** NIM membolehkan model AI dilaksanakan dengan satu arahan, sekali gus memudahkan penyepaduannya ke dalam aliran kerja sedia ada.
- **Prestasi Dioptimumkan:** NIM memanfaatkan enjin inferens yang telah dioptimumkan oleh NVIDIA, seperti TensorRT dan TensorRT-LLM, untuk memastikan kependaman rendah dan daya pemprosesan tinggi.
- **Kebolehskalaan:** NIM menyokong penskalaan automatik pada Kubernetes, membolehkannya mengendalikan beban kerja yang berubah-ubah dengan berkesan.
- **Keselamatan dan Kawalan:** Organisasi boleh mengekalkan kawalan terhadap data dan aplikasi mereka dengan mengehos sendiri perkhidmatan mikro NIM pada infrastruktur terurus milik mereka.
- **API Standard:** NIM menyediakan API standard industri, memudahkan pembinaan dan penyepaduan aplikasi AI seperti chatbot, pembantu AI dan banyak lagi.

NIM ialah sebahagian daripada NVIDIA AI Enterprise, yang bertujuan memudahkan pelaksanaan dan pengoperasian model AI serta memastikan model tersebut berjalan dengan cekap pada GPU NVIDIA.

- Demo: Menggunakan NVIDIA NIM untuk memanggil Phi-3.5-Vision-API  [[Klik pautan ini](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Menjalankan Phi-3/3.5 Secara Setempat
Inferens berkaitan Phi-3, atau mana-mana model bahasa seperti GPT-3, merujuk kepada proses menjana respons atau ramalan berdasarkan input yang diterimanya. Apabila anda memberikan gesaan atau soalan kepada Phi-3, model itu menggunakan rangkaian neural terlatihnya untuk membuat inferens tentang respons yang paling berkemungkinan dan relevan dengan menganalisis corak dan hubungan dalam data latihannya.

**Hugging Face Transformer**
Hugging Face Transformers ialah pustaka berkuasa yang direka untuk pemprosesan bahasa semula jadi (NLP) serta tugas pembelajaran mesin yang lain. Berikut ialah beberapa perkara utama mengenainya:

1. **Model Terlatih**: Pustaka ini menyediakan beribu-ribu model terlatih yang boleh digunakan untuk pelbagai tugas seperti pengelasan teks, pengecaman entiti bernama, menjawab soalan, peringkasan, penterjemahan dan penjanaan teks.

2. **Saling Kendali Rangka Kerja**: Pustaka ini menyokong berbilang rangka kerja pembelajaran mendalam, termasuk PyTorch, TensorFlow dan JAX. Ini membolehkan anda melatih model dalam satu rangka kerja dan menggunakannya dalam rangka kerja yang lain.

3. **Keupayaan Multimodal**: Selain NLP, Hugging Face Transformers turut menyokong tugas dalam penglihatan komputer (contohnya, pengelasan imej, pengesanan objek) dan pemprosesan audio (contohnya, pengecaman pertuturan, pengelasan audio).

4. **Mudah Digunakan**: Pustaka ini menawarkan API dan alatan untuk memuat turun dan memperhalus model dengan mudah, menjadikannya mudah digunakan oleh pemula mahupun pakar.

5. **Komuniti dan Sumber**: Hugging Face mempunyai komuniti yang aktif serta dokumentasi, tutorial dan panduan yang menyeluruh untuk membantu pengguna bermula dan memanfaatkan sepenuhnya pustaka ini.
[dokumentasi rasmi](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) atau [repositori GitHub mereka](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Ini kaedah yang paling lazim digunakan, tetapi ia juga memerlukan pecutan GPU. Lagipun, senario seperti Vision dan MoE memerlukan banyak pengiraan, yang akan menjadi sangat perlahan pada CPU jika tidak dikuantisasikan.


- Demo: Menggunakan Transformer untuk memanggil Phi-3.5-Instruct [Klik pautan ini](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Menggunakan Transformer untuk memanggil Phi-3.5-Vision [Klik pautan ini](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Menggunakan Transformer untuk memanggil Phi-3.5-MoE [Klik pautan ini](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ialah platform yang direka untuk memudahkan penggunaan model bahasa besar (LLM) secara setempat pada mesin anda. Platform ini menyokong pelbagai model seperti Llama 3.1, Phi 3, Mistral dan Gemma 2, antara lain. Platform ini memudahkan proses dengan menggabungkan pemberat model, konfigurasi dan data ke dalam satu pakej, sekali gus memudahkan pengguna menyesuaikan dan mencipta model mereka sendiri. Ollama tersedia untuk macOS, Linux dan Windows. Ini alat yang hebat jika anda ingin mencuba atau melaksanakan LLM tanpa bergantung pada perkhidmatan awan. Ollama ialah cara yang paling mudah; anda hanya perlu melaksanakan arahan berikut.


```bash

ollama run phi3.5

```

### Diagnostik teks Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) menjalankan
inferens pada perkakasan anda sendiri tanpa langganan awan atau kunci API model.
Pemasangan awal, muat turun model dan muat turun pembekal pelaksanaan memerlukan
sambungan rangkaian dan ruang cakera yang mencukupi. Sesuatu **pembekal pelaksanaan** ialah
komponen masa jalan yang menjalankan model pada CPU, GPU atau NPU.

Diagnostik pilihan ini diuji dengan CLI **0.14.0** dan CPU yang dicache
varian **`Phi-4-mini-instruct-generic-cpu:5`**. Permintaan CLI dan OpenAI SDK kedua-duanya
memulangkan teks. CLI [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
dan [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
ialah pratonton: dokumentasinya membenarkan perubahan yang memutuskan keserasian tanpa notis.
**Tempoh sokongan enam bulan belum disahkan.** Anggap ini sebagai diagnostik teks semasa
bukan sebagai penyelesaian pelajaran ini atau pengganti makmal awan.

Pasang masa jalan menggunakan [panduan persediaan Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Jalankan arahan berikut pada mesin natif anda, bukan di dalam Codespaces atau bekas
pembangunan. Dalam CLI 0.14.0, periksa pelayan sedia ada dan model yang dipilih:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Jika tiada pelayan yang sedang berjalan, mulakannya dengan `foundry server start`. Jika model yang dipilih
belum dicache, semak dahulu lesennya, saiz muat turun dan perkakasan yang disokong.
Muat turun ialah operasi berasingan yang perlu dilakukan secara jelas:

```shell
foundry model download phi-4-mini
```

Setelah model dicache, cuba satu permintaan ringkas. Ini menguji penjanaan, bukan
ketepatan model atau tempoh sokongannya:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Seterusnya, gunakan persekitaran Python kursus dengan pakej `openai` dipasang.
Dari punca repositori, jalankan [diagnostik Python](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Skrip ini membaca alamat gelung balik semasa pelayan dan ID model sebenar
yang dipilih oleh CLI. Skrip ini tidak memuat turun model, memulakan pelayan atau menggunakan
kelayakan awan. Port boleh berubah antara larian, jadi jangan salin alamat lama.
Jika model yang dipilih belum dicache atau pelayan belum sedia, proses akan dihentikan dengan
penjelasan.

Foundry Local menggunakan `/v1/chat/completions` di sini, bukan laluan awan
`/openai/v1/responses` laluan. Kunci pemegang tempat hanya diperlukan oleh antara muka klien OpenAI; ia bukan rahsia Azure.
Penggantian titik akhir semata-mata tidak
dapat memindahkan sejarah Responses, embeddings, imej, ejen terhos atau latihan terlaras kursus
ini. Tiada latihan penglihatan setempat, MoE atau pelaksanaan alat yang
disahkan dalam diagnostik ini.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) ialah pemecut pembelajaran mesin merentas platform untuk inferens dan latihan. ONNX Runtime for Generative AI (GENAI) ialah alat berkuasa yang membantu anda menjalankan model AI generatif dengan cekap merentas pelbagai platform. 

## Apakah itu ONNX Runtime?
ONNX Runtime ialah projek sumber terbuka yang membolehkan inferens model pembelajaran mesin berprestasi tinggi. Ia menyokong model dalam format Open Neural Network Exchange (ONNX) format, iaitu piawaian untuk mewakili model pembelajaran mesin. Inferens ONNX Runtime boleh mempercepat pengalaman pelanggan dan mengurangkan kos, serta menyokong model daripada rangka kerja pembelajaran mendalam seperti PyTorch dan TensorFlow/Keras serta pustaka pembelajaran mesin klasik seperti scikit-learn, LightGBM, XGBoost dan sebagainya. ONNX Runtime serasi dengan pelbagai perkakasan, pemacu dan sistem pengendalian, serta memberikan prestasi optimum dengan memanfaatkan pemecut perkakasan apabila sesuai, selain pengoptimuman dan transformasi graf.

## Apakah itu AI Generatif?
AI generatif merujuk kepada sistem AI yang boleh menjana kandungan baharu, seperti teks, imej atau muzik, berdasarkan data yang digunakan untuk melatihnya. Contohnya termasuk model bahasa seperti GPT-3 dan model penjanaan imej seperti Stable Diffusion. Pustaka ONNX Runtime for GenAI menyediakan gelung AI generatif untuk model ONNX, termasuk inferens dengan ONNX Runtime, pemprosesan logits, carian dan pensampelan, serta pengurusan cache KV.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI memperluas keupayaan ONNX Runtime untuk menyokong model AI generatif. Berikut ialah beberapa ciri utama:

- **Sokongan Platform yang Luas:** Ia berfungsi pada pelbagai platform, termasuk Windows, Linux, macOS, Android dan iOS.
- **Sokongan Model:** Ia menyokong banyak model AI generatif popular, seperti LLaMA, GPT-Neo, BLOOM dan banyak lagi.
- **Pengoptimuman Prestasi:** Ia merangkumi pengoptimuman untuk pelbagai pemecut perkakasan seperti GPU NVIDIA, GPU AMD dan banyak lagi2.
- **Mudah Digunakan:** Ia menyediakan API untuk memudahkan penyepaduan ke dalam aplikasi, membolehkan anda menjana teks, imej dan kandungan lain dengan kod yang minimum
- Pengguna boleh memanggil fungsi generate aras tinggi() atau menjalankan setiap lelaran model dalam gelung, menjana satu token pada satu masa dan, secara pilihan, mengemas kini parameter penjanaan dalam gelung tersebut.
- ONNX Runtime turut menyokong carian tamak/carian beam dan pensampelan TopP serta TopK untuk menjana jujukan token, di samping pemprosesan logits terbina dalam seperti penalti pengulangan. Anda juga boleh menambah pemarkahan tersuai dengan mudah.

## Bermula
Untuk bermula dengan ONNX Runtime for GENAI, anda boleh mengikuti langkah berikut:

### Pasang ONNX Runtime:
```Python
pip install onnxruntime
```
### Pasang Sambungan AI Generatif:
```Python
pip install onnxruntime-genai
```

### Jalankan Model: Berikut ialah contoh ringkas dalam Python:
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### Demo: Menggunakan ONNX Runtime GenAI untuk memanggil Phi-3.5-Vision


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Lain-lain**

Selain kaedah rujukan ONNX Runtime, Ollama dan Foundry Local, kita juga boleh melengkapkan rujukan model terkuantiti berdasarkan kaedah rujukan model yang disediakan oleh pengeluar yang berbeza. Contohnya, rangka kerja Apple MLX dengan Apple Metal, Qualcomm QNN dengan NPU, Intel OpenVINO dengan CPU/GPU dan sebagainya. Anda juga boleh mendapatkan lebih banyak kandungan daripada [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Lagi

Kita telah mempelajari asas-asas Phi-3/Keluarga 3.5, tetapi untuk mempelajari lebih lanjut tentang SLM, kita memerlukan lebih banyak pengetahuan. Anda boleh mendapatkan jawapannya dalam Phi-3 Cookbook. Jika anda ingin mengetahui lebih lanjut, sila lawati [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->