# Localhost’ta Çalışan Geliştirici Kuralları

[English](README.md)

## Tek kaynak, tek localhost adresi

Her modülü belirlenen kanonik Git klasöründen derle. Depoyu, dalı, commit’i, paket kimliğini ve tam adresi kaydet. Sonucu kullanıcının gerçek NextLife localhost adresinden tarayıcıda doğrula. Başka kopya, eski paket ve ayrı porttaki ön test, teslim değildir. Korunan mevcut değişiklikleri silme. Geçici dosyaları, testleri ve raporları kullanıcının belirlediği çalışma alanında tut.

Değişiklikleri modülün kendi Git çalışma kopyasına uygulayın ve yerel düzenlemelerin üzerine yazmadan ilgili dalı eşitleyin. NextLife Java arka ucunu, NextDesign ortak Angular arayüzünü yönetir. ChatGPT taslakları için ayrılan `CHATGPT`, Gemini taslakları için ayrılan `GEMINE` klasörünü kullanın. Ayrı çalışma kökleri oluşturmayın, taslak veya arşivlerden derlemeyin.

## Zorunlu teslim kuralı: “Localhost’ta göster”

“Localhost’ta göster”, kullanıcının kendi Mac’indeki çalışan `http://nextlife.localhost/` ürününü ve ilgili gerçek sayfayı ifade eder (Çalışma Alanım için `/home`). Değişikliği kullanıcının Human Centered Computing klasöründeki ilgili modülün asıl kaynak koduna işle. Ortak arayüz ve yerleşim değişikliğinin sahibi NextDesign’dır. Normal yerel Docker paketini bu kaynaktan derle ve mevcut adreste çalıştır. Taslak klasörlerinde yalnızca taslak, test ve yedek tut.

Ayrı önizleme, başka port veya bilgisayar, çalışan konteynere elle dosya kopyalama ya da geçici değişiklik teslim yerine geçmez. Kaynak ve Docker paketi belirlenmeden, görünür sonuç gerçek adreste doğrulanmadan “uygulandı” deme. Yalnız önizleme varsa veya erişim/oturum doğrulamayı engelliyorsa neyin sınandığını ve neyin açık kaldığını belirt. Localhost talebi GitHub’a gönderme veya ana dala birleştirme onayı değildir.

## Kullanıcıya gösterim

Modül değiştiğinde doğrulanmış gerçek localhost bağlantısını sonuçla birlikte ver. NextAPI gibi alanlarda bir ön test adresini ürün bağlantısı gibi sunma. Canlı durum, izole test ve hazır olmayan bağımlılıkları ayrı göster.

## Ön onayla GitHub’a gönderme ve birleştirme

İnsan, belirli değişikliği GitHub’a gönderme ve ana dala birleştirme için önceden onayladıysa, kodu yetkili depoda doğrula ve zorunlu testleri çalıştır. Kapsam, hedef depo ve dal ile geçerli onay eşleşiyorsa değişikliği normal PR sürecinden gönder ve gerekli kontroller geçince ikinci bir onay istemeden birleştir. Korumaları veya bağımsız inceleme şartını atlama.

Yeni kapsam, beklenmeyen otomatik dağıtım, başarısız kontrol veya değişen onay koşulu varsa dur. Açık kalan PR’ı sırf listeyi boşaltmak için birleştirme. Hazırlık, PR, birleştirme ve dağıtım durumlarını ayrı bildir.

## Docker, NextSetup ve kanıt

- Lokal geliştirme ile kurum kurulumu ayrı işlerdir. Bir modülün yerelde elle başlaması, NextSetup’ın o modülü kurabildiğini kanıtlamaz. Kurucu, onaylı GitHub sürümü veya sabit imajla ayrı, temiz kurum profilinde sınanır.
- İki ortamda aynı onaylı kod ve davranışı etkileyen eşdeğer koşullarla aynı kullanıcı akışını çalıştır. Sürüm, yerel düzenlemeler, Docker imajı, port, veri, yetki, giriş ve servis sağlık koşullarını yaz. Deneyde özel koşul kullanıldıysa sonucu dağıtım kanıtı sayma.
- Sağlık kontrolü, erişim ve temel işlevi ayrı doğrula. Docker’da çalışan, durmuş, kurulu olmayan ve doğrulanamayan servisleri ayır. Yönetici envanterinin görünür olması kullanıcıya yetki vermez.
- Uygulayan, yeniden çalıştırılabilir kanıtı ve varsa başarısız koşuları sunar. Bağımsız kontrol, mümkünse kullanıcının açacağı gerçek adreste yapılır. Sonuç ancak belirtilen kapsam doğrulanınca “Bitti” sayılır.
- Raporu ilgili NextEvidence modül klasöründe, mevcut erişim düzeyini koruyarak kaydet. Parola, anahtar ve ham kurum verisini rapora veya GitHub’a koyma.

İnsan testinden önce davranışı etkileyen özellik bayraklarını ve ayarları kaydet. Açıklanmamış ayar, yardımcı servis, hazır imaj veya özel rota kullanma. Yerel çalışma ile aynı onaylı GitHub sürümünün temiz NextSetup kurulumunu karşılaştırmadan eşdeğerlik iddiasında bulunma.

Vaka ve kanıt: [ETH-E003 · NextEvidence / NextDeveloper / Human AI](https://github.com/human-centered-computing/nextevidence/blob/3760d3f8b252b6abb3d89fa2e89c039cd6d90bd9/evidence/nextdeveloper/human-ai/ETH-E003.md) (erişim kısıtlı).

İlgili kaynaklar: [NextDeveloper çalışma kuralları](../README.tr.md) ve [insan onayı](../APPROVAL-AND-PREAPPROVAL.tr.md).
