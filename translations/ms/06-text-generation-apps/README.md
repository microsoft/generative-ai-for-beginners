# Membina Aplikasi Penjanaan Teks

[![Membina Aplikasi Penjanaan Teks](../../../translated_images/ms/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Klik imej di atas untuk melihat video pelajaran ini)_

Setakat ini, melalui kurikulum ini, anda telah melihat bahawa terdapat konsep teras seperti prompt dan juga seluruh disiplin yang dipanggil "kejuruteraan prompt". Banyak alat yang boleh anda gunakan seperti ChatGPT, Office 365, Microsoft Power Platform dan banyak lagi, menyokong penggunaan prompt untuk membantu anda mencapai sesuatu.

Untuk menambahkan pengalaman sedemikian pada aplikasi, anda perlu memahami konsep seperti prompt dan pelengkapan serta memilih pustaka untuk digunakan. Itulah yang akan anda pelajari dalam bab ini.

## Pengenalan

Dalam bab ini, anda akan:

- Mempelajari pustaka openai dan konsep terasnya.
- Membina aplikasi penjanaan teks menggunakan openai.
- Memahami cara menggunakan konsep seperti prompt, suhu dan token untuk membina aplikasi penjanaan teks.

## Matlamat pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Menerangkan maksud aplikasi penjanaan teks.
- Membina aplikasi penjanaan teks menggunakan openai.
- Mengkonfigurasi aplikasi anda untuk menggunakan lebih banyak atau lebih sedikit token serta mengubah suhu, bagi menghasilkan output yang pelbagai.

## Apakah itu aplikasi penjanaan teks?

Biasanya, apabila anda membina aplikasi, aplikasi itu mempunyai sejenis antara muka seperti yang berikut:

- Berasaskan arahan. Aplikasi konsol ialah aplikasi lazim yang membolehkan anda menaip arahan untuk melaksanakan tugas. Contohnya, `git` ialah aplikasi berasaskan arahan.
- Antara muka pengguna (UI). Sesetengah aplikasi mempunyai antara muka pengguna grafik (GUI) yang membolehkan anda mengklik butang, memasukkan teks, memilih pilihan dan banyak lagi.

### Aplikasi konsol dan UI mempunyai batasan

Bandingkannya dengan aplikasi berasaskan arahan yang membolehkan anda menaip arahan:

- **Terhad**. Anda tidak boleh menaip sebarang arahan, hanya arahan yang disokong oleh aplikasi.
- **Khusus untuk bahasa tertentu**. Sesetengah aplikasi menyokong banyak bahasa, tetapi secara lalai aplikasi dibina untuk bahasa tertentu, walaupun anda boleh menambah sokongan untuk bahasa lain.

### Kelebihan aplikasi penjanaan teks

Jadi, apakah perbezaan aplikasi penjanaan teks?

Dalam aplikasi penjanaan teks, anda mempunyai lebih banyak fleksibiliti dan tidak terhad kepada set arahan atau bahasa input tertentu. Sebaliknya, anda boleh menggunakan bahasa semula jadi untuk berinteraksi dengan aplikasi. Satu lagi kelebihannya ialah anda sudah berinteraksi dengan sumber data yang dilatih menggunakan korpus maklumat yang luas, manakala aplikasi tradisional mungkin terhad kepada kandungan dalam pangkalan data.

### Apakah yang boleh saya bina dengan aplikasi penjanaan teks?

Terdapat banyak perkara yang boleh anda bina. Contohnya:

- **Bot sembang**. Bot sembang yang menjawab soalan tentang topik seperti syarikat anda dan produknya mungkin sesuai.
- **Pembantu**. LLM sangat baik dalam perkara seperti meringkaskan teks, mendapatkan cerapan daripada teks, menghasilkan teks seperti resume dan banyak lagi.
- **Pembantu kod**. Bergantung pada model bahasa yang anda gunakan, anda boleh membina pembantu kod yang membantu anda menulis kod. Contohnya, anda boleh menggunakan produk seperti GitHub Copilot serta ChatGPT untuk membantu anda menulis kod.

## Bagaimanakah saya boleh bermula?

Anda perlu mencari cara untuk bersepadu dengan LLM, yang biasanya melibatkan dua pendekatan berikut:

- Gunakan API. Di sini, anda membina permintaan web dengan prompt anda dan menerima teks yang dijana.
- Gunakan pustaka. Pustaka membantu merangkum panggilan API dan memudahkan penggunaannya.

## Pustaka/SDK

Terdapat beberapa pustaka terkenal untuk menggunakan LLM seperti:

- **openai**, pustaka ini memudahkan anda menyambung kepada model dan menghantar prompt.

Kemudian terdapat pustaka yang beroperasi pada tahap lebih tinggi seperti:

- **Langchain**. Langchain terkenal dan menyokong Python.
- **Semantic Kernel**. Semantic Kernel ialah pustaka daripada Microsoft yang menyokong bahasa C#, Python dan Java.

## Aplikasi pertama menggunakan openai

Mari kita lihat cara membina aplikasi pertama kita, pustaka yang diperlukan, jumlah yang diperlukan dan sebagainya.

### Pasang openai

Terdapat banyak pustaka untuk berinteraksi dengan OpenAI atau Azure OpenAI. Anda juga boleh menggunakan pelbagai bahasa pengaturcaraan seperti C#, Python, JavaScript, Java dan banyak lagi. Kami memilih untuk menggunakan pustaka Python `openai`, jadi kami akan menggunakan `pip` untuk memasangnya.

```bash
pip install openai
```

### Cipta sumber

Anda perlu melaksanakan langkah berikut:

- Cipta akaun Azure di [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Dapatkan akses kepada Azure OpenAI. Pergi ke [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) dan minta akses.

  > [!NOTE]
  > Semasa penulisan ini, anda perlu memohon akses kepada Azure OpenAI.

- Pasang Python <https://www.python.org/>
- Cipta sumber Azure OpenAI Service. Lihat panduan ini untuk mengetahui cara [mencipta sumber](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Cari kunci API dan titik akhir

Pada ketika ini, anda perlu memberitahu pustaka `openai` kunci API yang hendak digunakan. Untuk mencari kunci API anda, pergi ke bahagian "Keys and Endpoint" bagi sumber Azure OpenAI anda dan salin nilai "Key 1".

![Panel sumber Keys and Endpoint dalam Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Setelah maklumat ini disalin, mari kita arahkan pustaka untuk menggunakannya.

> [!NOTE]
> Anda disarankan untuk mengasingkan kunci API daripada kod anda. Anda boleh berbuat demikian dengan menggunakan pemboleh ubah persekitaran.
>
> - Tetapkan pemboleh ubah persekitaran `OPENAI_API_KEY` kepada kunci API anda.
>   `export OPENAI_API_KEY='sk-...'`

### Sediakan konfigurasi Azure

Jika anda menggunakan Azure OpenAI (kini sebahagian daripada Microsoft Foundry), berikut ialah cara menyediakan konfigurasi. Kami menggunakan klien `OpenAI` standard yang ditujukan kepada titik akhir `/openai/v1/` Azure OpenAI, yang berfungsi dengan Responses API dan tidak memerlukan `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Di atas, kami menetapkan perkara berikut:

- `api_key`, ini ialah kunci API anda yang boleh didapati dalam Azure Portal atau portal Microsoft Foundry.
- `base_url`, ini ialah titik akhir sumber Foundry anda dengan tambahan `/openai/v1/`. Titik akhir v1 yang stabil berfungsi merentas OpenAI dan Azure OpenAI tanpa pengurusan `api_version`.

> [!NOTE] > `os.environ` membaca pemboleh ubah persekitaran. Anda boleh menggunakannya untuk membaca pemboleh ubah persekitaran seperti `AZURE_OPENAI_API_KEY` dan `AZURE_OPENAI_ENDPOINT`. Tetapkan pemboleh ubah persekitaran ini dalam terminal anda atau dengan menggunakan pustaka seperti `dotenv`.

## Jana teks

Cara untuk menjana teks adalah dengan menggunakan Responses API melalui kaedah `responses.create`. Berikut ialah contohnya:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Dalam kod di atas, kami mencipta respons dan menghantar model yang ingin digunakan serta prompt. Kemudian kami mencetak teks yang dijana melalui `response.output_text`.

### Perbualan berbilang giliran

Responses API sesuai untuk penjanaan teks satu giliran mahupun bot sembang berbilang giliran - anda memberikan senarai mesej dalam `input` untuk membina perbualan:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Ketahui lebih lanjut tentang fungsi ini dalam bab akan datang.

## Latihan - aplikasi penjanaan teks pertama anda

Setelah mempelajari cara menyediakan dan mengkonfigurasi openai, tiba masanya untuk membina aplikasi penjanaan teks pertama anda. Untuk membina aplikasi anda, ikuti langkah berikut:

1. Cipta persekitaran maya dan pasang openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Jika anda menggunakan Windows, taip `venv\Scripts\activate` dan bukannya `source venv/bin/activate`.

   > [!NOTE]
   > Cari kunci Azure OpenAI anda dengan pergi ke [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst), cari `Open AI` dan pilih `Open AI resource`, kemudian pilih `Keys and Endpoint` dan salin nilai `Key 1`.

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
   > Jika anda menggunakan OpenAI biasa (bukan Azure), gunakan `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (tanpa `base_url`) dan berikan nama model seperti `gpt-5-mini` dan bukannya nama penggunaan.

   Anda sepatutnya melihat output seperti berikut:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Jenis prompt yang berbeza untuk tujuan yang berbeza

Kini anda telah melihat cara menjana teks menggunakan prompt. Anda juga sudah mempunyai program yang berjalan dan boleh diubah suai untuk menjana pelbagai jenis teks.

Prompt boleh digunakan untuk pelbagai jenis tugas. Contohnya:

- **Jana jenis teks tertentu**. Contohnya, anda boleh menjana puisi, soalan kuiz dan sebagainya.
- **Cari maklumat**. Anda boleh menggunakan prompt untuk mencari maklumat seperti contoh berikut: 'Apakah maksud CORS dalam pembangunan web?'.
- **Jana kod**. Anda boleh menggunakan prompt untuk menjana kod, contohnya membangunkan ungkapan nalar yang digunakan untuk mengesahkan e-mel atau menjana keseluruhan program seperti aplikasi web.

## Kes penggunaan yang lebih praktikal: penjana resipi

Bayangkan anda mempunyai bahan-bahan di rumah dan ingin memasak sesuatu. Untuk itu, anda memerlukan resipi. Salah satu cara untuk mencari resipi adalah dengan menggunakan enjin carian atau anda boleh menggunakan LLM.

Anda boleh menulis prompt seperti ini:

> "Tunjukkan 5 resipi untuk hidangan dengan bahan-bahan berikut: ayam, kentang dan lobak merah. Senaraikan semua bahan yang digunakan bagi setiap resipi"

Berdasarkan prompt di atas, anda mungkin mendapat respons seperti:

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

Hasil ini bagus, saya tahu apa yang hendak dimasak. Pada ketika ini, penambahbaikan yang mungkin berguna ialah:

- Menapis bahan-bahan yang saya tidak suka atau alah kepadanya.
- Menyediakan senarai beli-belah, sekiranya saya tidak mempunyai semua bahan di rumah.

Untuk kes di atas, mari tambahkan prompt tambahan:

> "Sila buang resipi yang mengandungi bawang putih kerana saya alah kepadanya dan gantikannya dengan bahan lain. Selain itu, sila sediakan senarai beli-belah untuk resipi tersebut dengan mengambil kira bahawa saya sudah mempunyai ayam, kentang dan lobak merah di rumah."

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

Itulah lima resipi anda, tanpa bawang putih dan anda juga mempunyai senarai beli-belah yang mengambil kira bahan yang sudah ada di rumah.

## Latihan - bina penjana resipi

Setelah kita mencuba suatu senario, mari tulis kod yang sepadan dengan senario yang ditunjukkan. Untuk berbuat demikian, ikuti langkah berikut:

1. Gunakan fail _app.py_ sedia ada sebagai titik permulaan
1. Cari pemboleh ubah `prompt` dan ubah kodnya seperti berikut:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Jika anda menjalankan kod sekarang, anda sepatutnya melihat output seperti:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > NOTA, LLM anda tidak bersifat deterministik, jadi anda mungkin mendapat hasil yang berbeza setiap kali menjalankan program.

   Bagus, mari kita lihat cara menambah baiknya. Untuk menambah baiknya, kita mahu memastikan kod ini fleksibel supaya bahan dan bilangan resipi boleh ditambah baik dan diubah.

1. Mari ubah kod dengan cara berikut:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Jika kod ini dijalankan sebagai ujian, hasilnya mungkin kelihatan seperti ini:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Tambah baik dengan menambahkan penapis dan senarai beli-belah

Kini kita mempunyai aplikasi berfungsi yang mampu menghasilkan resipi dan fleksibel kerana bergantung pada input pengguna, baik dari segi bilangan resipi mahupun bahan yang digunakan.

Untuk menambah baiknya lagi, kita mahu menambahkan perkara berikut:

- **Tapis bahan-bahan**. Kita mahu dapat menapis bahan yang tidak disukai atau yang menyebabkan alahan. Untuk melaksanakan perubahan ini, kita boleh mengedit prompt sedia ada dan menambahkan syarat penapis pada penghujungnya seperti berikut:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Di atas, kami menambahkan `{filter}` pada penghujung prompt dan turut mendapatkan nilai penapis daripada pengguna.

  Contoh input semasa menjalankan program kini boleh kelihatan seperti ini:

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

  Seperti yang anda lihat, semua resipi yang mengandungi susu telah ditapis. Namun, jika anda tidak toleran terhadap laktosa, anda mungkin mahu menapis resipi yang mengandungi keju juga, jadi arahan perlu dinyatakan dengan jelas.

- **Sediakan senarai beli-belah**. Kita mahu menyediakan senarai beli-belah dengan mengambil kira bahan yang sudah ada di rumah.

  Untuk fungsi ini, kita boleh cuba menyelesaikan semuanya dalam satu prompt atau membahagikannya kepada dua prompt. Mari cuba pendekatan yang kedua. Di sini kami mencadangkan penambahan prompt tambahan, tetapi untuk melaksanakannya, kita perlu menambahkan hasil prompt terdahulu sebagai konteks kepada prompt seterusnya.

  Cari bahagian dalam kod yang mencetak hasil daripada prompt pertama dan tambahkan kod berikut di bawahnya:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Ambil perhatian tentang perkara berikut:

  1. Kami membina prompt baharu dengan menambahkan hasil daripada prompt pertama pada prompt baharu:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Kami membuat permintaan baharu, tetapi turut mengambil kira bilangan token yang diminta dalam prompt pertama, jadi kali ini kami menetapkan `max_output_tokens` kepada 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Setelah mencuba kod ini, kita mendapat output berikut:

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

Setakat ini, kita mempunyai kod yang berfungsi, tetapi ada beberapa penambahbaikan yang patut kita lakukan untuk memperbaikinya lagi. Antara perkara yang patut kita lakukan ialah:

- **Asingkan rahsia daripada kod**, seperti kunci API. Rahsia tidak sepatutnya berada dalam kod dan hendaklah disimpan di lokasi yang selamat. Untuk mengasingkan rahsia daripada kod, kita boleh menggunakan pemboleh ubah persekitaran dan pustaka seperti `python-dotenv` untuk memuatkannya daripada fail. Beginilah rupanya dalam kod:

  1. Cipta fail `.env` dengan kandungan berikut:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Nota, untuk Azure OpenAI dalam Microsoft Foundry, anda perlu menetapkan pemboleh ubah persekitaran berikut:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Dalam kod, anda akan memuatkan pemboleh ubah persekitaran seperti berikut:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Sedikit tentang panjang token**. Kita patut mempertimbangkan jumlah token yang diperlukan untuk menjana teks yang kita inginkan. Token memerlukan kos, jadi jika boleh, kita patut cuba menggunakan token secara berhemat. Contohnya, bolehkah kita merumuskan gesaan supaya kita boleh menggunakan lebih sedikit token?

  Untuk menukar jumlah token yang digunakan, anda boleh menggunakan parameter `max_output_tokens`. Contohnya, jika anda ingin menggunakan 100 token, lakukan seperti berikut:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Bereksperimen dengan suhu**. Suhu ialah sesuatu yang belum kita sebut setakat ini, tetapi merupakan konteks penting bagi prestasi program kita. Semakin tinggi nilai suhu, semakin rawak output yang dihasilkan. Sebaliknya, semakin rendah nilai suhu, semakin mudah dijangka output yang dihasilkan. Fikirkan sama ada anda mahu output yang pelbagai atau tidak.

  Untuk mengubah suhu, anda boleh menggunakan parameter `temperature`. Contohnya, jika anda ingin menggunakan suhu 0.5, lakukan seperti berikut:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Nota, semakin hampir nilainya kepada 1.0, semakin pelbagai output yang dihasilkan.

- **Model penaakulan tidak menggunakan `temperature`**. Ini ialah perubahan penting pada tahun 2026. Model semasa yang tidak lapuk dalam Microsoft Foundry ialah **model penaakulan** (keluarga GPT-5, siri o) - dan model ini **tidak menyokong `temperature` atau `top_p`** (begitu juga `max_tokens`; gunakan `max_output_tokens`). Jika anda menghantar `temperature` kepada `gpt-5-mini`, anda akan menerima ralat "parameter not supported". Jadi, untuk mencuba contoh suhu di atas, halakannya kepada model yang masih menyokong kawalan pensampelan - contohnya model **Llama** terbuka seperti `Llama-3.3-70B-Instruct` daripada [katalog model Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), yang dipanggil melalui titik akhir Foundry Models / Azure AI Inference (dengan cara yang sama seperti sampel `githubmodels-*`). Untuk model penaakulan seperti GPT-5, anda mengawal output dengan cara yang berbeza:
  - **Kejuruteraan gesaan** - arahan yang jelas, contoh dan output berstruktur (lihat pelajaran [04 - Kejuruteraan Gesaan](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) mengambil alih tugas yang dahulunya dilakukan oleh tetapan pensampelan.
  - **Kawalan penaakulan** - parameter seperti usaha penaakulan/ketahapan memperdagangkan kedalaman penaakulan dengan kependaman dan kos.

  Ringkasnya: `temperature`/`top_p` masih sah pada banyak model (Llama, Mistral, Phi dan keluarga GPT-4.x - walaupun GPT-4.x sedang dihentikan), tetapi hala tuju model penaakulan seperti GPT-5 adalah kejuruteraan gesaan + kawalan penaakulan.

## Tugasan

Untuk tugasan ini, anda boleh memilih perkara yang ingin dibina.

Berikut beberapa cadangan:

- Ubah suai aplikasi penjana resipi untuk memperbaikinya lagi. Cuba pelbagai nilai suhu dan gesaan untuk melihat hasil yang boleh anda peroleh.
- Bina "rakan belajar". Aplikasi ini sepatutnya dapat menjawab soalan tentang sesuatu topik, contohnya Python. Anda boleh menggunakan gesaan seperti "Apakah topik tertentu dalam Python?", atau gesaan yang meminta aplikasi menunjukkan kod untuk topik tertentu dan sebagainya.
- Bot sejarah: hidupkan sejarah, arahkan bot untuk memainkan watak sejarah tertentu dan tanya soalan tentang kehidupan serta zamannya.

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

Berikut beberapa gesaan yang boleh anda gunakan:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Uji pengetahuan

Apakah fungsi konsep suhu?

1. Ia mengawal tahap kerawakan output.
1. Ia mengawal saiz respons.
1. Ia mengawal jumlah token yang digunakan.

## 🚀 Cabaran

Semasa mengerjakan tugasan, cuba pelbagai nilai suhu; cuba tetapkannya kepada 0, 0.5 dan 1. Ingat bahawa 0 menghasilkan output yang paling kurang pelbagai, manakala 1 menghasilkan output yang paling pelbagai. Nilai manakah yang paling sesuai untuk aplikasi anda?

## Syabas! Teruskan Pembelajaran Anda

Selepas menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif anda!

Pergi ke Pelajaran 7 untuk melihat cara [membina aplikasi sembang](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->