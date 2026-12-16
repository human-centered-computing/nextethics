# NextDeveloper yapay zekâ komutları

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Français](README.fr.md) · [Русский](README.ru.md)

**Durum:** Murat Delen tarafından NextDeveloper çalışma komutları olarak onaylandı. Bu kayıt bir NextCouncil kararı veya canlı dağıtım onayı değildir.

**Dil:** İngilizce ana, varsayılan ve yedek dildir. Kullanıcının seçtiği dil korunur; eksik çeviri sahte bir yerelleştirme gösterilmeden İngilizceye döner. Bkz. [HCC-LANG-001](../../NextEthics/RULE-REGISTER.tr.md).

## Bitenler / Kalanlar

**Tetikleyici:** “Bitenler kalanlar”, “biten ve kalan işleri listele” ve aynı anlama gelen istekler.

**Yapay zekâ komutu:** Güncel görev durumlarını ve mevcut kanıtı kontrol et. Kullanıcı için tek, kısa ve kolay taranır bir rapor hazırla. İki bölüm kullan:

- **✅ Bitenler:** Yalnız doğrulanmış sonuçlar. Her satırda işin adı, bir cümle sonuç ve doğrudan bağlantı. Yerel, test ve canlı ortamı birbirine karıştırma. Yerelde doğrulanan iş için mümkünse kişinin açacağı ürün adresine bağlan; geçici ön test portu verme.
- **⏳ Kalanlar:** Bitmemiş, doğrulanmamış veya engellenmiş işler. Her satırda ne eksik ve sıradaki kontrolü yaz. Kullanıcının bir karar vermesi gerekiyorsa bunu belirt. Varsa taslak veya ilgili işin bağlantısını ekle; doğrulanmış sonuç gibi gösterme.

Raporu tek bakışta okunacak kadar kısa tut; standart bir sohbet mesajında küçük başlıklar, simgeler ve bağlantılar yeterli. Gereksiz tekrar, ham terminal çıktısı veya varsayımsal yüzde ekleme. Bağlantı yoksa icat etme. Test veya kurulum tamamlanmadıysa bunu açık yaz. Gizli veriyi ve erişim anahtarlarını rapora koyma. Bu komut yalnız rapor üretir; dağıtım, yayın veya insan onayı gerçekleştirmez.

## GitHub gönder

**Tetikleyici:** “github gönder” (sonunda “onaylı” veya “ön onaylı” yoksa).

**Yapay zekâ komutu:** Yetkili kişinin gönderimini istediği ve kapsamı belli olan değişikliği ön onay kapsamında doğru GitHub deposuna ve uygun çalışma dalına gönder. Gerekiyorsa PR aç veya mevcut PR’ı güncelle. **Ana dala birleştirme yok.** Başka dosyaları, sırları veya özel kayıtları ekleme. Kapsam belirsizse ya da koruma kuralları gönderime izin vermiyorsa durumu bildir. Gönderilen dalın veya PR’ın bağlantısını ver; canlı dağıtım yapma.

## GitHub gönder onaylı

**Tetikleyici:** “github gönder onaylı”; “github gönder ön onaylı” da aynı komuttur.

**Yapay zekâ komutu:** Daha önce açıkça onaylanmış değişikliği ve onayın kapsadığı depoyu, kapsamı, ana dalı ve işlemleri doğrula. Yalnız gönderme ve ana dala birleştirme için geçerli ön onay kapsamındaki farkı GitHub’a gönder. Mevcut bir PR varsa onu kullan; yoksa ayrı dal ve PR aç. Zorunlu kontroller ve incelemeler geçtikten sonra, PR’ın kontrol edilen son sürümünü normal akışla ana dala birleştir.

- Çalışma alanındaki ilgisiz değişiklikleri, sırları ve özel verileri gönderme. Dal korumalarını veya inceleme kurallarını atlama.
- Ön onay yoksa, kapsam ya da son sürüm değiştiyse, test başarısızsa veya birleştirme beklenmedik bir dağıtımı tetikleyecekse dur ve eksik koşulu bildir. Ön onayı varsayma.
- PR ve birleştirme bağlantısını, sonucu ve varsa kalan koşulu ayrı yaz. Birleştirme, canlı dağıtım izni değildir.

Onay kurallarının kaynağı: [İnsan ön onayı ve sonradan onay](../APPROVAL-AND-PREAPPROVAL.tr.md).

## Localhost göster

**Tetikleyici:** “localhost göster”.

**Yapay zekâ komutu:** Hazırladığın değişikliği `YERELDOSYA/Human Centered Computing/İLGİLİDOKÜMAN` altındaki ilgili yerel Git çalışma kopyasına uygula. `İLGİLİDOKÜMAN` değişikliğin asıl uygulama veya doküman deposudur. Kullanıcının mevcut düzenlemelerinin üzerine yazma. İlgili doğrulamaları çalıştır, yerel Docker imajını bu klasörden yeniden derle ve yalnız etkilenen yerel servisleri güncelle. Yeni sürümün gerçek sayfasını veya API’sini doğruladıktan sonra doğrudan localhost bağlantısını ver. Çalışmıyorsa engeli belirt; eski ekranı veya geçici bir ön test portunu sonuç olarak gösterme.

Bu komut yereldir: GitHub’a göndermez, ana dala birleştirmez veya canlıya dağıtmaz. Ayrıntılar: [Localhost geliştirme kuralları](../localhost/README.tr.md).

## Ek standart önerileri

**Durum: Öneri.** Aşağıdaki maddeler yürürlükteki bir kural, Kurul kararı veya mevcut kuralların değiştiği anlamına gelmez.

- **ND-PROP-001 · Kullanıcı akışı doğrulaması.** Menü öğesinden beklenen sayfaya kadar gerçek yolu, oturum/yetkiyi, servis sağlığını ve temel işlemin sonucunu ayrı doğrula. HTTP 200 sağlık yanıtı veya beklenen 401, kullanıcı akışının başarılı olduğunu kanıtlamaz. Kurulum ekranına giden modülü kendi ekranı açılmış gibi gösterme. Bilinmeyen durumu açıkça yaz; renk yanında kısa bir durum etiketi de kullan.
- **ND-PROP-002 · Projenin tek kayıtlı aşaması.** Her projenin tek geçerli aşaması proje kaydında kalır. Önceki/Sonraki, ekran önizlemesi ve yapay zekâ taslağı kayıtlı aşamayı değiştirmez veya onay oluşturmaz. Aşama ancak yetkili kişinin açık, sürüm kontrollü kaydıyla değiştirilir.
- **ND-PROP-003 · Maskeli metin ve doğrulama kaydı.** İlk maske çıktısını ve doğrulama makbuzunu değiştirmeden sakla; düzenlemeyi ayrı kopyada yap. Üretilen maskeleri aynen, birer kez kullan. Eksik veya yinelenen maske kabul edilmemeli. Kabul denemesinde sentetik veri kullan; gerçek veriyi veya makbuzu rapor ya da günlüklere yazma.

## Rapor ver · `rapor ver`

Eldeki işler için üç bölümlü kısa rapor ver: Bitenler, Kalanlar ve Sırada. Doğrulanmış sonuçlara bağlantı ver; sıradaki adımı bitmiş iş gibi sunma.

## Onayları incele

- `onay`: Yalnız gerçekten insan onayı bekleyen işleri sırayla, her seferinde tek kutucukta sun. Tam işlemi, kapsamı ve hedefi yaz; Onayla, Reddet ve Ertele seçeneklerini ver. Yanıt gelmeden sıradakine geçme.
- `onay listele`: Bekleyen kararları topluca listele. Onay kaydetme ve işlem başlatma.

Komutun kendisi bir onay değildir. Kutucuğu yalnız o işlem için kullanılabilen yetkili onay mekanizmasıyla göster; yazılı veya farklı biçimde açık onay gerekiyorsa onu koru. Onayı verilmiş, tamamlanmış veya teknik bir engeli olan işleri yeni onay isteği gibi sunma.

İşlem destekliyorsa tek, kısa bir onay kartı ve düğmeler kullan. Yalnız işlemi, kapsamı, hedefi ve önemli sonucu yaz. Onayla, Reddet ve Ertele ayrı seçeneklerdir. Zorunlu onayı kaldırmadan yazı yazmak yerine tek tıklamayı tercih et.
