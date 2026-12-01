# -*- coding: utf-8 -*-
"""taixuan 单元测试：12 项，覆盖三元运算、八十一首七百二十九赞与指纹封印。"""

import unittest

from taixuan import (
    BalancedTernary,
    SHOU_COUNT,
    TamperError,
    TritError,
    ZAN_PER_SHOU,
    ZAN_TOTAL,
    int_to_trits,
    seal,
    shou_code,
    shou_codes,
    ternary_digits,
    trits_to_int,
    verify,
    verify_sequence,
    zan_code,
    zan_sequence,
)


class TestBalancedTernary(unittest.TestCase):
    def test_roundtrip(self):
        for n in range(-40, 41):
            self.assertEqual(trits_to_int(int_to_trits(n)), n, f"往返失败: {n}")

    def test_negative_5(self):
        # 5 = 9 - 3 - 1 -> [1, -1, -1]
        self.assertEqual(int_to_trits(5), [1, -1, -1])

    def test_negative_two(self):
        self.assertEqual(int_to_trits(-2), [-1, 1])
        self.assertEqual(trits_to_int([-1, 1]), -2)

    def test_invalid_trit(self):
        with self.assertRaises(TritError):
            trits_to_int([2])

    def test_add(self):
        a = BalancedTernary(7)
        b = BalancedTernary(-3)
        self.assertEqual((a + b).value, 4)

    def test_sub_rsub(self):
        a = BalancedTernary(5)
        b = BalancedTernary(9)
        self.assertEqual((a - b).value, -4)
        self.assertEqual((9 - a).value, 4)

    def test_mul(self):
        a = BalancedTernary(-4)
        b = BalancedTernary(6)
        self.assertEqual((a * b).value, -24)

    def test_neg_abs(self):
        a = BalancedTernary(-13)
        self.assertEqual((-a).value, 13)
        self.assertEqual(abs(a).value, 13)

    def test_eq_hash(self):
        self.assertEqual(BalancedTernary(9), BalancedTernary(trits=[1, 0, 0]))
        self.assertEqual(hash(BalancedTernary(9)), hash(BalancedTernary(9)))

    def test_int_conversion(self):
        self.assertEqual(int(BalancedTernary(-25)), -25)


class TestShouZan(unittest.TestCase):
    def test_constants(self):
        self.assertEqual(SHOU_COUNT, 81)
        self.assertEqual(ZAN_PER_SHOU, 9)
        self.assertEqual(ZAN_TOTAL, 729)

    def test_shou_codes_unique(self):
        codes = shou_codes()
        self.assertEqual(len(codes), 81)
        self.assertEqual(len(set(codes)), 81)

    def test_shou_code_range_guard(self):
        with self.assertRaises(ValueError):
            shou_code(81)
        with self.assertRaises(ValueError):
            shou_code(-1)

    def test_zan_sequence_shape(self):
        seq = zan_sequence()
        self.assertEqual(len(seq), 729)
        codes = [code for _, _, code in seq]
        self.assertEqual(len(set(codes)), 729)  # 六位码两两不同
        self.assertEqual(seq[0], (0, 0, (0, 0, 0, 0, 0, 0)))
        self.assertEqual(seq[-1][0], 80)
        self.assertEqual(seq[-1][1], 8)

    def test_zan_code_guard(self):
        with self.assertRaises(ValueError):
            zan_code(0, 9)

    def test_ternary_digits(self):
        self.assertEqual(ternary_digits(0, 4), [0, 0, 0, 0])
        self.assertEqual(ternary_digits(80, 4), [2, 2, 2, 2])
        self.assertEqual(ternary_digits(8, 2), [2, 2])
        with self.assertRaises(ValueError):
            ternary_digits(81, 4)
        with self.assertRaises(ValueError):
            ternary_digits(-1, 4)


class TestSealVerify(unittest.TestCase):
    def test_seal_deterministic(self):
        self.assertEqual(seal([1, 2, 3]), seal([1, 2, 3]))
        self.assertNotEqual(seal([1, 2, 3]), seal([1, 2, 4]))

    def test_verify_pass_and_tamper(self):
        obj = {"首": 81, "赞": 729}
        fp = seal(obj)
        self.assertTrue(verify(obj, fp))
        with self.assertRaises(TamperError):
            verify({"首": 81, "赞": 730}, fp)

    def test_verify_sequence_tamper(self):
        seq = zan_sequence()
        fp = seal([[s, z, list(c)] for s, z, c in seq])
        self.assertTrue(verify_sequence(seq, fp))
        same = list(seq)
        s, z, c = same[365]
        same[365] = (s, z, tuple(x for x in c))  # 同值不变
        self.assertTrue(verify_sequence(same, fp))
        broken = list(seq)
        s, z, c = broken[100]
        new_c = tuple((x + 1) % 3 for x in c)  # 普通三进制逐位扰动，必变
        broken[100] = (s, z, new_c)
        with self.assertRaises(TamperError):
            verify_sequence(broken, fp)


if __name__ == "__main__":
    unittest.main()
