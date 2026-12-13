# Advertising launch gate
This is an ad-free preview, not an approved AdSense site. Do not enable ad requests until rights, privacy and owner details are resolved.

- Verify actual domain and ownership in AdSense. Custom domain recommended; check eligibility in account.
- Complete operator identity, real contact and legal review.
- Review Australian Children’s Online Privacy Code 2026 applicability and commencement with qualified counsel: https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/childrens-online-privacy-code
- Configure age-restricted treatment and avoid behavioural targeting for this teen-oriented audience: https://support.google.com/adsense/answer/9007197
- Configure a Google-certified CMP, including applicable EEA/UK/Swiss consent requirements: https://support.google.com/adsense/answer/13554116
- Copy the exact verified publisher ads.txt line from AdSense to public/ads.txt; no fake publisher IDs.
- Review actual CMP and ad network requests using CSP report-only on a staging deployment, then allow only required origins in script-src, frame-src, connect-src, img-src and other necessary directives. Current CSP intentionally blocks external scripts. Do not loosen CSP speculatively.
- Enable only the hidden ad-slot elements on homepage and ATAR page after approval. Use manual units, disable Auto ads, keep clear separation from inputs and buttons, reserve measured responsive space, verify CLS and accidental-click risk. Do not place ads on 404, feedback, thanks, legal or contact pages.
- Update privacy policy with actual data flows, providers, consent choices and retention before launch.
- Review placement policies: https://support.google.com/adsense/answer/1346295
