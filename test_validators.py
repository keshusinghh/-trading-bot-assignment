import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from bot.validators import (
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_symbol,
)


class ValidatorsTests(unittest.TestCase):
    def test_accepts_valid_inputs(self):
        validate_side("buy")
        validate_order_type("limit")
        validate_symbol("BTCUSDT")
        validate_quantity("0.001")
        validate_price("100000")

    def test_rejects_invalid_inputs(self):
        with self.assertRaises(ValueError):
            validate_side("hold")
        with self.assertRaises(ValueError):
            validate_order_type("stop")
        with self.assertRaises(ValueError):
            validate_symbol("")
        with self.assertRaises(ValueError):
            validate_quantity("0")
        with self.assertRaises(ValueError):
            validate_price("-1")


if __name__ == "__main__":
    unittest.main()
