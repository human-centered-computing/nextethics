# HCC-PROJ-001 · Project-specific data processing and ethical consent

[English](PROJECT-DATA-CONSENT.md) · [Türkçe](PROJECT-DATA-CONSENT.tr.md) · [General ethics rules](GENERAL-ETHICS-RULES.md)

**Version 1.0, 22 December 2026.** Murat Delen's explicit implementation direction as the declared current sole NextCouncil member is recorded; independent council service authorization and effective-date evidence have not been verified. Technical implementation and live acceptance are tracked separately. Accepting the foundational collaboration agreement does not constitute personal consent for a specific project.

## Rule

Define a versioned project-specific ethics form in NextProject. Explain controller and contact, specific purposes and legal grounds, collection method, data categories and processes, recipients/transfers, visibility and access, retention/deletion, individual rights and how to object or withdraw. Describe meaningful risks (e.g. leakage, improper access or reidentification) and safeguards plainly; consent does not waive controller security or legal obligations. Minimize data; separate choices for distinct optional purposes. Independently assess any legally required processing grounds; never pretend consent exists.

The information notice and explicit consent text are separate. Show a clear short summary of purpose, data, intended use, audience, retention, risks and rights; a **“Click for agreement details”** link exposes the complete notice and separate consent text before a decision. The summary is not a substitute for legally required notice. Consent is unchecked by default, freely accepted or declined; withdrawal must be equally accessible. Neither silence, preselection, sign-in, general terms nor an administrator or AI decision supplies the person's consent.

## Two entry paths, one control

1. **Prelinked project QR/link:** after trusted NextID authentication, resolve project and current form version. Display the form and open the linked feedback only after explicit affirmative consent. Without consent, no project feedback is collected; offer a separate unlinked feedback path where available.
2. **Later association:** an authorized actor may create an association/consent request only. Send the person a secure request explaining project, purpose, version and scope (NextNotify/NextApproval as appropriate; never transmit raw feedback). Until they accept, the project's users cannot access the individual content or identity; the association remains pending and analysis, AI use, citation and project outputs are blocked. Acceptance, refusal and withdrawal belong to the person.

## Anonymous aggregates

Previously lawfully anonymized, genuinely non-linkable aggregate issue statistics may be assessed separately. Inform participants about the intended use of genuine anonymous aggregates; no separate individual project consent is requested for that aggregate. Withdrawal stops subsequent individual-data use; do not promise extraction of a person’s contribution from previously irreversibly anonymized statistics. Check reidentification risks from small cells, rare combinations, free text, timestamps or locations; suppress unsafe cells. Masking, pseudonyms, opaque identifiers and re-linkable references are not anonymity. Without project consent, no project-specific identification, individual feedback access, matching or processing. Do not access unauthorized raw feedback to manufacture aggregate results.

## Implementation and review

- Minimal receipt: project/institution ID, safe internal subject reference, authorized purpose/process scope, form version and content digest, decision/time, validity and withdrawal. Keep request separate from granted consent. No raw personal text in NextLog.
- Enforce current consent server-side before every read, association, analysis, transfer, publication and AI call. Fail closed if denied, invalid, stale, mismatched subject/institution/project, expired, revoked or unverifiable. Preserve prior versions and receipt history under appropriate access; require fresh consent for changed scope. NextShield and NextLog support privacy-preserving auditing; UI bypass cannot grant access.
- Institutional ethics committee/NextCouncil authorization and individual participant consent are separate. Neither substitutes for the other. Neither a general agreement nor this form establishes legal compliance or equivalence to a qualified electronic signature.
- Acceptance tests: prelinked QR absent/affirmed/refused; later association pending/affirmed/refused; wrong subject/institution; form revision, withdrawal, expiration and service failure; direct API bypass; no identifiable leakage and only truly anonymous aggregate view. Synthetic evidence, independent review and live acceptance are separate.

**Legal source check:** [KVKK notice communiqué](https://www.kvkk.gov.tr/Icerik/4132/aydinlatma-yukumlulugunun-yerine-getirilmesinde-uyulacak-usul-ve-esaslar-hakkinda-teblig), [explicit consent guidance](https://www.kvkk.gov.tr/Icerik/2037/Acik-Riza-Alirken-Dikkat-Edilecek-Hususlar), [2026/347 Board decision announcement](https://www.kvkk.gov.tr/Icerik/8710/veri-sorumlulari-tarafindan-acik-riza-ve-aydinlatma-metinlerinin-ayri-ayri-duzenlenmesi-gerektigi-hakkinda-kisisel-verileri-koruma-kurulunun-18-02-2026-tarihli-ve-2026-347-sayili-ilke-kararina-iliskin-kamuoyu-duyurusu). This is a software/ethics standard; authorized persons must verify each project's applicable legal basis and actual notice.
