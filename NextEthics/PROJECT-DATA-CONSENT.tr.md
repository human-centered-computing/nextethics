# HCC-PROJ-001 · Projeye Özgü Veri İşleme ve Etik Onay

[English](PROJECT-DATA-CONSENT.md) · [Türkçe](PROJECT-DATA-CONSENT.tr.md) · [Genel etik kuralları](GENERAL-ETHICS-RULES.tr.md)

**Sürüm 1.0, 22 Aralık 2026.** Murat Delen'in tek mevcut NextCouncil üyesi sıfatıyla bildirdiği proje standardı ve açık uygulama talimatı kaydedilmiştir; bağımsız kurul servisindeki üye/yetki ve resmî yürürlük kaydı henüz doğrulanmadı. Teknik uygulama ve canlı kabul ayrı izlenir. Temel birlikte çalışma sözleşmesinin genel kabulü, belirli proje için kişinin açık rızası değildir.

## Kural

NextProject'te her projeye özgü sürümlü etik onay formu tanımlanır. Projenin veri sorumlusu ve irtibatı, verinin hangi belirli amaçlar ve hukuki sebeple, hangi toplama yöntemiyle, hangi kategoriler ve işlemler kapsamında işleneceği, aktarım/alıcılar, erişim ve görünürlük, saklama ve imha süreleri, kişi hakları ve itiraz/geri çekme yolu açıklanır. Riskler (ör. sızıntı, yanlış erişim, yeniden tanımlama) ve alınan tedbirler anlaşılır biçimde belirtilir; rıza veri sorumlusunun güvenlik veya hukuki yükümlülüklerini kaldırmaz. Gereksiz veri istenmez. İsteğe bağlı ve bağımsız amaçlar ayrı tercihlerdir. Zorunlu hukuki işleme şartları varsa ayrıca değerlendirilir; rıza varmış gibi kullanılmaz.

Aydınlatma ve açık rıza metni ayrı düzenlenir. İlk ekranda amaç, veri, kullanım, erişenler, saklama, riskler ve kişi hakları hakkında kısa, yanıltıcı olmayan özet; **“Sözleşmenin ayrıntıları için tıklayınız”** ile tam aydınlatma ve ayrı rıza metni onaydan önce erişilebilir. Özet yasal aydınlatmanın yerini tutmaz. Seçenek başlangıçta boş, özgürce kabul/ret edilebilir, geri alma aynı ölçüde erişilebilir olmalıdır. Önceden işaretleme, sessizlik, giriş/onay sözleşmesi, proje yöneticisinin veya yapay zekânın kararı kişi rızası değildir.

## İki yol, aynı güvenlik kuralı

1. **Önceden projeye bağlı QR/bağlantı:** Güvenli NextID oturumundan sonra proje ve güncel form sürümü doğrulanır. Form görüntülenip kişi açıkça kabul edince ilgili görüş formu açılır. Onay verilmezse proje görüşü alınmaz; mümkünse ayrı, proje dışı geri bildirim yolu sunulur.
2. **Sonradan bağlanan görüş:** Yetkili kişi yalnızca bağlantı/onay talebi oluşturabilir. Kullanıcının kendisine proje, amaç, sürüm ve kapsamı açıklayan güvenli onay isteği sunulur (NextNotify/NextApproval ile yalnız gerekli bilgi; ham görüş aktarılmaz). Kişi onaylayana kadar proje üyeleri tekil içeriğe veya kimliğe erişemez; bağlantı beklemede kalır, analiz, AI kullanımı, kaynak gösterme ve proje çıktısı engellenir. Onay/ret/geri alma kullanıcıya aittir.

## Anonim toplu veriler

Önceden meşru kapsamda anonimleştirilmiş ve doğrudan/dolaylı olarak bir kişiye geri bağlanamayan toplulaştırılmış sorun istatistikleri ayrıca değerlendirilebilir. Gerçek anonim toplamın kullanım amacı hakkında bilgilendirme yapılır; proje için kişiden ayrıca izin istenmez. İzin geri çekildiğinde bundan sonraki tekil kullanım durdurulur; önceden geri döndürülemez şekilde anonimleşmiş istatistiklerden kişiye ait bir katkının ayrıştırılabileceği vaat edilmez. Küçük grup, nadir kombinasyon, serbest metin, zaman ve konumdan yeniden tanımlama riski denetlenir; gerekli hücreler bastırılır. Maskelenmiş, takma kimlikli, opak referanslı veya tekrar eşleştirilebilir kayıt anonim değildir. Onay yoksa kişiyi, hesabını, tekil özgün geri bildirimi veya kaynağı projeye özel açığa çıkarmak, eşleştirmek ya da işlemek yasaktır. Anonim sonuç üretmek bahanesiyle yetkisiz ham içeriğe erişilmez.

## Uygulama ve denetim

- İzin kaydı asgari kapsamda: proje/kurum kimliği, kişi için güvenli iç referans, amaç/işlem kapsamı, form sürümü ve içerik özeti (hash), karar ve zaman, süre, geri çekme. Talep kaydı ile verilmiş izin ayrı. Ham kişisel veri/serbest görüş NextLog'a yazılmaz.
- Her okuma, bağlama, analiz, aktarım, yayın ve AI çağrısı sunucu tarafında güncel izin kontrolünden geçer. Yetkisiz, değişmiş sürüm, başka proje/kurum/kişi, süre dolmuş, ret, iptal veya servis belirsizliğinde kapalı kalır. Formun eski sürümü ve izin geçmişi uygun erişimle korunur; kapsam değişince yeniden izin gerekir. NextShield ve NextLog asgari veriyle denetimi destekler; onay kuralları UI'ı atlayarak ihlal edilemez.
- Kurumsal etik kurul/NextCouncil proje kararı ve kişinin katılım rızası farklıdır; biri diğerinin yerini tutmaz. Genel kabul, onay formu, KVKK uyumu veya e-imza eşdeğerliği iddiası değildir.
- Kabul testleri: önceden bağlı QR onaysız/olumlu/ret; sonradan bağlama beklemede/olumlu/ret; başka kişi ve kurum; sürüm değişikliği, geri çekme, süre, servis hatası; API doğrudan erişimi; tanımlanabilir verinin sızıntı yapmaması ve yalnız gerçek anonim toplu gösterim. Sentetik kanıt, bağımsız inceleme ve canlı kabul ayrı.

**Hukuki dayanak kontrolü:** [KVKK aydınlatma tebliği](https://www.kvkk.gov.tr/Icerik/4132/aydinlatma-yukumlulugunun-yerine-getirilmesinde-uyulacak-usul-ve-esaslar-hakkinda-teblig), [açık rıza rehberi](https://www.kvkk.gov.tr/Icerik/2037/Acik-Riza-Alirken-Dikkat-Edilecek-Hususlar), [2026/347 sayılı Kurul ilke kararı duyurusu](https://www.kvkk.gov.tr/Icerik/8710/veri-sorumlulari-tarafindan-acik-riza-ve-aydinlatma-metinlerinin-ayri-ayri-duzenlenmesi-gerektigi-hakkinda-kisisel-verileri-koruma-kurulunun-18-02-2026-tarihli-ve-2026-347-sayili-ilke-kararina-iliskin-kamuoyu-duyurusu). Bu bir yazılım/etik standardıdır; projeye özgü hukuki değerlendirme ve fiilî aydınlatma metni ayrıca yetkili kişi tarafından doğrulanmalıdır.
