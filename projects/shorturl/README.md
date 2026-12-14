# shorturl.la

shorturl.la is a hosted link-management application with account-based destination editing, tags, QR generation and click reports. A separate public toolkit provides browser URL utilities and server-assisted checks without the same account workflow.

[Official website](https://shorturl.la/) · [Product directory](../../README.md)

Reviewed 2026-12-14 from local source. **Live deployment and end-to-end operation have not been verified.**

## Create a managed link

Sign in using the account flow, create a link with a destination and a recognizable title, and add tags if they help organize the library. Later edits change the redirect destination while retaining the short address. Inspect recorded click reports in the application rather than expecting the public UTM builder to supply those reports.

No account was created and no email was sent during this review.

## Choose the right kind of public utility

Encoding, parsing, parameter cleanup and similar utilities can compute a result in the browser. Redirect/status/DNS/SSL checks need a server to query the supplied target. Read the operation before pasting a confidential or internal address.

A styled QR image is static. If it contains a managed short link, the redirect behind that link can be edited; the printed pixels themselves do not change.

## Questions about plans and data

**Are all tools account-only?** No. The routes distinguish public utilities from authenticated link management.

**Does a QR download include analytics?** A QR image alone does not count scans. A managed destination may record subsequent redirect requests.

**Can I rely on the current price from this record?** No. The local pricing and older policy text differ, and paid/team/custom-domain availability has not been verified.

## Capabilities in the reviewed source

- Account-based creation and editing of short links, titles and tags.
- Click analytics with location, referrer, browser/device and time dimensions in the source.
- Styled QR generation and a public campaign URL builder.
- Client-side URL formatting utilities and server-assisted redirect, status, DNS, SSL and page checks.
- Magic-link authentication flow implemented by the application.

## Tool directory

These URLs are defined by the reviewed source; they have not been HTTP checked. Entries describe implemented pages, not a guarantee of deployed availability.

### Browser tools

| Tool | Purpose |
| --- | --- |
| [QR Code Generator](https://shorturl.la/qr-code-generator) | Turn any link, Wi‑Fi network, vCard, or WhatsApp message into a styled QR code. Custom colors, dot shapes, and a center logo. |
| [UTM Builder](https://shorturl.la/utm-builder) | Add source, medium, and campaign parameters to any URL in a consistent format, so your analytics show exactly what's working. |
| [URL Encoder & Decoder](https://shorturl.la/url-encoder-decoder) | Percent-encode or decode any string so it's safe to use inside a query parameter, path, or form value. |
| [URL Parser](https://shorturl.la/url-parser) | Break any URL down into protocol, host, path, query parameters, and fragment. |
| [URL Validator](https://shorturl.la/url-validator) | Check that a URL is properly formatted — valid protocol, host, and structure — before you share it. |
| [UTM & Tracking Parameter Remover](https://shorturl.la/utm-link-cleaner) | Strip utm_ parameters, fbclid, gclid and other tracking codes from links, one or many at a time. |
| [URL Slug Generator](https://shorturl.la/url-slug-generator) | Turn any title into a clean, readable URL slug. Handles accents and Cyrillic. |
| [WhatsApp Link Generator](https://shorturl.la/whatsapp-link-generator) | Create a wa.me click-to-chat link with a prefilled message, and a QR code to match. |
| [Mailto Link Generator](https://shorturl.la/mailto-link-generator) | Create a mailto: link with subject and body prefilled, with HTML ready to paste. |
| [Wi-Fi QR Code Generator](https://shorturl.la/wifi-qr-code) | Let guests join your Wi-Fi with a scan instead of typing the password. |
| [URL Comparison Tool](https://shorturl.la/url-comparison) | Compare two URLs part by part and see exactly what differs, including query parameters. |
| [Query String Builder](https://shorturl.la/query-string-builder) | Build a correctly encoded query string from key-value pairs and attach it to any URL. |
| [Bulk UTM Builder](https://shorturl.la/bulk-utm-builder) | Add UTM parameters to a whole list of URLs at once, or per row from CSV. |
| [Google Calendar Link Generator](https://shorturl.la/google-calendar-link-generator) | Create an Add to Google Calendar link, plus an .ics file for Apple and Outlook. |
| [YouTube Timestamp Link Generator](https://shorturl.la/youtube-timestamp-link) | Create a YouTube link that starts at an exact second, in watch, short and embed form. |
| [Base64 Encoder & Decoder](https://shorturl.la/base64-encode-decode) | Encode text to Base64 or decode it back, with UTF-8 and URL-safe support. |
| [SMS Character Counter](https://shorturl.la/sms-character-counter) | See how many SMS segments a message uses, and which characters switch it to Unicode. |
| [QR Code Size Calculator](https://shorturl.la/qr-code-size-calculator) | Find the minimum print size of a QR code for the distance it will be scanned from. |
| [Redirect Code Chooser](https://shorturl.la/redirect-code-chooser) | Answer three questions to find out whether you need a 301, 302, 303, 307 or 308 redirect. |
| [SERP Preview Tool](https://shorturl.la/serp-preview) | Preview how a title and description may look in Google results, on desktop and mobile. |
| [Social Media Preview](https://shorturl.la/social-media-preview) | Preview how a link will look on Facebook, LinkedIn, X and chat apps, before the page is live. |
| [URL Structure Explainer](https://shorturl.la/url-structure) | Paste any URL and see its parts colour-coded, with an explanation of what each one does. |

### Server-assisted checks

| Tool | Purpose |
| --- | --- |
| [Redirect Checker](https://shorturl.la/redirect-checker) | Follow a link through every redirect hop and see the final destination and status codes. |
| [URL Expander](https://shorturl.la/url-expander) | Reveal the real destination behind a bit.ly, t.co, or any other shortened link before you click. |
| [HTTP Header Checker](https://shorturl.la/http-header-checker) | Inspect the response headers a URL returns: caching, security, redirects, and more. |
| [HTTP Status Code Checker](https://shorturl.la/http-status-checker) | Check the status code of up to 25 URLs at once, see where each one ends up and export the results as CSV. |
| [Meta Tag Checker](https://shorturl.la/meta-tag-checker) | Read the title, description, canonical, robots and social tags of any page, with a search result preview. |
| [Open Graph Checker](https://shorturl.la/open-graph-checker) | See how a link will look when shared on Facebook, LinkedIn, X or in a chat app before you post it. |
| [URL Safety Checker](https://shorturl.la/url-safety-checker) | Check a link for common warning signs, such as lookalike domains, long redirect chains and downloads, before you click. |
| [Security Headers Checker](https://shorturl.la/security-headers-checker) | Grade a site's security headers from A to F and see exactly which ones to fix first. |
| [SSL Certificate Checker](https://shorturl.la/ssl-certificate-checker) | See when a site's certificate expires, who issued it, and whether browsers will trust it. |
| [Robots.txt Checker](https://shorturl.la/robots-txt-checker) | Read and test a site's robots.txt: see its rules, warnings, and whether a URL is blocked. |
| [Sitemap Checker](https://shorturl.la/sitemap-checker) | Find and validate a sitemap: count its URLs, spot problems and test a sample of them. |
| [Broken Link Checker](https://shorturl.la/broken-link-checker) | Find broken links on a page: up to 50 links checked, with 404s, errors and redirects flagged. |
| [DNS Lookup](https://shorturl.la/dns-lookup) | Look up a domain's A, AAAA, CNAME, MX, NS and TXT records, with SPF and DMARC. |

## Access and data processing

Link management requires an account; many public utilities do not. The pricing template describes a Free plan and a Growing offer marked coming soon, while older policy wording calls the service free. Exact live plan enforcement and a paid release cannot be established from the checkout, so pricing_model is left null. No paid price or plan limit is guaranteed here.

Account email, destinations and link metadata are server-side data. Redirects feed click analytics; location and device/referrer information are processed in the backend. Server-assisted tools submit URLs or hosts to the service, which then makes network checks. Browser-only utilities have a different processing path. This product is not an all-local tool suite.

## Limitations

- Short links depend on a working service and domain.
- Magic-link delivery, production session settings and analytics infrastructure were not exercised.
- Pricing, custom-domain entitlement and paid/team availability are not verified; coming-soon text is not treated as a released feature.
- A server URL check is not a permanent guarantee of safety or future availability.
- Public checker operations have server-side limits; deployment-specific enforcement may differ.

## Official references

- [Official website](https://shorturl.la/)
- [Public tools](https://shorturl.la/tools)
- [Pricing information](https://shorturl.la/pricing)
- [Privacy](https://shorturl.la/privacy)

## Review evidence

- Repository `shorturlv3`, revision `26068f8c59e2866e07863bc95322202b9e8c7eab`: `internal/routes/routes.go`, `internal/catalog/tools.go`, `internal/catalog/checker.go`, `internal/catalog/client.go`, `internal/api/links.go`, `internal/services/links.go`, `internal/services/auth.go`, `internal/analytics/click.go`, `web/templates/pricing.html`, `web/templates/privacy.html`.

Authenticated routes, public client/server tool catalogs and link/analytics code were inspected. Pricing and policy text conflict, so exact live terms are deliberately unknown. Homepage demonstration statistics and personal sample names are not copied as product evidence.
