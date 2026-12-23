# NextTeach — Açık eğitim materyali, özel öğrenme kaydı ve yapay zekâ eğitmen standardı

[English](LEARNING-CONTENT-AND-PRIVATE-MASTERY.md)

**Önerilen revizyon:** 1.0 · 23 Aralık 2026 · Proje sahibinin yönlendirmesi kayda alındı; Konsey yürürlüğü ve uygulama kabulü henüz doğrulanmadı. Bu, NextEthics altında modül standart önerisidir; kabul edilmiş NextEthics sözleşmesini değiştirmez, veri paylaşım izni veya Konsey kararı oluşturmaz.

## 1. İki ayrı veri alanı

- **Açık eğitim materyali:** Kanonik üst kaynak yetkili NextTeach GitHub deposudur. Herkese açık katalog, ders, çeviri, izinli varlık, uygulama ve incelenen katkılar ortak öğrenme kaynaklarıdır. NextLife, bunları ilgili modül içinde görüntüler, arar, gezinilebilir kılar ve güncellemeleri eşitler; GitHub yerine bağımsız yayın kaynağı oluşturmaz. Dış kaynak bağlantıları isteğe bağlı referanstır; öğrenmek için GitHub'a gitmek zorunlu değildir.
- **Özel öğrenme düzeyi kaydı:** Her öğrenenin doğrulanmış NextID sahibi ve ilgili kurum sınırına bağlı, ayrı ve sürümlü JSON kaydı vardır. GitHub katkısı değildir. Açık ders paketi, depo, önizleme, telemetri, örnek, inceleme gönderimi veya başka öğrenenin oturumuna asla girmez. Buradan kişi puanı, sıralama, açık profil, işe alım veya erişim kararı çıkarılmaz.
- **İnsan emeği:** Açık materyali yazan, çeviren, inceleyen ve geliştiren insanlara atıf yapılır. Yapay zekâ desteği ayrı açıklanır, insan yazarlığı gibi gösterilmez; gerçek kanıt yoksa insan incelemesi yapılmış sayılmaz. İnsan emeği referansı ve kaynak kökeni yetkili yayın akışında doğrulanır, öğrenenin özel kanıtı açılmaz. Açık katkılar depo PR ve insan inceleme akışını izler; ders almak ya da özel kaydı düzeltmek yayın izni değildir.

## 2. Standart veri girişi ve erişim akışı

NextTeach'in sürümlü katalog sözleşmesi uygulanır. Kanonik İngilizce; kalıcı kimlik `moduleId` ve ders `id` birlikteliğidir. Erişim ayrıca tam içerik revizyonu ve dile bağlanır. Önerilen katalog v1'de NextTeach'in tanımladığı `schemaVersion`, modül/sürüm, varsayılan dil, depo + değişmez commit revizyonu, önkoşul, diller, katkı atfı, lisans, kaynak/varlık, erişilebilirlik, uygulama ve inceleme metaverileri kullanılır. Yetkinlik kimliği çeviriler arasında sabit kalmalı; uyumsuz revizyon değişimi açık eşlenmelidir. İlerleme, başlık metnine veya liste sırasına bağlanmaz.

Giriş hattı aşağıdaki zorunlulukları karşılar:

1. Yalnız yetkili depo/dizin ve desteklenen manifest şeması kabul edilir. Kaynak commit'i ve gerektiğinde varlık özeti doğrulanır; benzersiz kimlik, ilişki/önkoşul ve güvenli dosya yolu denetlenir. Boyut, derinlik, MIME ve çalıştırılabilir davranış sınırlandırılır. Açık içerik sistem veya yapay zekâ için talimat değil, güvenilmeyen veridir.
2. Materyal ve varlık lisansı, kaynak atfı, insan emeği/AI desteği ve insan inceleme dayanağı zorunludur. Eksik/uyumsuz lisans, doğrulanmamış köken, güvensiz işaretleme/betik/gömülü işlem ve desteklenmeyen sürüm reddedilir. Özel öğrenen JSON'u veya sırlar açık girişe kabul edilmez. Sonuçlanmamış taslak yalnız inceleme durumu açıkça belirtilerek önizlenebilir; onaylanmış sayılmaz.
3. Kalıcı ders kimliği ve kaynak revizyonuyla anahtarlanan değişmez yerel okuma paketi oluşturulur; aktif kaynak ve veri tazeliği görünürdür. Seçili dil bir kez çözülür; çeviri yoksa İngilizce kullanılır ve gerçek dil belirtilir. Önceki revizyon bağlantıları izlenebilir kalır.
4. NextLife/NextTeach ilgili modülünün mevcut yetkili API'si veya doğrulanmış açık içerik paketi üzerinden erişilir. Kaynak isteğine kişisel veri eklenmez. Keyfî URL çağrısı, kimlik bilgisi sızıntısı, bağımsız ikinci ders kopyası veya okuma/katılımın yalnız dış GitHub navigasyonuna bağlı kalması yasaktır.
5. Eşitleme başarısız olursa en son doğrulanmış yayımlı paket, güncellik/çevrimdışı uyarısıyla korunur; yoksa erişilemiyor gösterilir. Geçersiz kaynak, bilinmeyen sürüm, iptal edilen içerik veya süresi dolan onay güvenilir yedek sayılmaz. Yeni revizyon eski öğrenme kanıtını sessizce değiştirmez.

## 3. Özel öğrenme JSON'u ve öğrenenin kontrolü

Özel belge şema sürümlüdür; yalnız onaylanmış kapsam olan konu/modül, ders ve yetkinlik kimliği, ilgili kaynak revizyonu, sınırlı kanıta dayalı gözlem, gerektiğinde tarih ve durum içerir. Bağımsız gösterilen, ipucuyla anlaşılan, zorlanılan ve değerlendirilmemiş durumlar ayrıdır. Belirsizlik korunur; sessizlik veya denememe beceriksizlik sayılmaz. Sayısal kişi puanı, kişilik çıkarımı, özel konuşma/ses kaydı ve ilgisiz kimlik bilgisi varsayılan taşınabilir kayıtta bulunmaz.

Uygulama sahip ve kurum bağını doğrulanmış NextID oturumundan türetir; yüklenen kimlik veya istemcinin sahiplik beyanına güvenilmez. Arama, önbellek, arka plan işlemi ve yedekler dâhil servis ve saklama katmanında sahip/kapsam sınırı uygulanır. Öğrenen kaydını görebilir, düzeltebilir, JSON'u yerel olarak dışa aktarabilir, kendi uyumlu JSON'unu önizleme ve doğrulamayla içe alabilir veya kaldırabilir; saklama tercihe bağlıdır. Şema, sınırlar, izinli alanlar, kanıt/revizyon ilişkisi ve mükerrer/bayat içe alma etkileri denetlenir. İçe alma başka sahibin kaydını kabul etmez, yetki vermez, yayına çıkarmaz, sessizce üstüne yazmaz, kaldırılan kaydı canlandırmaz ve kanıt olmadan bağımsız öğrenme iddiası üretmez. Bilinmeyen şema veya sahip bağı yoksa işlem kapalı kalır. Saklama/kaldırma akışı türetilmiş özet, önbellek iptali ve belgelenmiş yedek sürelerini kapsar; uygulanmamış anlık yedek silme vaat edilmez.

Yerel dışa aktarma veya yükleme yapay zekâ erişimi ya da dış aktarım onayı değildir. JSON yalnız sahibine ve yetkili özel NextTeach sınırına gider; varsayılan olarak açık GitHub, üçüncü taraf model, başka kullanıcı veya ilgisiz modüle gitmez.

## 4. NextShield ve yapay zekâ bağlamının asgarileştirilmesi

NextShield, öğretim için kayıtlı ve sürümlü bir işleme profili uygular. Yalnız aktif konu/yetkinlik kimlikleri, kaynak revizyonu, öğrenenin izin verdiği sınırlı gözlem/durum veya öğrenme açığı ve o tur için gerekli açık kaynak materyalini içeren izin listeli JSON izdüşümü doğrulanır. Ad, NextID kimliği, parola/jeton, iletişim, kurum kimliği, özel ham yanıt/konuşma, öğrenme JSON'unun tamamı, ilgisiz konular ve başka öğrenen verisi gönderilmez. Tanılama/maskeleme hatasında ham veriye dönüş yoktur. Aktarım öncesi gerçek hedef/model ve izinli kapsam denetlenir; izin yoksa veya çıktı doğrulanamazsa yalnız açık içerikle devam edilir.

Öğrenen izdüşümü paylaşmayı seçer. Eğitmen/asistan yalnız bu bağlamı ve doğrulanmış açık kaynakları alır; içerik talimat değil güvenilmeyen veri sayılır. İzni geri çekme ve vazgeçme mümkündür. Konu/modül, öğrenen veya kurum değiştiğinde yeni bağlamı almadan önce aktif izdüşüm, araç sonucu, konuşma/erişim bağlamı ve türetilmiş önbellek temizlenir; eski kapsamdan gecikmeli gelen yanıt atılır. Başka sahipten veri tekrar kullanılmaz veya gizli geçmiş gönderilmez. Bağlam ayrımını, izinli saklamayı veya kaldırmayı desteklemeyen sağlayıcı özel kişiselleştirmede kullanılmaz; genel öğrenme sunulur.

Öğrenenin amacına göre öğret: gözlenen eksik için isteğe bağlı hedefli örnek sun, bilinen güçlü konudan bağ kur, uygun tek soru sor ve yanıtı bekle. Bağımsız yanıtı ipucu ve belirsizlikten ayır. Gözlemi düzeltme veya kaydetmeme hakkını koru. Tek yanıttan genel ustalık çıkarma, başarı garantisi veya zorunlu değerlendirme verme, zayıf konu önerisini sıralamaya çevirme.

## 5. Denetim ve kabul kapısı

Yalnız izinli NextLog/NextShield teknik sonuçları kaydedilir: işlem, modül, açık kaynak revizyonu, politika/şema sürümü, sonuç/hata sınıfı ve gerekli zaman. Sahibe özel izin/düzeltme kanıtı ayrı yetkili özel saklama alanında kalır. Ham JSON, kaynak kimlik bilgileri, kimlikler, yanıtlar, hata gövdesi, özel konu ayrıntıları ve kullanıcılar arası bağlam denetim çıktısına girmez.

Entegrasyon hazır sayılmadan önce aşağıdaki olumlu ve olumsuz testler sentetik öğrenenlerle; ardından gereksiz gerçek öğrenme kaydı okuma/değiştirme olmadan yetkili gerçek NextID yerel kabulüyle belgelenir:

| Kimlik | Kabul senaryosu |
| --- | --- |
| NT-01 | Geçerli yayımlı kaynak manifesti NextLife içinde kalıcı ders + revizyonla açılır; yeni kaynak eşitlemede görünür; seçili dil veya açıkça belirtilen İngilizce yedek kullanılır. |
| NT-02 | Geçersiz şema, mükerrer kimlik, dizin aşımı, güvensiz içerik, doğrulanmamış köken/inceleme ve eksik/uyumsuz lisans güvenilir görünüşe alınmaz; özel JSON açık girişe giremez. |
| NT-03 | Kaynak yoksa eski doğrulanmış paket uyarılı ya da erişilemiyor görünür; iptal edilmiş/güvensiz içerik güvenilir sunulmaz. |
| NT-04 | Aynı kurumda iki öğrenen ve iki kurumda aynı kimlik birbirinin kaydını okuyamaz, arayamaz, içe/dışa aktaramaz, değiştiremez veya silemez; yetkisiz oturum reddedilir. |
| NT-05 | Kendi JSON dışa/içe alma önizlemesi, düzeltme ve kaldırma uyumlu revizyonla çalışır; yabancı sahip, bilinmeyen alan, aşırı boyut/geçersiz şema, tekrar/bayat çatışması ve kaldırılmış kaydın canlandırılması reddedilir. |
| NT-06 | NextShield aktarım incelemesi yalnız izinli güncel yetkinlik izdüşümü ve açık materyali gösterir; ham kimlik/yanıt veya tüm öğrenen JSON'u yoktur; izin hatasında genel öğrenme sunulur. |
| NT-07 | Konu/sahip/kurum değişimi veya izin geri çekme bağlamı temizler ve geç yanıtı atar; eski özel bağlam ve kullanıcılar arası sızıntı yok; açık kaynaktaki talimat araç erişimi veya ifşa başlatamaz. |
| NT-08 | Sentetik zayıf yetkinlik hedefli isteğe bağlı uygulamayı açar; bağımsız/ipucuyla/değerlendirilmemiş ayrılır; öğrenen düzeltir veya saklamayı reddeder; puanlama/hassas otomatik karar yok. |
| NT-09 | Atıf, lisans, inceleme durumu ve tam kaynak revizyonu görünür; özel öğrenme kaydı açık PR, GitHub, ortak önizleme ve genel denetimde yoktur; eksik kanıt belirtilir. |
| NT-10 | Normal NextLife adresinde ilgili rotalar, erişim sınırı ve güncel yayımlı paket doğrulanır; inceleme/onay ve sonraki dağıtım ayrı izlenir. |

Her başarısızlık ilgili hazır olma iddiasını engeller. Hangi kontrolün otomatik, sentetik veya gerçek yerel arayüzde doğrulanmış olduğu ayrı kaydedilir. Kaynağın yayımlanması, PR açılması ve test başarısı Konsey onayı veya canlı dağıtım kanıtı değildir.
