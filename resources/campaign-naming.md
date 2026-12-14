# A small campaign-link convention

This original example is a working convention a team can adapt. It is not a mandatory analytics standard and does not guarantee any platform's attribution or channel assignment.

## Define the values before building links

| Field | Role in this example | Example value |
| --- | --- | --- |
| utm_source | Stable publisher or traffic origin | newsletter |
| utm_medium | Stable channel label | email |
| utm_campaign | Initiative shared across placements | 2027_01_launch |
| utm_content | Distinguishes placements in that initiative | hero or footer |

Use lowercase values, underscores within a value and a short shared vocabulary. Keep a note when a value changes; silently renaming the same source can split reporting. A team using another established convention should preserve its reporting meaning rather than adopting these exact labels mechanically.

## Start from a portable sheet

[Download the CSV example](campaign-links.csv). It uses the reserved example.com domain and synthetic campaign data. Every row has a destination and a source/medium/campaign/content combination.

The first row becomes:

```text
https://example.com/launch?utm_source=newsletter&utm_medium=email&utm_campaign=2027_01_launch&utm_content=hero
```

The footer row keeps the same campaign and changes content to footer. This lets a reporting system distinguish the placements if it records those parameters. Do not put customer names, email addresses, secret tokens or other private information into campaign values: URLs can be shared and logged.

## Check the handoff

- Open the destination you intend to use before a real campaign, when network verification is authorized.
- Inspect any existing query string and fragment; append parameters with a URL-aware builder.
- Confirm that encoding preserves the intended values.
- Review one output row per placement and keep the sheet with the campaign plan.
- Verify collection separately in the analytics system; a correctly formed URL is only one part of that workflow.

The included example is validated offline by `python3 scripts/check_resources.py`. [BestUTM](../projects/bestutm/README.md) documents the studio's related builder, bulk generation and campaign-handoff workflows.

Reuse permissions await owner approval; see [licensing decisions](../docs/licensing.md).
