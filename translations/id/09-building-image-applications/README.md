# Membangun Aplikasi Pembuatan Gambar

[![Membangun Aplikasi Pembuatan Gambar](../../../translated_images/id/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM tidak hanya digunakan untuk menghasilkan teks. Anda juga dapat membuat gambar dari deskripsi teks. Sebagai modalitas, gambar berguna di bidang MedTech, arsitektur, pariwisata, pengembangan game, pemasaran, dan lainnya. Dalam pelajaran ini, kita akan melihat model **GPT Image** yang tersedia saat ini dan membangun aplikasi pembuatan gambar.

## Pendahuluan

Pembuatan gambar memungkinkan Anda mengubah prompt dalam bahasa alami menjadi gambar. Dalam pelajaran ini, kita menggunakan keluarga model **`gpt-image`** dari OpenAI—generasi model gambar terbaru yang tersedia di **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** dan platform OpenAI. Model-model ini menggantikan model DALL·E yang lebih lama (DALL·E 2/dan 3 sudah usang).

Sepanjang pelajaran ini, kita menggunakan sebuah perusahaan rintisan fiktif bernama **Edu4All**, yang membangun perangkat pembelajaran. Timnya ingin membuat ilustrasi untuk tugas dan materi belajar.

## Tujuan pembelajaran

Di akhir pelajaran ini, Anda akan mampu:

- Menjelaskan apa itu pembuatan gambar dan kegunaannya.
- Memahami keluarga model `gpt-image` dan perbedaannya dari model DALL·E yang sudah usang.
- Membangun aplikasi pembuatan gambar dengan Python (dan TypeScript / .NET).
- Mengedit gambar dan menerapkan pembatasan keselamatan dengan metaprompt.

## Apa itu pembuatan gambar?

Model pembuatan gambar membuat gambar dari prompt teks. Model modern seperti `gpt-image` dibangun dengan teknik transformer + difusi: model mempelajari hubungan antara teks dan gambar selama pelatihan, lalu, berdasarkan prompt, secara iteratif "menghilangkan derau" dari derau acak hingga terbentuk gambar yang sesuai dengan deskripsi.

Dua keluarga model gambar yang dikenal luas adalah:

- **`gpt-image` (OpenAI)** —generasi terbaru yang digunakan dalam pelajaran ini. Model ini mendukung pembuatan gambar dari teks dan pengeditan gambar (inpainting dengan mask).
- **Midjourney** —model pihak ketiga populer dengan layanan dan alur kerja berbasis Discord sendiri.

> Model gambar OpenAI yang lebih lama— **DALL·E 2** dan **DALL·E 3** —sudah usang. DALL·E 3 tidak lagi tersedia untuk deployment baru, dan fitur seperti `create_variation` hanya tersedia di DALL·E 2. Gunakan model `gpt-image` untuk aplikasi baru.

### Model `gpt-image` mana yang sebaiknya saya gunakan?

**Tinjauan siklus hidup, 11 Desember 2026:** Contoh Python dan TypeScript kini menggunakan **`gpt-image-2.5-flare`**, dengan format permintaan pembuatan dan pengeditan yang dijelaskan di bawah. Flare adalah opsi gambar cepat untuk penggunaan sehari-hari; kita menggunakan kualitas sedang, bukan pengaturan maksimum yang lebih mahal. Migrasi ini menghindari penghentian langsung OpenAI `gpt-image-2` tetapi tidak **menjamin bebas dari penghentian hingga 11 Juni 2027**. Azure dan OpenAI langsung memiliki jadwal yang berbeda.

| Model | Catatan |
| --- | --- |
| **`gpt-image-2.5-flare`** | Pilihan baru untuk contoh. Jadwal umum Azure mencantumkan versi `2026-09-09`, GA, masa pensiun 9 September 2027; referensi Images API-nya mencantumkan snapshot `2026-09-08`. Periksa versi deployment dan SKU yang tepat, jangan menganggap tanggal-tanggal tersebut dapat dipertukarkan. OpenAI langsung menggunakan snapshot `gpt-image-2.5-flare-2026-09-08`, tanpa penghentian yang diumumkan dalam jadwal yang diperiksa; ini bukan jaminan enam bulan. |
| `gpt-image-2` | Pilihan sebelumnya untuk contoh. Versi Azure `2026-04-21` akan dihentikan pada 21 Oktober 2027. OpenAI langsung telah mencabut dukungannya dan akan menghentikannya pada 10 Februari 2027. |
| `gpt-image-2.5-sunburst` | Opsi GA Azure lainnya yang tercantum dalam jadwal. Tidak diperlukan untuk latihan ini; evaluasi biaya dan kualitasnya sebelum beralih. |
| `gpt-image-1.5` | Masa pensiun Azure pada 16 Juni 2027 hanya memberi jeda lima hari setelah batas waktu, bukan jaminan bebas dari penghentian. OpenAI langsung menghentikannya pada 1 Desember 2026. |
| `gpt-image-1-mini` | Azure akan menghentikannya pada 7 April 2027; OpenAI langsung menghentikannya pada 1 Desember 2026. Bukan pengganti untuk periode ini. |
| `gpt-image-1` | Penawaran pratinjau Azure dihentikan pada 28 Oktober 2026. Jangan lakukan deployment. |

Azure mendokumentasikan Flare pada endpoint [pembuatan v1](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) dan [endpoint pengeditan](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Keduanya menerima `1024x1024`, `quality="medium"` dan `output_format="png"` mengembalikan data gambar base64. Jangan kirim parameter lama `response_format` . Kartu model [OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) mengonfirmasi dukungan pembuatan, pengeditan, dan inpainting untuk snapshot OpenAI langsung.

Sebelum menyediakan sumber daya, lakukan [tinjauan siklus hidup penyedia](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), termasuk tanggal penghentian untuk pelanggan baru, ketersediaan regional, dan biaya. Format API diperiksa berdasarkan dokumentasi dan pengujian offline, bukan deployment gambar langsung.

**Lab langsung masih diblokir selama periode peninjauan ini.** Entri Flare tidak
ditemukan dalam katalog regional sumber daya pengujian yang diperiksa, dan tidak ada model gambar yang di-
deploy. Kebijakan gambar OpenAI langsung memberikan pemberitahuan penghentian minimum tiga bulan,
bukan enam bulan. Petunjuk di bawah ini mempertahankan latihan pembuatan dan
pengeditan untuk deployment yang disetujui secara terpisah; baik byte PNG tiruan
maupun pembuatan teks Foundry Local tidak memverifikasi lab gambar ini.

> **Penting:** `gpt-image` Model mengembalikan gambar yang dihasilkan sebagai **base64** (`b64_json`), bukan sebagai URL. Kode Anda mendekode string base64 menjadi byte lalu menyimpannya—tidak ada URL gambar yang perlu diunduh.

## Penyiapan

Anda dapat menjalankan contoh dengan **Azure OpenAI di Microsoft Foundry** (contoh `aoai-*` atau) platform OpenAI **contoh** (atau `oai-*` contoh).

### 1. Buat dan deploy model

Untuk Azure, pilih deployment `gpt-image-2.5-flare` setelah memeriksa versi, wilayah, dan siklus hidup yang tepat di atas. Gunakan panduan [membuat sumber daya](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) jika Anda belum memiliki sumber daya yang kompatibel. Untuk OpenAI langsung, pastikan Anda memiliki akses ke `gpt-image-2.5-flare-2026-09-08`. Permintaan gambar dikenai biaya; skrip OpenAI langsung mengirim satu permintaan pembuatan dan satu permintaan pengeditan.

### 2. Konfigurasikan `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Temukan nilai-nilai ini di halaman **Deployments** sumber daya Anda di [portal Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Pisahkan deployment gambar dari `AZURE_OPENAI_DEPLOYMENT`, yang digunakan pelajaran lain untuk teks. Skrip Azure mandiri dan aplikasi TypeScript masih menerima variabel lama sebagai opsi cadangan untuk penyiapan yang hanya menggunakan gambar.

Untuk OpenAI langsung, tetapkan `OPENAI_API_KEY`. Secara default, skrip menggunakan snapshot Flare bertanggal; tetapkan `OPENAI_IMAGE_MODEL` hanya jika memang sengaja memilih model gambar lain yang kompatibel dan telah ditinjau siklus hidupnya.

### 3. Instal pustaka

Buat `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Lalu buat dan aktifkan lingkungan virtual, kemudian instal:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Membangun aplikasi

Buat `app.py` dengan kode berikut. Kode ini menghasilkan gambar dan menyimpannya sebagai PNG.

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

Jalankan dengan `python app.py`. Anda akan mendapatkan PNG yang disimpan di `images/`.

> Setiap pemanggilan `images.generate` menghasilkan gambar yang berbeda untuk prompt yang sama—model gambar tidak menerima parameter `temperature` yang sama (seperti kontrol pembuatan teks). Untuk mendapatkan variasi, cukup panggil API lagi; untuk mengurangi variasi, buat prompt Anda lebih spesifik.

## Mengedit gambar

`gpt-image` Model **dapat mengedit** gambar yang sudah ada: berikan gambar, **mask** (opsional yang menandai area yang akan diubah), dan prompt yang menjelaskan perubahan. Seperti pada pembuatan gambar, hasil edit dikembalikan sebagai base64. Mask harus berupa PNG berukuran kurang dari 4 MB, memiliki dimensi yang sama dengan gambar masukan, dan menggunakan piksel transparan untuk area yang akan diubah.

Jalankan contoh ini dari direktori pelajaran untuk menggunakan gambar lounge dan mask yang sesuai di `images/`. Contoh ini menggunakan klien dan deployment yang sama seperti contoh pembuatan gambar. Gunakan `images.edit`, bukan operasi DALL-E yang sudah dihentikan `images.create_variation` .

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
  <img src="../../../translated_images/id/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/id/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/id/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Menetapkan batasan dengan metaprompt

Setelah dapat membuat gambar, Anda memerlukan pembatasan agar aplikasi tidak menghasilkan konten yang tidak aman atau tidak sesuai dengan citra merek. Sebuah **metaprompt** adalah teks yang ditambahkan di awal prompt pengguna untuk membatasi keluaran model.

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

Kini setiap gambar dihasilkan dalam batasan yang ditetapkan oleh metaprompt. Padukan ini dengan filter konten bawaan Microsoft Foundry untuk pertahanan berlapis.

## Tugas—mari bantu siswa

Siswa Edu4All membutuhkan gambar untuk penilaian mereka. Bangun aplikasi yang menghasilkan gambar **monumen** (monumen apa pun pilihan Anda) dalam berbagai konteks kreatif—misalnya, bangunan terkenal saat matahari terbenam dengan seorang anak yang sedang memandanginya.

Cobalah sendiri, lalu bandingkan dengan solusi referensi:

- **Python (Azure) solusi:** Bandingkan hasil kerja Anda dengan [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) aplikasi:** Jelajahi contoh pembuatan lengkap di [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) aplikasi:** Lihat contoh OpenAI langsung di [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) aplikasi:** Jelajahi [proyek pembuatan gambar](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) notebook:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) mempertahankan jalur SDK yang lebih lama. Kontrak permintaan Flare dan runtime-nya masih perlu divalidasi; gunakan contoh Python atau TypeScript v1 untuk migrasi ini.

Untuk latihan terpandu, kerjakan notebook di [folder Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` untuk Azure atau `oai-assignment.ipynb` untuk OpenAI.

## Kerja bagus! Lanjutkan pembelajaran Anda

Setelah menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif Anda!

Lanjutkan belajar ke pelajaran 10.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->