import unittest
import pandas as pd
from study import compare


class Coverage(unittest.TestCase):
    def test_match_and_filter(self):
        frame = pd.DataFrame(dict(Country=['A']*4+['B']*4, Year=[2000,2000,2023,2023]*2,
                                  Location=['RURAL','URBAN']*4, Access_pct=[10,90,80,95,None,20,80,101]))
        out = compare(frame)
        self.assertEqual((out['paired'],out['outside'],out['missing']),(1,1,1))
        self.assertEqual(out['last_median_pp'],15)
        with self.assertRaises(ValueError):
            compare(pd.concat([frame,frame]))
