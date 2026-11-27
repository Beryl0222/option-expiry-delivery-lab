"""检查离线资料的格式、引用和业务时点。"""
from pathlib import Path
import unittest

from inspect_inputs import read_table


DATA = Path(__file__).resolve().parents[1] / "data"
FIELDS = {
    'contract_series': ['series', 'underlier', 'kind', 'strike', 'multiple', 'expires', 'automatic_tick'],
    'customer_inventory': ['account', 'seat', 'contract', 'units', 'rank', 'blocked'],
    'cash_margin': ['account', 'cash', 'other_hold', 'premium_margin', 'risk_limit'],
    'options_deadline': ['seat', 'cutoff', 'contract', 'prior_settle', 'exercise_fix', 'final_settle', 'future_margin_rate', 'exercise_fee'],
    'exercise_intents': ['request', 'at', 'account', 'series', 'action', 'quantity', 'priority'],
    'clearing_notices': ['version', 'known', 'seat', 'series', 'kind', 'account', 'lots', 'replaces'],
    'risk_marks': ['mark', 'contract', 'known', 'reference_price', 'margin_rate'],
}


class InputBundleTest(unittest.TestCase):
    def test_csv_contract(self):
        self.assertEqual({p.stem for p in DATA.glob("*.csv")}, set(FIELDS))
        for name, expected in FIELDS.items():
            with self.subTest(table=name):
                fields, rows = read_table(DATA, name)
                self.assertEqual(fields, expected)
                self.assertTrue(rows)
                self.assertTrue(all(None not in row and None not in row.values() for row in rows))

    def test_related_source_records(self):
        _, records = read_table(DATA, 'exercise_intents')
        requests = {row['request']: row for row in records}
        _, records = read_table(DATA, 'clearing_notices')
        notes = {row['version']: row for row in records}
        _, records = read_table(DATA, 'risk_marks')
        marks = {row['mark']: row for row in records}
        self.assertGreater(requests['Q4']['at'], '2026-05-20T07:15:00Z')
        self.assertEqual(notes['N6']['replaces'], notes['N1']['version'])
        self.assertGreater(int(notes['N1']['lots']), int(notes['N6']['lots']))
        self.assertLess(marks['V1']['known'], notes['N6']['known'])
        self.assertLess(notes['N6']['known'], marks['V2']['known'])
        self.assertEqual(marks['V1']['contract'], marks['V2']['contract'])


if __name__ == "__main__":
    unittest.main()
