# Initial directory quality report

Reviewed: 2026-12-14. Work is prepared in the local directory repository; it has not been pushed or published.

## Delivered

- 17 product guides for every unique domain in the owner's final repository/domain mapping.
- 736 source-defined tool and application routes, including game pages and profession-specific document starting points. This is an inventory count, not a count of separate products or independently tested features.
- 12 category guides, a main directory and a canonical product JSON file with JSON Schema.
- Three original practical references: a browser AI trial, hypothetical growth/income arithmetic with JSON fixtures, and a campaign-link convention with a CSV template.
- Contribution, security and rights guidance; five synchronized issue forms; a prepared organization profile; offline checks and a GitHub Actions validation workflow.

The full product list and per-product uncertainties are in the [research record](research.md). Companion and audit repositories do not create duplicate products. All 17 final domains are included as source-reviewed records; none is labeled deployment-verified. Paletnest and AboutReiki were excluded because they were absent from the owner's final mapping.

## Checks executed

| Check | Result |
| --- | --- |
| `python3 scripts/check.py` | Passed: product schema, required fields, duplicates, category and documentation consistency, generated-file freshness, Markdown structure, internal links/anchors, public-content hygiene patterns, resources and six validator regression tests. |
| `python3 scripts/build.py --check` | Passed: checked-in documents and generated issue forms match the canonical data. |
| Local source-route cross-check | 602 routes matched local HTML/templates; another 134 matched composed or backend routes/content definitions. No missing route was found among the 736 recorded entries. |
| Independent Markdown parsing | All 736 tool links rendered in two-column tool tables with one top-level title per product guide. |
| Issue form product choices | All five forms match the 17 canonical product names plus the shared-directory/resource option. |
| Resource arithmetic | Three decimal-based numeric fixtures recomputed successfully. |
| Campaign example | Three synthetic CSV rows and the documented URL checked offline. |
| `git diff --check` | Passed for the tracked diff; the repository validator separately checked new Markdown files. |

Local validation used Python 3.9.6 and jsonschema 4.25.1. The dependency file pins that validator version. The GitHub Actions job is prepared for Python 3.12 but has not been run on GitHub.

## Verification boundaries

The owner directed source-only research. Initial site requests made before that instruction are excluded from the evidence; there were no further product-site requests. The optional external-link checker was run only in its no-network reporting mode. HTTP responses, deployed canonical tags, form delivery and runtime service configuration are not verified.

Product browser interactions, model inference, file exports, media playback, print quality, account creation and current vendor prices were not tested. Markdown parsing checks structure; it is not a visual review of GitHub on desktop/mobile. Existing product test reports are historical context, not newly executed tests.

The hygiene scan found no personal email addresses, absolute user paths, personal GitHub profile links or common credential patterns in the public documentation/data. Manual review also excluded private application code, customer data and product media. A pattern scan is not a complete secret audit.

## Maintenance

Edit `data/projects.json` for product facts and individually written guide sections; edit `data/categories.json` for category descriptions. Run `python3 scripts/build.py` to reproduce the documents and issue forms, then `python3 scripts/check.py`. The generator does not require the private product repositories or network access.

See the [maintenance guide](maintenance.md) for adding, updating, archiving or removing a product and interpreting unknown fields. The external checker makes requests only with its explicit network flag and owner authorization; no network checks run in CI.

## Decisions awaiting the owner

- Approve documentation, dataset and script licenses. The current LICENSE grants no new reuse permissions; [licensing proposals](licensing.md) are ready for review.
- Approve a public push after reviewing this local result.
- Publish the [prepared organization profile](organization-profile.md) in the separate organization repository if desired. No such repository was created.

GitHub Pages and llms.txt were not added: the Markdown/JSON directory already serves the initial purpose, and neither an extra site nor an experimental index has an established benefit for this edition. The data model leaves room for later generation from the same source.
