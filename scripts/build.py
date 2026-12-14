#!/usr/bin/env python3
"""Render the directory from data/projects.json; no network or product source required."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://github.com/indiewebstudio/projects'

def read(name):
    return json.loads((ROOT / 'data' / name).read_text(encoding='utf-8'))

def cell(value):
    return str(value).replace('|', '\\|').replace('\n', ' ')

def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |', '| ' + ' | '.join(['---'] * len(headers)) + ' |'] + ['| ' + ' | '.join(cell(v) for v in row) + ' |' for row in rows])

def render():
    catalog = read('projects.json')
    cats = read('categories.json')
    products = catalog['projects']
    visible = [p for p in products if p['status'] == 'documented']
    outputs = {}
    def put(path, body):
        outputs[path] = body.rstrip() + '\n'
    for p in products:
        body = [f"# {p['name']}", p['description'], f"[Official website]({p['website']}) · [Product directory](../../README.md)",
                f"Reviewed {p['last_reviewed_at']} from local source. **Live deployment and end-to-end operation have not been verified.**"]
        body += [f"## {s['heading']}\n\n{s['body']}" for s in p['guide']]
        if p['features']:
            body += ['## Capabilities in the reviewed source\n\n' + '\n'.join('- ' + x for x in p['features'])]
        if p['tools']:
            body += ['## Tool directory\n\nThese URLs are defined by the reviewed source; they have not been HTTP checked. Entries describe implemented pages, not a guarantee of deployed availability.']
            for group in dict.fromkeys(t['category'] for t in p['tools']):
                tools = [t for t in p['tools'] if t['category'] == group]
                body += [f'### {group}\n\n' + table(['Tool', 'Purpose'], [(f"[{t['name']}]({t['url']})", t['description']) for t in tools])]
        body += ['## Access and data processing\n\n' + p['access_notes'] + '\n\n' + p['privacy_notes']]
        if p['limitations']:
            body += ['## Limitations\n\n' + '\n'.join('- ' + x for x in p['limitations'])]
        body += ['## Official references\n\n' + '\n'.join(f"- [{x['label']}]({x['url']})" for x in p['official_links'])]
        evidence = []
        for source in p['review']['sources']:
            evidence.append(f"- Repository `{source['repository']}`, revision `{source['revision']}`: " + ', '.join('`' + f + '`' for f in source['files']) + '.')
        body += ['## Review evidence\n\n' + '\n'.join(evidence) + '\n\n' + p['review']['notes']]
        put(f"projects/{p['slug']}/README.md", '\n\n'.join(body))
    root = ['![Indie Web Studio — independent web tools and digital products](assets/indie-web-studio-banner.png)', '# Indie Web Studio', 'Independent web products for creative work, business, learning and everyday tasks. This repository brings together product guides, practical resources and a structured directory published by Indie Web Studio.',
            '**Review scope:** this edition documents selected products from their local source repositories. Inclusion does not certify that a deployment is live or that every feature has been tested. [Review method and findings](docs/research.md).',
            '## Product directory']
    for cat in cats:
        items = [p for p in visible if p['categories'][0] == cat['id']]
        if not items:
            continue
        root += [f"### [{cat['name']}](categories/{cat['id']}.md)\n\n" + table(['Product', 'What it does', 'Website', 'Documentation'], [(p['name'], p['short_description'], f"[{p['domain']}]({p['website']})", f"[Guide](projects/{p['slug']}/README.md)") for p in items])]
    root += ['## Start with a task\n\n' + '\n'.join(f"- **{p['task']['name']}:** [{p['name']}](projects/{p['slug']}/README.md) — {p['task']['reason']}" for p in visible if p.get('task')),
             '## Open resources\n\n[Resource library](resources/README.md): small, original references and reproducible examples. Reuse permissions are awaiting owner approval; public access alone does not grant a license.',
             '## Machine-readable directory\n\n[`data/projects.json`](data/projects.json) is the authoritative product dataset. [`data/schema.json`](data/schema.json) defines its JSON Schema; [`data/categories.json`](data/categories.json) defines the categories. Product guides, category pages and this index are generated from these files. Unknown values are `null` or omitted.\n\nRead `review.basis`, `deployment_status` and `last_reviewed_at` before interpreting a record. Tool URLs identify source-defined routes, not independently tested services. [Data format and maintenance](docs/maintenance.md).',
             '## About and feedback\n\n[About Indie Web Studio](ABOUT.md) · [Contributing](CONTRIBUTING.md) · [Report a correction](https://github.com/indiewebstudio/projects/issues/new/choose) · [Security](SECURITY.md) · [Rights and licensing](docs/licensing.md).\n\nProduct application source is not distributed in this repository. No third-party products are being presented as independent studio recommendations.']
    put('README.md', '\n\n'.join(root))
    for cat in cats:
        members = [p for p in visible if cat['id'] in p['categories']]
        if not members:
            continue
        body = [f"# {cat['name']}", cat['description'], '[All products](../README.md)']
        for p in members:
            body += [f"## {p['name']}\n\n{p['category_notes'][cat['id']]}\n\n[Product guide](../projects/{p['slug']}/README.md) · [Official website]({p['website']})"]
            related = [t for t in p['tools'] if cat['id'] in t.get('featured_in_categories', [])][:3]
            if related:
                body += ['\n'.join(f"- [{t['name']}]({t['url']}) — {t['description']}" for t in related)]
        body += ['All entries are based on local source review. Deployment availability is unverified.']
        put(f"categories/{cat['id']}.md", '\n\n'.join(body))
    research = ['# Research record', f"Review date: {catalog['reviewed_at']}. Scope: {len(products)} selected products, grouped by domain rather than repository count.",
                '## Method\n\nThe owner requested source-only research. The records below are based on local checked-out source, route registries, templates and implementation files. Existing README files and audit exports were treated as secondary evidence. No product application code, credentials or personal contact details are copied into this repository.\n\nSome initial HTTP requests were made before the source-only instruction; they are excluded from this edition\'s evidence. No further site requests were made. Source presence does not establish a working deployment, current pricing, successful account creation, media playback or browser compatibility. No product functional tests were rerun as part of this directory review.',
                '## Inventory\n\n' + table(['Product', 'Source review', 'Deployment'], [(f"[{p['name']}](../projects/{p['slug']}/README.md)", p['last_reviewed_at'], p['deployment_status']) for p in products])]
    for p in products:
        research += [f"## {p['name']}\n\n{p['review']['notes']}\n\nUnconfirmed: " + ' '.join(p['unverified'])]
    research += ['## Scope decisions\n\nOnly the owner-supplied repository/domain mapping is included. Paletnest and AboutReiki appeared in the earlier draft brief but were omitted from the final supplied mapping. Audit directories are historical evidence, not separate products. The Arcana mobile repository does not establish app-store availability; no separate mobile product is listed.',
                 '## Publication decisions\n\nNo GitHub Pages site is added in this edition: GitHub already renders these documents, and the same JSON can support a site later. No RSS feed is needed without a publishing stream. An experimental llms.txt would duplicate the index without an established benefit here, so it is omitted. No synthetic featured ranking, screenshots, unverified social accounts or copied product datasets are added.\n\nThe organization profile is prepared in docs/organization-profile.md only. Publishing that profile, choosing licenses and pushing this repository remain owner decisions.']
    put('docs/research.md', '\n\n'.join(research))
    # Keep form product choices synchronized with the canonical catalog.
    forms = [
        ('information-correction', 'Product information correction', 'Correct a product description or capability.', 'Which information is incorrect?', 'Describe the current statement, the correction and evidence.'),
        ('broken-link', 'Broken link', 'Report a product or documentation link that does not work.', 'What happens when you follow the link?', 'Include the page containing it, destination URL and observed error.'),
        ('product-feedback', 'Product feedback', 'Share non-sensitive feedback about a studio product.', 'What did you try and what happened?', 'Describe the workflow, expected result and observed result.'),
        ('feature-suggestion', 'Feature suggestion', 'Suggest a product or directory improvement.', 'What problem would this solve?', 'Explain the task and why the current workflow is insufficient.'),
        ('resource-correction', 'Resource correction', 'Correct a resource example, formula or file.', 'What should change in the resource?', 'Name the resource, give a reproducible example and explain the correction.'),
    ]
    for slug, name, description, question, hint in forms:
        form = {
            'name': name,
            'description': description,
            'body': [
                {'type': 'markdown', 'attributes': {'value': 'Use synthetic examples. Do not include passwords, tokens, private URLs, customer files or personal information. Security reports need a private channel; see SECURITY.md.'}},
                {'type': 'dropdown', 'id': 'product', 'attributes': {'label': 'Product or area', 'options': [p['name'] for p in products] + ['Directory / shared resource']}, 'validations': {'required': True}},
                {'type': 'input', 'id': 'page', 'attributes': {'label': 'Affected page or resource', 'description': 'A public URL or a path inside this directory.'}, 'validations': {'required': True}},
                {'type': 'textarea', 'id': 'details', 'attributes': {'label': question, 'description': hint}, 'validations': {'required': True}},
                {'type': 'textarea', 'id': 'evidence', 'attributes': {'label': 'Evidence or reproduction', 'description': 'Public references, a synthetic input or browser details when relevant.'}},
            ],
        }
        # JSON is a valid YAML representation and avoids a generator dependency.
        put(f'.github/ISSUE_TEMPLATE/{slug}.yml', json.dumps(form, indent=2, ensure_ascii=False))
    return outputs

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='fail if generated documents differ; do not write')
    args = parser.parse_args()
    stale = []
    for path, content in render().items():
        target = ROOT / path
        if args.check:
            if not target.exists() or target.read_text(encoding='utf-8') != content:
                stale.append(path)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding='utf-8')
    if stale:
        raise SystemExit('Generated files out of date: ' + ', '.join(stale))
    print(('Checked' if args.check else 'Generated') + f' {len(render())} documents.')

if __name__ == '__main__':
    main()
