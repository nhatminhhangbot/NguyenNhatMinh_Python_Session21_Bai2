import unittest
from Bai2 import (
    calculate_total,
    validate_info,
    ItemNotFoundError,
    InvalidQuantityError,
    current_order
)


class TestHighlandsPOS(unittest.TestCase):
    def setUp(self):
        current_order.clear()

    def test_calculate_total(self):
        mock_order = [
            {"code": "P1", "name": "Phin Sữa Đá", "price": 35000, "quantity": 2},
            {"code": "F1", "name": "Freeze Trà Xanh", "price": 55000, "quantity": 1}
        ]
        result = calculate_total(mock_order)
        self.assertEqual(
            result, 125000, "Hàm tính toán tổng tiền bị sai lệch!")

    def test_invalid_quantity(self):
        with self.assertRaises(InvalidQuantityError):
            validate_info("T1", "-1")
        with self.assertRaises(InvalidQuantityError):
            validate_info("T1", "0")

    def test_invalid_drink_code(self):
        with self.assertRaises(ItemNotFoundError):
            validate_info("A1", "2")

    def test_value_error_quantity(self):
        with self.assertRaises(ValueError):
            validate_info("P1", "hai")


if __name__ == "__main__":
    unittest.main()
