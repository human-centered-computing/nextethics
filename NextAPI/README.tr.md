# NextAPI kuralları

[Türkçe](README.tr.md) · [English](README.md)

## Her modülün API sözleşmesi NextAPI’de bulunur

1. NextAPI’nin modül listesi kanonik NextCatalog’dan gelir. Her modül, desteklediği API sözleşmesini kendi yayımlanmış sürümüyle birlikte NextAPI’de tanımlar. Bir modül API yayımlamıyorsa “API yayımlamıyor”; sözleşme hazırlanmamışsa “Belge eksik” gösterilir. Boş kayıt, canlı bir uç noktaymış gibi sunulmaz.
2. Her sözleşmede işlem adı, HTTP yöntemi ve yol şablonu, gerekli yetki ve kurum kapsamı, girdi/çıktı şeması, tipik hata durumları, sürüm, kaynak ve son doğrulama durumu yer alır. İç servis, dış API, test örneği ve canlı doğrulama açıkça ayrılır.
3. Örnekler sentetiktir. Parola, token, gerçek kişisel veri, gizli başlık değeri ve iç ağın özel erişim bilgisi belgede olmaz. Yetkisiz kullanıcının göremeyeceği sözleşme ayrıntısı ve yetkili iç servis işlemleri herkese açılmaz. Gerektiğinde örnek, NextShield’dan çıkan güvenli biçimi gösterir.
4. NextAPI API’ye yeni yetki vermez. Salt okunur ve güvenli denemeler açıkça tanımlanır; yazma işlemleri kendiliğinden çalıştırılmaz ve örnek istekler gerçek kayıt oluşturmaz. HTTP yanıtının alınması işlevin veya yetki kapsamının doğrulandığı anlamına gelmez.
5. API ekleme, kaldırma, kapsam veya şema değişikliğiyle NextAPI belgesi de aynı değişiklikte güncellenir. Test sonucu ve sürüm farkı ayrı tutulur. Belgeyi bakım yapan modül, eksikleri katalogda görünür kılar.

Bu, yerel ürün standardıdır; bir Konsey kararı veya erişim yetkisi oluşturmaz.

## Bağımsız modüller ve otomatik bağlantı

- Her modül kendi servisini, sürümünü ve verisini yönetir; tek başına başlatılabilir. Başka modülün veritabanına, dosyalarına veya iç sınıflarına doğrudan bağlanmaz.
- Modüller arası iletişim yalnız NextAPI’de belgelenen, sürümlü API sözleşmeleri üzerinden yapılır. Birlikte kurulumda NextSetup, tanımlanmış bağımlılığın servis adresini ve dar kapsamlı servis kimliğini otomatik hazırlar. Son kullanıcı her modül için elle adres veya anahtar girmez.
- İlgili işlem başlamadan önce kaynak ve yetki doğrulanır. Bağlı servis yoksa veya doğrulanamıyorsa yalnız bağımlı işlev kullanılamaz; modülün bağımsız işlevleri sürer. Veri uydurulmaz, kayıt kendiliğinden başka hedefe gönderilmez, yetki gevşetilmez.
- Servis sağlık kontrolü, bağlantının kurulması ve gerçek işlemin başarıyla tamamlanması ayrı durumlar olarak doğrulanır; bağımlılık arızası kişisel veri eklenmeden NextShield kurallarına uygun biçimde kaydedilir.
