"""Run the package's plain assertion tests without a test-framework dependency."""
import importlib.util
from pathlib import Path
import unittest


def load_suite():
    suite = unittest.TestSuite()
    for path in sorted(Path(__file__).parent.glob("test_*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for name in sorted(vars(module)):
            if name.startswith("test_") and callable(getattr(module, name)):
                suite.addTest(unittest.FunctionTestCase(getattr(module, name), description=f"{path.name}: {name}"))
    return suite


if __name__ == "__main__":
    result = unittest.TextTestRunner(verbosity=2).run(load_suite())
    raise SystemExit(not result.wasSuccessful())
