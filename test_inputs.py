import unittest


class InputChecks(unittest.TestCase):
    def test_missing_endpoint(self):
        import pandas as pd
        from study import compare
        frame = pd.DataFrame(dict(Country=["X"]*6, Year=[2000]*2+[2001]*2+[2023]*2,
                                  Location=["URBAN", "RURAL"]*3,
                                  Access_pct=[101, None, 60, 50, 60, 55]))
        with self.assertRaisesRegex(ValueError, "endpoint"):
            compare(frame)
