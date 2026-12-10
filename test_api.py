import tempfile
import unittest
from pathlib import Path
from api import process

class EventTests(unittest.TestCase):
    def test_durable_duplicate(self):
        with tempfile.TemporaryDirectory() as directory:
            db = Path(directory) / "test.sqlite"
            event = {"id": "one", "action": "START"}
            self.assertEqual(process(db, event)[0], 201)
            self.assertEqual(process(db, event)[0], 409)
            self.assertEqual(process(db, {"id": "two", "action": "STOP"})[0], 201)
            for invalid in (None, [], {}, {"id": "", "action": "START"}, {"id": "x", "action": "OTHER"}):
                self.assertEqual(process(db, invalid)[0], 400)

if __name__ == "__main__":
    unittest.main()
