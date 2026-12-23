# Module integration acceptance / Modül geliştirme entegrasyon kabul kuralı

**Rule:** HCC-DEV-MODULE-001, revision 1. Project owner direction recorded on 2026-12-23. This is a development and test standard; formal NextCouncil activation and production authorization are not asserted.

## Mandatory principle

A module is not ready merely because it builds or passes isolated tests. Developers must verify its actual entry point within NextLife, preserving human access, privacy, institutional isolation and continuity. No developer or AI may bypass identity checks to make a test appear successful.

For every module and affected release:
1. Declare its exact canonical route and shared gateway/API mapping, approved NextID client and exact callback, issuer, permitted origin, expected audience, institution/tenant and role contract. Use central settings and approved NextID capabilities; never invent broad grants, use a wildcard redirect, or reuse secrets.
2. Validate authorized sign-in and return, navigation from the shared menu, refresh and direct URL entry, logout/expired session, and a second unauthorized or wrong-institution identity. Reject expired, invalid, wrong-audience and wrong-tenant tokens. Do not expose other users' data.
3. Validate API health and actual operation independently. Bounded redirects, timeouts and dependency failure must lead to a clear, accessible recovery state; unaffected services remain usable. Optional background failures must not block the portal or disguise real foreground errors. Clear stale protected data on loss of authorization.
4. Test the real build from its intended environment and canonical address; match the served revision, Sade/Ayrıntılı and relevant submenus, verify neighboring modules, and preserve rollback and existing data. Report test, pilot and production evidence separately.
5. Record recurring failures and verified causes, corrective and regression tests, and unresolved gaps in NextRoadmap. Adopt agreed improvements in the shared component or reusable test rather than copying ad hoc fixes. Record only non-sensitive evidence. A failed or unverified mandatory gate blocks acceptance; it does not authorize broad privileges or production deployment.

## Türkçe

Her modül geliştirmesinde geçit/API rotası, NextID dönüş adresi, istemci, token hedef kitlesi, kurum ve rol sözleşmesi merkezi standartla doğrulanır. Yetkili ve yetkisiz kullanıcı, farklı kurum, süre dolumu, doğrudan bağlantı, yenileme ve çıkış senaryoları gerçek tarayıcıda test edilir. Hata başka modülleri engellemez; sonsuz yönlendirme veya kimlik denetimini atlama kabul edilmez. Sade/Ayrıntılı, alt menüler ve gerçek yüklenen sürüm doğrulanır. Mevcut veri, çalışan servisler ve geri alma korunur. Tekrar karşılaşılan hatalar NextRoadmap'e, çözüm ve regresyon testleriyle kaydedilir. Zorunlu test başarısız veya doğrulanmamışsa modül hazır kabul edilmez. Bu kural geliştirme/test kapsamındadır; Konsey yürürlüğü veya canlı dağıtım onayı iddia edilmez.
