# NCT-EFFORT-001 · Main-branch PR effort scoring

[Türkçe](#tr)

**Revision 1.** Project-owner instruction recorded. Council enactment and software enforcement are not verified. This rule measures estimated effort for the annual NextContribution ledger only; it is not a general ranking, measured human benefit, or a permission to publish or pay.

1. Each eligible pull request actually merged into literal `main` in a Human Centered Computing repository receives one integer effort score in **1–100**. The verified human GitHub account that performed the merge assigns the score. The score is attributed to the personal account that opened the PR, not to the merger merely for merging. Pending scores are not set to zero or one by default. A PR is never counted twice.
2. **Record the score in NextContribution, `Efforts/<year>/efforts.json`** (example: `Efforts/2026/efforts.json`). GitHub’s merge timestamp in `Europe/Istanbul` determines the year. Keep the repo, PR number, opener, merger, scorer, score, merge time and revision history in the members-only ledger. The public repository contains only an empty schema template. Do not disclose personal scores or source records outside the authorized scope.
3. Use GitHub’s numeric account ID for attribution and scorer authorization. A login is display metadata only; renames do not move or split credit. Do not guess missing IDs or disclose them outside the authorized scope.
4. Assess the work using its context and evidence; do not infer effort from hours, lines of code, or PR frequency. The number is a human estimate, not measured benefit. General contribution ethics and disclosure safeguards still apply.

<a id="tr"></a>
## Ana dala birleşen PR’ın emek puanı

**Sürüm 1.** Proje sahibinin talimatı kayıt altına alınmıştır. Kurul yürürlüğü ve yazılımda uygulandığı doğrulanmış değildir. Bu kural yalnız NextContribution’ın yıllık emek hesabı içindir; genel kişi sıralaması, ölçülmüş insan faydası, paylaşım veya dağıtım yetkisi değildir.

1. Human Centered Computing depolarında gerçekten `main` dalına birleşen her uygun PR’a **1–100 arasında tek bir tam sayı emek puanı** verilir. Puanı GitHub’da birleşmeyi fiilen yapan doğrulanmış insan verir. Puan birleştirene değil **PR’ı açan kişisel hesaba** yazılır. Girilmemiş puana 0 ya da 1 atanmaz; aynı PR ikinci kez sayılmaz.
2. **Kayıt dosyası: NextContribution → `Efforts/<yıl>/efforts.json`** (örnek: `Efforts/2026/efforts.json`). Yılı GitHub birleşme zamanı belirler (`Europe/Istanbul`). Repo, PR numarası, açan/birleştiren/puanlayan hesaplar, birleşme zamanı, puan ve düzeltme geçmişi yalnız yetkili HCC üyelerinin görebildiği kayıtta tutulur. Açık repoda yalnız boş şablon yer alır.
3. Puan sahipliği ve puan verme yetkisi GitHub’ın **sayısal hesap ID’si** ile belirlenir. Kullanıcı adı yalnız gösterim içindir; ad değişikliği puanı bölmez veya başka hesaba taşımaz. Eksik ID tahmin edilmez ve ID’ler yetkili kapsam dışında yayımlanmaz.
4. Birleştiren kişi işin bağlamını ve kanıtını değerlendirir; saat, kod satırı veya PR sıklığı puanı otomatik belirlemez. Bu sayı yaklaşık bir emek değerlendirmesidir; insanlara sağlanan fayda ayrı ölçülür. [Katkı etiği ve paylaşım güvenceleri](CONTRIBUTION-ETHICS.md#tr) geçerliliğini korur.
