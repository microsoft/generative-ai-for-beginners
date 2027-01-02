# Membina Aplikasi Penjanaan Imej

[![Membina Aplikasi Penjanaan Imej](../../../translated_images/ms/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM bukan sekadar menjana teks. Anda juga boleh menjana imej daripada penerangan teks. Imej sebagai modaliti berguna dalam MedTech, seni bina, pelancongan, pembangunan permainan, pemasaran dan banyak lagi. Dalam pelajaran ini, kita melihat model **GPT Image** terkini dan membina aplikasi penjanaan imej.

## Pengenalan

Penjanaan imej membolehkan anda menukar gesaan bahasa semula jadi menjadi gambar. Dalam pelajaran ini, kita menggunakan keluarga model **`gpt-image`** daripada OpenAI — generasi model imej semasa yang tersedia di **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** dan platform OpenAI. Model ini menggantikan model DALL·E yang lebih lama (DALL·E 2/dan 3 ialah model legasi).

Sepanjang pelajaran ini, kita menggunakan syarikat pemula rekaan, **Edu4All**, yang membina alat pembelajaran. Pasukannya mahu menjana ilustrasi untuk tugasan dan bahan pembelajaran.

## Matlamat pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Menjelaskan maksud penjanaan imej dan kegunaannya.
- Memahami keluarga model `gpt-image` serta perbezaannya daripada model DALL·E legasi.
- Membina aplikasi penjanaan imej dalam Python (dan TypeScript / .NET).
- Menyunting imej dan menerapkan kawalan keselamatan dengan metaprompt.

## Apakah itu penjanaan imej?

Model penjanaan imej menghasilkan imej daripada gesaan teks. Model moden seperti `gpt-image` dibina berasaskan teknik transformer + diffusion: model mempelajari hubungan antara teks dan imej semasa latihan, kemudian, apabila diberikan gesaan, model menghilangkan hingar daripada hingar rawak secara berulang untuk menghasilkan imej yang sepadan dengan penerangan.

Dua keluarga model imej yang terkenal ialah:

- **`gpt-image` (OpenAI)** - generasi semasa yang digunakan dalam pelajaran ini. Ia menyokong penjanaan teks-ke-imej dan penyuntingan imej (inpainting menggunakan topeng).
- **Midjourney** - model pihak ketiga yang popular dengan perkhidmatan dan aliran kerja berasaskan Discord tersendiri.

> Model imej OpenAI yang lebih lama - **DALL·E 2** dan **DALL·E 3** - ialah model legasi. DALL·E 3 tidak lagi tersedia untuk pelaksanaan baharu, dan ciri seperti `create_variation` hanya wujud dalam DALL·E 2. Gunakan model `gpt-image` untuk aplikasi baharu.

### Model `gpt-image` manakah yang patut saya gunakan?

**Semakan kitar hayat, 11 Disember 2026:** Sampel Python dan TypeScript kini menggunakan **`gpt-image-2.5-flare`**, dengan format permintaan penjanaan dan penyuntingan yang diterangkan di bawah. Flare ialah pilihan imej pantas untuk kegunaan harian; kita menggunakan kualiti sederhana dan bukannya tetapan maksimum yang lebih mahal. Migrasi ini mengelakkan penutupan terus OpenAI, tetapi tidak `gpt-image-2` menjamin tiada penamatan sehingga 11 Jun 2027 **Azure dan OpenAI terus mempunyai jadual yang berbeza.**. Azure dan OpenAI terus mempunyai jadual yang berbeza.

| Model | Nota |
| --- | --- |
| **`gpt-image-2.5-flare`** | Pilihan sampel baharu. Jadual umum Azure menyenaraikan versi `2026-09-09`, GA, dengan persaraan pada 9 September 2027; rujukan Images API mereka menyenaraikan snapshot `2026-09-08`. Semak versi dan SKU pelaksanaan yang tepat, dan jangan anggap tarikh tersebut boleh saling menggantikan. OpenAI terus menggunakan snapshot `gpt-image-2.5-flare-2026-09-08`, tanpa penutupan diumumkan dalam jadual yang disemak; ini bukan jaminan enam bulan. |
| `gpt-image-2` | Pilihan sampel terdahulu. Versi Azure `2026-04-21` akan bersara pada 21 Oktober 2027. OpenAI terus telah menamatkan penggunaannya dan akan menutupnya pada 10 Februari 2027. |
| `gpt-image-2.5-sunburst` | Satu lagi pilihan GA Azure dalam jadual. Tidak diperlukan untuk latihan ini; nilai kos dan kualitinya sebelum beralih. |
| `gpt-image-1.5` | Persaraan Azure pada 16 Jun 2027 hanya lima hari selepas tarikh akhir, bukan jaminan tiada penamatan. OpenAI terus menutupnya pada 1 Disember 2026. |
| `gpt-image-1-mini` | Azure akan bersara pada 7 April 2027; OpenAI terus menutupnya pada 1 Disember 2026. Bukan pengganti untuk tempoh ini. |
| `gpt-image-1` | Tawaran pratonton Azure bersara pada 28 Oktober 2026. Jangan gunakannya untuk pelaksanaan. |

Azure mendokumenkan Flare pada titik akhir penjanaan [v1](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) dan [titik akhir penyuntingan](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Kedua-duanya menerima `1024x1024`, `quality="medium"` dan `output_format="png"` memulangkan data imej base64. Jangan hantar parameter legasi `response_format` . Kad model [OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) mengesahkan penjanaan, penyuntingan dan inpainting untuk snapshot OpenAI terus.

Sebelum menyediakan sumber, lengkapkan [semakan kitar hayat penyedia](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), termasuk tarikh penamatan untuk pelanggan baharu, ketersediaan serantau dan kos. Format API disemak berdasarkan dokumentasi dan ujian luar talian, bukan pelaksanaan imej langsung.

**Makmal langsung masih disekat untuk tempoh semakan ini.** Tiada entri Flare dikembalikan dalam katalog serantau sumber ujian yang disemak, dan tiada model imej
dilaksanakan. Dasar imej OpenAI terus memberikan notis persaraan minimum tiga bulan,
bukan enam bulan. Arahan di bawah mengekalkan latihan penjanaan dan penyuntingan
untuk pelaksanaan yang diluluskan secara berasingan; bait PNG olok-olok
dan penjanaan teks Foundry Local tidak mengesahkan makmal imej ini.
dan penjanaan teks Foundry Local tidak mengesahkan makmal imej ini.

> **Penting:** `gpt-image` Model **memulangkan imej yang dijana sebagai** (`b64_json`)base64, bukannya URL. Kod anda menyahkod rentetan base64 menjadi bait dan menyimpannya — tiada URL imej untuk dimuat turun.

## Persediaan

Anda boleh menjalankan sampel menggunakan **Azure OpenAI dalam Microsoft Foundry** (sampel `aoai-*` atau) platform OpenAI **sampel** (platform OpenAI `oai-*` sampel).

### 1. Cipta dan laksanakan model

Untuk Azure, pilih pelaksanaan `gpt-image-2.5-flare` selepas menyemak versi, rantau dan kitar hayat yang tepat di atas. Gunakan panduan [mencipta sumber](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) jika anda belum mempunyai sumber yang serasi. Untuk OpenAI terus, sahkan akses kepada `gpt-image-2.5-flare-2026-09-08`. Permintaan imej dikenakan caj; skrip OpenAI terus membuat satu permintaan penjanaan dan satu permintaan penyuntingan.

### 2. Konfigurasikan `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Cari nilai ini pada halaman **Deployments** sumber anda dalam [portal Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Asingkan pelaksanaan imej daripada `AZURE_OPENAI_DEPLOYMENT`, yang digunakan oleh pelajaran lain untuk teks. Skrip Azure kendiri dan aplikasi TypeScript masih menerima pemboleh ubah lama sebagai nilai sandaran untuk persediaan imej sahaja yang sedia ada.

Untuk OpenAI terus, tetapkan `OPENAI_API_KEY`. Skrip ini menggunakan snapshot Flare bertarikh secara lalai; tetapkan `OPENAI_IMAGE_MODEL` hanya apabila sengaja memilih model imej serasi lain yang telah disemak kitar hayatnya.

### 3. Pasang pustaka

Cipta fail `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Kemudian cipta dan aktifkan persekitaran maya, lalu pasang:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Bina aplikasi

Cipta `app.py` dengan kod berikut. Kod ini menjana imej dan menyimpannya sebagai PNG.

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

Jalankannya dengan `python app.py`. Anda akan mendapat fail PNG yang disimpan di bawah `images/`.

> Setiap panggilan kepada `images.generate` menghasilkan imej yang berbeza untuk gesaan yang sama — model imej tidak menerima parameter `temperature` seed (yang merupakan kawalan penjanaan teks). Untuk mendapatkan variasi, panggil sahaja API sekali lagi; untuk mengurangkan variasi, jadikan gesaan anda lebih khusus.

## Menyunting imej

`gpt-image` Model **boleh menyunting** imej sedia ada: berikan imej itu, topeng **pilihan** (yang menandakan kawasan untuk diubah), dan gesaan yang menerangkan perubahan tersebut. Seperti penjanaan, hasil suntingan dipulangkan sebagai base64. Topeng mestilah PNG bersaiz kurang daripada 4 MB, mempunyai dimensi yang sama dengan imej input dan menggunakan piksel lutsinar untuk kawasan yang ingin diubah.

Jalankan contoh ini dari direktori pelajaran untuk menggunakan imej ruang rehat dan topeng sepadan dalam `images/`. Contoh ini menggunakan klien dan pelaksanaan yang sama seperti contoh penjanaan. Gunakan `images.edit`, bukannya operasi DALL-E yang telah ditamatkan `images.create_variation` ini.

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/ms/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ms/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ms/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Menetapkan batas dengan metaprompt

Selepas anda boleh menjana imej, anda memerlukan kawalan keselamatan agar aplikasi anda tidak menghasilkan kandungan yang tidak selamat atau tidak menepati identiti jenama. Metaprompt **metaprompt** ialah teks yang anda tambahkan sebelum gesaan pengguna untuk mengehadkan output model.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# pass `prompt` to client.images.generate(...)
```

Setiap imej kini dijana dalam batas yang ditetapkan oleh metaprompt. Gabungkan ini dengan penapis kandungan terbina dalam Microsoft Foundry untuk pertahanan berlapis.

## Tugasan - mari kita bantu pelajar

Pelajar Edu4All memerlukan imej untuk penilaian mereka. Bina aplikasi yang menjana imej **monumen** (anda bebas memilih monumen) yang diletakkan dalam konteks kreatif yang berbeza — contohnya, mercu tanda terkenal ketika matahari terbenam dengan seorang kanak-kanak memerhatikannya.

Cuba sendiri, kemudian bandingkan dengan penyelesaian rujukan:

- **Python (Azure) penyelesaian:** Bandingkan hasil kerja anda dengan [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Aplikasi (Azure) Python:** Terokai contoh penjanaan penuh dalam [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Aplikasi (OpenAI) Python:** Lihat contoh OpenAI terus dalam [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **Aplikasi (Azure) TypeScript:** Terokai [projek penjanaan imej](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) notebook:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) masih menggunakan laluan SDK yang lebih lama. Kontrak permintaan Flare dan masa jalankannya masih perlu disahkan; gunakan contoh v1 Python atau TypeScript untuk migrasi ini.

Untuk latihan berpandu, ikuti notebook dalam [folder Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` untuk Azure atau `oai-assignment.ipynb` untuk OpenAI.

## Syabas! Teruskan pembelajaran anda

Selepas melengkapkan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif anda!

Pergi ke pelajaran 10 untuk terus belajar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->