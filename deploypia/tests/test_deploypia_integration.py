import os
import unittest

from deploypia import Deploypia


class Integration(unittest.TestCase):
    @unittest.skipUnless(os.environ.get("DEPLOYPIA_TEST_KEY"), "DEPLOYPIA_TEST_KEY not set")
    def test_live_smoke(self):
        self.assertIn("items", Deploypia(os.environ["DEPLOYPIA_TEST_KEY"]).storage.list(limit=1))


if __name__ == "__main__":
    unittest.main()
