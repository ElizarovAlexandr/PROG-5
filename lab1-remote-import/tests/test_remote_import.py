import os
import subprocess
import sys
import time
import unittest
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
ROOTSERVER = PROJECT / "rootserver"


class RemoteImportTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = subprocess.Popen(
            [sys.executable, "-m", "http.server", "8765", "--bind", "127.0.0.1"],
            cwd=ROOTSERVER,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        time.sleep(0.5)

    @classmethod
    def tearDownClass(cls):
        cls.server.terminate()
        cls.server.wait(timeout=5)

    def test_module_and_package(self):
        code = """
import sys
sys.path.insert(0, r'{project}')
import activation_script
sys.path.append('http://127.0.0.1:8765')
import myremotemodule
from student_package import calculator, greeting
assert myremotemodule.myfoo().startswith('Студент 3 курса')
assert calculator.add(2, 3) == 5
assert calculator.multiply(4, 5) == 20
assert greeting.hello('Оля') == 'Привет, Оля!'
print('remote import: OK')
""".format(project=PROJECT)
        result = subprocess.run(
            [sys.executable, "-c", code], capture_output=True, text=True, cwd=PROJECT
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("remote import: OK", result.stdout)

    def test_unavailable_host(self):
        code = """
import sys
sys.path.insert(0, r'{project}')
import activation_script
sys.path.append('http://127.0.0.1:1')
try:
    import module_that_does_not_exist
except (ImportError, RuntimeError) as error:
    print(type(error).__name__)
else:
    raise AssertionError('ошибка недоступного хоста не обработана')
""".format(project=PROJECT)
        result = subprocess.run(
            [sys.executable, "-c", code], capture_output=True, text=True, cwd=PROJECT
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue("RuntimeError" in result.stdout or "ImportError" in result.stdout or "ModuleNotFoundError" in result.stdout)


if __name__ == "__main__":
    unittest.main()


