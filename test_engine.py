import unittest
from engine import *
class Tests(unittest.TestCase):
 def test_balance(self):
  for org in ['Small business','Corporate','Nonprofit']:
   db=demo(org); s=statements(db); self.assertEqual(s['assets'],s['liabilities']+s['equity'])
 def test_payroll(self):
  db=demo('Corporate'); p=payroll(1000000,200000,50000,80000); post(db,'p','2026-12-07','pay',p); self.assertEqual(sum(balances(db).values()),0)
 def test_duplicate(self):
  db=demo('Small business'); self.assertRaises(sqlite3.IntegrityError,post,db,'rent','2026-12-01','duplicate',[('Rent',100,0),('Cash',0,100)])
 def test_unbalanced(self):
  self.assertRaises(ValueError,post,connect(),'x','2026-12-01','bad',[('Cash',100,0)])
 def test_classify(self):
  self.assertEqual(classify('ADOBE',-100),'Software'); self.assertIsNone(classify('owner',100))
 def test_forecast(self): self.assertEqual(forecast(100,20,10,2),[110,120])
if __name__=='__main__': unittest.main()
