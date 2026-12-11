import os
import tempfile
import unittest
from pathlib import Path

_ci_dir = Path(tempfile.gettempdir()) / "vodiwalker-panel-ci"
_ci_dir.mkdir(parents=True, exist_ok=True)
os.environ["DATA_DIR"] = str(_ci_dir / "data")
os.environ["SECRET_KEY"] = "unit-test-only-secret"


class ApplicationSmokeTests(unittest.TestCase):
    def test_fastapi_application_metadata(self):
        import main

        self.assertEqual(main.app.title, "VodiWalker")
        self.assertEqual(main.app.version, "27.3.0")


if __name__ == "__main__":
    unittest.main()
