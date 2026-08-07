import importlib
import unittest


class MainAppTests(unittest.TestCase):
    def test_root_main_exports_app(self):
        module = importlib.import_module("main")
        self.assertTrue(hasattr(module, "app"))

    def test_package_main_exports_app(self):
        module = importlib.import_module("app.main")
        self.assertTrue(hasattr(module, "app"))


if __name__ == "__main__":
    unittest.main()
