# NextShield kuralları

[Türkçe](README.tr.md) · [English](README.md)

## Maskeleme ve temiz çıktı

1. Bir modül, veri kaydetmeden veya paylaşmadan önce amaca uygun NextShield maskeleme tipini seçer. Mümkün olduğunda ham veriyi hiç göndermez; yalnız izinli teknik koda dayalı bir çıktı ister. Maskeleme için ham veri gerçekten gerekiyorsa en az kısmı yalnız yetkili ve güvenli NextShield girişine gönderir.
2. İşleme tipi hizmet tarafından doğrulanır: güvenli teknik alanları seçme, uygun dahili ekranda maskeleme, ya da izin verilmeyen alanı tamamen çıkarma. Takma ad veya kısmi maske her zaman anonimleştirme değildir; böyle bir çıktı kendiliğinden açık paylaşım için uygun sayılmaz.
3. Çağıran modül yalnız NextShield’ın doğrulanmış temiz yanıtını kullanır. Ham istek, ham yanıt, hata metni, kişisel tanımlayıcılar veya anahtarlar uygulama kayıtlarına, NextLog’a ya da GitHub’a düşmez. Maske başarısızsa, tip bilinmiyorsa veya çıktı doğrulanamıyorsa paylaşım durur; ham veriyle devam edilmez.
4. NextLog için varsayılan teknik olay; modül, sabit hata kodu, seviye, hizmet/işlem, dönüş durumu, sürüm ve kayıt zamanıyla sınırlıdır. GitHub’a isteğe bağlı paylaşımda yalnız önizlenen teknik özet kullanılabilir; tam saat yerine UTC tarihi verilir ve kullanıcı gönderimi onaylar.
5. NextShield’ın kendi teşhis kaydı işlem türü, politika sürümü ve başarı/hata durumu gibi kişisel olmayan teknik alanlarla sınırlıdır. Ham girdi, tarayıcıda veya hizmette yeni bir iz olarak bırakılmaz.

## Modül profilleri ve çıktı biçimi

- Her modül, ihtiyacını ve hangi alanların korunması gerektiğini tarif ederek NextShield’a sürümlü bir maskeleme profili ekler. Profili NextShield’da gözden geçirip kaydetmeden çağrı yapılamaz. Çağıran modül yalnızca onaylı profil adını ve desteklenen çıktı biçimini seçebilir; istek içinde yeni izinli alan, desen veya kural dayatamaz.
- **Metin** yanıtı, profilin maskelediği metni döndürür. Desen temelli maskeleme tek başına kişinin belirlenemeyeceği anlamına gelmez. **JSON** yanıtı ise sadece profilin izin verdiği alanları ve veri tiplerini taşır; tanımsız alanlar, dinamik anahtarlar, eşleşmeyen değerler ve kişisel tanımlayıcılar olduğu gibi aktarılmaz.
- İstek ve yanıt boyutu, veri derinliği ve kabul edilen biçimler sınırlıdır. Bilinmeyen profil, desteklenmeyen biçim veya hatalı JSON reddedilir. Modül yalnız doğrulanmış yanıtı kullanır; hata durumunda girdi yeniden gönderim, kayıt veya dış paylaşım için açığa çıkmaz.
- Her profil için sentetik örneklerle alan izinleri, hatalı veri, kişisel veri içeren alan adları ve temiz çıktı doğrulanır. Sadece maskeleme işleminin türü, profil sürümü ve sonucu teknik kayda yazılabilir.

Bu belge yerel ürün tasarım standardıdır. Konsey kararı ya da veri işleme yetkisi oluşturmaz.
