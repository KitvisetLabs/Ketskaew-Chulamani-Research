import unittest
from analyze_kc_dew_event_joint_quality_scope import cases,evaluate
class TestScope(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            self.assertEqual(evaluate(r),r["expect"])
    def test_all_feasible_overlap(self):
        unions=[]
        for both in range(148,251):
            only_a,only_b=263-both,250-both
            neither=365-both-only_a-only_b
            self.assertGreaterEqual(min(both,only_a,only_b,neither),0)
            unions.append(evaluate({"overlap":both,"accepted":None,"voluntary":True})["gross_union"])
        self.assertEqual((min(unions),max(unions),len(unions)),(263,365,103))
