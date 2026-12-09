# Depo araçları

## Müfredatı PDF'ye aktar

Node.js 22 veya üzerini kullanın. Depo kök dizininden şu komutu çalıştırın:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linux'ta Playwright ayrıca tarayıcı sistem bağımlılıklarını gerektirebilir. Bunları
`npx playwright install --with-deps chromium` ile yükleyin.

Dönüştürücü, `docs/_sidebar.md` içindeki Markdown bölüm bağlantılarını sırasıyla okur
ve `pdf/readme.pdf` dosyasını yazar. İçerik dosyalarını, çıktı yolunu, yazdırma kenar boşluklarını veya medya modunu değiştirmek için `docsifytopdf.js` dosyasını düzenleyin. Göreli bölüm görselleri
özgün dizinlerinden çözümlenir. Geçici HTML, hata durumunda bile her zaman kaldırılır.


Dışa aktarma, kullanım ömrü sona ermiş docsify-to-pdf araç zinciri yerine Markdown-it ve Playwright'ın Chromium'unu kullanır.
Oluşturulan belgedeki JavaScript devre dışı bırakılır.

## TypeScript ders bağımlılıkları

TypeScript ders uygulamaları Node.js 20 veya 22 ve üzerini gerektirir. nodemon'ın
minimatch bağımlılığını geçici olarak yalnızca 11.0.8 veya üzeri bir sürüme
sabitler; çünkü nodemon 3.1.14 hâlâ güvenlik açığı bulunan 10. sürümü ister. nodemon
üst akışta yamalanmış bir minimatch sürümünü desteklediğinde bu geçersiz kılmayı kaldırın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->