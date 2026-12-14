import unittest
from copy import deepcopy
from unittest.mock import patch

import app


class TestLop(unittest.TestCase):
    def setUp(self):
        self.lop = deepcopy(app.lop)
        patcher = patch.object(app, "lop", self.lop)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_dang_ky_dung_lop(self):
        self.assertIs(app.dang_ky("L02", "A"), True)
        self.assertEqual([x["ds_sv"] for x in self.lop], [[], ["A"], []])

    def test_lop_khong_ton_tai(self):
        truoc = deepcopy(self.lop)
        self.assertIs(app.dang_ky("X", "A"), False)
        self.assertEqual(self.lop, truoc)

    def test_trung_ma(self):
        self.lop[0]["ds_sv"] = ["A"]
        self.assertIs(app.dang_ky("L01", "A"), False)
        self.assertEqual(self.lop[0]["ds_sv"], ["A"])

    def test_cho_cuoi_va_lop_day(self):
        self.lop[0]["ds_sv"] = ["A"]
        self.assertIs(app.dang_ky("L01", "B"), True)
        self.assertIs(app.dang_ky("L01", "C"), False)
        self.assertEqual(self.lop[0]["ds_sv"], ["A", "B"])
