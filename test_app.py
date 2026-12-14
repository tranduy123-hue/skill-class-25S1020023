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

    def xem_va_doc_ket_qua(self):
        from contextlib import redirect_stdout
        from io import StringIO

        output = StringIO()
        with redirect_stdout(output):
            tong = app.xem_lop()
        return tong, output.getvalue().splitlines()

    def test_chua_co_dang_ky(self):
        tong, dong = self.xem_va_doc_ket_qua()
        self.assertEqual(tong, 0)
        self.assertEqual(len(dong), 3)
        self.assertIn("0/3", dong[1])

    def test_tong_phi_theo_luot(self):
        self.lop[0]["ds_sv"] = ["A", "B"]
        self.lop[1]["ds_sv"] = ["A"]
        tong, dong = self.xem_va_doc_ket_qua()
        self.assertEqual(tong, 120000)
        self.assertEqual(dong, [
            "L01 - Kỹ năng thuyết trình: 2/2",
            "L02 - Tiếng Anh giao tiếp: 1/3",
            "L03 - Thiết kế đồ họa: 0/2",
        ])

    def test_khong_co_lop(self):
        self.lop.clear()
        self.assertEqual(self.xem_va_doc_ket_qua(), (0, []))

    def test_chuyen_thanh_cong(self):
        self.lop[0]["ds_sv"] = ["A", "B"]
        self.lop[1]["ds_sv"] = ["C", "D"]
        self.assertIs(app.chuyen_lop("A", "L01", "L02"), True)
        self.assertEqual([x["ds_sv"] for x in self.lop], [["B"], ["C", "D", "A"], []])

    def test_chuyen_that_bai_giu_nguyen_danh_sach(self):
        self.lop[0]["ds_sv"] = ["A"]
        for sv, cu, moi, ds in [
            ("A", "X", "L02", []),
            ("A", "L01", "X", []),
            ("B", "L01", "L02", []),
            ("A", "L01", "L02", ["B", "C", "D"]),
            ("A", "L01", "L02", ["A"]),
            ("A", "L01", "L01", []),
        ]:
            with self.subTest(sv=sv, cu=cu, moi=moi, ds=ds):
                self.lop[1]["ds_sv"] = ds
                truoc = deepcopy(self.lop)
                self.assertIs(app.chuyen_lop(sv, cu, moi), False)
                self.assertEqual(self.lop, truoc)
