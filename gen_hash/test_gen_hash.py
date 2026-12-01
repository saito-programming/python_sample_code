import hashlib
import unittest

from gen_hash import generate_hash

class TestGenerateHash(unittest.TestCase):

    def test_known_value(self):
        # 既知のMD5ハッシュ値と一致することを確認
        expected = hashlib.md5("password".encode("utf-8")).hexdigest()
        self.assertEqual(generate_hash("password"), expected)
        self.assertEqual(generate_hash("password"), "5f4dcc3b5aa765d61d8327deb882cf99")

    def test_determinism(self):
        # 同じ入力からは常に同じ値が得られることを確認
        first = generate_hash("password")
        second = generate_hash("password")
        self.assertEqual(first, second)

    def test_empty_string(self):
        # 空文字でもエラーにならず、既知の空文字MD5と一致することを確認
        self.assertEqual(generate_hash(""), hashlib.md5(b"").hexdigest())

    def test_case_sensitivity(self):
        # 大文字と小文字の違い（"Password" vs "password"）が反映されることを確認
        self.assertNotEqual(generate_hash("Password"), generate_hash("password"))

    def test_whitespace_difference(self):
        # 前後の空白や改行の違い（"password" vs "password "）が区別されることを確認
        self.assertNotEqual(generate_hash("password"), generate_hash("password "))

if __name__ == "__main__":
    unittest.main()
