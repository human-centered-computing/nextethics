# NextArticle etik kuralları

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [Üst dizin](../README.tr.md)

İngilizce ana belgedir; bu metin Türkçe çeviridir.

Bu kurallar NextCouncil’daki NextArticle çalışma grubuna karşılık gelir ve yalnızca yetki kapsamında uygulanır. **Sürümlü kural metni NextEthics’te tutulur**; incelemeyi yetkili insanlar yapar. İnceleme kaydına kural kimliğini ve sürümünü ekle. İç etik kontrol, kurum etik kurulunun veya dergi hakemliğinin yerine geçmez. Bu tasarım standardı veri toplama, görevlendirme veya yayımlama izni vermez.

[NextArticle çalışma grubu](https://github.com/human-centered-computing/nextcouncil/blob/main/NextArticle/README.tr.md)

- [Yazar etiği](Authors/README.tr.md)
- [Hakem etiği](Reviewers/README.tr.md)

## Makale araştırma, değerlendirme ve yayın döngüsü

Aşağıdaki kurallar, dört model koşulunu benimseyen bir makale için NextArticle proje iş akışını tanımlar. Yukarıdaki yazar ve hakem etiği kurallarını tamamlar. Bu koşul iç yayın denetimidir; bilimsel bir standart değildir ve editörün, insan hakemlerin veya kurum etik kurulunun yerini tutmaz.

### NA-W01 — İnsan ihtiyacından yeniden uygulamaya

**Tartışma → uygulama → makale → eğitim → yeniden uygulama.** İnsan ihtiyaçlarını ve kararları NextAgora’da kaydet, ortaya çıkan uygulamayı sına, yalnızca kanıtın desteklediğini yaz ve ayrı NextTeach materyali hazırla. Öğrenilenleri uygulamaya geri taşı. Yeni ihtiyaçlar yeni tartışma başlatır; önceki döngünün sonucu olarak geriye dönük sayılmaz. İnsan merkezli Endüstri 5.0 ve ötesi çalışmada tasarım kararlarını yalnızca otomasyon veya işlem sayısıyla değil, etkilenen insanların karar yetkisi, insan sorumluluğu, yardım ve itiraz olanağı ve insan sonuçlarıyla gerekçelendir.

### NA-W02 — İnsan sorumluluğu, araştırma dürüstlüğü ve kaynaklar

Sorumlu insan yazar; iddiaların, katkıların atfının, düzeltmelerin ve yayın kararının sahibidir. Çıkar çatışmalarını, önemli yapay zekâ katkılarını, olumsuz sonuçları, açık sınırlılıkları, geçerli onam ve kurum etiği koşullarını kaydet. Yapay zekâ yazar veya dergi hakemi değildir. Her düzeltme döngüsünde insan geri bildirimini ve literatürü yeniden değerlendir; değişiklikle doğrudan ilgili yeni kaynaklar bulunuyorsa ekle. Başlık, yazarlar, yayın durumu, DOI veya yayınevinin/kaynağın asıl bağlantısını doğrula; kaynağın ilgili iddiayı gerçekten desteklediğini kontrol et. İlgili birincil ve yetkili kaynakları öncele. Atıf, kanıt, katılımcı verisi, ölçüm, destek veya onay uydurma; kaynakçayı ilgisiz kayıtlarla şişirme. Önemli düzeltmeleri ve karşı kanıtı görünür tut.

### NA-W03 — Kanıtı iddiadan ayır

Teknik tekrar testini (sentetik girdiler, sürümlenmiş deneme verileri, beklenen davranış, özet değerleri ve tekrar üretilebilirlik sınırları dahil), yapay zekâ destekli denetimi, gerçek işleyişte gözlenen davranışı ve ölçülen insan sonuçlarını ayrı tut. Tekrar testi yalnız sınanan davranışı gösterir; gerçek hizmetin hazır olduğunu, erişilebilirlik uygunluğunu, insan yetkilendirmesini veya faydayı kanıtlamaz. Model puanı ya da kararı kullanıcı faydasının ölçüsü değildir. Kararların, uygulamanın, kanıt dosyalarının, testlerin ve sonuçların kesin sürümlerini sabitle. Neyin sınanıp sınanmadığını, bağlam veya rollerin hangilerinin canlandırıldığını ve kanıtın tek ortamdan mı sahadan mı geldiğini açıkla. Planlanan çalışmayı, saha verisi ve onam eksiklerini sonuç olarak değil, bekliyor olarak kaydet. NextTeach materyali ve öğretim örnekleri araştırma kanıtından ayrıdır.

### NA-W04 — Aynı adayı sabitle, kaydet ve gönder

1. Anlamlı insan veya hakem geri bildiriminden sonra makaleyi güncelle; İngilizce ve Türkçe sürümlerin değişmez kaydını tut. Makalede gerçekten değişiklik yapılan her sürümün Türkçe dosyasını yetkili alıcıya özel olarak gönder.
2. Sürümü ve paylaşılmasına izin verilen kanıtı GitHub’da korumalı bir PR ile kaydet ve hakemlere göndermeden önce amaçlanan sürümün `main` dalında olduğunu doğrula. Makale commit kimliğini, kanıt dosyası manifestosunu ve paket özet değerini kaydet. `main` kaynak ve sürüm geçmişidir; web yayını veya dergi başvurusu değildir.
3. **Aynı sabit adayı ve kapsamı** gerçek ChatGPT, Gemini, Claude ve Codex değerlendirme oturumlarına ver. Yetkili makaleyi, gerçek kanıt dosyalarını ve test çıktılarını, [canlı NextAgora dizinini](https://github.com/human-centered-computing/nextagora/tree/main/NA-00000000001) ve iddiaları destekleyen değişmez kaynak konumlarını ekle. Canlı dizin gezinme içindir; sabit kanıtın yerini tutmaz. Yalnızca açık veya açıkça yetkilendirilmiş içeriği paylaş; korunan veri, sır, özel oturum bağlantısı veya izinsiz konuşma paylaşma. Bağlantının gönderilmesi, hakemin onu açtığını göstermez.
4. Bir hakeme erişilemiyorsa diğer hakemlerle ve düzeltmelerle devam et; eksik yanıtı «bekliyor» veya «erişilemiyor» olarak işaretle. Kararı taklit etme, başka yanıtı onun yerine koyma veya uydurma. Yeni bir makale sürümü tekrar değerlendirilmelidir; önceki kararlar yeni adayı onaylamaz.

### NA-W05 — Hakem kaydı ve yazar yanıtı

Her gerçek yanıt için `NextArticle/PeerReview/<manuscript-version>/<model-name>.md` altında İngilizce bir kayıt aç. Kesin aday commit’ini ve paket özet değerini, verilen değerlendirme görevini ve kanıtları, gerçekte incelenen ve incelenmeyen içeriği, model kimliği ve biliniyorsa sürümünü, özgün kararı, kaygıları ve yazar yanıtını veya bekleme durumunu yaz. Tam yanıtı, doğrulanmış karar kaydını ve editoryal özeti birbirinden ayır. Ayıklamaları açıkla; özel sağlayıcı ve oturum bağlantılarını, yetkisiz içeriği, hassas kişisel verileri ve erişim bilgilerini çıkar. Görüş ayrılıklarını, karar verilmeyen durumları ve kapsamı sakla. İzin verilen her kaydı korumalı kaynak dalına kaydedip birleştir; önceki geçmişi sessizce ezme.

### NA-W06 — Kaynak birleştirmesini açık yayın kararından ayır

NextArticle üzerinden yalnız **dört gerçek model hakemi aynı son makale sürümünü açıkça onayladığında** ve sorumlu insan yazarın değerlendirmesi ile zorunlu kanıt, hak, gizlilik ve kurum inceleme koşulları tamamlandığında yayımla. Yanıt yokluğu, koşullu veya verilmemiş karar, eski karar, düzeltme talebi, olumlu tepki veya GitHub birleştirmesi yayın onayı sayılmaz. Dört olumlu yapay zekâ değerlendirmesi de yalnızca iç gönderim öncesi kontroldür. Gerçek dergi hakemliği, dizinlenme, kabul, dergiye gönderim veya akreditasyon iddia etme; bu iş akışıyla dergiye yazma veya makale gönderme. Yayın kararının sürümlü kaydını tut ve öğrenilenleri NextTeach’e ve sonraki uygulamaya taşı.
