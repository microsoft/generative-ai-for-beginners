# Penyiapan Cloud ☁️ – GitHub Codespaces

**Gunakan panduan ini jika Anda tidak ingin memasang apa pun secara lokal.**  
Codespaces menyediakan instans VS Code gratis berbasis browser dengan semua dependensi yang sudah terpasang.

---

## 1.  Mengapa Codespaces?

| Manfaat | Artinya bagi Anda |
|---------|----------------------|
| ✅ Tanpa instalasi | Berfungsi di Chromebook, iPad, PC laboratorium sekolah… |
| ✅ Kontainer pengembangan siap pakai | Python 3, Node.js, .NET, dan Java sudah tersedia |
| ✅ Kuota gratis | Akun pribadi mendapatkan **120 jam inti / 60 GB-jam per bulan** |

> 💡 **Tips**  
> Jaga kuota Anda agar tetap tersedia dengan cara **menghentikan** atau **menghapus** Codespaces yang tidak aktif  
> (Lihat ▸ Palet Perintah ▸ *Codespaces: Hentikan Codespace*).

---

## 2.  Buat Codespace (satu klik)

1. **Fork** repositori ini (kanan atas **tombol Fork** tombol).  
2. Di fork Anda, klik **Code ▸ Codespaces ▸ Create codespace on main**.  
   ![Dialog yang menampilkan tombol untuk membuat codespace](../../../translated_images/id/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

✅ Jendela VS Code di browser akan terbuka dan kontainer pengembangan mulai dibuat.
Proses ini memerlukan **~2 menit** pada kali pertama.

## 3. Tambahkan kunci API Anda (dengan cara yang aman)

### Opsi A: Secrets Codespaces — Disarankan

1. ⚙️ Ikon roda gigi -> Palet Perintah-> Codespaces : Kelola secret pengguna -> Tambahkan secret baru.
2. Nama: OPENAI_API_KEY
3. Nilai: tempelkan kunci Anda → Tambahkan secret

Selesai—kode kami akan menggunakannya secara otomatis.

### Opsi B: file .env (jika Anda benar-benar memerlukannya)

```bash
cp .env.copy .env
code .env         # fill in OPENAI_API_KEY=your_key_here
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->