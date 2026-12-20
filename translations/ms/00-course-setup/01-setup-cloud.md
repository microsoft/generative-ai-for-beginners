# Persediaan Awan ☁️ – GitHub Codespaces

**Gunakan panduan ini jika anda tidak mahu memasang apa-apa secara setempat.**  
Codespaces menyediakan instance VS Code percuma berasaskan pelayar dengan semua kebergantungan telah dipasang.

---

## 1. Mengapa Codespaces?

| Manfaat | Maksudnya untuk anda |
|---------|----------------------|
| ✅ Tiada pemasangan | Berfungsi pada Chromebook, iPad, PC makmal sekolah… |
| ✅ Bekas dev yang telah dibina | Python 3, Node.js, .NET, Java sudah tersedia |
| ✅ Kuota percuma | Akaun peribadi mendapat **120 jam teras / 60 GB-jam sebulan** |

> 💡 **Petua**  
> Pastikan kuota anda mencukupi dengan cara **menghentikan** atau **memadamkan** Codespaces yang tidak aktif  
> (View ▸ Command Palette ▸ *Codespaces: Stop Codespace*).

---

## 2. Cipta Codespace (satu klik)

1. **Fork** repositori ini (bahagian atas kanan **butang Fork** butang).  
2. Dalam fork anda, klik **Code ▸ Codespaces ▸ Create codespace on main**.  
   ![Dialog yang menunjukkan butang untuk mencipta Codespace](../../../translated_images/ms/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

✅ Tetingkap VS Code dalam pelayar akan dibuka dan bekas dev mula dibina.
Ini mengambil masa **~2 minit** kali pertama.

## 3. Tambahkan kunci API anda (cara yang selamat)

### Pilihan A Rahsia Codespaces — Disyorkan

1. ⚙️ Ikon gear -> Command Pallete-> Codespaces : Manage user secret -> Tambahkan rahsia baharu.
2. Nama: OPENAI_API_KEY
3. Nilai: tampal kunci anda → Tambah rahsia

Itu sahaja—kod kami akan menggunakannya secara automatik.

### Pilihan B fail .env (jika anda benar-benar memerlukannya)

```bash
cp .env.copy .env
code .env         # fill in OPENAI_API_KEY=your_key_here
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->