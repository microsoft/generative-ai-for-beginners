# Depo araçları

## Müfredatı PDF olarak dışa aktarın

Node.js 22 veya üzeri bir sürüm kullanın. Depo kök dizininde şu komutu çalıştırın:

```shell
npm ci
npm run pdf:install
npm run convert
```

Linux'ta Playwright ayrıca tarayıcı sistem bağımlılıklarını gerektirebilir. Bunları
şu komutla `npx playwright install --with-deps chromium`.

Dönüştürücü, içindeki Markdown bölüm bağlantılarını `docs/_sidebar.md`, sırasıyla,
ve `pdf/readme.pdf`yazar. Şunu düzenleyin `docsifytopdf.js` içerik dosyalarını,
çıktı yolunu, yazdırma kenar boşluklarını veya medya modunu değiştirmek için. Bölümlerdeki görsellerin göreli yolları
özgün dizinlerine göre çözümlenir. Geçici HTML, hata durumunda da dâhil olmak üzere, her zaman silinir.

Dışa aktarma işleminde artık kullanılmayan
docsify-to-pdf araç zinciri yerine Markdown-it ve Playwright'ın Chromium'u kullanılır. Oluşturulan belgede JavaScript devre dışı bırakılır.

## TypeScript derslerinin bağımlılıkları

TypeScript ders uygulamaları Node.js 20 veya 22 ve üzeri bir sürüm gerektirir. Geçici olarak
yalnızca nodemon'un minimatch bağımlılığı 11. sürüme yükseltilir; çünkü nodemon 3.1.14
hâlâ 10. sürümü ister. Kilit dosyalarındaki tüm minimatch kopyalarını 11.0.10 veya
daha sonraki bir sürümde tutun; buna nodemon geçersiz kılmasının kapsamadığı glob'un geçişli bağımlılığı da
dâhildir. 11.0.6 ile 11.0.9 arasındaki sürümler şu güvenlik açığından
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
nodemon, yukarı akışta yamalı bir minimatch sürümünü desteklediğinde geçersiz kılmayı kaldırın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->