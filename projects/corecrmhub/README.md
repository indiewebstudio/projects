# CoreCRMHub

CoreCRMHub combines interactive browser CRM demonstrations with comparison content, guides and practical sales/business utilities. The reviewed implementation includes public calculators, document tools and data preparation pages driven by a shared tool registry.

[Official website](https://corecrmhub.com/) · [Product directory](../../README.md)

Reviewed 2026-12-14 from local source. **Live deployment and end-to-end operation have not been verified.**

## Use the CRM interfaces to learn a workflow

Open the classic demo to follow contacts, companies, deals and tasks. Edit a sample contact or move a deal and inspect how the related screen changes. Core CRM organizes another experience around follow-ups, leads, a deal board, accounts and reports.

Both interfaces use sample data and reset. Do not treat either page as a durable record of real customer work. Copying a business process out of the demonstration is different from storing that process in a production CRM.

## Prepare data before a CRM import

Start with CSV Cleaner when a contact list contains inconsistent spaces, email formatting or duplicate rows. Use a column-mapping tool to match the output to the target CRM, then inspect the exported file. An import validator can identify structural issues; it does not prove that the destination account will accept every row.

The comparison builder serves a different task: it presents the checked-in CRM plan and feature data side by side, rather than importing or altering customer records.

## Choose the public tool, not a prototype route

This directory links the public /tools/ and /calculators/ routes derived by the server, not the Studio URLs kept for development or compatibility. Only ready registry entries with public pages are listed.

**Will changes to demo records survive a refresh?** No. The reviewed CRM code resets the sample state.

**Are comparison prices confirmed current?** No. They come from the local data snapshot; use the linked vendor source and review date on the product site when evaluating an offer.

## Capabilities in the reviewed source

- Two browser CRM experiences with sample records, related entities and calculated dashboards.
- Public sales, CRM cost, customer value and campaign calculators.
- Quote, estimate, proposal and other business document preparation tools.
- CSV cleaning, deduplication, column mapping, validation and format conversions.
- CRM comparisons and a comparison builder based on the checked-in product data.

## Tool directory

These URLs are defined by the reviewed source; they have not been HTTP checked. Entries describe implemented pages, not a guarantee of deployed availability.

### CRM demonstrations

| Tool | Purpose |
| --- | --- |
| [Interactive CRM demo](https://corecrmhub.com/demo/) | Explore contacts, companies, deals, tasks and an updating dashboard using sample data. |
| [Core CRM](https://corecrmhub.com/core-crm/) | Explore a follow-up inbox, lead scoring, deal board, accounts and reports in a resettable browser workspace. |

### Documents

| Tool | Purpose |
| --- | --- |
| [Quote Builder](https://corecrmhub.com/tools/quote-builder/) | Build a professional quote with line items, discount and tax, then save it as a PDF. |
| [Estimate Builder](https://corecrmhub.com/tools/estimate-builder/) | Give a customer a clear, non-binding cost estimate and save it as a PDF. |
| [Proposal Builder](https://corecrmhub.com/tools/proposal-builder/) | Write a sectioned proposal with cover, scope, timeline and pricing, then save it as a PDF. |
| [Sales Order](https://corecrmhub.com/tools/sales-order/) | Confirm an order with reference, items, delivery date and terms, then save it as a PDF. |
| [Meeting Notes](https://corecrmhub.com/tools/meeting-notes/) | Capture agenda, notes, decisions and action items, then save a clean PDF. |
| [Client Brief](https://corecrmhub.com/tools/client-brief/) | Turn a client conversation into a one-page brief covering goals, scope, budget and timeline. |
| [PDF Maker](https://corecrmhub.com/tools/pdf-maker/) | Write a document, add pictures and save it as a PDF. No sign-up. |
| [Markdown to PDF](https://corecrmhub.com/tools/markdown-to-pdf/) | Write Markdown, preview it as a document and save it as a PDF. |
| [Document Merger](https://corecrmhub.com/tools/document-merger/) | Combine PDFs and pictures into one PDF, in the order you choose. |

### Sales & CRM

| Tool | Purpose |
| --- | --- |
| [CRM ROI Calculator](https://corecrmhub.com/calculators/crm-roi-calculator/) | Estimate the return on a CRM from time saved and extra deals. |
| [Customer Acquisition Cost](https://corecrmhub.com/calculators/customer-acquisition-cost-calculator/) | What it costs on average to win one new customer, split by marketing, sales and other costs. |
| [CRM Total Cost](https://corecrmhub.com/calculators/crm-total-cost-calculator/) | What a CRM really costs over 1, 3 and 5 years, with setup, add-ons and price increases. |
| [Lead Value Calculator](https://corecrmhub.com/calculators/lead-value-calculator/) | Work out what a lead is worth and how much you can afford to pay for one. |
| [Sales Forecast](https://corecrmhub.com/calculators/sales-forecast/) | Turn your pipeline and win rate into an expected revenue figure. |
| [Sales Commission](https://corecrmhub.com/calculators/sales-commission/) | Calculate commission with an optional accelerator above quota. |
| [Sales Conversion Rate](https://corecrmhub.com/calculators/sales-conversion-rate/) | See how leads become opportunities and customers at each step. |
| [Sales Velocity](https://corecrmhub.com/calculators/sales-velocity/) | How fast your pipeline turns into revenue. |
| [Lifetime Value (CLV)](https://corecrmhub.com/calculators/customer-lifetime-value/) | Estimate the profit a customer brings over the whole relationship. |
| [CAC Payback Calculator](https://corecrmhub.com/calculators/cac-payback-calculator/) | How many months it takes to earn back what a customer cost to win. |
| [Pipeline Coverage](https://corecrmhub.com/calculators/sales-pipeline-calculator/) | Check whether your pipeline is big enough to hit your target. |
| [Sales Pipeline Designer](https://corecrmhub.com/tools/sales-pipeline-designer/) | Design your sales pipeline stages, set probabilities and colours, preview it as a board and export it. |
| [Lead Scoring Builder](https://corecrmhub.com/tools/lead-scoring-builder/) | Build a lead scoring system: criteria, points and Hot/Warm/Cold cut-offs, then test it on example leads. |
| [Sales Funnel Visualizer](https://corecrmhub.com/tools/sales-funnel-visualizer/) | Turn stage counts into a funnel chart with conversion rates, drop-off and the biggest bottleneck. Save as PNG. |
| [CRM Comparison Builder](https://corecrmhub.com/tools/crm-comparison-builder/) | Pick two to four CRMs and compare plans, prices, limits and features side by side. |

### Marketing

| Tool | Purpose |
| --- | --- |
| [UTM Builder](https://corecrmhub.com/tools/utm-builder/) | Create a tracking link your whole team can understand. |
| [QR Code Generator](https://corecrmhub.com/tools/qr-code-generator/) | Turn any link into a QR code you can download as PNG or SVG. |
| [Campaign ROI](https://corecrmhub.com/calculators/campaign-roi-calculator/) | Return on a marketing campaign after all its costs. |
| [ROAS Calculator](https://corecrmhub.com/calculators/roas-calculator/) | Revenue earned for every unit spent on ads. |
| [CPC / CPM / CPA](https://corecrmhub.com/calculators/ad-cost-calculator/) | Cost per click, per thousand views and per conversion in one place. |
| [Budget Planner](https://corecrmhub.com/calculators/marketing-budget-planner/) | Work backwards from a customer goal to the leads and budget you need. |

### Email

| Tool | Purpose |
| --- | --- |
| [Email Template Builder](https://corecrmhub.com/tools/email-template-builder/) | Build an email from blocks, preview desktop and mobile, and export clean HTML. |
| [Email Signature](https://corecrmhub.com/tools/email-signature/) | Build a clean email signature and paste it into Gmail, Outlook or Apple Mail. |
| [Email CTR Calculator](https://corecrmhub.com/calculators/email-ctr-calculator/) | Open rate, click rate and click-to-open rate for a send. |
| [Email Conversion](https://corecrmhub.com/calculators/email-conversion-calculator/) | How many emails and clicks it takes to get a conversion. |
| [Email Marketing ROI](https://corecrmhub.com/calculators/email-marketing-roi/) | Return on an email program after tools and production costs. |

### Data

| Tool | Purpose |
| --- | --- |
| [CSV Cleaner](https://corecrmhub.com/tools/csv-cleaner/) | Clean a contact file before it reaches your CRM: spaces, emails, phones and duplicates. |
| [Duplicate Contacts Finder](https://corecrmhub.com/tools/duplicate-finder/) | Find duplicate contacts in a CSV by email, phone, name and company, confirm the matches and export a clean file. |
| [CRM Import Validator](https://corecrmhub.com/tools/crm-import-validator/) | Check a CSV for missing headers, bad emails, duplicates and inconsistent phones before you import it into a CRM. |
| [CSV Column Mapper](https://corecrmhub.com/tools/csv-column-mapper/) | Map your file columns to HubSpot, Salesforce or Pipedrive fields and download a clean import file. |
| [CSV to JSON](https://corecrmhub.com/tools/csv-to-json/) | Convert CSV to JSON with the shape and types you choose. |
| [JSON to CSV](https://corecrmhub.com/tools/json-to-csv/) | Convert a JSON list to CSV for spreadsheets and CRM imports. |
| [CRM Migration Planner](https://corecrmhub.com/tools/crm-migration-planner/) | Answer a few questions and get a migration checklist, risks to watch and a suggested order of work. |
| [CSV to Table](https://corecrmhub.com/tools/csv-to-table/) | Open a CSV as a searchable, sortable, editable table with find and replace and export. |

### Landing Pages

| Tool | Purpose |
| --- | --- |
| [Page Conversion](https://corecrmhub.com/calculators/landing-conversion-calculator/) | Conversion rate, revenue per visitor and the value of an improvement. |
| [A/B Test Sample Size](https://corecrmhub.com/calculators/ab-test-calculator/) | How many visitors each variant needs before you can trust the result. |

### Templates

| Tool | Purpose |
| --- | --- |
| [CRM Implementation Checklist](https://corecrmhub.com/tools/crm-implementation-checklist/) | A ten-phase checklist for setting up a CRM, from goals to results review. Tick it off, save locally, print or export. |

## Access and data processing

The reviewed public tools and CRM demos are account-free and presented as free. A hidden Studio mode and planned/mockup registry entries are not advertised as public released capabilities.

CRM demonstration records remain in tab memory and reset on refresh. Some utilities keep drafts or settings in browser storage. The site source also implements optional aggregate page/button counters and submission endpoints; demo data locality is not a claim that the entire site has no server interaction.

## Limitations

- CRM sample interfaces are not a persistent hosted CRM account or shared team database.
- Registry entries marked planned or mockup are omitted from the tool inventory.
- Vendor pricing and comparison data may age; no live vendor pricing was checked.
- Generated documents and CSV mappings need review before use with actual customers or systems.

## Official references

- [Official website](https://corecrmhub.com/)
- [Public tools](https://corecrmhub.com/tools/)
- [Calculators](https://corecrmhub.com/calculators/)
- [CRM comparisons](https://corecrmhub.com/compare/)
- [Guides](https://corecrmhub.com/guides/)
- [Privacy](https://corecrmhub.com/privacy/)

## Review evidence

- Repository `core`, revision `20f37ab77bde2636948d5d23d2b1b3a232a184b9`: `data/registry.json`, `internal/registry/registry.go`, `internal/web/server.go`, `internal/web/site.go`, `templates/site/home.html`, `templates/site/core-crm.html`, `templates/site/privacy.html`, `assets/js/core-crm/core-crm.js`, `assets/js/tools/csv-cleaner.js`.

The README contains older prototype notes. The current registry and route implementation distinguish ready public tools, planned entries, mockups and optional Studio mode. The audit directory is historical supporting material, not another CoreCRMHub product.
