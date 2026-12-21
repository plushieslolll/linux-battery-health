import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('linux-battery-health.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_input_boundaries(self):
        self.check(['--uevent'], 'POWER_SUPPLY_ENERGY_FULL=42\nPOWER_SUPPLY_CHARGE_FULL=5\nPOWER_SUPPLY_CHARGE_FULL_DESIGN=10', 'Capacity relative to design: 50.0%')
        result = subprocess.run(
            [sys.executable, SCRIPT, *['--uevent']], input='POWER_SUPPLY_ENERGY_FULL=42\nPOWER_SUPPLY_CHARGE_FULL_DESIGN=100',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')

    def test_json_lines(self):
        args = ['--jsonl', '3', '4']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'full': 3, 'design': 4, 'retention_ratio': 0.75}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check(['3', '4'], '', 'Capacity relative to design: 75.0%')
        self.check(['0', '0'], '', None)

if __name__ == '__main__':
    unittest.main()
