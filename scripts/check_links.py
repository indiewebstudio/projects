#!/usr/bin/env python3
"""Optional external-link audit. Makes no requests without --network."""
import argparse
import concurrent.futures
import json
import re
import time
import urllib.error
import urllib.request
from urllib.parse import urldefrag
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRANSIENT = {408, 425, 429, 500, 502, 503, 504}


def urls():
    found = set()
    for path in ROOT.rglob('*.md'):
        if any(part in {'.git', '.venv', '__pycache__'} for part in path.parts):
            continue
        for url in re.findall(r'\]\((https?://[^\s)]+)\)', path.read_text(encoding='utf-8')):
            found.add(urldefrag(url)[0])
    catalog = json.loads((ROOT / 'data/projects.json').read_text(encoding='utf-8'))
    for p in catalog['projects']:
        for key in ['website', 'canonical_url', 'privacy_policy_url', 'documentation_url', 'logo']:
            if p.get(key):
                found.add(urldefrag(p[key])[0])
        found.update(urldefrag(t['url'])[0] for t in p['tools'])
        found.update(urldefrag(x['url'])[0] for x in p['official_links'])
        found.update(urldefrag(x)[0] for x in p['screenshots'])
    return sorted(found)


def check(url, opener=urllib.request.urlopen, pause=time.sleep):
    last = None
    for attempt in range(3):
        try:
            request = urllib.request.Request(url, headers={'User-Agent': 'IndieWebStudio-LinkReview/1.0'})
            with opener(request, timeout=12) as response:
                status = response.status
                final_url = response.geturl()
                # Small read: inspect reachability without downloading full documents/media.
                response.read(1024)
            if 200 <= status < 300:
                return {'url': url, 'result': 'ok', 'status': status, 'final_url': final_url}
            last = {'url': url, 'result': 'warning', 'status': status}
            if status not in TRANSIENT:
                return last
        except urllib.error.HTTPError as error:
            code = error.code
            error.close()
            last = {'url': url, 'result': 'broken' if code in {404, 410} else 'warning', 'status': code}
            if code not in TRANSIENT:
                return last
        except (urllib.error.URLError, TimeoutError, OSError) as error:
            last = {'url': url, 'result': 'warning', 'detail': str(error)}
        if attempt < 2:
            pause(attempt + 1)
    return last


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--network', action='store_true', help='explicitly authorize HTTP requests')
    parser.add_argument('--limit', type=int, default=0, help='maximum URLs to request; 0 means all')
    args = parser.parse_args()
    selected = urls()
    if not args.network:
        print(json.dumps({'result': 'not_run', 'reason': 'Network checks require --network and owner authorization.', 'url_count': len(selected)}, indent=2))
        return
    if args.limit < 0:
        parser.error('--limit must be non-negative')
    if args.limit:
        selected = selected[:args.limit]
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(check, selected))
    print(json.dumps({'results': results, 'note': '403, throttling, timeouts and transient server errors are warnings. A successful response does not test tool functionality or detect every soft 404.'}, indent=2))
    if any(r['result'] == 'broken' for r in results):
        raise SystemExit(1)

if __name__ == '__main__':
    main()
