# İnsan Merkezli Bilişim kural kaydı

[English](RULE-REGISTER.md) · [Türkçe](RULE-REGISTER.tr.md)

Bu kayıt insanın teyit ettiği proje standardını, yürürlükteki Kurul kararından ayırır. Depoda yayımlamak tek başına kuralı yürürlüğe sokmaz ve uygulamada denetlendiğini göstermez.

| Kural / sürüm | Kapsam | İnsan onayı | Kurul yürürlüğü |
| --- | --- | --- | --- |
| HCC-LANG-001 / 2 | İnsan Merkezli Bilişim genelinde: arayüzler, kamuya açık belgeler ve hikâyeler | Proje standardı olarak teyit edildi | Doğrulanmış Kurul kararı bu kayıtta yok |
| HCC-GOV-001 / 1 | Kural önerilerini kaydetme ve yürürlüğe alma | Öneri kaydedildi; resmî karar kaydedilmedi | Beklemede; yeni bir yürürlükteki Kurul kuralı değil |
| HCC-RES-001 / 1 | SCIE hedefli araştırma, gönderim ve tartışma turu sınırı | Proje sahibi yönlendirmesi kaydedildi | Kurul yürürlüğü doğrulanmadı |
| HCC-PROJ-001 / 1 | Projeye özgü kişisel veri erişimi ve işleme | Mevcut tek üyenin açık talimatı kaydedildi | Bağımsız yürürlük kaydı doğrulanmadı |
| NCT-LOCAL-001 / 1 | Kurum içi emek kanıtı; puan ve coin yok | Proje sahibi yönlendirmesi kaydedildi | Kurul yürürlüğü doğrulanmadı |

## HCC-LANG-001: Varsayılan dil ve desteklenen diller

İngilizce ana dil, varsayılan dil ve çeviri eksikse kullanılan yedek dildir. Standart **İngilizce dahil toplam on dil** kapsar: İngilizce (`en`), Türkçe (`tr`), Almanca (`de`), Arapça (`ar`), Kurmancî (`ku`), İspanyolca (`es`), Japonca (`ja`), Basitleştirilmiş Çince (`zh-CN`), Fransızca (`fr`) ve Rusça (`ru`). Kullanıcı desteklenen dili seçebilir. Arapça sağdan sola gösterilir. İngilizceye dönülen içerik çevrilmiş gibi gösterilmez. Mevcut dosya adları bu kayıtla değiştirilmez. Bu, proje genelinde bir hedeftir; her modülde on dilin hazır olduğu anlamına gelmez. Arayüz, belge ve hikâye desteğini her modülde ayrı doğrula; eksikleri açıkça bildir. Mevcut kamuya açık bağlantıları koru. İkinci sürüm birinci sürümün yerini alır; ilk sekiz dilli liste depo geçmişinde korunur. Mevcut zh-Hans dil kodu, Basitleştirilmiş Çince için geçerli bir diğer koddur; on birinci dil oluşturmaz.

## HCC-GOV-001: Öneri kaydı ve onay kanıtı

Yeni bir kural belirlendiğinde kapsamı, önerilen sürümü ve insan onayı durumu kaydedilir. Öneri kayda girince yürürlüğe girmez. Yalnızca yetkili insanın tam o kapsam ve sürüm için verdiği açık karar yürürlüğe alma dayanağıdır. Sessizlik, genel araç izni, birleştirme ve yapay zekâ önerisi onay değildir.

[Kurul karar akışına](../NextCouncil/COUNCIL-DECISIONS.tr.md) göre yetkili NextCouncil karar kaydı ve sürümü, karar sahibinin yetkisi, görünürlük ve yürürlük süresi doğrulanır. Önceki sürümler korunur; onay ve sahadaki uygulama ayrı izlenir. Kamuya yalnız paylaşımı onaylı bilgiler yazılır. Özel konuşmalar, kişisel veriler ve kısıtlı kanıtlar yayımlanmaz. Onay yoksa veya doğrulanamıyorsa kayıt beklemede kalır.

### İnsan Konseyi faaliyete geçene kadar geçici uygulama

Güncel proje talimatına göre önceden görünür kılınan, düşük riskli ve geri alınabilir bir pilot, belirtilen inceleme süresinde yetkili bir insan itiraz etmezse **geçici olarak** uygulanabilir. Başlamadan önce kapsamı, sorumluyu, inceleme sonunu, geri alma adımını, bitiş tarihini ve görünür itiraz yolunu kaydet. Durumu **geçici — insan onayı kaydedilmedi** olarak göster; yürürlükteki Kurul kuralı gibi sunma. İtiraz pilotu durdurur ve geri alma adımını başlatır. Süre dolunca veya Konsey faaliyete geçince geçici yol sona erer. Bundan sonra bağlayıcı kuralı Konsey açıkça kabul eder, reddeder veya yeniden düzenler.

Bu geçici talimat önemli sonuçlar doğuran işlemleri, canlı dağıtımı, yetki veya kimlik değişikliğini, izinli kitle dışına paylaşımı, özel bilgi açıklamayı, geri alınamaz değişiklikleri veya güvenlik kurallarına aykırı işlemleri yetkilendirmez. Bunlar için geçerli açık yetki gerekir. İtiraz olmaması olumlu onay sayılmaz.

### İnsan kararı: birbirini dışlayan üç durum, sırayla işleyen adımlar değil

| Durum | Anlamı ve sonucu |
| --- | --- |
| `HUMAN_APPROVED` | Yetkili insan bu kapsamı ve tam bu sürümü açıkça onayladı. Geçerlilik süresinde ve aynı kapsamda rutin olarak yeniden onay istenmez. Yetki ve karar dayanağı kaydedilir; uygulama denetlenir. Süre bitimi, iptal ve daha yeni ret dikkate alınır. Önemli sonuç doğuran işleme ayrıca gereken onayın yerini tutmaz. |
| `NO_HUMAN_DECISION` | Ne onay ne ret kaydedildi. Konsey faaliyete geçene kadar yalnız yetkili insan sahibinin belirlediği, kapsamı açık bir kural yukarıdaki görünür, süreli, düşük riskli ve geri alınabilir pilot yoluna girebilir. Yapay zekâ önerisi sessizlikten yetki kazanmaz. Kararsızlık, onaydan ayrı görünür. |
| `HUMAN_REJECTED` | Reddedilen sürümü uygulamayı durdur. Gerekçeyi yetkili kayda işle; geçici etkileri incele ve geri al. Düzeltilecekse yeni sürüm aç. Reddedilen sürümü sessizce canlandırma. |

Bu durumlar belirli bir anda aynı sürüm için birbirini dışlar. Değişen kural yeni sürümdür; önceki sürümün kararı devralınmaz. Daha yeni geçerli ret, eski onaya üstün gelir. NextCouncil’in mevcut yetkisi ve yürürlük, hesap verebilirlik ve yayımlama kontrolleri değişmez.

## HCC-RES-001: SCIE hazırlığı ve tartışma turları

[Hazırlık, yazara gönderim eşiği, NextAgora duraklatması ve 1.000 tur üst sınırı](../docs/governance/SCIE-RESEARCH-AND-RELEASE-GATE.tr.md). Bu kayıt dış yayın, hakem görevi veya duraklatılmış bir tartışmayı başlatmaz.

## HCC-AI-001: Karşılıklı gelişim

[Genel Etik Kuralları’nda kayıtlı öneri](GENERAL-ETHICS-RULES.tr.md). Murat Delen’in yönlendirmesi kaydedildi; Konsey kararı ve yürürlük tarihi henüz yok.

## HUMANAI-OVERSIGHT-001: İnsan denetimi ve HumanAI doğrulaması

[Sürüm 1](HUMANAI-OVERSIGHT.tr.md). Proje sahibinin yönlendirmesi kayıtlıdır; Kurul yürürlüğü ve yazılımda uygulama doğrulanmamıştır.

[Projeye Özgü Veri İşleme ve Etik Onay (HCC-PROJ-001)](PROJECT-DATA-CONSENT.tr.md)

## NextShield: Veri maskeleme ve temiz çıktı

[NextShield kuralı](../NextShield/README.tr.md): Modül amaca uygun işlemi seçer; yalnız NextShield’ın doğrulanmış temiz yanıtı kullanılır. İşlem başarısızsa ham veri kayıt veya paylaşım yoluna dönmez.

## NextAPI: Her modülün API sözleşmesi

[NextAPI kuralı](../NextAPI/README.tr.md): Tüm modüller NextAPI’de görünür. Sözleşme, yetki, sürüm, sentetik örnek ve doğrulama durumu belgelenir; eksik veya iç hizmet canlı, herkese açık bir deneme olarak gösterilmez.

## NCT-LOCAL-001: Kurum içi emek kanıtı

[Kurum içi emek kanıtı](../NextContribution/LOCAL-EFFORT-EVIDENCE.tr.md)
