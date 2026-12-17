# Content and image references

Research checked on 7 November 2026. The website uses factual, concise descriptions; it does not add unverified degrees, pricing, opening hours, testimonials, or outcome guarantees.

- [SUP’RH — Cellule d’écoute psychologique](https://suprh.com/cellule-decoute-psychologique/): clinical psychology, ethnopsychoanalysis, infant/adolescent psychopathology, teaching, listening service and student discussion groups. Summarized in the homepage introduction; the source is also linked on the interventions page.
- [Afaf Loudini’s professional LinkedIn profile](https://ma.linkedin.com/in/afaf-loudini-447746131): professional identity and public activities.
- [MarocPsy practitioner listing](https://marocpsy.com/praticien/352-afaf-loudini): corroborates the Maârif practice address. No directory rating or verification badge has been copied.
- [Med.tn practitioner listing](https://www.med.tn/doctor/psychologist/casablanca/--psychologue-afaf-loudini-208643.html): corroborates the phone number and address; source of the public practitioner portrait, downloaded from https://www.med.tn/uploads/offices/208643_mme-loudini-afaf_1657280473.jpg. The original is retained as `images/afaf-loudini-portrait.jpg`, and the website serves `images/afaf-portrait.webp`. This is a real public profile image, not an AI-generated portrait. The source does not state a reuse license.
- [L’ODJ — interview by Basma Berrada, 14 September 2023](https://www.lodj.ma/Seisme-au-Maroc-comprendre-l-impact-psychologique-avec-Dr-Afaf-Loudini_a78071.html): linked from the homepage and interventions page. The new copy summarizes the subject only and does not reproduce clinical advice.
- [Faculty event programme, 13 March 2023](https://fdc.ma/FDC/upLoadAvis/Avis626.pdf): confirms Afaf Loudini’s participation in the Eventure mental-health event.
- [2M — Les Experts](https://www.youtube.com/watch?v=9pzTwAKgcvc&t=1906s): existing website’s video link retained.

The conference, television and interview images were already supplied in the repository. WebP versions preserve the original imagery and improve loading. No synthetic office images or stock photographs are presented as the real practice. The university conference description and consultation formats retain the existing site’s information; no new specialties or credentials were inferred from directory categories.

The official full logo (`images/afaf-loudini-official-logo.jpeg`) was supplied directly by the site owner. The header and favicon use the matching transparent logo symbol already present in the repository. Neither artwork has been redrawn or recolored.

The portrait used at `/images/afaf-portrait.webp` was supplied by the site owner from this image URL: https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSK3pgHrGV0g8MZ_tiEUqB3MCe0EJL-SmspSPpa6Jxbgw&s=10. It is stored locally so the site does not depend on a third-party thumbnail host.

## SEO remediation — 16 December 2026

The practitioner profile reuses the existing service formats and background descriptions and links SUP’RH, the September 2023 L’ODJ interview and the professional LinkedIn profile. No academic degree, institution, registration number or years of experience were inferred. Expanded service descriptions clarify the existing first-contact process; they do not add a new clinical specialty or treatment promise.

The confidentiality information describes the actual static site, Google Fonts, Google Maps and external WhatsApp/e-mail/phone links. Official provider policies linked: https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement, https://policies.google.com/privacy?hl=fr and https://www.whatsapp.com/legal/privacy-policy. It makes no jurisdiction-specific legal compliance claim. Schema vocabulary checked against https://schema.org/ProfessionalService.

## Target keyword update — 16 December 2026

The user supplied the target query list recorded in `KEYWORD-STRATEGY.md` and asked to ignore the numeric annotations. Child/adolescent sections use the existing individual-consultation audiences and first-contact process. The Arabic homepage translates existing practitioner, service, appointment, address and FAQ information; it does not establish Arabic as a language offered during consultations. The practitioner name remains in Latin script rather than introducing an unconfirmed Arabic spelling. The professional title “psychothérapeute” remains pending confirmation; it has not been added as a claimed qualification.

French/Arabic alternate-language annotations were checked against https://developers.google.com/search/docs/specialty/international/localized-versions. No keyword volumes, competition levels or positions have been inferred.

## Cabinet photography — 16 December 2026

The site owner supplied four photographs of the actual cabinet and building entrance in this chat. They are copied unchanged from the attachments into `images/cabinet-consultation.webp`, `images/cabinet-bureau.webp`, `images/cabinet-salon.webp` and `images/cabinet-entree.webp`. Captions identify visible spaces without inferring a floor number, accessibility arrangement or room-specific clinical service. The French contact page and Arabic homepage display all four photographs. The cabinet entity and contact-page social preview now use these actual premises photographs.

## Social profiles confirmed by the owner — 16 December 2026

The owner supplied Instagram https://www.instagram.com/psy.afafloudini and Facebook https://www.facebook.com/psy.loudiniafaf/. These replace the previous Instagram handle in current page links and Person sameAs data; the French and Arabic footers share the same profile links.

## Complete FR / AR versions — 17 December 2026

At the owner’s request, all seven French page templates now also produce complete Arabic versions with the same structure, images, services, gallery, FAQs and privacy information. Arabic copy is maintained explicitly in `scripts/translations_ar.py`; incomplete translations stop the build. Internal navigation stays in the selected language, and the FR / العربية control switches to the matching page and retains section anchors when JavaScript is enabled. The old abbreviated Arabic homepage and French-only labels have been replaced. Translation does not establish Arabic as a language offered in consultations. Professional identity and owner-confirmed social URLs are unchanged.

## Choosing a psychologist guide — 17 December 2026

- User selected the French title “Psy à Casa : comment choisir un psychologue à Casablanca ?” and URL `/choisir-psychologue-casablanca.html`.
- New original French and Arabic copy covers appointment preparation, questions to ask, access to the actual Maârif cabinet and existing services. No fees, qualifications, availability, session language, clinical outcomes, practitioner authorship or review have been invented.
- General preparation references consulted: [NIMH — Psychotherapies](https://www.nimh.nih.gov/health/topics/psychotherapies), particularly questions about experience, approach and confidentiality; [APA — Understanding psychotherapy](https://www.apa.org/topics/psychotherapy/understanding), particularly practical selection and first appointment preparation. The article explains that their US administrative/professional rules are not Moroccan rules.
- [Google Article guidance](https://developers.google.com/search/docs/appearance/structured-data/article) informed the Article node, matching visible headline, image, publisher, language and last-modified date. No fabricated author or review property. The canonical, hreflang and sitemap use the shared page generator.
