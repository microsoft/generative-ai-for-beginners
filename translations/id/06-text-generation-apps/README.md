# Membangun Aplikasi Pembuatan Teks

[![Membangun Aplikasi Pembuatan Teks](../../../translated_images/id/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Klik gambar di atas untuk menonton video pelajaran ini)_

Sejauh ini, melalui kurikulum ini, Anda telah mempelajari konsep inti seperti prompt dan bahkan suatu bidang khusus yang disebut "rekayasa prompt". Banyak alat yang dapat Anda gunakan, seperti ChatGPT, Office 365, Microsoft Power Platform, dan lainnya, mendukung penggunaan prompt untuk membantu Anda melakukan sesuatu.

Untuk menambahkan pengalaman seperti itu ke aplikasi, Anda perlu memahami konsep seperti prompt dan penyelesaian, serta memilih pustaka yang akan digunakan. Itulah yang akan Anda pelajari dalam bab ini.

## Pendahuluan

Dalam bab ini, Anda akan:

- Mempelajari pustaka openai dan konsep intinya.
- Membangun aplikasi pembuatan teks menggunakan openai.
- Memahami cara menggunakan konsep seperti prompt, suhu, dan token untuk membangun aplikasi pembuatan teks.

## Tujuan pembelajaran

Di akhir pelajaran ini, Anda akan mampu:

- Menjelaskan apa itu aplikasi pembuatan teks.
- Membangun aplikasi pembuatan teks menggunakan openai.
- Mengonfigurasi aplikasi agar menggunakan lebih banyak atau lebih sedikit token, serta mengubah suhu untuk menghasilkan keluaran yang beragam.

## Apa itu aplikasi pembuatan teks?

Biasanya, saat membangun aplikasi, aplikasi tersebut memiliki semacam antarmuka seperti berikut:

- Berbasis perintah. Aplikasi konsol adalah contoh aplikasi yang umum: Anda mengetik perintah, lalu aplikasi menjalankan tugas. Contohnya, `git` adalah aplikasi berbasis perintah.
- Antarmuka pengguna (UI). Beberapa aplikasi memiliki antarmuka pengguna grafis (GUI) yang memungkinkan Anda mengeklik tombol, memasukkan teks, memilih opsi, dan lainnya.

### Aplikasi konsol dan UI memiliki keterbatasan

Bandingkan dengan aplikasi berbasis perintah tempat Anda mengetik perintah:

- **Terbatas**. Anda tidak bisa mengetik sembarang perintah, hanya perintah yang didukung aplikasi.
- **Bahasa tertentu**. Beberapa aplikasi mendukung banyak bahasa, tetapi secara default aplikasi dibuat untuk bahasa tertentu, meskipun dukungan bahasa lain dapat ditambahkan.

### Manfaat aplikasi pembuatan teks

Lalu, apa bedanya aplikasi pembuatan teks?

Dalam aplikasi pembuatan teks, Anda memiliki lebih banyak fleksibilitas dan tidak dibatasi oleh sekumpulan perintah atau bahasa masukan tertentu. Sebaliknya, Anda dapat menggunakan bahasa alami untuk berinteraksi dengan aplikasi. Manfaat lainnya, Anda berinteraksi langsung dengan sumber data yang telah dilatih menggunakan kumpulan informasi yang sangat luas, sedangkan aplikasi tradisional mungkin terbatas pada isi basis data.

### Apa yang dapat saya bangun dengan aplikasi pembuatan teks?

Ada banyak hal yang dapat Anda bangun. Contohnya:

- **Chatbot**. Chatbot yang menjawab pertanyaan tentang berbagai topik, seperti perusahaan dan produknya, bisa menjadi pilihan yang tepat.
- **Asisten**. LLM sangat bagus untuk tugas seperti meringkas teks, memperoleh wawasan dari teks, membuat teks seperti resume, dan lainnya.
- **Asisten kode**. Bergantung pada model bahasa yang Anda gunakan, Anda dapat membangun asisten kode yang membantu menulis kode. Misalnya, Anda dapat menggunakan produk seperti GitHub Copilot maupun ChatGPT untuk membantu menulis kode.

## Bagaimana cara memulai?

Anda perlu menemukan cara untuk berintegrasi dengan LLM, yang biasanya melibatkan dua pendekatan berikut:

- Gunakan API. Di sini, Anda membuat permintaan web dengan prompt dan menerima teks yang dihasilkan.
- Gunakan pustaka. Pustaka membantu merangkum panggilan API dan membuatnya lebih mudah digunakan.

Untuk Microsoft Foundry, ikuti [penyiapan penyedia dan siklus hidup](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
sebelum melakukan deployment. Contoh [resep Python mandiri](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
mendukung penggunaan kunci sumber daya yang diizinkan atau [autentikasi Microsoft Entra ID tanpa kunci](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Pilihan autentikasi tersebut hanya berlaku untuk skrip ini; notebook dan contoh
TypeScript tetap menggunakan penyiapan berbasis kunci yang didokumentasikan.

## Pustaka/SDK

Ada beberapa pustaka terkenal untuk bekerja dengan LLM, seperti:

- **openai**, pustaka ini memudahkan Anda terhubung ke model dan mengirimkan prompt.

Lalu, ada pustaka yang beroperasi pada tingkat lebih tinggi, seperti:

- **Langchain**. Langchain terkenal dan mendukung Python.
- **Semantic Kernel**. Semantic Kernel adalah pustaka dari Microsoft yang mendukung bahasa C#, Python, dan Java.

## Aplikasi pertama menggunakan openai

Mari kita lihat cara membangun aplikasi pertama, pustaka apa yang diperlukan, berapa banyak yang dibutuhkan, dan sebagainya.

### Instal openai

Ada banyak pustaka untuk berinteraksi dengan OpenAI atau Azure OpenAI. Berbagai bahasa pemrograman juga dapat digunakan, seperti C#, Python, JavaScript, Java, dan lainnya. Kita memilih menggunakan `openai` pustaka Python, jadi kita akan menggunakan `pip` untuk menginstalnya.

```bash
pip install openai
```

### Buat sumber daya

Anda perlu melakukan langkah-langkah berikut:

- Buat akun di Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Dapatkan akses ke Azure OpenAI. Buka [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) dan minta akses.

  > [!NOTE]
  > Pada saat artikel ini ditulis, Anda perlu mengajukan permohonan akses ke Azure OpenAI.

- Instal Python <https://www.python.org/>
- Buat sumber daya Azure OpenAI Service. Lihat panduan ini untuk mengetahui cara [membuat sumber daya](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Temukan kunci API dan titik akhir

Pada tahap ini, Anda perlu memberi tahu pustaka `openai` kunci API yang akan digunakan. Untuk menemukan kunci API, buka bagian "Keys and Endpoint" pada sumber daya Azure OpenAI Anda, lalu salin nilai "Key 1".

![Panel sumber daya Keys and Endpoint di Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Setelah informasi ini disalin, mari beri tahu pustaka untuk menggunakannya.

> [!NOTE]
> Sebaiknya pisahkan kunci API dari kode Anda. Caranya, gunakan variabel lingkungan.
>
> - Atur variabel lingkungan `OPENAI_API_KEY` ke kunci API Anda.
>   `export OPENAI_API_KEY='sk-...'`

### Konfigurasikan Azure

Jika Anda menggunakan Azure OpenAI (yang kini menjadi bagian dari Microsoft Foundry), berikut cara mengonfigurasinya. Kita menggunakan `OpenAI` klien standar yang diarahkan ke titik akhir Azure OpenAI `/openai/v1/` , yang berfungsi dengan Responses API dan tidak memerlukan `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Kode di atas menetapkan hal-hal berikut:

- `api_key`, ini adalah kunci API yang ditemukan di Azure Portal atau portal Microsoft Foundry.
- `base_url`, ini adalah titik akhir sumber daya Foundry Anda dengan `/openai/v1/` ditambahkan. Titik akhir v1 yang stabil berfungsi untuk OpenAI dan Azure OpenAI tanpa `api_version` manajemen.

> [!NOTE] > `os.environ` membaca variabel lingkungan. Anda dapat menggunakannya untuk membaca variabel lingkungan seperti `AZURE_OPENAI_API_KEY` dan `AZURE_OPENAI_ENDPOINT`. Atur variabel lingkungan ini di terminal atau dengan menggunakan pustaka seperti `dotenv`.

## Buat teks

Cara membuat teks adalah dengan menggunakan Responses API melalui metode `responses.create` . Berikut contohnya:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Pada kode di atas, kita membuat respons dan meneruskan model yang ingin digunakan serta prompt. Lalu, kita mencetak teks yang dihasilkan melalui `response.output_text`.

### Percakapan beberapa giliran

Responses API cocok untuk pembuatan teks satu giliran maupun chatbot dengan beberapa giliran—Anda memberikan daftar pesan di dalam `input` untuk menyusun percakapan:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Fungsionalitas ini akan dibahas lebih lanjut dalam bab mendatang.

## Latihan - aplikasi pembuatan teks pertama Anda

Setelah mempelajari cara menyiapkan dan mengonfigurasi openai, saatnya membangun aplikasi pembuatan teks pertama Anda. Untuk membangun aplikasi, ikuti langkah-langkah berikut:

1. Buat lingkungan virtual dan instal openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Jika menggunakan Windows, ketik `venv\Scripts\activate` sebagai pengganti `source venv/bin/activate`.

   > [!NOTE]
   > Temukan kunci Azure OpenAI Anda dengan membuka [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) lalu cari `Open AI` dan pilih `Open AI resource` kemudian pilih `Keys and Endpoint` dan salin nilai `Key 1` .

1. Buat file _app.py_ dan isi dengan kode berikut:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > Jika menggunakan OpenAI biasa (bukan Azure), gunakan `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (tanpa `base_url`) dan teruskan nama model seperti `gpt-6-luna` sebagai pengganti nama deployment. Periksa [tinjauan siklus hidup khusus penyedia](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure dan OpenAI langsung memiliki jadwal yang berbeda.

   Anda akan melihat keluaran seperti berikut:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Berbagai jenis prompt untuk berbagai keperluan

Sekarang Anda telah melihat cara membuat teks menggunakan prompt. Anda bahkan telah menjalankan program yang dapat dimodifikasi dan diubah untuk menghasilkan berbagai jenis teks.

Prompt dapat digunakan untuk berbagai macam tugas. Contohnya:

- **Buat jenis teks tertentu**. Misalnya, Anda dapat membuat puisi, pertanyaan untuk kuis, dan sebagainya.
- **Mencari informasi**. Anda dapat menggunakan prompt untuk mencari informasi, seperti pada contoh berikut: 'Apa arti CORS dalam pengembangan web?'.
- **Buat kode**. Anda dapat menggunakan prompt untuk membuat kode, misalnya mengembangkan ekspresi reguler untuk memvalidasi email. Atau, mengapa tidak membuat seluruh program, seperti aplikasi web?

## Kasus penggunaan yang lebih praktis: pembuat resep

Bayangkan Anda memiliki bahan-bahan di rumah dan ingin memasak sesuatu. Untuk itu, Anda memerlukan resep. Anda bisa mencari resep menggunakan mesin pencari atau menggunakan LLM.

Anda dapat menulis prompt seperti ini:

> "Tunjukkan 5 resep hidangan dengan bahan-bahan berikut: ayam, kentang, dan wortel. Cantumkan semua bahan yang digunakan untuk setiap resep"

Berdasarkan prompt di atas, Anda mungkin mendapatkan respons seperti:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

Hasil ini bagus, saya jadi tahu apa yang harus dimasak. Pada tahap ini, beberapa peningkatan yang mungkin berguna adalah:

- Menyaring bahan-bahan yang tidak saya sukai atau yang membuat saya alergi.
- Membuat daftar belanja jika saya tidak memiliki semua bahan di rumah.

Untuk kasus di atas, mari tambahkan prompt lain:

> "Tolong hilangkan resep yang menggunakan bawang putih karena saya alergi, dan ganti dengan bahan lain. Selain itu, buat daftar belanja untuk resep-resep tersebut dengan mempertimbangkan bahwa saya sudah memiliki ayam, kentang, dan wortel di rumah."

Sekarang Anda mendapatkan hasil baru, yaitu:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

Itulah lima resep Anda, tanpa bawang putih, serta daftar belanja yang mempertimbangkan bahan-bahan yang sudah tersedia di rumah.

## Latihan - buat pembuat resep

Setelah mencoba skenario tersebut, mari tulis kode untuk mewujudkannya. Untuk melakukannya, ikuti langkah-langkah berikut:

1. Gunakan file _app.py_ yang sudah ada sebagai titik awal
1. Temukan variabel `prompt` dan ubah kodenya menjadi seperti berikut:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Jika sekarang Anda menjalankan kode, hasilnya akan terlihat seperti:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > CATATAN: LLM Anda bersifat nondeterministik, jadi hasilnya mungkin berbeda setiap kali Anda menjalankan program.

   Bagus, mari lihat cara meningkatkan hasilnya. Agar lebih baik, kita ingin memastikan kodenya fleksibel, sehingga bahan dan jumlah resep dapat disesuaikan dan diubah.

1. Mari ubah kode dengan cara berikut:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Saat kode dijalankan sebagai uji coba, hasilnya bisa terlihat seperti ini:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Tingkatkan dengan menambahkan filter dan daftar belanja

Kini kita memiliki aplikasi yang berfungsi untuk menghasilkan resep dan bersifat fleksibel karena bergantung pada masukan pengguna, baik jumlah resep maupun bahan yang digunakan.

Untuk meningkatkannya lebih lanjut, kita ingin menambahkan hal-hal berikut:

- **Saring bahan-bahan**. Kita ingin dapat menyaring bahan yang tidak disukai atau menyebabkan alergi. Untuk menerapkan perubahan ini, kita dapat mengedit prompt yang sudah ada dan menambahkan kondisi filter di bagian akhir seperti berikut:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Di atas, kita menambahkan `{filter}` di bagian akhir prompt, dan kita juga mengambil nilai filter dari pengguna.

  Contoh masukan saat menjalankan program kini dapat terlihat seperti ini:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  Seperti yang Anda lihat, semua resep yang mengandung susu telah disaring. Namun, jika Anda intoleran laktosa, mungkin Anda juga ingin menyaring resep yang mengandung keju, jadi Anda perlu menjelaskannya dengan tegas.

- **Buat daftar belanja**. Kita ingin membuat daftar belanja dengan mempertimbangkan bahan-bahan yang sudah tersedia di rumah.

  Untuk fungsionalitas ini, kita dapat mencoba menyelesaikan semuanya dalam satu prompt atau membaginya menjadi dua prompt. Mari coba pendekatan kedua. Di sini, kita menyarankan penambahan prompt lain, tetapi agar pendekatan itu berfungsi, hasil dari prompt pertama perlu ditambahkan sebagai konteks ke prompt kedua.

  Temukan bagian kode yang mencetak hasil dari prompt pertama, lalu tambahkan kode berikut di bawahnya:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Perhatikan hal-hal berikut:

  1. Kita sedang membuat prompt baru dengan menambahkan hasil dari prompt pertama ke prompt baru:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Kita membuat permintaan baru, tetapi juga mempertimbangkan jumlah token yang diminta dalam prompt pertama, jadi kali ini kita mengatakan `max_output_tokens` adalah 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Setelah mencoba kode ini, kini kita mendapatkan output berikut:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Sempurnakan penyiapan Anda

Sejauh ini, kita memiliki kode yang berfungsi, tetapi ada beberapa penyesuaian yang sebaiknya dilakukan untuk menyempurnakannya. Beberapa hal yang sebaiknya kita lakukan adalah:

- **Pisahkan rahasia dari kode**, seperti kunci API. Rahasia tidak seharusnya disimpan dalam kode dan harus disimpan di lokasi yang aman. Untuk memisahkan rahasia dari kode, kita dapat menggunakan variabel lingkungan dan pustaka seperti `python-dotenv` untuk memuatnya dari sebuah file. Berikut contoh penerapannya dalam kode:

  1. Buat file `.env` dengan konten berikut:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Catatan: untuk Azure OpenAI di Microsoft Foundry, Anda perlu menetapkan variabel lingkungan berikut:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Dalam kode, Anda dapat memuat variabel lingkungan seperti ini:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Sekilas tentang panjang token**. Kita sebaiknya mempertimbangkan jumlah token yang diperlukan untuk menghasilkan teks yang kita inginkan. Token membutuhkan biaya, jadi sebisa mungkin kita harus menghemat jumlah token yang digunakan. Misalnya, bisakah kita menyusun prompt agar menggunakan lebih sedikit token?

  Untuk mengubah jumlah token yang digunakan, Anda dapat menggunakan `max_output_tokens` parameter. Misalnya, jika ingin menggunakan 100 token, Anda dapat melakukan hal berikut:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Bereksperimen dengan temperature**. Temperature adalah hal yang belum kita bahas sejauh ini, tetapi merupakan konteks penting yang memengaruhi kinerja program kita. Semakin tinggi nilai temperature, semakin acak outputnya. Sebaliknya, semakin rendah nilai temperature, semakin mudah diprediksi outputnya. Pertimbangkan apakah Anda menginginkan variasi pada output atau tidak.

  Untuk mengubah temperature, Anda dapat menggunakan `temperature` parameter. Misalnya, jika ingin menggunakan temperature 0.5, Anda dapat melakukan hal berikut:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Catatan: semakin dekat nilainya ke 1.0, semakin beragam outputnya.

- **Pengambilan sampel bergantung pada model dan pengaturan penalaran**. Contoh-contoh ini menggunakan `gpt-6-luna` dengan penalaran dinonaktifkan. Notebook `githubmodels-*` temperature dan contoh JavaScript menggunakan Chat Completions, sehingga menetapkan `reasoning_effort="none"` dan `max_completion_tokens` sebagai gantinya. Pertahankan pengaturan tersebut saat membandingkan temperature. Contoh `gpt-5-mini` lama tidak mendukung kontrol pengambilan sampel ini, dan pilihan Llama yang sebelumnya dihosting akan dihentikan sebelum batas waktu tinjauan kami. Untuk model yang menjalankan penalaran, gunakan:
  - **Rekayasa prompt** - instruksi, contoh, dan output terstruktur yang jelas (lihat pelajaran [04 - Rekayasa Prompt](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) menggantikan fungsi yang sebelumnya dijalankan oleh pengaturan sampling.
  - **Kontrol penalaran** - parameter seperti upaya penalaran/dan tingkat kerincian menyeimbangkan kedalaman penalaran dengan latensi dan biaya.

  Lihat [panduan parameter GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) dan [dukungan penalaran Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) sebelum beralih model. Model yang mampu melakukan penalaran tidak otomatis menerima kontrol sampling. Batas token yang kecil juga mencakup token penalaran, jadi latihan singkat ini menonaktifkan penalaran agar tersedia ruang untuk output yang terlihat.

## Tugas

Untuk tugas ini, Anda dapat memilih apa yang ingin dibuat.

Berikut beberapa saran:

- Ubah aplikasi pembuat resep untuk menyempurnakannya lebih lanjut. Coba berbagai nilai temperature dan prompt untuk melihat hasil yang bisa Anda dapatkan.
- Buat "teman belajar". Aplikasi ini harus dapat menjawab pertanyaan tentang suatu topik, misalnya Python. Anda dapat menggunakan prompt seperti "Apa itu topik tertentu dalam Python?" atau prompt yang meminta aplikasi menampilkan kode untuk topik tertentu, dan sebagainya.
- Bot sejarah: hidupkan sejarah dengan menginstruksikan bot untuk memerankan tokoh sejarah tertentu, lalu ajukan pertanyaan tentang kehidupan dan zamannya.

## Solusi

### Teman belajar

Berikut adalah prompt awal. Lihat bagaimana Anda dapat menggunakannya dan menyesuaikannya sesuai keinginan.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Bot sejarah

Berikut beberapa prompt yang dapat Anda gunakan:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Uji pemahaman

Apa fungsi konsep temperature?

1. Mengontrol tingkat keacakan output.
1. Mengontrol panjang respons.
1. Mengontrol jumlah token yang digunakan.

## 🚀 Tantangan

Saat mengerjakan tugas, cobalah mengubah temperature menjadi 0, 0.5, dan 1. Ingat, 0 menghasilkan variasi paling sedikit dan 1 paling banyak. Nilai mana yang paling cocok untuk aplikasi Anda?

## Kerja Bagus! Lanjutkan Pembelajaran Anda

Setelah menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif Anda!

Lanjutkan ke Pelajaran 7, tempat kita akan membahas cara [membangun aplikasi obrolan](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->