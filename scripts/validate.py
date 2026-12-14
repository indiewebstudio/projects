#!/usr/bin/env python3
"""Validate data, generated docs, Markdown structure, internal links and public hygiene."""
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit
from jsonschema import Draft202012Validator, FormatChecker
from build import ROOT, render, read


def anchors(text):
    seen = {}
    result = set()
    for heading in re.findall(r'^#{1,6} (.+)$', text, re.M):
        heading = re.sub(r'\[([^]]+)\]\([^)]*\)', r'\1', heading)
        slug = re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-')
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        result.add(slug + (f'-{count}' if count else ''))
    return result


def validate():
    errors = []
    catalog = read('projects.json')
    schema = read('schema.json')
    Draft202012Validator.check_schema(schema)
    for e in Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(catalog):
        errors.append('/'.join(map(str, e.absolute_path)) + ': ' + e.message)
    if errors:
        return errors
    cats = read('categories.json')
    catids = [c.get('id') for c in cats]
    if len(set(catids)) != len(catids):
        errors.append('Duplicate category IDs')
    for c in cats:
        if set(c) != {'id', 'name', 'description'} or any(not isinstance(v, str) or not v.strip() for v in c.values()):
            errors.append('Invalid category record')
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', c.get('id', '')):
            errors.append('Invalid category slug')
    products = catalog['projects']
    for key in ['id', 'slug', 'domain', 'canonical_url']:
        values = [p[key] for p in products]
        if len(set(values)) != len(values):
            errors.append('Duplicate product ' + key)
    for p in products:
        name = p['id']
        if p['id'] != p['slug']:
            errors.append(name + ': ID and slug must agree')
        if set(p['category_notes']) != set(p['categories']) or not set(p['categories']) <= set(catids):
            errors.append(name + ': invalid category membership or missing category notes')
        if urlsplit(p['website']).hostname != p['domain'] or urlsplit(p['canonical_url']).hostname != p['domain']:
            errors.append(name + ': website/canonical domain mismatch')
        expected = 'https://github.com/indiewebstudio/projects/blob/main/projects/' + p['slug'] + '/README.md'
        if p['documentation_url'] != expected:
            errors.append(name + ': documentation URL mismatch')
        if date.fromisoformat(p['last_reviewed_at']) > date.fromisoformat(catalog['reviewed_at']):
            errors.append(name + ': review date later than edition date')
        if p['review']['basis'] == 'local_source' and p['deployment_status'] != 'unverified':
            errors.append(name + ': local source cannot establish deployment status')
        urls = [t['url'] for t in p['tools']]
        if len(set(urls)) != len(urls):
            errors.append(name + ': duplicate tool URLs')
        for tool in p['tools']:
            if not set(tool.get('featured_in_categories', [])) <= set(p['categories']):
                errors.append(name + ': tool featured in a non-member category')
            if urlsplit(tool['url']).hostname != p['domain']:
                errors.append(name + ': tool URL uses another domain')
        for source in p['review']['sources']:
            if set(source.get('sha256', {})) != set(source['files']):
                errors.append(name + ': evidence file fingerprints missing or inconsistent')
    outputs = render()
    for path, content in outputs.items():
        target = ROOT / path
        if not target.exists() or target.read_text(encoding='utf-8') != content:
            errors.append(path + ': generated output is stale; run python3 scripts/build.py')
    expected_products = {p['slug'] for p in products}
    for path in (ROOT / 'projects').glob('*/README.md'):
        if path.parent.name not in expected_products:
            errors.append(str(path.relative_to(ROOT)) + ': orphan product guide')
    expected_cats = {c['id'] for c in cats if any(c['id'] in p['categories'] and p['status'] == 'documented' for p in products)}
    for path in (ROOT / 'categories').glob('*.md'):
        if path.stem not in expected_cats:
            errors.append(str(path.relative_to(ROOT)) + ': orphan category page')
    mdcount = 0
    for path in sorted(ROOT.rglob('*')):
        if not path.is_file() or any(part in {'.git', '.venv', 'node_modules', '__pycache__'} for part in path.parts) or path.suffix not in {'.md', '.json', '.yml', '.yaml', '.txt', '.py'}:
            continue
        text = path.read_text(encoding='utf-8')
        relative = str(path.relative_to(ROOT))
        if re.search(r'/Users/|github\.com/(?!indiewebstudio(?:/|\b))[A-Za-z0-9_-]+|-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[A-Z0-9]{16}', text) and not relative.startswith('scripts/'):
            errors.append(relative + ': possible private path, personal GitHub URL or secret')
        if re.search(r'(?<![\w/.-])[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}', text) and not relative.startswith('scripts/'):
            errors.append(relative + ': email address requires manual review')
        if path.suffix != '.md':
            continue
        mdcount += 1
        lines = text.splitlines()
        opening = next((line for line in lines if line.strip() and not re.fullmatch(r'!\[[^\]\n]*\]\([^\)\n]+\)', line)), '')
        if not opening.startswith('# '):
            errors.append(relative + ': missing level-one title after optional cover image')
        if sum(bool(re.match(r'^# ', l)) for l in lines) != 1:
            errors.append(relative + ': expected one level-one title')
        if not text.endswith('\n'):
            errors.append(relative + ': missing final newline')
        fence = None
        previous_level = 1
        for i, line in enumerate(lines):
            if line.rstrip() != line:
                errors.append(f'{relative}:{i+1}: trailing whitespace')
            match = re.match(r'^(`{3,}|~{3,})', line)
            if match:
                marker = match[1][0]
                if fence is None:
                    fence = marker
                elif fence == marker:
                    fence = None
                continue
            if fence:
                continue
            heading = re.match(r'^(#{1,6}) ', line)
            if heading:
                level = len(heading[1])
                if level > previous_level + 1:
                    errors.append(f'{relative}:{i+1}: heading level skipped')
                previous_level = level
                if i and lines[i - 1] != '':
                    errors.append(f'{relative}:{i+1}: heading needs a blank line before it')
                if i + 1 < len(lines) and lines[i + 1] != '':
                    errors.append(f'{relative}:{i+1}: heading needs a blank line after it')
        if fence:
            errors.append(relative + ': unclosed fenced code block')
        # Inline and reference link destinations in this repository use plain relative paths.
        destinations = re.findall(r'!?\[[^\]\n]+\]\(([^\s)]+)\)', text)
        destinations += re.findall(r'^\[[^]]+\]:\s*(\S+)', text, re.M)
        for dest in destinations:
            dest = dest.strip('<>')
            url = urlsplit(dest)
            if url.scheme or url.netloc:
                if url.scheme and url.scheme not in {'https', 'http'}:
                    errors.append(relative + ': unsupported link scheme ' + dest)
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            try:
                target.relative_to(ROOT)
            except ValueError:
                errors.append(relative + ': link escapes repository ' + dest)
                continue
            if not target.exists():
                errors.append(relative + ': broken link ' + dest)
            elif url.fragment and target.suffix == '.md' and unquote(url.fragment) not in anchors(target.read_text(encoding='utf-8')):
                errors.append(relative + ': missing anchor ' + dest)
    print(f'Validated {len(products)} products, {sum(len(p["tools"]) for p in products)} tool routes and {mdcount} Markdown files.')
    return errors

if __name__ == '__main__':
    problems = validate()
    if problems:
        print('\n'.join(problems), file=sys.stderr)
        raise SystemExit(1)
    print('All checks passed (offline; no deployment or external-link assertions).')
