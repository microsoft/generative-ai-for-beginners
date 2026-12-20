[![Model Sumber Terbuka](../../../translated_images/ms/16-lesson-banner.6b56555e8404fda1.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/CuICgfuHFSg?si=x8SpFRUsIxM9dohN)

## Pengenalan

Dunia LLM sumber terbuka menarik dan sentiasa berkembang. Pelajaran ini bertujuan memberikan tinjauan mendalam tentang model sumber terbuka. Jika anda mencari maklumat tentang perbandingan model proprietari dengan model sumber terbuka, rujuk pelajaran [“Meneroka dan Membandingkan LLM yang Berbeza”](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst). Pelajaran ini turut merangkumi topik penalaan halus, tetapi penerangan yang lebih terperinci boleh didapati dalam pelajaran [“Penalaan Halus LLM”](../18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst).

## Matlamat pembelajaran

- Memahami model sumber terbuka
- Memahami manfaat penggunaan model sumber terbuka
- Meneroka model terbuka yang tersedia di Hugging Face dan katalog model Microsoft Foundry

## Apakah itu Model Sumber Terbuka?

Perisian sumber terbuka telah memainkan peranan penting dalam perkembangan teknologi merentas pelbagai bidang. Open Source Initiative (OSI) telah menetapkan [10 kriteria untuk perisian](https://web.archive.org/web/20241126001143/https://opensource.org/osd?WT.mc_id=academic-105485-koreyst) diklasifikasikan sebagai sumber terbuka. Kod sumber mestilah dikongsi secara terbuka di bawah lesen yang diluluskan oleh OSI.

Walaupun pembangunan LLM mempunyai unsur yang serupa dengan pembangunan perisian, prosesnya tidak sama sepenuhnya. Hal ini telah mencetuskan banyak perbincangan dalam komuniti tentang takrif sumber terbuka dalam konteks LLM. Untuk sesebuah model menepati takrif sumber terbuka tradisional, maklumat berikut harus tersedia kepada umum:

- Set data yang digunakan untuk melatih model.
- Pemberat model penuh sebagai sebahagian daripada latihan.
- Kod penilaian.
- Kod penalaan halus.
- Pemberat model penuh dan metrik latihan.

Pada masa ini, hanya terdapat beberapa model yang memenuhi kriteria ini. Model [OLMo yang dicipta oleh Allen Institute for Artificial Intelligence (AllenAI)](https://huggingface.co/allenai/OLMo-7B?WT.mc_id=academic-105485-koreyst) merupakan salah satu model yang memenuhi kategori ini.

Dalam pelajaran ini, selepas ini kita akan merujuk model-model tersebut sebagai “model terbuka” kerana mungkin model itu tidak memenuhi kriteria di atas pada masa penulisan.

## Manfaat Model Terbuka

**Sangat Boleh Disesuaikan** - Oleh sebab model terbuka dikeluarkan bersama maklumat latihan yang terperinci, penyelidik dan pembangun boleh mengubah suai bahagian dalaman model. Hal ini membolehkan penciptaan model yang sangat khusus dan ditala halus untuk tugasan atau bidang kajian tertentu. Contohnya termasuk penjanaan kod, operasi matematik dan biologi.

**Kos** - Kos bagi setiap token untuk menggunakan dan melaksanakan model ini lebih rendah berbanding model proprietari. Semasa membina aplikasi AI Generatif, prestasi berbanding harga model ini untuk kegunaan anda wajar dipertimbangkan.

![Kos Model](../../../translated_images/ms/model-price.3f5a3e4d32ae00b4.webp?WT.mc_id=academic-105485-koreyst)
Sumber: Artificial Analysis

**Fleksibiliti** - Penggunaan model terbuka memberikan anda fleksibiliti untuk menggunakan model yang berbeza atau menggabungkannya. Contohnya ialah [Pembantu HuggingChat ](https://huggingface.co/chat?WT.mc_id=academic-105485-koreyst) yang membolehkan pengguna memilih model yang digunakan secara langsung dalam antara muka pengguna:

![Pilih Model](../../../translated_images/ms/choose-model.f095d15bbac92214.webp?WT.mc_id=academic-105485-koreyst)

## Meneroka Model Terbuka yang Berbeza

### Llama 2

[LLama2](https://huggingface.co/meta-llama?WT.mc_id=academic-105485-koreyst), yang dibangunkan oleh Meta, ialah model terbuka yang dioptimumkan untuk aplikasi berasaskan sembang. Hal ini disebabkan oleh kaedah penalaan halusnya, yang merangkumi sejumlah besar dialog dan maklum balas manusia. Dengan kaedah ini, model menghasilkan lebih banyak respons yang selaras dengan jangkaan manusia, lalu memberikan pengalaman pengguna yang lebih baik.

Beberapa contoh versi Llama yang ditala halus termasuk [Llama Jepun](https://huggingface.co/elyza/ELYZA-japanese-Llama-2-7b?WT.mc_id=academic-105485-koreyst), yang dikhususkan untuk bahasa Jepun, dan [Llama Pro](https://huggingface.co/TencentARC/LLaMA-Pro-8B?WT.mc_id=academic-105485-koreyst), iaitu versi model asas yang dipertingkatkan.

### Mistral

[Mistral](https://huggingface.co/mistralai?WT.mc_id=academic-105485-koreyst) ialah model terbuka yang sangat mengutamakan prestasi tinggi dan kecekapan. Model ini menggunakan pendekatan Mixture-of-Experts yang menggabungkan sekumpulan model pakar khusus menjadi satu sistem. Bergantung pada input, model tertentu akan dipilih untuk digunakan. Hal ini menjadikan pengiraan lebih berkesan kerana setiap model hanya memproses input yang menjadi kepakarannya.

Beberapa contoh versi Mistral yang ditala halus termasuk [BioMistral](https://huggingface.co/BioMistral/BioMistral-7B?text=Mon+nom+est+Thomas+et+mon+principal?WT.mc_id=academic-105485-koreyst), yang memfokuskan bidang perubatan, dan [OpenMath Mistral](https://huggingface.co/nvidia/OpenMath-Mistral-7B-v0.1-hf?WT.mc_id=academic-105485-koreyst), yang menjalankan pengiraan matematik.

### Falcon

[Falcon](https://huggingface.co/tiiuae?WT.mc_id=academic-105485-koreyst) ialah LLM yang dicipta oleh Technology Innovation Institute (**TII**). Falcon-40B dilatih dengan 40 bilion parameter dan terbukti menunjukkan prestasi yang lebih baik daripada GPT-3 dengan belanjawan pengiraan yang lebih kecil. Hal ini disebabkan penggunaan algoritma FlashAttention dan perhatian berbilang pertanyaan yang mengurangkan keperluan memori semasa inferens. Dengan masa inferens yang lebih singkat ini, Falcon-40B sesuai untuk aplikasi sembang.

Beberapa contoh versi Falcon yang ditala halus ialah [OpenAssistant](https://huggingface.co/OpenAssistant/falcon-40b-sft-top1-560?WT.mc_id=academic-105485-koreyst), iaitu pembantu yang dibina berasaskan model terbuka, dan [GPT4ALL](https://huggingface.co/nomic-ai/gpt4all-falcon?WT.mc_id=academic-105485-koreyst), yang memberikan prestasi lebih tinggi daripada model asas.

## Cara Memilih

Tiada satu jawapan yang sesuai untuk semua orang dalam memilih model terbuka. Titik permulaan yang baik ialah menggunakan ciri penapisan mengikut tugasan dalam katalog model Microsoft Foundry. Ciri ini membantu anda memahami jenis tugasan yang model tersebut telah dilatih untuk melaksanakannya. Hugging Face juga menyediakan papan pendahulu LLM yang menunjukkan model dengan prestasi terbaik berdasarkan metrik tertentu.

Jika anda ingin membandingkan LLM merentas pelbagai jenis, [Artificial Analysis](https://artificialanalysis.ai/?WT.mc_id=academic-105485-koreyst) ialah satu lagi sumber yang sangat baik:

![Kualiti Model](../../../translated_images/ms/model-quality.aaae1c22e00f7ee1.webp?WT.mc_id=academic-105485-koreyst)
Sumber: Artificial Analysis

Jika anda mengusahakan kes penggunaan tertentu, mencari versi yang ditala halus dan memfokuskan bidang yang sama boleh memberikan hasil yang berkesan. Bereksperimen dengan beberapa model terbuka untuk melihat prestasinya berdasarkan jangkaan anda dan pengguna anda juga merupakan amalan yang baik.

## Langkah Seterusnya

Kelebihan terbesar model terbuka ialah anda boleh mula menggunakannya dengan agak cepat. Lihat [katalog model Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst), yang menampilkan koleksi Hugging Face khusus dengan model-model yang telah kita bincangkan di sini.

## Pembelajaran tidak terhenti di sini, teruskan perjalanan anda

Selepas melengkapkan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan anda tentang AI Generatif!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->