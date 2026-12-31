import tempfile
import unittest
from pathlib import Path
from database import initialize, add_transaction, update_transaction, delete_transaction, get_transactions, summarize, csv_report

class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name) / 'test.db'
        initialize(self.db)

    def tearDown(self):
        self.tmp.cleanup()

    def add(self, kind='Income', amount=30000, category='Salary', day='2026-12-01', note=''):
        return add_transaction(kind, amount, category, day, note, path=self.db)

    def test_create_and_persistence(self):
        i = self.add()
        initialize(self.db)
        self.assertEqual(get_transactions(path=self.db)[0]['id'], i)

    def test_summary_and_month(self):
        self.add()
        self.add('Expense', 125.50, 'Food')
        self.add('Expense', 100, 'Food')
        self.add('Expense', 1000, 'Travel', '2026-11-30')
        self.assertEqual(summarize(get_transactions('2026-12', self.db)), (3000000, 22550, 2977450, {'Food': 22550}))

    def test_update_and_delete(self):
        i = self.add()
        update_transaction(i, 'Expense', 50.01, 'Travel', '2026-12-03', path=self.db)
        self.assertEqual(get_transactions(path=self.db)[0]['amount_paise'], 5001)
        delete_transaction(i, self.db)
        self.assertEqual(get_transactions(path=self.db), [])

    def test_invalid(self):
        for v in [0, -10, 0.001, 'nan', 'Infinity']:
            with self.assertRaises(ValueError): self.add(amount=v)
        with self.assertRaises(ValueError): self.add(day='invalid')
        with self.assertRaises(ValueError): self.add(category=' ')

    def test_report(self):
        self.add('Expense', 1.01, 'Food', note='=1+1')
        report = csv_report(get_transactions(path=self.db))
        self.assertIn('1.01', report)
        self.assertIn("'=1+1", report)

if __name__ == '__main__': unittest.main()
