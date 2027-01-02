# Membina Aplikasi Penjanaan Teks

[![Membina Aplikasi Penjanaan Teks](../../../translated_images/ms/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Klik imej di atas untuk melihat video pelajaran ini)_

Setakat ini dalam kurikulum ini, anda telah melihat konsep teras seperti prompt dan juga bidang yang dikenali sebagai "kejuruteraan prompt". Banyak alat yang boleh anda gunakan seperti ChatGPT, Office 365, Microsoft Power Platform dan banyak lagi, menyokong penggunaan prompt untuk menyelesaikan sesuatu.

Untuk menambahkan pengalaman sedemikian pada aplikasi, anda perlu memahami konsep seperti prompt, completion dan memilih pustaka untuk digunakan. Itulah yang akan anda pelajari dalam bab ini.

## Pengenalan

Dalam bab ini, anda akan:

- Mempelajari pustaka openai dan konsep terasnya.
- Membina aplikasi penjanaan teks menggunakan openai.
- Memahami cara menggunakan konsep seperti prompt, temperature dan token untuk membina aplikasi penjanaan teks.

## Matlamat pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Menerangkan maksud aplikasi penjanaan teks.
- Membina aplikasi penjanaan teks menggunakan openai.
- Mengkonfigurasi aplikasi anda supaya menggunakan lebih atau kurang token dan mengubah temperature untuk menghasilkan output yang berbeza-beza.

## Apakah aplikasi penjanaan teks?

Biasanya apabila anda membina aplikasi, aplikasi itu mempunyai sejenis antara muka seperti yang berikut:

- Berasaskan arahan. Aplikasi konsol ialah aplikasi lazim yang membolehkan anda menaip arahan untuk melaksanakan tugas. Contohnya, `git` ialah aplikasi berasaskan arahan.
- Antara muka pengguna (UI). Sesetengah aplikasi mempunyai antara muka pengguna grafik (GUI) yang membolehkan anda mengklik butang, memasukkan teks, memilih pilihan dan banyak lagi.

### Aplikasi konsol dan UI mempunyai batasan

Bandingkan dengan aplikasi berasaskan arahan yang membolehkan anda menaip arahan:

- **Terhad**. Anda tidak boleh menaip sebarang arahan, hanya arahan yang disokong oleh aplikasi.
- **Khusus kepada bahasa**. Sesetengah aplikasi menyokong banyak bahasa, tetapi secara lalai aplikasi dibina untuk bahasa tertentu, walaupun anda boleh menambah sokongan untuk bahasa lain.

### Manfaat aplikasi penjanaan teks

Jadi, apakah perbezaan aplikasi penjanaan teks?

Dalam aplikasi penjanaan teks, anda mempunyai lebih banyak fleksibiliti dan tidak terhad kepada sekumpulan arahan atau bahasa input tertentu. Sebaliknya, anda boleh menggunakan bahasa semula jadi untuk berinteraksi dengan aplikasi. Manfaat lain ialah anda sudah berinteraksi dengan sumber data yang dilatih menggunakan korpus maklumat yang luas, sedangkan aplikasi tradisional mungkin terhad kepada kandungan pangkalan data.

### Apakah yang boleh saya bina dengan aplikasi penjanaan teks?

Terdapat banyak perkara yang boleh anda bina. Contohnya:

- **Chatbot**. Chatbot yang menjawab soalan tentang topik seperti syarikat anda dan produknya mungkin sesuai.
- **Pembantu**. LLM sangat bagus untuk perkara seperti meringkaskan teks, mendapatkan cerapan daripada teks, menghasilkan teks seperti resume dan banyak lagi.
- **Pembantu kod**. Bergantung pada model bahasa yang anda gunakan, anda boleh membina pembantu kod yang membantu anda menulis kod. Contohnya, anda boleh menggunakan produk seperti GitHub Copilot dan juga ChatGPT untuk membantu anda menulis kod.

## Bagaimanakah saya boleh bermula?

Anda perlu mencari cara untuk berintegrasi dengan LLM, yang biasanya melibatkan dua pendekatan berikut:

- Gunakan API. Di sini, anda membina permintaan web dengan prompt anda dan menerima teks yang dijana.
- Gunakan pustaka. Pustaka membantu merangkum panggilan API dan menjadikannya lebih mudah digunakan.

Untuk Microsoft Foundry, ikuti [persediaan pembekal dan kitar hayat](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
sebelum melaksanakan. Contoh resipi Python [mandiri](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
menyokong sama ada kunci sumber yang dibenarkan atau [pengesahan Microsoft Entra ID tanpa kunci](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Tukar kaedah pengesahan itu hanya terpakai pada skrip ini; buku nota dan contoh
TypeScript mengekalkan persediaan berasaskan kunci seperti yang didokumenkan.

## Pustaka/SDK

Terdapat beberapa pustaka terkenal untuk bekerja dengan LLM seperti:

- **openai**, pustaka ini memudahkan anda menyambung kepada model anda dan menghantar prompt.

Kemudian terdapat pustaka yang beroperasi pada tahap lebih tinggi seperti:

- **Langchain**. Langchain terkenal dan menyokong Python.
- **Semantic Kernel**. Semantic Kernel ialah pustaka Microsoft yang menyokong bahasa C#, Python dan Java.

## Aplikasi pertama menggunakan openai

Mari kita lihat cara membina aplikasi pertama kita, pustaka yang diperlukan, jumlah yang diperlukan dan sebagainya.

### Pasang openai

Terdapat banyak pustaka untuk berinteraksi dengan OpenAI atau Azure OpenAI. Pelbagai bahasa pengaturcaraan juga boleh digunakan, seperti C#, Python, JavaScript, Java dan banyak lagi. Kami memilih untuk menggunakan `openai` pustaka Python, jadi kami akan menggunakan `pip` untuk memasangnya.

```bash
pip install openai
```

### Cipta sumber

Anda perlu melaksanakan langkah-langkah berikut:

- Cipta akaun Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Dapatkan akses kepada Azure OpenAI. Pergi ke [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) dan mohon akses.

  > [!NOTE]
  > Pada masa penulisan ini, anda perlu memohon akses kepada Azure OpenAI.

- Pasang Python <https://www.python.org/>
- Cipta sumber Azure OpenAI Service. Lihat panduan ini untuk mengetahui cara [mencipta sumber](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Cari kunci API dan titik akhir

Pada peringkat ini, anda perlu memberitahu pustaka `openai` anda kunci API yang hendak digunakan. Untuk mencari kunci API anda, pergi ke bahagian "Keys and Endpoint" pada sumber Azure OpenAI anda dan salin nilai "Key 1".

![Panel sumber Keys and Endpoint dalam Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Setelah maklumat ini disalin, mari arahkan pustaka supaya menggunakannya.

> [!NOTE]
> Sebaiknya asingkan kunci API daripada kod anda. Anda boleh berbuat demikian dengan menggunakan pemboleh ubah persekitaran.
>
> - Tetapkan pemboleh ubah persekitaran `OPENAI_API_KEY` kepada kunci API anda.
>   `export OPENAI_API_KEY='sk-...'`

### Sediakan konfigurasi Azure

Jika anda menggunakan Azure OpenAI (yang kini sebahagian daripada Microsoft Foundry), berikut ialah cara menyediakan konfigurasi. Kami menggunakan `OpenAI` client standard yang ditujukan kepada titik akhir Azure OpenAI `/openai/v1/` , yang berfungsi dengan Responses API dan tidak memerlukan `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Di atas, kita menetapkan perkara berikut:

- `api_key`, iaitu kunci API anda yang ditemui dalam Azure Portal atau Microsoft Foundry portal.
- `base_url`, iaitu titik akhir sumber Foundry anda dengan `/openai/v1/` ditambah padanya. Titik akhir v1 yang stabil berfungsi merentas OpenAI dan Azure OpenAI tanpa `api_version` pengurusan.

> [!NOTE] > `os.environ` membaca pemboleh ubah persekitaran. Anda boleh menggunakannya untuk membaca pemboleh ubah persekitaran seperti `AZURE_OPENAI_API_KEY` dan `AZURE_OPENAI_ENDPOINT`. Tetapkan pemboleh ubah persekitaran ini dalam terminal anda atau dengan menggunakan pustaka seperti `dotenv`.

## Jana teks

Cara menjana teks adalah dengan menggunakan Responses API melalui kaedah `responses.create` . Berikut ialah contohnya:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Dalam kod di atas, kita mencipta respons dan menghantar model yang ingin digunakan serta prompt. Kemudian, kita mencetak teks yang dijana melalui `response.output_text`.

### Perbualan berbilang giliran

Responses API sesuai untuk penjanaan teks satu giliran dan chatbot berbilang giliran - anda memberikan senarai mesej dalam `input` untuk membina perbualan:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Fungsi ini akan dibincangkan dengan lebih lanjut dalam bab akan datang.

## Latihan - aplikasi penjanaan teks pertama anda

Setelah mengetahui cara menyediakan dan mengkonfigurasi openai, tiba masanya untuk membina aplikasi penjanaan teks pertama anda. Untuk membina aplikasi anda, ikuti langkah-langkah berikut:

1. Cipta persekitaran maya dan pasang openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Jika anda menggunakan Windows, taip `venv\Scripts\activate` dan bukannya `source venv/bin/activate`.

   > [!NOTE]
   > Cari kunci Azure OpenAI anda dengan pergi ke [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) dan cari `Open AI` lalu pilih `Open AI resource` kemudian pilih `Keys and Endpoint` dan salin nilai `Key 1` .

1. Cipta fail _app.py_ dan masukkan kod berikut:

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
   > Jika anda menggunakan OpenAI biasa (bukan Azure), gunakan `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (bukan `base_url`) dan berikan nama model seperti `gpt-6-luna` dan bukannya nama pelaksanaan. Semak [semakan kitar hayat khusus pembekal](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure dan OpenAI secara langsung mempunyai jadual yang berbeza.

   Anda sepatutnya melihat output seperti yang berikut:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Jenis prompt yang berbeza untuk tujuan yang berbeza

Kini anda telah melihat cara menjana teks menggunakan prompt. Anda juga mempunyai program yang sudah berjalan dan boleh diubah suai untuk menjana pelbagai jenis teks.

Prompt boleh digunakan untuk pelbagai jenis tugas. Contohnya:

- **Jana sejenis teks**. Contohnya, anda boleh menjana puisi, soalan untuk kuiz dan sebagainya.
- **Mencari maklumat**. Anda boleh menggunakan prompt untuk mencari maklumat seperti dalam contoh berikut: 'Apakah maksud CORS dalam pembangunan web?'.
- **Jana kod**. Anda boleh menggunakan prompt untuk menjana kod, contohnya membangunkan ungkapan nalar untuk mengesahkan e-mel atau menjana keseluruhan program seperti aplikasi web.

## Kes penggunaan yang lebih praktikal: penjana resipi

Bayangkan anda mempunyai bahan-bahan di rumah dan ingin memasak sesuatu. Untuk itu, anda memerlukan resipi. Salah satu cara untuk mencari resipi ialah menggunakan enjin carian, atau anda boleh menggunakan LLM.

Anda boleh menulis prompt seperti berikut:

> "Tunjukkan 5 resipi hidangan menggunakan bahan-bahan berikut: ayam, kentang dan lobak merah. Senaraikan semua bahan yang digunakan bagi setiap resipi"

Berdasarkan prompt di atas, anda mungkin mendapat respons yang serupa dengan:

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

Hasil ini bagus, saya tahu apa yang hendak dimasak. Pada peringkat ini, penambahbaikan yang mungkin berguna ialah:

- Menapis bahan-bahan yang saya tidak suka atau yang menyebabkan alahan.
- Menyediakan senarai beli-belah sekiranya saya tidak mempunyai semua bahan di rumah.

Untuk kes-kes di atas, mari tambahkan prompt lain:

> "Sila buang resipi yang mengandungi bawang putih kerana saya alah kepadanya dan gantikannya dengan bahan lain. Selain itu, sila sediakan senarai beli-belah untuk resipi tersebut, dengan mengambil kira bahawa saya sudah mempunyai ayam, kentang dan lobak merah di rumah."

Kini anda mempunyai hasil baharu, iaitu:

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

Itulah lima resipi anda, tanpa bawang putih, dan anda juga mempunyai senarai beli-belah yang mengambil kira bahan-bahan yang sudah ada di rumah.

## Latihan - bina penjana resipi

Setelah mencuba satu senario, mari tulis kod untuk melaksanakan senario yang ditunjukkan. Untuk berbuat demikian, ikuti langkah-langkah berikut:

1. Gunakan fail _app.py_ sedia ada sebagai titik permulaan
1. Cari pemboleh ubah `prompt` dan ubah kodnya seperti berikut:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Jika anda menjalankan kod sekarang, anda akan melihat output yang serupa dengan:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > PERHATIAN, LLM anda tidak deterministik, jadi anda mungkin mendapat hasil yang berbeza setiap kali anda menjalankan program.

   Bagus, mari lihat cara menambah baik keadaan. Untuk berbuat demikian, kita mahu memastikan kod ini fleksibel supaya bahan-bahan dan bilangan resipi boleh ditambah baik dan diubah.

1. Mari ubah kod dengan cara berikut:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Kod yang digunakan untuk ujian mungkin kelihatan seperti ini:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Tambah penapis dan senarai beli-belah untuk menambah baik

Kini kita mempunyai aplikasi berfungsi yang mampu menghasilkan resipi dan fleksibel kerana bergantung pada input pengguna, dari segi bilangan resipi serta bahan-bahan yang digunakan.

Untuk menambah baik lagi, kita mahu menambahkan perkara berikut:

- **Tapis bahan-bahan**. Kita mahu dapat menapis bahan-bahan yang tidak disukai atau yang menyebabkan alahan. Untuk melaksanakan perubahan ini, kita boleh mengedit prompt sedia ada dan menambah syarat penapis pada penghujungnya seperti berikut:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Di atas, kita menambahkan `{filter}` pada penghujung prompt dan turut mendapatkan nilai penapis daripada pengguna.

  Contoh input semasa menjalankan program kini boleh kelihatan seperti berikut:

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

  Seperti yang anda lihat, semua resipi yang mengandungi susu telah ditapis. Namun, jika anda tidak toleran terhadap laktosa, anda mungkin mahu menapis resipi yang mengandungi keju juga, jadi anda perlu menyatakannya dengan jelas.

- **Sediakan senarai beli-belah**. Kita mahu menyediakan senarai beli-belah dengan mengambil kira barang yang sudah ada di rumah.

  Untuk fungsi ini, kita boleh cuba menyelesaikan semuanya dalam satu prompt atau membahagikannya kepada dua prompt. Mari cuba pendekatan yang kedua. Di sini kita mencadangkan penambahan prompt lain, tetapi supaya cara ini berfungsi, kita perlu menambahkan hasil prompt pertama sebagai konteks kepada prompt kedua.

  Cari bahagian dalam kod yang mencetak hasil daripada prompt pertama dan tambahkan kod berikut di bawahnya:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Perhatikan perkara berikut:

  1. Kami membina gesaan baharu dengan menambahkan hasil daripada gesaan pertama pada gesaan baharu:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Kami membuat permintaan baharu, tetapi turut mengambil kira bilangan token yang diminta dalam gesaan pertama. Jadi kali ini kami menyatakan `max_output_tokens` ialah 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Dengan mencuba kod ini, kini kita mendapat output berikut:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Tingkatkan persediaan anda

Setakat ini, kita mempunyai kod yang berfungsi, tetapi ada beberapa pelarasan yang patut kita lakukan untuk menambah baiknya. Antara perkara yang patut kita lakukan ialah:

- **Asingkan rahsia daripada kod**, seperti kunci API. Rahsia tidak sepatutnya disimpan dalam kod dan patut disimpan di lokasi yang selamat. Untuk mengasingkan rahsia daripada kod, kita boleh menggunakan pemboleh ubah persekitaran dan pustaka seperti `python-dotenv` untuk memuatkannya daripada fail. Beginilah rupanya dalam kod:

  1. Cipta fail `.env` dengan kandungan berikut:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Perhatikan bahawa untuk Azure OpenAI dalam Microsoft Foundry, anda perlu menetapkan pemboleh ubah persekitaran berikut:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Dalam kod, anda boleh memuatkan pemboleh ubah persekitaran seperti ini:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Sedikit tentang panjang token**. Kita patut mempertimbangkan bilangan token yang diperlukan untuk menjana teks yang diingini. Token berharga wang, jadi jika boleh, kita patut menggunakan token secara berjimat. Contohnya, bolehkah kita merumuskan gesaan supaya menggunakan lebih sedikit token?

  Untuk menukar bilangan token yang digunakan, anda boleh menggunakan `max_output_tokens` parameter. Contohnya, jika anda mahu menggunakan 100 token, anda boleh menulis:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Mencuba suhu**. Suhu ialah sesuatu yang belum kita sebut setakat ini, tetapi ia penting untuk memahami cara program kita berfungsi. Semakin tinggi nilai suhu, semakin rawak outputnya. Sebaliknya, semakin rendah nilai suhu, semakin mudah diramal outputnya. Fikirkan sama ada anda mahu output anda mempunyai variasi atau tidak.

  Untuk mengubah suhu, anda boleh menggunakan `temperature` parameter. Contohnya, jika anda mahu menggunakan suhu 0.5, anda boleh menulis:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Perhatikan bahawa semakin hampir nilainya kepada 1.0, semakin pelbagai outputnya.

- **Persampelan bergantung pada model dan tetapan penaakulan**. Contoh ini menggunakan `gpt-6-luna` dengan penaakulan dilumpuhkan. Buku nota suhu dan sampel JavaScript menggunakan Chat Completions, jadi tetapkan `githubmodels-*` dan `reasoning_effort="none"` sebaliknya. Kekalkan tetapan itu apabila membandingkan suhu. Sampel lama `max_completion_tokens` tidak menyokong kawalan persampelan ini, dan pilihan Llama terhos terdahulu ditamatkan sebelum tarikh akhir semakan kami. Untuk model yang dijalankan dengan penaakulan didayakan, gunakan: `gpt-5-mini` Kejuruteraan gesaan
  - **- arahan, contoh dan output berstruktur yang jelas** - arahan, contoh dan output berstruktur yang jelas (lihat pelajaran [04 - Kejuruteraan Gesaan](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) dahulunya dikawal oleh tetapan persampelan.
  - **Kawalan penaakulan** - parameter seperti usaha penaakulan/dan kepanjangan jawapan mengimbangi kedalaman penaakulan dengan kependaman dan kos.

  Semak [panduan parameter GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) dan [sokongan penaakulan Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) sebelum bertukar model. Model yang mampu melakukan penaakulan tidak semestinya menerima kawalan persampelan. Had token yang rendah juga merangkumi token penaakulan, jadi latihan ringkas ini melumpuhkan penaakulan agar ruang mencukupi untuk output yang dapat dilihat.

## Tugasan

Untuk tugasan ini, anda boleh memilih perkara yang ingin dibina.

Berikut ialah beberapa cadangan:

- Ubah suai aplikasi penjana resipi untuk menambah baiknya lagi. Cuba nilai suhu dan gesaan yang berbeza untuk melihat hasil yang boleh anda peroleh.
- Bina "rakan belajar". Aplikasi ini sepatutnya boleh menjawab soalan tentang sesuatu topik, contohnya Python. Anda boleh menggunakan gesaan seperti "Apakah topik tertentu dalam Python?" atau gesaan yang meminta aplikasi menunjukkan kod untuk topik tertentu dan sebagainya.
- Bot sejarah: hidupkan sejarah dengan mengarahkan bot untuk memainkan watak sejarah tertentu, kemudian ajukan soalan tentang kehidupan dan zamannya.

## Penyelesaian

### Rakan belajar

Di bawah ialah gesaan permulaan. Lihat cara anda boleh menggunakannya dan mengubah suainya mengikut cita rasa anda.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Bot sejarah

Berikut ialah beberapa gesaan yang boleh anda gunakan:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Uji pengetahuan

Apakah fungsi konsep suhu?

1. Ia mengawal tahap kerawakan output.
1. Ia mengawal panjang respons.
1. Ia mengawal bilangan token yang digunakan.

## 🚀 Cabaran

Semasa mengerjakan tugasan, cuba pelbagai nilai suhu: tetapkan kepada 0, 0.5 dan 1. Ingat bahawa 0 menghasilkan variasi paling sedikit manakala 1 menghasilkan variasi paling banyak. Nilai manakah yang paling sesuai untuk aplikasi anda?

## Kerja yang bagus! Teruskan pembelajaran anda

Selepas melengkapkan pelajaran ini, lihat koleksi kami tentang [Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan anda tentang AI Generatif!

Pergi ke Pelajaran 7, tempat kita akan melihat cara [membina aplikasi sembang](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->