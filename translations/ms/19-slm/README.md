# Pengenalan kepada Model Bahasa Kecil untuk AI Generatif bagi Pemula
AI generatif ialah bidang kecerdasan buatan yang menarik dan berfokus pada penciptaan sistem yang mampu menjana kandungan baharu. Kandungan ini boleh merangkumi teks dan imej hinggalah muzik malah seluruh persekitaran maya. Salah satu aplikasi AI generatif yang paling mengujakan ialah dalam bidang model bahasa.

## Apakah Model Bahasa Kecil?

Model Bahasa Kecil (SLM) ialah varian berskala kecil bagi model bahasa besar (LLM), yang memanfaatkan banyak prinsip seni bina dan teknik LLM, tetapi menggunakan sumber pengkomputeran yang jauh lebih sedikit. 

SLM ialah subset model bahasa yang direka untuk menjana teks yang menyerupai tulisan manusia. Tidak seperti model yang lebih besar, seperti GPT-4, SLM lebih padat dan cekap, menjadikannya sesuai untuk aplikasi yang sumber pengkomputerannya terhad. Walaupun saiznya lebih kecil, model ini masih boleh melaksanakan pelbagai tugas. Biasanya, SLM dibina dengan memampatkan atau menyuling LLM, dengan tujuan mengekalkan sebahagian besar fungsi dan keupayaan linguistik model asal. Pengurangan saiz model ini menurunkan kerumitan keseluruhan, menjadikan SLM lebih cekap dari segi penggunaan memori dan keperluan pengkomputeran. Walaupun telah dioptimumkan sedemikian, SLM masih boleh melaksanakan pelbagai tugas pemprosesan bahasa semula jadi (NLP):

- Penjanaan Teks: Mencipta ayat atau perenggan yang koheren dan relevan dari segi konteks.
- Pelengkapan Teks: Meramalkan dan melengkapkan ayat berdasarkan gesaan yang diberikan.
- Penterjemahan: Menukar teks daripada satu bahasa kepada bahasa yang lain.
- Peringkasan: Memadatkan teks yang panjang menjadi ringkasan yang lebih pendek dan mudah difahami.

Walaupun begitu, terdapat beberapa kompromi dari segi prestasi atau kedalaman pemahaman berbanding model yang lebih besar. 

## Bagaimanakah Model Bahasa Kecil Berfungsi?
SLM dilatih menggunakan sejumlah besar data teks. Semasa latihan, model ini mempelajari corak dan struktur bahasa, lalu membolehkannya menjana teks yang betul dari segi tatabahasa dan sesuai dari segi konteks. Proses latihan merangkumi:

- Pengumpulan Data: Mengumpulkan set data teks yang besar daripada pelbagai sumber.
- Prapemprosesan: Membersihkan dan menyusun data supaya sesuai untuk latihan.
- Latihan: Menggunakan algoritma pembelajaran mesin untuk mengajar model memahami dan menjana teks.
- Penalaan Halus: Melaraskan model untuk meningkatkan prestasinya bagi tugas tertentu.

Pembangunan SLM sejajar dengan keperluan yang semakin meningkat terhadap model yang boleh digunakan dalam persekitaran dengan sumber terhad, seperti peranti mudah alih atau platform pengkomputeran pinggir, yang mungkin tidak praktikal untuk menggunakan LLM berskala penuh kerana keperluan sumbernya yang tinggi. Dengan mengutamakan kecekapan, SLM mengimbangi prestasi dengan kebolehcapaian, sekali gus membolehkan penggunaan yang lebih meluas merentas pelbagai domain.

![slm](../../../translated_images/ms/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Objektif Pembelajaran

Dalam pelajaran ini, kami berharap dapat memperkenalkan pengetahuan tentang SLM dan menggabungkannya dengan Microsoft Phi-3 untuk mempelajari pelbagai senario dalam kandungan teks, visi dan MoE.

Pada akhir pelajaran ini, anda seharusnya dapat menjawab soalan-soalan berikut:

- Apakah itu SLM?
- Apakah perbezaan antara SLM dengan LLM?
- Apakah Keluarga Microsoft Phi-3/3.5?
- Bagaimanakah cara menjalankan inferens dengan Keluarga Microsoft Phi-3/3.5?

Bersedia? Mari kita mulakan.

## Perbezaan antara Model Bahasa Besar (LLM) dengan Model Bahasa Kecil (SLM)

Kedua-dua LLM dan SLM dibina berasaskan prinsip asas pembelajaran mesin kebarangkalian, dengan pendekatan yang serupa dalam reka bentuk seni bina, metodologi latihan, proses penjanaan data dan teknik penilaian model. Walau bagaimanapun, terdapat beberapa faktor utama yang membezakan kedua-dua jenis model ini.

## Aplikasi Model Bahasa Kecil

SLM mempunyai pelbagai aplikasi, termasuk:

- Chatbot: Menyediakan sokongan pelanggan dan berinteraksi dengan pengguna secara perbualan.
- Penciptaan Kandungan: Membantu penulis dengan menjana idea atau malah merangka keseluruhan artikel.
- Pendidikan: Membantu pelajar menyiapkan tugasan penulisan atau mempelajari bahasa baharu.
- Kebolehcapaian: Mencipta alat untuk individu kurang upaya, seperti sistem teks kepada pertuturan.

**Saiz**
  
Perbezaan utama antara LLM dengan SLM terletak pada skala model. LLM, seperti ChatGPT (GPT-4), boleh mengandungi anggaran 1.76 trilion parameter, manakala SLM sumber terbuka seperti Mistral 7B direka dengan jauh lebih sedikit parameter—kira-kira 7 bilion. Perbezaan ini terutamanya disebabkan oleh perbezaan dalam seni bina model dan proses latihan. Contohnya, ChatGPT menggunakan mekanisme swa-perhatian dalam rangka kerja pengekod-penyahkod, manakala Mistral 7B menggunakan perhatian tetingkap gelongsor, yang membolehkan latihan yang lebih cekap dalam model penyahkod sahaja. Perbezaan seni bina ini memberikan kesan besar terhadap kerumitan dan prestasi model-model ini.

**Pemahaman**

SLM biasanya dioptimumkan untuk prestasi dalam domain tertentu, menjadikannya sangat khusus tetapi berpotensi terhad dalam keupayaannya memberikan pemahaman konteks yang luas merentas pelbagai bidang pengetahuan. Sebaliknya, LLM bertujuan meniru kecerdasan seperti manusia pada tahap yang lebih menyeluruh. Dilatih menggunakan set data yang luas dan pelbagai, LLM direka untuk berprestasi baik merentas pelbagai domain, sekali gus menawarkan kepelbagaian dan kebolehsuaian yang lebih tinggi. Oleh itu, LLM lebih sesuai untuk pelbagai tugas hiliran, seperti pemprosesan bahasa semula jadi dan pengaturcaraan.

**Pengkomputeran**

Latihan dan penggunaan LLM memerlukan banyak sumber, dan selalunya memerlukan infrastruktur pengkomputeran yang besar, termasuk gugusan GPU berskala besar. Contohnya, latihan model seperti ChatGPT dari awal mungkin memerlukan ribuan GPU dalam tempoh yang panjang. Sebaliknya, SLM dengan bilangan parameter yang lebih kecil lebih mudah diakses dari segi sumber pengkomputeran. Model seperti Mistral 7B boleh dilatih dan dijalankan pada mesin tempatan yang dilengkapi keupayaan GPU sederhana, walaupun latihan masih memerlukan beberapa jam menggunakan berbilang GPU.

**Bias**

Bias ialah isu yang diketahui dalam LLM, terutamanya disebabkan oleh sifat data latihan. Model-model ini selalunya bergantung pada data mentah yang tersedia secara terbuka di internet, yang mungkin kurang mewakili atau salah mewakili kumpulan tertentu, memperkenalkan pelabelan yang salah, atau mencerminkan bias linguistik yang dipengaruhi oleh dialek, variasi geografi dan peraturan tatabahasa. Selain itu, kerumitan seni bina LLM secara tidak sengaja boleh memburukkan bias, yang mungkin tidak disedari tanpa penalaan halus yang teliti. Sebaliknya, SLM yang dilatih menggunakan set data yang lebih terhad dan khusus domain sememangnya kurang terdedah kepada bias sedemikian, walaupun tidak terkecuali daripadanya.

**Inferens**

Saiz SLM yang lebih kecil memberikan kelebihan ketara dari segi kelajuan inferens, membolehkan model ini menjana output dengan cekap pada perkakasan tempatan tanpa memerlukan pemprosesan selari yang meluas. Sebaliknya, LLM, disebabkan oleh saiz dan kerumitannya, selalunya memerlukan sumber pengkomputeran selari yang besar untuk mencapai masa inferens yang boleh diterima. Kehadiran ramai pengguna serentak memperlahankan lagi masa respons LLM, khususnya apabila digunakan secara berskala besar.

Ringkasnya, walaupun LLM dan SLM berkongsi asas pembelajaran mesin yang sama, kedua-duanya berbeza dengan ketara dari segi saiz model, keperluan sumber, pemahaman konteks, kerentanan terhadap bias dan kelajuan inferens. Perbezaan ini mencerminkan kesesuaian masing-masing untuk kes penggunaan yang berbeza, dengan LLM lebih serba boleh tetapi memerlukan banyak sumber, manakala SLM menawarkan kecekapan yang lebih khusus kepada domain dengan keperluan pengkomputeran yang lebih rendah.

***Nota: Dalam pelajaran ini, kami akan memperkenalkan SLM dengan menggunakan Microsoft Phi-3 / 3.5 sebagai contoh.***

## Pengenalan kepada Keluarga Phi-3 / Phi-3.5

Keluarga Phi-3 / 3.5 terutamanya menyasarkan senario aplikasi teks, visi dan Ejen (MoE):

### Phi-3 / 3.5 Instruct

Terutamanya untuk penjanaan teks, pelengkapan sembang dan pengekstrakan maklumat daripada kandungan, dan sebagainya.

**Phi-3-mini**

Model bahasa 3.8B ini tersedia di Microsoft Foundry, Hugging Face dan Ollama. Model Phi-3 mengatasi prestasi model bahasa yang bersaiz sama dan lebih besar dengan ketara dalam penanda aras utama (lihat angka penanda aras di bawah; angka yang lebih tinggi adalah lebih baik). Phi-3-mini mengatasi model yang saiznya dua kali ganda, manakala Phi-3-small dan Phi-3-medium mengatasi model yang lebih besar, termasuk GPT-3.5.

**Phi-3-small & medium**

Dengan hanya 7B parameter, Phi-3-small mengatasi GPT-3.5T dalam pelbagai penanda aras bahasa, penaakulan, pengekodan dan matematik.

Phi-3-medium dengan 14B parameter meneruskan trend ini dan mengatasi Gemini 1.0 Pro.

**Phi-3.5-mini**

Kita boleh menganggapnya sebagai peningkatan kepada Phi-3-mini. Walaupun parameternya kekal sama, model ini meningkatkan keupayaan untuk menyokong berbilang bahasa (menyokong lebih daripada 20 bahasa: Arab, Cina, Czech, Denmark, Belanda, Inggeris, Finland, Perancis, Jerman, Ibrani, Hungary, Itali, Jepun, Korea, Norway, Poland, Portugis, Rusia, Sepanyol, Sweden, Thai, Turki, Ukraine) ​​dan menambah sokongan yang lebih mantap untuk konteks panjang.

Phi-3.5-mini dengan 3.8B parameter mengatasi model bahasa yang bersaiz sama dan setanding dengan model yang saiznya dua kali ganda.

### Phi-3 / 3.5 Vision

Kita boleh menganggap model Instruct Phi-3/3.5 sebagai keupayaan Phi untuk memahami, manakala Vision memberikan Phi mata untuk memahami dunia.


**Phi-3-Vision**

Phi-3-vision, yang hanya mempunyai 4.2B parameter, meneruskan trend ini dan mengatasi model yang lebih besar seperti Claude-3 Haiku dan Gemini 1.0 Pro V dalam tugas penaakulan visual umum, OCR serta tugas pemahaman jadual dan rajah.


**Phi-3.5-Vision**

Phi-3.5-Vision juga merupakan peningkatan kepada Phi-3-Vision dengan penambahan sokongan untuk berbilang imej. Anda boleh menganggapnya sebagai peningkatan dalam keupayaan visi; model ini bukan sahaja boleh melihat gambar, malah juga video.

Phi-3.5-vision mengatasi model yang lebih besar seperti Claude-3.5 Sonnet dan Gemini 1.5 Flash dalam tugas OCR, pemahaman jadual dan carta, serta setanding dalam tugas penaakulan pengetahuan visual umum. Menyokong input berbilang bingkai, iaitu penaakulan berdasarkan berbilang imej input


### Phi-3.5-MoE

***Campuran Pakar(MoE)*** membolehkan model dilatih terlebih dahulu dengan pengiraan yang jauh lebih sedikit, bermakna anda boleh meningkatkan skala model atau saiz set data dengan ketara menggunakan belanjawan pengiraan yang sama seperti model padat. Khususnya, model MoE sepatutnya mencapai kualiti yang sama seperti model padat yang sepadan dengan lebih pantas semasa latihan awal.

Phi-3.5-MoE terdiri daripada modul pakar 16x3.8B. Dengan hanya 6.6B parameter aktif, Phi-3.5-MoE mencapai tahap penaakulan, pemahaman bahasa dan matematik yang serupa dengan model yang jauh lebih besar

Kita boleh menggunakan model Keluarga Phi-3/3.5 berdasarkan senario yang berbeza. Tidak seperti LLM, anda boleh menggunakan Phi-3/3.5-mini atau Phi-3/3.5-Vision pada peranti pinggir.


## Cara menggunakan model Keluarga Phi-3/3.5

Kami berharap dapat menggunakan Phi-3/3.5 dalam pelbagai senario. Seterusnya, kita akan menggunakan Phi-3/3.5 berdasarkan senario yang berbeza.

![phi3](../../../translated_images/ms/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferens melalui API Awan

**Microsoft Foundry Models**

> **Nota:** GitHub Models telah ditamatkan pada penghujung Julai 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ialah penggantinya secara langsung.

> **Nota:** Seluruh keluarga Phi-3/3.5 (varian Instruct, Vision dan MoE) telah ditamatkan daripada katalog Microsoft Foundry Models pada 2025-08-30. Gunakan `Phi-4` (Instruct) atau `Phi-4-mini-instruct` di sana — contoh Phi-3/3.5 di bawah masih berfungsi melalui Hugging Face, Ollama, ONNX Runtime dan NVIDIA NIM.

Microsoft Foundry Models kini menyediakan model pengganti Phi-4. Gunakan `Phi-4` atau `Phi-4-mini-instruct` menggantikan model Phi-3/3.5 yang telah ditamatkan apabila mengikuti contoh API awan.

- Demo: Perbandingan kesan Phi-3-mini dan Phi-3.5-mini dalam senario bahasa Cina

![phi3](../../../translated_images/ms/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/ms/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Jika anda ingin menggunakan model visi (multimodal) dalam awan, gunakan `Phi-4-multimodal-instruct` yang tersedia pada masa ini melalui Microsoft Foundry, bukannya model Phi-3/3.5 Vision yang telah ditamatkan; untuk tugas teks, gunakan `Phi-4` atau `Phi-4-mini-instruct`. Model Phi-3.5 MoE telah ditamatkan daripada Microsoft Foundry, jadi gunakan pilihan lain yang diterangkan dalam pelajaran ini (contohnya Hugging Face) jika anda ingin mencubanya. Jika berminat, anda boleh membaca Phi Cookbook untuk mengetahui cara memanggil model Phi melalui Microsoft Foundry [Klik pautan ini](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Selain katalog Microsoft Foundry Models berasaskan awan, anda juga boleh menggunakan [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) untuk membuat panggilan berkaitan. Anda boleh melawati NVIDIA NIM untuk melengkapkan panggilan API bagi Keluarga Phi-3/3.5. NVIDIA NIM (Perkhidmatan Mikro Inferens NVIDIA) ialah sekumpulan perkhidmatan mikro inferens dipercepat yang direka untuk membantu pembangun menggunakan model AI dengan cekap merentas pelbagai persekitaran, termasuk awan, pusat data dan stesen kerja.

Berikut ialah beberapa ciri utama NVIDIA NIM:

- **Kemudahan Penggunaan:** NIM membolehkan model AI digunakan dengan satu arahan, sekali gus memudahkan penyepaduannya ke dalam aliran kerja sedia ada.
- **Prestasi Dioptimumkan:** NIM memanfaatkan enjin inferens NVIDIA yang telah dioptimumkan, seperti TensorRT dan TensorRT-LLM, untuk memastikan kependaman rendah dan daya pemprosesan tinggi.
- **Kebolehskalaan:** NIM menyokong penskalaan automatik pada Kubernetes, yang membolehkannya mengendalikan beban kerja yang berbeza-beza dengan berkesan.
- **Keselamatan dan Kawalan:** Organisasi boleh mengekalkan kawalan terhadap data dan aplikasi mereka dengan mengehos sendiri perkhidmatan mikro NIM pada infrastruktur terurus mereka sendiri.
- **API Standard:** NIM menyediakan API standard industri, yang memudahkan pembinaan dan penyepaduan aplikasi AI seperti chatbot, pembantu AI dan banyak lagi.

NIM ialah sebahagian daripada NVIDIA AI Enterprise, yang bertujuan untuk memudahkan penggunaan dan pengoperasian model AI serta memastikan model tersebut berjalan dengan cekap pada GPU NVIDIA.

- Demo: Menggunakan NVIDIA NIM untuk memanggil Phi-3.5-Vision-API  [[Klik pautan ini](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Menjalankan Phi-3/3.5 Secara Setempat
Inferens berkaitan Phi-3, atau mana-mana model bahasa seperti GPT-3, merujuk kepada proses menjana respons atau ramalan berdasarkan input yang diterima. Apabila anda memberikan gesaan atau soalan kepada Phi-3, model ini menggunakan rangkaian neural terlatihnya untuk membuat inferens tentang respons yang paling berkemungkinan dan relevan dengan menganalisis corak dan hubungan dalam data yang digunakan untuk melatihnya.

**Hugging Face Transformer**
Hugging Face Transformers ialah pustaka berkuasa yang direka untuk pemprosesan bahasa semula jadi (NLP) dan tugasan pembelajaran mesin yang lain. Berikut ialah beberapa perkara utama mengenainya:

1. **Model Pralatihan**: Pustaka ini menyediakan beribu-ribu model pralatihan yang boleh digunakan untuk pelbagai tugasan seperti pengelasan teks, pengecaman entiti bernama, menjawab soalan, peringkasan, terjemahan dan penjanaan teks.

2. **Kesalingkendalian Rangka Kerja**: Pustaka ini menyokong berbilang rangka kerja pembelajaran mendalam, termasuk PyTorch, TensorFlow dan JAX. Ini membolehkan anda melatih model dalam satu rangka kerja dan menggunakannya dalam rangka kerja yang lain.

3. **Keupayaan Multimodal**: Selain NLP, Hugging Face Transformers juga menyokong tugasan dalam penglihatan komputer (cth., pengelasan imej, pengesanan objek) dan pemprosesan audio (cth., pengecaman pertuturan, pengelasan audio).

4. **Kemudahan Penggunaan**: Pustaka ini menyediakan API dan alatan untuk memuat turun serta memperhalus model dengan mudah, menjadikannya mudah diakses oleh pengguna baharu mahupun pakar.

5. **Komuniti dan Sumber**: Hugging Face mempunyai komuniti yang aktif serta dokumentasi, tutorial dan panduan yang komprehensif untuk membantu pengguna bermula dan memanfaatkan sepenuhnya pustaka ini.
[dokumentasi rasmi](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) atau [repositori GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst) mereka.

Ini ialah kaedah yang paling lazim digunakan, tetapi ia juga memerlukan pecutan GPU. Lagipun, senario seperti Vision dan MoE memerlukan banyak pengiraan, yang akan menjadi sangat perlahan pada CPU jika tidak dikuantumkan.


- Demo: Menggunakan Transformer untuk memanggil Phi-3.5-Instruct [Klik pautan ini](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Menggunakan Transformer untuk memanggil Phi-3.5-Vision [Klik pautan ini](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Menggunakan Transformer untuk memanggil Phi-3.5-MoE [Klik pautan ini](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ialah platform yang direka untuk memudahkan pelaksanaan model bahasa besar (LLM) secara setempat pada mesin anda. Platform ini menyokong pelbagai model seperti Llama 3.1, Phi 3, Mistral dan Gemma 2, serta model-model lain. Platform ini memudahkan proses dengan menghimpunkan pemberat model, konfigurasi dan data ke dalam satu pakej, sekali gus memudahkan pengguna menyesuaikan dan mencipta model mereka sendiri. Ollama tersedia untuk macOS, Linux dan Windows. Ia merupakan alat yang hebat jika anda ingin mencuba atau menggunakan LLM tanpa bergantung pada perkhidmatan awan. Ollama ialah cara yang paling langsung; anda hanya perlu melaksanakan arahan berikut.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ialah persekitaran masa jalan luar talian pada peranti Microsoft untuk menjalankan model seperti Phi sepenuhnya pada perkakasan anda sendiri - tanpa langganan Azure, kunci API atau sambungan rangkaian. Ia memilih penyedia pelaksanaan terbaik yang tersedia secara automatik (NPU, GPU atau CPU) dan menyediakan titik akhir yang serasi dengan OpenAI, jadi kod SDK Inferens AI `openai`/Azure sedia ada boleh menggunakannya dengan perubahan yang minimum. Rujuk [dokumentasi Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) untuk bermula.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Atau gunakan SDK secara terus dalam Python:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime untuk GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) ialah pemecut pembelajaran mesin untuk inferens dan latihan merentas platform. ONNX Runtime untuk AI Generatif (GENAI) ialah alat berkuasa yang membantu anda menjalankan model AI generatif dengan cekap merentas pelbagai platform.

## Apakah itu ONNX Runtime?
ONNX Runtime ialah projek sumber terbuka yang membolehkan inferens model pembelajaran mesin berprestasi tinggi. Ia menyokong model dalam format Open Neural Network Exchange (ONNX), iaitu standard untuk mewakili model pembelajaran mesin. Inferens ONNX Runtime boleh memberikan pengalaman pelanggan yang lebih pantas dan kos yang lebih rendah, serta menyokong model daripada rangka kerja pembelajaran mendalam seperti PyTorch dan TensorFlow/Keras serta pustaka pembelajaran mesin klasik seperti scikit-learn, LightGBM, XGBoost dan sebagainya. ONNX Runtime serasi dengan perkakasan, pemacu dan sistem pengendalian yang berbeza, serta memberikan prestasi optimum dengan memanfaatkan pemecut perkakasan apabila sesuai, di samping pengoptimuman dan transformasi graf.

## Apakah itu AI Generatif?
AI generatif merujuk kepada sistem AI yang boleh menjana kandungan baharu, seperti teks, imej atau muzik, berdasarkan data yang digunakan untuk melatihnya. Contohnya termasuk model bahasa seperti GPT-3 dan model penjanaan imej seperti Stable Diffusion. Pustaka ONNX Runtime untuk GenAI menyediakan gelung AI generatif untuk model ONNX, termasuk inferens dengan ONNX Runtime, pemprosesan logits, carian dan pensampelan serta pengurusan cache KV.

## ONNX Runtime untuk GENAI
ONNX Runtime untuk GENAI memperluas keupayaan ONNX Runtime untuk menyokong model AI generatif. Berikut ialah beberapa ciri utama:

- **Sokongan Platform Luas:** Ia berfungsi pada pelbagai platform, termasuk Windows, Linux, macOS, Android dan iOS.
- **Sokongan Model:** Ia menyokong banyak model AI generatif yang popular, seperti LLaMA, GPT-Neo, BLOOM dan banyak lagi.
- **Pengoptimuman Prestasi:** Ia merangkumi pengoptimuman untuk pelbagai pemecut perkakasan seperti GPU NVIDIA, GPU AMD dan banyak lagi2.
- **Kemudahan Penggunaan:** Ia menyediakan API untuk penyepaduan yang mudah ke dalam aplikasi, membolehkan anda menjana teks, imej dan kandungan lain dengan kod yang minimum
- Pengguna boleh memanggil kaedah generate() peringkat tinggi atau menjalankan setiap lelaran model dalam satu gelung, menjana satu token pada satu masa dan mengemas kini parameter penjanaan secara pilihan di dalam gelung tersebut.
- ONNX Runtime juga menyokong carian greedy/beam dan pensampelan TopP, TopK untuk menjana jujukan token serta pemprosesan logits terbina dalam seperti penalti pengulangan. Anda juga boleh menambah pemarkahan tersuai dengan mudah.

## Bermula
Untuk bermula dengan ONNX Runtime untuk GENAI, anda boleh mengikuti langkah-langkah berikut:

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

Selain kaedah rujukan ONNX Runtime, Ollama dan Foundry Local, kita juga boleh melengkapkan rujukan model terkuantum berdasarkan kaedah rujukan model yang disediakan oleh pengeluar yang berbeza. Contohnya, rangka kerja Apple MLX dengan Apple Metal, Qualcomm QNN dengan NPU, Intel OpenVINO dengan CPU/GPU dan sebagainya. Anda juga boleh mendapatkan lebih banyak kandungan daripada [Buku Masakan Phi-3](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Lagi

Kita telah mempelajari asas-asas Keluarga Phi-3/3.5, tetapi untuk mengetahui lebih lanjut tentang SLM, kita memerlukan lebih banyak pengetahuan. Anda boleh menemukan jawapannya dalam Buku Masakan Phi-3. Jika anda ingin mengetahui lebih lanjut, sila lawati [Buku Masakan Phi-3](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->