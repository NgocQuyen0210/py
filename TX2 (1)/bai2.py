class TacGia:
    def __init__(self, ten, quoc_tich):
        self.ten = ten
        self.quoc_tich = quoc_tich

    def __str__(self):
        return f"{self.ten} ({self.quoc_tich})"


class Sach:
    def __init__(self, ma_sach, ten_sach, nam_xb, tac_gia: TacGia):
        self.ma_sach = ma_sach
        self.ten_sach = ten_sach
        self.nam_xb = nam_xb
        self.tac_gia = tac_gia   # hợp thành từ TacGia

    def get_tuoi_sach(self, nam_hien_tai=2025):
        return nam_hien_tai - self.nam_xb

    def __str__(self):
        return (f"Mã: {self.ma_sach}\n"
                f"Tên: {self.ten_sach}\n"
                f"Năm XB: {self.nam_xb}\n"
                f"Tác giả: {self.tac_gia}\n"
                f"Tuổi sách: {self.get_tuoi_sach()} năm")

    def __add__(self, other):
        return f"Tổng hợp: {self.ten_sach} & {other.ten_sach}"


class GiaoTrinh(Sach):
    def __init__(self, ma_sach, ten_sach, nam_xb, tac_gia, mon_hoc):
        super().__init__(ma_sach, ten_sach, nam_xb, tac_gia)
        self.mon_hoc = mon_hoc

    def __str__(self):
        return ("[Giáo trình]\n" +
                super().__str__() +
                f"\nMôn học: {self.mon_hoc}")


class ThamKhao(Sach):
    def __init__(self, ma_sach, ten_sach, nam_xb, tac_gia, linh_vuc):
        super().__init__(ma_sach, ten_sach, nam_xb, tac_gia)
        self.linh_vuc = linh_vuc

    def __str__(self):
        return ("[Tham khảo]\n" +
                super().__str__() +
                f"\nLĩnh vực: {self.linh_vuc}")


# ===== HÀM NHẬP =====
def nhap_tac_gia():
    print("  Nhập tác giả:")
    ten = input("    Tên tác giả: ")
    qt = input("    Quốc tịch: ")
    return TacGia(ten, qt)


def nhap_giao_trinh():
    print("\n--- Nhập sách GIÁO TRÌNH ---")
    ma = input("Mã sách: ")
    ten = input("Tên sách: ")
    nam = int(input("Năm xuất bản: "))
    tg = nhap_tac_gia()
    mon = input("Môn học: ")
    return GiaoTrinh(ma, ten, nam, tg, mon)


def nhap_tham_khao():
    print("\n--- Nhập sách THAM KHẢO ---")
    ma = input("Mã sách: ")
    ten = input("Tên sách: ")
    nam = int(input("Năm xuất bản: "))
    tg = nhap_tac_gia()
    lv = input("Lĩnh vực: ")
    return ThamKhao(ma, ten, nam, tg, lv)


def main():
    ds = []

    so_gt = int(input("Số giáo trình: "))
    for _ in range(so_gt):
        ds.append(nhap_giao_trinh())

    so_tk = int(input("\nSố sách tham khảo: "))
    for _ in range(so_tk):
        ds.append(nhap_tham_khao())

    print("\n===== DANH SÁCH SÁCH =====")
    for s in ds:
        print(s)
        print("-" * 40)

    # lấy 1 giáo trình và 1 tham khảo để cộng
    gt = next((s for s in ds if isinstance(s, GiaoTrinh)), None)
    tk = next((s for s in ds if isinstance(s, ThamKhao)), None)

    if gt and tk:
        print("\nKết quả phép cộng giữa một giáo trình và một tham khảo:")
        print(gt + tk)


if __name__ == "__main__":
    main()
