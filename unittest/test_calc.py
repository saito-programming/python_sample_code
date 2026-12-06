import unittest
from calc import add

class TestCalc(unittest.TestCase):
    # 正解用のメソッド
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    # わざと不正解にするメソッド
    def test_force_fail(self):
        self.assertNotEqual(add(2, 3), 999)

if __name__ == "__main__":
    unittest.main()
