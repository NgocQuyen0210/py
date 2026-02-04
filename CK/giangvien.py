class Nguoi:
    def __init__(self, ho_ten, ngay_sinh, dia_chi):
        self.ho_ten = ho_ten
        self.ngay_sinh = ngay_sinh
        self.dia_chi = dia_chi


class GiaoVien(Nguoi):
    def __init__(self, ho_ten, ngay_sinh, dia_chi,
                 mon_day, trinh_do, so_nam_ct):
        super().__init__(ho_ten, ngay_sinh, dia_chi)
        self.mon_day = mon_day
        self.trinh_do = trinh_do
        self.so_nam_ct = so_nam_ct   # số năm công tác (int)

    # nạp chồng toán tử <
    def __lt__(self, other):
        if not isinstance(other, GiaoVien):
            return NotImplemented
        return self.so_nam_ct < other.so_nam_ct

    def __str__(self):
        return (f"Ho ten: {self.ho_ten}, NS: {self.ngay_sinh}, "
                f"Dia chi: {self.dia_chi}, Mon day: {self.mon_day}, "
                f"Trinh do: {self.trinh_do}, So nam CT: {self.so_nam_ct}")


# --------- CÁC HÀM HỖ TRỢ ---------

def nhap_danh_sach_gv():
    ds = []
    while True:
        n = int(input("Nhap so giao vien (n > 3): "))
        if n > 3:
            break
        print("n phai > 3, nhap lai!")

    for i in range(n):
        print(f"\nNhap giao vien thu {i+1}:")
        ho_ten = input("  Ho ten: ")
        ngay_sinh = input("  Ngay sinh: ")
        dia_chi = input("  Dia chi: ")
        mon_day = input("  Mon day: ")
        trinh_do = input("  Trinh do (Cu nhan/Thac si/Tien si): ")
        so_nam_ct = int(input("  So nam cong tac: "))

        gv = GiaoVien(ho_ten, ngay_sinh, dia_chi,
                      mon_day, trinh_do, so_nam_ct)
        ds.append(gv)

    return ds


def in_danh_sach(ds):
    for gv in ds:
        print(gv)


def ghi_file(ds, ten_file):
    with open(ten_file, "w", encoding="utf-8") as f:
        for gv in ds:
            f.write(str(gv) + "\n")


# ---------------- CHƯƠNG TRÌNH CHÍNH ----------------

def main():
    ds_gv = nhap_danh_sach_gv()

    # Sắp xếp tăng dần theo số năm công tác (dùng toán tử < đã nạp chồng)
    ds_gv.sort()

    print("\nDanh sach giao vien sau khi sap xep tang dan theo so nam cong tac:")
    in_danh_sach(ds_gv)

    ghi_file(ds_gv, "GIAOVIEN.TXT")
    print("\nDa ghi ket qua vao tep GIAOVIEN.TXT")


if __name__ == "__main__":
    main()
