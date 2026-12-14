# tapit.im

tapit.im is an account-based personal page and link-in-bio builder. Users choose an address and theme, arrange profile content and link/image blocks, publish a page and inspect optional page-view and click statistics.

[Official website](https://tapit.im/) · [Product directory](../../README.md)

Reviewed 2026-12-14 from local source. **Live deployment and end-to-end operation have not been verified.**

## Create, edit and publish a page

Choose an available username, create an account and confirm the email address. Pick a theme, enter profile details and add blocks for the destinations or images you want visitors to see. Review the phone preview, save the content and publish when ready.

The public theme gallery is a preview route, so you can inspect designs before starting the account workflow. No registration or email action was performed in this review.

## Understand saving and visibility

Unsaved edits are not the same as a published change. The reviewed FAQ explains that Save keeps edits and that saved changes on a published page become visible immediately. Unpublish hides the page while keeping its content. Check the publication state before editing anything sensitive.

Theme changes alter presentation while preserving the underlying content. Uploaded images and published links are delivered by the hosted service rather than remaining only in the editing browser.

## Profile questions

**Can I bring my own domain?** Direct custom-domain hosting is not part of the reviewed product. The FAQ mentions domain forwarding as a separate registrar feature.

**Will an old username redirect after I rename it?** The FAQ warns that the old address stops working; update shared links.

**Are statistics guaranteed to be present?** No. The source supports an optional statistics service, whose deployed state was not verified.

## Capabilities in the reviewed source

- A personal page at a selected tapit.im username address.
- Theme selection while retaining profile content.
- Bio, cover/profile images, social icons and reorderable text/link/image/gallery blocks.
- Preview, save, publish and unpublish workflows.
- Account settings and data-export/deletion flows in the source.
- Views and click reports when the optional statistics backend is configured.

## Tool directory

These URLs are defined by the reviewed source; they have not been HTTP checked. Entries describe implemented pages, not a guarantee of deployed availability.

### Public preview

| Tool | Purpose |
| --- | --- |
| [Theme gallery](https://tapit.im/demo) | Preview profile themes before creating an account. |

### Account workspace

| Tool | Purpose |
| --- | --- |
| [Profile editor](https://tapit.im/app/edit) | Edit profile, social links and content blocks in the authenticated application. |
| [Page statistics](https://tapit.im/app/statistics) | Inspect views and link clicks when statistics infrastructure is enabled. |

## Access and data processing

The current FAQ describes accounts, themes, page content and built-in statistics as free. Email confirmation is required for publishing. Actual email delivery and the live availability of dependent services were not tested.

Accounts, published profile content and uploaded images are server-side data. Published pages are public and may be indexed. The source supports visit/click events and pseudonymous visitor counting when statistics are enabled; the policy describes retention and session cookies. This is a hosted publishing service, not a local-only editor.

## Limitations

- Public profile content should not contain information you intend to keep private.
- The source does not offer direct custom-domain hosting; registrar forwarding is a separate arrangement.
- Changing a username can invalidate the old shared address.
- Statistics depend on optional backend configuration; source presence does not establish that production collection is enabled.
- Saving changes to an already published page updates its public content.

## Official references

- [Official website](https://tapit.im/)
- [Theme gallery](https://tapit.im/demo)
- [How it works](https://tapit.im/how-it-works)
- [FAQ](https://tapit.im/faq)
- [Privacy](https://tapit.im/privacy)

## Review evidence

- Repository `tapitim`, revision `6ffd71422603c58653eb93f2652b7453c8ef044c`: `internal/server/server.go`, `internal/server/api.go`, `internal/server/statistics.go`, `internal/server/themes.go`, `internal/profile/profile.go`, `web/templates/app_edit.html`, `web/templates/info_faq.html`, `web/templates/info_privacy.html`, `web/templates/info_how_it_works.html`.

Public and authenticated route definitions, the profile model, editor template and current help/privacy pages establish the scope. Sample people and illustrative statistics are not copied as real usage evidence. Optional service configuration is kept distinct from guaranteed live functionality.
