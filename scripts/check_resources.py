#!/usr/bin/env python3
"""Recompute synthetic resources using independent standard-library arithmetic."""
import csv
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from urllib.parse import urlencode, urlsplit, parse_qs

ROOT = Path(__file__).resolve().parents[1]

def money(value):
    return str(value.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))

def check():
    data = json.loads((ROOT / 'resources/calculation-examples.json').read_text(encoding='utf-8'))
    seen = set()
    for e in data['examples']:
        assert e['id'] not in seen, 'Duplicate arithmetic example'
        seen.add(e['id'])
        if e['kind'] == 'compound':
            assert Decimal(e['contributions']) == 0
            periods = e['periods_per_year']
            value = Decimal(e['principal']) * (1 + Decimal(e['annual_rate']) / periods) ** (periods * e['years'])
            assert money(value) == e['expected_balance'], e['id']
        elif e['kind'] == 'dividend':
            annual = Decimal(e['portfolio_value']) * Decimal(e['assumed_annual_yield'])
            assert money(annual) == e['expected_annual_income'], e['id']
            assert money(annual / 12) == e['expected_average_monthly_income'], e['id']
        else:
            raise AssertionError('Unknown arithmetic example kind')
    with (ROOT / 'resources/campaign-links.csv').open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 3
    assert len({r['placement'] for r in rows}) == len(rows)
    for row in rows:
        assert set(row) == {'placement', 'url', 'utm_source', 'utm_medium', 'utm_campaign', 'utm_content'}
        assert urlsplit(row['url']).hostname == 'example.com'
        params = {k: v for k, v in row.items() if k.startswith('utm_')}
        assert all(v and v == v.lower() for v in params.values())
        output = row['url'] + '?' + urlencode(params)
        assert parse_qs(urlsplit(output).query) == {k: [v] for k, v in params.items()}
    first = rows[0]['url'] + '?' + urlencode({k: v for k, v in rows[0].items() if k.startswith('utm_')})
    assert first in (ROOT / 'resources/campaign-naming.md').read_text(encoding='utf-8')
    print(f'Checked {len(seen)} arithmetic fixtures and {len(rows)} campaign rows (offline).')

if __name__ == '__main__':
    check()
