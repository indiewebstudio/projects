# BestUTM

BestUTM is a client-side toolkit for campaign URLs and marketing operations. Its main builder creates tagged URLs and a local link library; companion tools support bulk generation, naming conventions, GA4 report preparation and publisher advertising snippets.

[Official website](https://bestutm.com/) · [Product directory](../../README.md)

Reviewed 2026-12-14 from local source. **Live deployment and end-to-end operation have not been verified.**

## From a campaign plan to links

Choose a single campaign name and stable source/medium values before building individual links. Enter the destination in the main builder, review the encoded output and save it under the campaign. Vary content for placements such as a hero button and footer. Export a backup if you need to move the library to another browser.

For a larger launch, use the bulk builder or campaign matrix, then run the checker before distributing the resulting sheet.

## Publisher workflows have a different role

GPT tag generation, responsive size mapping, GAM ad-unit naming, ads.txt and AdSense snippets prepare artifacts from your inputs. They do not authenticate to, inspect or modify an ad account. Review generated identifiers and code in the context of the site where they will be used.

A campaign handoff can combine a tracking plan, a link sheet and a checklist. These are working documents generated from the campaign details you supply, not performance reports.

## Common questions

**Will a UTM link show up in analytics immediately?** The destination must implement analytics, the visit must occur and collection/reporting settings must permit it. The URL builder cannot verify those conditions.

**Where is the saved library?** In the browser where you saved it. Use CSV export or JSON backup/restore rather than assuming team synchronization.

**Can I install Manager?** The reviewed landing page says no installable or purchasable release is available yet.

## Capabilities in the reviewed source

- Live campaign URL construction with parameter normalization and encoding.
- Browser-local saved links organized by campaign, with CSV export and JSON backup/restore.
- Bulk URLs, naming checks, comparison, campaign matrices and tracking-pack documents.
- GA4 channel checks and report cleanup based on supplied inputs.
- Google Ad Manager and AdSense code-generation and planning tools.

## Tool directory

These URLs are defined by the reviewed source; they have not been HTTP checked. Entries describe implemented pages, not a guarantee of deployed availability.

### Campaign links

| Tool | Purpose |
| --- | --- |
| [Campaign URL builder](https://bestutm.com/) | Build a tagged destination URL and save links in a browser-local campaign library. |

### Campaign and ad operations

| Tool | Purpose |
| --- | --- |
| [Campaign tracking pack](https://bestutm.com/campaign-pack.html) | Plan, document and hand off campaign links: generate a tracking plan, link sheet, UTM governance doc, launch checklist and client handoff as PDF, Markdown, HTML or CSV. |
| [UTM checker](https://bestutm.com/utm-checker.html) | Free UTM checker: paste a tagged URL to see missing parameters, capital letters, spaces, duplicates and other UTM mistakes. Runs in your browser. |
| [Bulk UTM builder](https://bestutm.com/bulk-utm-builder.html) | Free bulk UTM generator: paste URLs or import a CSV from Excel or Google Sheets, set source, medium and campaign once, export every tagged link. |
| [UTM naming generator](https://bestutm.com/utm-naming-generator.html) | Generate consistent UTM campaign names from year, market, product, audience and funnel stage — with a live convention check. |
| [UTM link comparison](https://bestutm.com/utm-compare.html) | Compare two or more tagged URLs side by side and see exactly which parameters differ. Useful for campaign audits. |
| [Campaign matrix generator](https://bestutm.com/campaign-matrix.html) | Generate every combination of platforms, placements, formats, creatives and audiences as tagged URLs. Export CSV or copy to a spreadsheet. |
| [QR code studio](https://bestutm.com/qr-code-generator.html) | Create print-ready QR codes with UTM tracking, custom colors, error correction and logo. Download SVG or PNG, or bulk-generate from a CSV. |
| [URL & query string tools](https://bestutm.com/utm-tools.html) | Encode and decode URLs, parse query strings, remove or extract UTM parameters, merge and sort parameters, convert URL parameters to JSON and back. |
| [UTM audit checklist](https://bestutm.com/utm-audit-checklist.html) | An interactive UTM audit checklist you can tick off, print or download before every campaign goes live. Covers naming, parameters and testing. |
| [GA4 channel checker](https://bestutm.com/ga4-channel-checker.html) | Paste a UTM link or a source / medium pair and see which GA4 default channel it lands in, such as Paid Search, Email or Unassigned, and why. |
| [GA4 report cleaner](https://bestutm.com/utm-report-cleaner.html) | Paste or upload a GA4 source / medium report and find traffic split across rows like Facebook, facebook and fb — plus every row GA4 reports as Unassigned. |
| [GA4 custom channel groups](https://bestutm.com/ga4-custom-channel-group.html) | Give QR codes, print, events and other UTM mediums their own GA4 channel instead of Unassigned. Generates the regex conditions and setup steps. |
| [Google Ads tracking template generator](https://bestutm.com/google-ads-utm-tracking-template.html) | Build a Google Ads Final URL suffix or tracking template with UTM parameters and ValueTrack ({campaignid}, {keyword}, {creative}). Checks names and GA4 channel. |
| [Meta Ads URL parameters generator](https://bestutm.com/meta-ads-url-parameters.html) | Build the URL parameters string for Facebook and Instagram ads with UTM tags and Meta's dynamic parameters ({{campaign.name}}, {{ad.name}}, {{placement}}). |
| [Google Ad Manager GPT tag generator](https://bestutm.com/gam-gpt-tag-generator.html) | Generate Google Publisher Tag code for Ad Manager: gpt.js loader, defineSlot, size mapping, lazy load, single request and key-value targeting, plus a div per slot. |
| [GPT size mapping generator](https://bestutm.com/gam-size-mapping-generator.html) | Build a Google Ad Manager size mapping visually: breakpoints to ad sizes, a preview of what shows at each width, and googletag.sizeMapping() code to paste. |
| [GAM click-through URL builder](https://bestutm.com/gam-click-through-url.html) | Build a Google Ad Manager click-through URL with UTM tags and Ad Manager macros (%ebuy!, %eaid!, %ecid!), plus the %%CLICK_URL_UNESC%% link. |
| [GAM ad unit naming & key-values](https://bestutm.com/gam-ad-unit-naming.html) | Generate Google Ad Manager ad unit codes from sites, sections and positions, check them against GAM's code rules, and build GPT key-value targeting. |
| [ads.txt generator & validator](https://bestutm.com/ads-txt-generator.html) | Create an ads.txt file from your AdSense publisher ID and other sellers, or paste one to find wrong fields, bad ca-pub- IDs and duplicates. |
| [RPM calculator](https://bestutm.com/rpm-calculator.html) | Free ad revenue calculator. Enter page views, impressions, clicks or earnings to get page RPM, impression RPM (eCPM), CPC and CTR, or work back from a target RPM. |
| [AdSense code generator](https://bestutm.com/adsense-code-generator.html) | Generate the AdSense Auto ads snippet and display, in-article, in-feed or Multiplex ad unit code from your publisher ID and ad slot ID. |

## Access and data processing

The public tools are implemented without user accounts and described as free. BestUTM Manager is a separate, unreleased self-hosted concept; its team and workspace features are not included as available capabilities.

URL assembly and tool processing run in client JavaScript. Saved links use browser storage and are not an account-synced library. The privacy text separately describes hosting logs, possible aggregate analytics and the optional Manager early-access submission. Generating parameters does not connect BestUTM to GA4 or advertising accounts.

## Limitations

- Campaign tags do not themselves collect analytics or guarantee attribution.
- The builder normalizes values; review the final URL when a naming convention is case-sensitive or relies on special characters.
- Generated ad snippets still depend on correct publisher/account identifiers and placement in the target website.
- Channel checks are explanations based on rules and inputs, not verified account reporting.
- Manager collaboration, deployment and pricing are planned, not a released offering.

## Official references

- [Official website](https://bestutm.com/)
- [All tools](https://bestutm.com/tools.html)
- [UTM naming guide](https://bestutm.com/blog/utm-naming-conventions.html)
- [Privacy](https://bestutm.com/privacy.html)

## Review evidence

- Repository `bestutm`, revision `69ca7718564c9b4c4e363ab13a046156467b096e`: `public/tools.html`, `public/index.html`, `public/assets/utm-core.js`, `public/assets/main.js`, `public/assets/tools/bulk.js`, `public/assets/tools/gpt.js`, `public/privacy.html`, `public/manager/index.html`.

The actual tools hub includes publisher ad-operations utilities as well as UTM tools. Current client modules were used to distinguish working public utilities from the Manager concept.
