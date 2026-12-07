import unittest

from alg import Stek, nabor, nod, nod_rek, sliy, vstav


class Proverki(unittest.TestCase):
    def test_sort(self):
        prim = [[], [3], [1, 2, 3], [3, 2, 1], [-2, 0, -2, 4, -5]]
        for seed in range(10):
            prim.append(nabor(50, "sluch", seed))
        for sort in (vstav, sliy):
            for sp in prim:
                with self.subTest(sort=sort.__name__, sp=sp):
                    kop = sp.copy()
                    itog = sort(sp)
                    self.assertEqual(itog, sorted(kop))
                    self.assertEqual(sp, kop)
                    self.assertIsNot(itog, sp)
            for osh in ("123", [1, "dva"]):
                with self.assertRaises(TypeError):
                    sort(osh)

    def test_nod(self):
        for f in (nod, nod_rek):
            for a, b, otv in [(0, 0, 0), (0, -9, 9), (24, -18, 6), (7, 5, 1)]:
                self.assertEqual(f(a, b), otv)
            for a, b in [(1.5, 2), (3, "2"), (True, 1)]:
                with self.assertRaises(TypeError):
                    f(a, b)

    def test_stek(self):
        st = Stek()
        self.assertFalse(st)
        for i in range(3):
            st.dob(i)
            self.assertTrue(st)
            self.assertEqual(st.verh(), i)
            self.assertEqual(len(st), i + 1)
        for i in (2, 1, 0):
            self.assertEqual(st.snyat(), i)
            self.assertEqual(len(st), i)
        self.assertFalse(st)
        for f in (st.verh, st.snyat):
            with self.assertRaises(IndexError):
                f()

    def test_nabor(self):
        por = list(range(100))
        self.assertEqual(nabor(100, "por"), por)
        self.assertEqual(nabor(100, "obr"), por[::-1])
        for vid in ("sluch", "povt", "pochti"):
            sp = nabor(100, vid, 1)
            self.assertEqual(len(sp), 100)
            self.assertEqual(sp, nabor(100, vid, 1))
            self.assertNotEqual(sp, nabor(100, vid, 2))
        pochti = nabor(100, "pochti", 1)
        self.assertEqual(sorted(pochti), por)
        self.assertEqual(sum(a != b for a, b in zip(pochti, por)), 2)
        self.assertLessEqual(len(set(nabor(100, "povt", 1))), 4)
        for vid in ("sluch", "povt", "pochti", "por", "obr"):
            self.assertEqual(nabor(0, vid), [])
