[English](README.md) · [Türkçe](README.tr.md)

# NextDesign: Önizlemede eksik bağlantıyı işaretleme

Bağlantısı eksik veya doğrulanmamış bir modül için örnek veriyle tasarım yapıyorsan, ilgili örneğin yanına küçük kırmızı bir etiket koy. Yalnız modülün standart adı görünsün: örneğin **NextMessage**. Ana cümle doğal kalsın. Parantez ya da tekrar eden açıklama ekleme. Etiketin anlamını erişilebilir ad ve kısa bir araç ipucuyla açıkla; gerçek servis kesintisi gibi algılanmamalı. Yüksek kontrastı, dar ekranı ve sağdan sola okuma yönünü gözet.

Örnek: “Üç yeni mesajın var.” **NextMessage** (arayüzde modül adı kırmızı).

Örneği yalnız geliştirme önizlemesinde göster. Normal ekranda örnek sayacı, mesajı, onayı veya işlemi gerçek veri gibi sunma. Beklenen kullanım durumlarını gösterirken ilgisiz denetimleri bozma. Geliştiriciye aktarırken hangi bağlantının eksik olduğunu ve gerçek akışta neyin doğrulanacağını belirt.

[NextDeveloper: Uygulama ve kabul kuralı](../NextDeveloper/README.tr.md)

## Ortak modül gezinme standardı

- Menüde modül adına tıklanınca `/<modül-kimliği>` adresindeki **Genel bakış** açılır. Araya zorunlu bileşen ekranı girmez.
- Bileşenler alt menüde gerçek adlarıyla görünür. Liste `/<modül-kimliği>/bilesen`, numaralı sayfalar `/<modül-kimliği>/bilesen1`, `bilesen2` gibi tire kullanmayan adreslerle açılır. Önceden paylaşılmış adresler mümkün olduğunda çalışmaya devam eder.
- Türkçe arayüzde modül üst başlığındaki sloganlara cümle düzeni uygula: ilk harf büyük, sonraki sözcükler küçük; özel adları ve kısaltmaları koru.
- Teknik destek ve eğitim geçişi için [NextTeach standardını](../NextTeach/README.tr.md#modül-eğitimleri-ve-erişim-standardı) kullan.
