import unittest
from scheduler import choose
A={"source":"a","id":"1","created":90,"model":"large"}
B={"source":"b","id":"2","created":94,"model":"small"}
class Tests(unittest.TestCase):
 def test_affinity(self):self.assertEqual(choose([A,B],"small",100)["head"],B)
 def test_aged(self):self.assertEqual(choose([A,B],"small",121)["head"],A)
 def test_barrier(self):self.assertEqual(choose([A,{**B,"model":None}],"small",100)["head"],A)
 def test_bound(self):self.assertEqual(choose([A,{**B,"created":99}],"small",100)["head"],A)
 def test_busy(self):self.assertEqual(choose([A,B],"small",100,True)["reason"],"BUSY")
 def test_empty(self):self.assertEqual(choose([],None,100)["reason"],"EMPTY")
 def test_duplicate(self):
  with self.assertRaises(ValueError):choose([A,A],None,100)
