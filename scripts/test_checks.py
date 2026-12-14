#!/usr/bin/env python3
"""Regression checks for validation failures and HTTP classification; no real HTTP."""
import copy
import json
from io import BytesIO
import unittest
import urllib.error
from unittest.mock import patch
from jsonschema import Draft202012Validator, FormatChecker
import check_links
import validate
from build import read


class DirectoryChecks(unittest.TestCase):
    def test_schema_rejects_missing_metadata_and_bad_date(self):
        catalog = copy.deepcopy(read('projects.json'))
        catalog['projects'][0].pop('publisher')
        catalog['projects'][0]['last_reviewed_at'] = 'not-a-date'
        errors = list(Draft202012Validator(read('schema.json'), format_checker=FormatChecker()).iter_errors(catalog))
        self.assertGreaterEqual(len(errors), 2)

    def test_duplicate_domain_and_false_live_claim_are_rejected(self):
        catalog = copy.deepcopy(read('projects.json'))
        catalog['projects'][1]['domain'] = catalog['projects'][0]['domain']
        catalog['projects'][0]['deployment_status'] = 'verified_active'
        original = validate.read
        with patch.object(validate, 'read', side_effect=lambda n: catalog if n == 'projects.json' else original(n)):
            errors = validate.validate()
        self.assertIn('Duplicate product domain', errors)
        self.assertTrue(any('local source cannot establish deployment status' in e for e in errors))

    def test_stale_generated_document_is_rejected(self):
        original = validate.render
        def changed():
            outputs = original()
            outputs['README.md'] += 'out-of-sync\n'
            return outputs
        with patch.object(validate, 'render', side_effect=changed):
            errors = validate.validate()
        self.assertTrue(any('README.md: generated output is stale' in e for e in errors))

    def test_schema_rejects_duplicate_category_and_non_boolean_account_flag(self):
        catalog = copy.deepcopy(read('projects.json'))
        record = catalog['projects'][0]
        record['categories'] = ['ai', 'ai']
        record['requires_account'] = 'unknown'
        errors = list(Draft202012Validator(read('schema.json')).iter_errors(catalog))
        self.assertGreaterEqual(len(errors), 2)

    def test_http_statuses_do_not_confuse_throttling_with_broken_links(self):
        for status, expected, attempts in [(404, 'broken', 1), (410, 'broken', 1), (403, 'warning', 1), (429, 'warning', 3), (503, 'warning', 3)]:
            with self.subTest(status=status):
                calls = []
                def fake(request, timeout):
                    calls.append(request.full_url)
                    raise urllib.error.HTTPError(request.full_url, status, 'synthetic', {}, BytesIO(b''))
                result = check_links.check('https://example.com/', opener=fake, pause=lambda _: None)
                self.assertEqual(result['result'], expected)
                self.assertEqual(len(calls), attempts)

    def test_transient_http_error_can_recover(self):
        calls = []
        class Response:
            status = 200
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False
            def geturl(self):
                return 'https://example.com/final'
            def read(self, n):
                return b'synthetic'
        def fake(request, timeout):
            calls.append(1)
            if len(calls) == 1:
                raise urllib.error.HTTPError(request.full_url, 503, 'synthetic', {}, BytesIO(b''))
            return Response()
        result = check_links.check('https://example.com/', opener=fake, pause=lambda _: None)
        self.assertEqual(result['result'], 'ok')
        self.assertEqual(result['final_url'], 'https://example.com/final')
        self.assertEqual(len(calls), 2)


if __name__ == '__main__':
    unittest.main()
