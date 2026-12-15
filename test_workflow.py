import unittest, sqlite3
from engine import demo, statements
from workflow import review, approve
from models import working_capital, salon_margin, grant_budget
class WorkflowTests(unittest.TestCase):
    def test_import(self):
        db=demo('Small business'); rows=review(db,'demo_data/bank.csv')
        self.assertEqual([r['status'] for r in rows],['Suggested','Suggested','Review required','Duplicate'])
        before=statements(db)['net']; approve(db,rows[0]); self.assertEqual(statements(db)['net'],before-5999)
        with self.assertRaises(sqlite3.IntegrityError): approve(db,rows[0])
        with self.assertRaises(ValueError): approve(db,rows[2])
        db.close()
    def test_models(self):
        self.assertAlmostEqual(working_capital(365000,62,38),24000)
        self.assertEqual(salon_margin(100,40,200,6000)['monthly_profit'],6000)
        self.assertEqual(grant_budget(500000,270000)['remaining'],230000)
