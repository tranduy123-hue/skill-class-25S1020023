HOC_PHI = 40000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    for khoa in lop:
        if khoa["ma"] == ma_lop:
            ds_sv = khoa["ds_sv"]
            if ma_sv in ds_sv or len(ds_sv) >= khoa["si_so"]:
                return False
            ds_sv.append(ma_sv)
            return True
    return False


def xem_lop():
    tong = 0
    for khoa in lop:
        so_sv = len(khoa["ds_sv"])
        print(f"{khoa['ma']} - {khoa['ten']}: {so_sv}/{khoa['si_so']}")
        tong += so_sv
    return tong * HOC_PHI


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    pass


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
