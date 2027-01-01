import unittest
from analyze_kc_buriram_br5062_category_share_scope import load,run
class Control(unittest.TestCase):
    def test_exact(self):
        f=load();self.assertEqual(run(f),f.get('counts',f.get('expected')))
if __name__=='__main__':unittest.main()
