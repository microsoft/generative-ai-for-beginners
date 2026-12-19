[![Model Sumber Terbuka](../../../translated_images/ms/18-lesson-banner.f30176815b1a5074.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/6UAwhL9Q-TQ?si=5jJd8yeQsCfJ97em)

# Penalaan Halus LLM Anda

Penggunaan model bahasa besar untuk membina aplikasi AI generatif membawa cabaran baharu. Isu utamanya ialah memastikan kualiti respons (ketepatan dan kerelevanan) dalam kandungan yang dijana oleh model untuk permintaan pengguna tertentu. Dalam pelajaran terdahulu, kita membincangkan teknik seperti kejuruteraan gesaan dan penjanaan diperkaya dapatan yang cuba menyelesaikan masalah ini dengan _mengubah suai input gesaan_ kepada model sedia ada.

Dalam pelajaran hari ini, kita membincangkan teknik ketiga, iaitu **penalaan halus**, yang cuba menangani cabaran ini dengan _melatih semula model itu sendiri_ menggunakan data tambahan. Mari kita teliti butirannya.

## Objektif Pembelajaran

Pelajaran ini memperkenalkan konsep penalaan halus untuk model bahasa pralatih, meneroka manfaat dan cabaran pendekatan ini, serta memberikan panduan tentang masa dan cara menggunakan penalaan halus untuk meningkatkan prestasi model AI generatif anda.

Pada akhir pelajaran ini, anda sepatutnya dapat menjawab soalan berikut:

- Apakah penalaan halus untuk model bahasa?
- Bilakah dan mengapakah penalaan halus berguna?
- Bagaimanakah saya boleh menala halus model pralatih?
- Apakah batasan penalaan halus?

Bersedia? Mari kita mulakan.

## Panduan Bergambar

Ingin mendapatkan gambaran menyeluruh tentang perkara yang akan kita pelajari sebelum kita mendalaminya? Lihat panduan bergambar ini yang menerangkan perjalanan pembelajaran dalam pelajaran ini - daripada mempelajari konsep teras dan sebab penalaan halus diperlukan, hinggalah memahami proses dan amalan terbaik untuk melaksanakan tugas penalaan halus. Topik ini menarik untuk diterokai, jadi jangan lupa melihat halaman [Sumber](./RESOURCES.md?WT.mc_id=academic-105485-koreyst) untuk pautan tambahan yang menyokong perjalanan pembelajaran kendiri anda!

![Panduan Bergambar untuk Penalaan Halus Model Bahasa](../../../translated_images/ms/18-fine-tuning-sketchnote.11b21f9ec8a70346.webp?WT.mc_id=academic-105485-koreyst)

## Apakah penalaan halus untuk model bahasa?

Mengikut definisi, model bahasa besar telah _dipralatih_ menggunakan sejumlah besar teks daripada pelbagai sumber termasuk internet. Seperti yang telah kita pelajari dalam pelajaran terdahulu, kita memerlukan teknik seperti _kejuruteraan gesaan_ dan _penjanaan diperkaya dapatan_ untuk meningkatkan kualiti respons model terhadap soalan pengguna ("gesaan").

Teknik kejuruteraan gesaan yang popular melibatkan pemberian panduan tambahan kepada model tentang respons yang diharapkan, sama ada dengan memberikan _arahan_ (panduan yang jelas) atau _memberikan beberapa contoh_ (panduan tersirat). Ini dikenali sebagai _pembelajaran beberapa contoh_ tetapi teknik ini mempunyai dua batasan:

- Had token model boleh mengehadkan bilangan contoh yang boleh anda berikan, sekali gus mengurangkan keberkesanannya.
- Kos token model boleh menjadikan pemberian contoh dalam setiap gesaan mahal dan mengehadkan fleksibiliti.

Penalaan halus ialah amalan lazim dalam sistem pembelajaran mesin: kita mengambil model pralatih dan melatihnya semula dengan data baharu untuk meningkatkan prestasinya bagi tugas tertentu. Dalam konteks model bahasa, kita boleh menala halus model pralatih _dengan set contoh terpilih untuk tugas atau domain aplikasi tertentu_ untuk mencipta **model tersuai** yang mungkin lebih tepat dan relevan untuk tugas atau domain khusus itu. Manfaat sampingan penalaan halus ialah ia juga boleh mengurangkan bilangan contoh yang diperlukan untuk pembelajaran beberapa contoh - sekali gus mengurangkan penggunaan token dan kos berkaitan.

## Bilakah dan mengapakah kita patut menala halus model?

Dalam _konteks_ ini, apabila kita bercakap tentang penalaan halus, yang dimaksudkan ialah penalaan halus **terselia** yang melibatkan latihan semula dengan **menambahkan data baharu** yang bukan sebahagian daripada set data latihan asal. Ini berbeza daripada pendekatan penalaan halus tanpa seliaan, yang melatih semula model menggunakan data asal tetapi dengan hiperparameter yang berbeza.

Perkara utama yang perlu diingat ialah penalaan halus merupakan teknik lanjutan yang memerlukan tahap kepakaran tertentu untuk mendapatkan hasil yang diingini. Jika dilakukan dengan tidak betul, teknik ini mungkin tidak memberikan peningkatan yang dijangkakan malah boleh merendahkan prestasi model untuk domain sasaran anda.

Jadi, sebelum anda mempelajari "cara" menala halus model bahasa, anda perlu tahu "mengapa" anda patut memilih pendekatan ini dan "bila" proses penalaan halus patut dimulakan. Mulakan dengan bertanya soalan berikut kepada diri sendiri:

- **Kes penggunaan**: Apakah _kes penggunaan_ anda untuk penalaan halus? Aspek manakah pada model pralatih semasa yang ingin anda tingkatkan?
- **Alternatif**: Adakah anda telah mencuba _teknik lain_ untuk mencapai hasil yang diingini? Gunakannya untuk menyediakan garis dasar perbandingan.
  - Kejuruteraan gesaan: Cuba teknik seperti gesaan beberapa contoh dengan contoh respons gesaan yang relevan. Nilai kualiti respons.
  - Penjanaan Diperkaya Dapatan: Cuba memperkaya gesaan dengan hasil pertanyaan yang diperoleh melalui carian data anda. Nilai kualiti respons.
- **Kos**: Adakah anda telah mengenal pasti kos penalaan halus?
  - Kebolehtalaan - adakah model pralatih tersedia untuk penalaan halus?
  - Usaha - untuk menyediakan data latihan, menilai dan memperhalus model.
  - Pengkomputeran - untuk menjalankan tugas penalaan halus dan menggunakan model yang ditala halus
  - Data - akses kepada contoh berkualiti yang mencukupi untuk memberikan kesan melalui penalaan halus
- **Manfaat**: Adakah anda telah mengesahkan manfaat penalaan halus?
  - Kualiti - adakah model yang ditala halus mengatasi garis dasar?
  - Kos - adakah penggunaan token berkurang apabila gesaan dipermudah?
  - Kebolehlanjutan - bolehkah model asas digunakan semula untuk domain baharu?

Dengan menjawab soalan-soalan ini, anda sepatutnya dapat menentukan sama ada penalaan halus ialah pendekatan yang sesuai untuk kes penggunaan anda. Sebaik-baiknya, pendekatan ini hanya wajar jika manfaatnya melebihi kos. Setelah membuat keputusan untuk meneruskannya, tiba masanya untuk memikirkan _bagaimana_ anda boleh menala halus model pralatih tersebut.

Ingin mengetahui lebih lanjut tentang proses membuat keputusan? Tonton [Perlukah Menala Halus atau Tidak](https://www.youtube.com/watch?v=0Jo-z-MFxJs)

## Bagaimanakah kita boleh menala halus model pralatih?

Untuk menala halus model pralatih, anda perlu mempunyai:

- model pralatih untuk ditala halus
- set data untuk penalaan halus
- persekitaran latihan untuk menjalankan tugas penalaan halus
- persekitaran pengehosan untuk menggunakan model yang ditala halus

## Penalaan Halus pada Microsoft Foundry

[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ialah tempat anda menala halus, menggunakan dan mengurus model tersuai di Azure hari ini (platform ini menghimpunkan fungsi yang sebelum ini terdapat dalam Azure OpenAI Studio dan Azure AI Studio). Sebelum memulakan tugas, anda perlu memahami pilihan yang disediakan oleh Foundry serta amalan terbaik yang disyorkan oleh platform ini. Di sebalik tabir, Foundry menggunakan **LoRA (penyesuaian berpangkat rendah)** untuk menala halus model dengan cekap, menjadikan latihan lebih pantas dan berpatutan berbanding latihan semula setiap pemberat.

### Langkah 1: Pilih teknik latihan

Foundry menyokong tiga teknik penalaan halus. **Mulakan dengan SFT** - teknik ini meliputi julat senario yang paling luas.

| Teknik | Fungsinya | Masa untuk menggunakannya |
| --- | --- | --- |
| **Penalaan Halus Terselia (SFT)** | Melatih model menggunakan pasangan contoh input/output supaya model belajar menghasilkan respons yang anda inginkan. | Pilihan lalai untuk kebanyakan tugas: pengkhususan domain, prestasi tugas, gaya dan nada, pematuhan arahan serta penyesuaian bahasa. |
| **Pengoptimuman Keutamaan Langsung (DPO)** | Belajar daripada pasangan respons yang _diutamakan berbanding yang tidak diutamakan_ untuk menyelaraskan output dengan keutamaan manusia. | Meningkatkan kualiti respons, keselamatan dan penjajaran apabila anda mempunyai maklum balas perbandingan. |
| **Penalaan Halus Pengukuhan (RFT)** | Menggunakan isyarat ganjaran daripada _penilai_ untuk mengoptimumkan tingkah laku yang kompleks melalui pembelajaran pengukuhan. | Domain objektif yang memerlukan penaakulan intensif (matematik, kimia, fizik) dengan jawapan betul dan/salah yang jelas. Memerlukan kepakaran ML yang lebih tinggi. |

### Langkah 2: Pilih peringkat latihan

Foundry membolehkan anda memilih cara dan tempat latihan dijalankan:

- **Standard** - latihan dijalankan di rantau sumber anda dan menjamin penyetempatan data. Gunakannya apabila data mesti kekal di rantau tertentu.
- **Global** - lebih murah dan lebih pantas untuk mendapat giliran dengan menggunakan kapasiti di luar rantau anda (data dan pemberat disalin ke rantau latihan). Pilihan lalai yang baik apabila penyetempatan data bukan keperluan.
- **Developer** - kos paling rendah, menggunakan kapasiti terbiar tanpa jaminan/SLA (tugas boleh dihentikan sementara dan disambung semula). Sesuai untuk percubaan.

### Langkah 3: Pilih model asas

> **Sekatan kitar hayat (disemak pada 11 Disember 2026):** Latihan `gpt-4.1-mini` SFT tidak diperakui sehingga **11 Jun 2027**. Azure menetapkan tarikh persaraan latihan (tidak lebih awal daripada **14 April 2027** untuk pelanggan sedia ada) secara berasingan daripada persaraan penggunaan model yang ditala halus (**14 Oktober 2027**). Khidmat penalaan halus layan diri OpenAI secara langsung ditamatkan pada **15 Disember 2026**. Kekalkan objektif pembelajaran SFT: model yang menyokong inferens atau penalaan halus pengukuhan tidak semestinya pengganti SFT secara automatik. Semak [semakan kitar hayat penyedia](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) sebelum memulakan tugas.

Jadual sokongan latihan [semasa](https://learn.microsoft.com/azure/foundry/fine-tuning/overview?WT.mc_id=academic-105485-koreyst#supported-models) menyenaraikan sokongan SFT, DPO dan RFT mengikut model. Sokongan untuk latihan berbeza daripada sokongan untuk menyediakan hasilnya: tarikh persaraan model inferens bukan jaminan sokongan latihan.

Model OpenAI `gpt-oss-20b` ialah laluan migrasi SFT yang berpotensi, bukan pengganti yang telah disahkan. Foundry mendokumenkan Latihan Terurus dengan zon Data atau latihan Global serta **penggunaan tanpa pelayan Global Standard sahaja**; anda tidak perlu menyediakan GPU latihan. Walau bagaimanapun, jadual persaraan yang disemak tidak mengesahkan tempoh sokongan latihan dan penyediaan model terlatih ini sehingga **11 Jun 2027**. Tarikh tawaran `gpt-oss-120b` inferens tidak terpakai kepada `gpt-oss-20b`.

Sebelum memigrasikan buku nota, penyelenggara perlu mengesahkan tempoh kitar hayat tersebut, sumber dan rantau latihan yang layak, akses kepada model yang dipilih serta belanjawan untuk latihan dan penyediaan. Panduan [Python SFT](https://learn.microsoft.com/azure/foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) mendokumenkan API muat naik dan tugas v1 Azure. Migrasi juga memerlukan langkah penggunaan yang jelas sebelum inferens; ID model terlaras OpenAI secara langsung bukan nama penggunaan Azure. Kekalkan latihan sedia ada sebagai disekat sehingga semakan ini selesai, bukannya menukar SFT kepada RFT secara senyap.

> Foundry menawarkan dua mod: **tanpa pelayan** (harga berasaskan penggunaan, tiada kuota GPU untuk diurus, OpenAI dan model terpilih) dan **pengkomputeran terurus** (VM milik anda sendiri melalui Azure Machine Learning untuk julat model yang paling luas). Kebanyakan pengguna patut bermula dengan pilihan tanpa pelayan.

### Amalan terbaik Foundry

- **Tetapkan garis dasar dahulu.** Ukur model asas menggunakan kejuruteraan gesaan dan RAG _sebelum_ anda menala halus, supaya peningkatan dapat dibuktikan.
- **Mulakan dengan kecil, kemudian tingkatkan skala.** Mulakan dengan 50-100 contoh berkualiti tinggi untuk mengesahkan pendekatan, kemudian tingkatkan kepada 500+ untuk kegunaan produksi. Kualiti lebih penting daripada kuantiti - singkirkan contoh berkualiti rendah.
- **Formatkan data dengan betul.** Fail latihan dan pengesahan mestilah dalam format JSONL, UTF-8 **dengan BOM**, dan bersaiz kurang daripada 512 MB, menggunakan format mesej chat-completions. Sentiasa sertakan fail pengesahan supaya anda dapat memantau pemadanan berlebihan.
- **Kekalkan gesaan sistem latihan semasa inferens.** Gunakan mesej sistem yang sama semasa memanggil model seperti yang digunakan semasa latihan.
- **Nilai titik semak - jangan gunakan titik terakhir tanpa pertimbangan.** Foundry menyimpan tiga epoch terakhir sebagai titik semak yang boleh digunakan; pilih titik yang paling baik membuat generalisasi dengan memantau `train_loss` / `valid_loss` dan ketepatan token.
- **Ukur kos token bersama kualiti** apabila membandingkan model yang ditala halus dengan garis dasar.
- **Lakukan lelaran melalui penalaan halus berterusan.** Anda boleh menala halus model yang telah ditala halus menggunakan data baharu (disokong untuk model OpenAI).
- **Ambil kira kos pengehosan.** Model tersuai yang digunakan dikenakan caj setiap jam, dan penggunaan yang tidak aktif akan dialih keluar selepas 15 hari - bersihkan penggunaan yang tidak diperlukan.

Ikuti panduan menyeluruh dari awal hingga akhir dalam [Sesuaikan model dengan penalaan halus](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst), dan lihat panduan untuk [DPO](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-direct-preference-optimization?WT.mc_id=academic-105485-koreyst) dan [RFT](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reinforcement-fine-tuning?WT.mc_id=academic-105485-koreyst) apabila anda bersedia mencuba teknik lain.

## Penalaan Halus dalam Amalan

Sumber berikut menunjukkan aliran kerja penalaan halus menggunakan set data terpilih. Semak model dan perkhidmatan pengehosan setiap tutorial berdasarkan semakan kitar hayat di atas sebelum memulakan tugas berbayar. Anda memerlukan akaun dengan penyedia tertentu serta akses kepada model dan set data yang berkaitan.

| Penyedia     | Tutorial                                                                                                                                                                       | Penerangan                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenAI       | [Cara menala halus model sembang](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_finetune_chat_models.ipynb?WT.mc_id=academic-105485-koreyst)                | Pelajari cara menala halus model sembang OpenAI terkini untuk domain tertentu ("pembantu resipi") dengan menyediakan data latihan, menjalankan tugas penalaan halus dan menggunakan model yang ditala halus untuk inferens.                                                                                                                                                                                                                                              |
| Microsoft Foundry | [Sesuaikan model dengan penalaan halus](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | Pelajari cara menala halus model yang kini disokong seperti `gpt-4.1-mini` **di Azure** dengan Microsoft Foundry: sediakan dan muat naik data latihan serta pengesahan, jalankan tugas penalaan halus, kemudian gunakan model baharu itu.                                                                                                                                                                                                                                                                 |
| Hugging Face | [Penalaan Halus LLM dengan Hugging Face](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst)                                               | Catatan blog ini membimbing anda untuk memperhalus sebuah _LLM terbuka_ (contohnya: `CodeLlama 7B`) dengan menggunakan [transformers](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) pustaka dan [Transformer Reinforcement Learning (TRL)](https://huggingface.co/docs/trl/index?WT.mc_id=academic-105485-koreyst) dengan [set data](https://huggingface.co/docs/datasets/index?WT.mc_id=academic-105485-koreyst) di Hugging Face. |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🤗 AutoTrain | [Penalaan Halus LLM dengan AutoTrain](https://github.com/huggingface/autotrain-advanced/?WT.mc_id=academic-105485-koreyst)                                                         | AutoTrain (atau AutoTrain Advanced) ialah pustaka python yang dibangunkan oleh Hugging Face yang membolehkan penalaan halus untuk pelbagai tugas, termasuk penalaan halus LLM. AutoTrain ialah penyelesaian tanpa kod dan penalaan halus boleh dilakukan dalam awan anda sendiri, di Hugging Face Spaces atau secara setempat. Ia menyokong GUI berasaskan web, CLI dan latihan melalui fail konfigurasi yaml.                                                                               |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🦥 Unsloth | [Penalaan Halus LLM dengan Unsloth](https://github.com/unslothai/unsloth?WT.mc_id=academic-105485-koreyst)                                                         | Unsloth ialah rangka kerja sumber terbuka yang menyokong penalaan halus LLM dan pembelajaran pengukuhan (RL). Unsloth memudahkan latihan, penilaian dan penggunaan setempat dengan [notebook](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). Ia juga menyokong penjanaan pertuturan daripada teks (TTS), BERT dan model multimodal. Untuk bermula, baca panduan langkah demi langkah mereka [Panduan Penalaan Halus LLM](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide).                                                                          |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
## Tugasan

Pilih salah satu tutorial di atas dan ikuti langkah-langkahnya. _Kami mungkin menghasilkan semula versi tutorial ini dalam Jupyter Notebooks dalam repositori ini untuk rujukan sahaja. Sila gunakan sumber asal secara langsung untuk mendapatkan versi terkini_.

## Syabas! Teruskan Pembelajaran Anda.

Selepas melengkapkan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif anda!

Tahniah!! Anda telah melengkapkan pelajaran terakhir daripada siri v2 untuk kursus ini! Jangan berhenti belajar dan membina. \*\*Lihat halaman [SUMBER](RESOURCES.md?WT.mc_id=academic-105485-koreyst) untuk mendapatkan senarai cadangan tambahan khusus bagi topik ini.

Siri pelajaran v1 kami juga telah dikemas kini dengan lebih banyak tugasan dan konsep. Jadi, luangkan sedikit masa untuk menyegarkan pengetahuan anda — dan sila [kongsi soalan dan maklum balas anda](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) untuk membantu kami menambah baik pelajaran ini untuk komuniti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->