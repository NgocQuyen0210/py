# =======================
# Lớp Tác Giả
# =======================
class TacGia:
    def __init__(self, ten, quoc_tich):
        self.ten = ten
        self.quoc_tich = quoc_tich

    def __str__(self):
        return f"Tác giả: {self.ten} ({self.quoc_tich})"


# =======================
# Lớp Sách (HỢP THÀNH)
# =======================
class Sach:
    def __init__(self, ma_sach, ten_sach, nam_xuat_ban, tac_gia):
        self.ma_sach = ma_sach
        self.ten_sach = ten_sach
        self.nam_xuat_ban = nam_xuat_ban
        self.tac_gia = tac_gia   # <-- HỢP THÀNH

    def get_tuoi_sach(self):
        return 2025 - self.nam_xuat_ban

    def __str__(self):
        return (
            f"Mã sách: {self.ma_sach}\n"
            f"Tên sách: {self.ten_sach}\n"
            f"Năm xuất bản: {self.nam_xuat_ban}\n"
            f"{self.tac_gia}\n"
            f"Tuổi sách: {self.get_tuoi_sach()} năm"
        )

    def __add__(self, other):
        return f"Tổng hợp: {self.ten_sach} & {other.ten_sach}"


# =======================
# Lớp Giáo Trình (KẾ THỪA)
# =======================
class GiaoTrinh(Sach):
    def __init__(self, ma_sach, ten_sach, nam_xuat_ban, tac_gia, mon_hoc):
        super().__init__(ma_sach, ten_sach, nam_xuat_ban, tac_gia)
        self.mon_hoc = mon_hoc

    def __str__(self):
        return super().__str__() + f"\nMôn học: {self.mon_hoc}"


# =======================
# Lớp Tham Khảo (KẾ THỪA)
# =======================
class ThamKhao(Sach):
    def __init__(self, ma_sach, ten_sach, nam_xuat_ban, tac_gia, linh_vuc):
        super().__init__(ma_sach, ten_sach, nam_xuat_ban, tac_gia)
        self.linh_vuc = linh_vuc

    def __str__(self):
        return super().__str__() + f"\nLĩnh vực: {self.linh_vuc}"


# =======================
# MAIN
# =======================
def main():
    # Tạo tác giả
    tg1 = TacGia("Nguyễn Văn A", "Việt Nam")
    tg2 = TacGia("Trần Thị B", "Việt Nam")

    # Tạo sách
    gt = GiaoTrinh(
        "GT01",
        "Lập trình Python",
        2020,
        tg1,
        "Công nghệ thông tin"
    )

    tk = ThamKhao(
        "TK01",
        "Trí tuệ nhân tạo",
        2018,
        tg2,
        "Khoa học máy tính"
    )

    # In thông tin sách
    print("=== GIÁO TRÌNH ===")
    print(gt)
    print("\n=== SÁCH THAM KHẢO ===")
    print(tk)

    # Phép cộng 2 sách
    print("\n=== KẾT QUẢ PHÉP CỘNG ===")
    print(gt + tk)


if __name__ == "__main__":
    main()
