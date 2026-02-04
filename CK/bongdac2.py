import os
os.system('cls')
class Nguoi:
    def __init__(self, ho_ten, tuoi, quoc_tich):
        self.ho_ten = ho_ten
        self.tuoi = tuoi
        self.quoc_tich = quoc_tich


class CauLacBo:
    def __init__(self, ten_clb, ma_clb, hlv, nam_tl):
        self.ten_clb = ten_clb
        self.ma_clb = ma_clb
        self.hlv = hlv
        self.nam_tl = nam_tl

    def __str__(self):
        return f"{self.ten_clb} ({self.ma_clb}), HLV: {self.hlv}, Nam TL: {self.nam_tl}"


class CauThu(Nguoi):
    def __init__(self, ho_ten, tuoi, quoc_tich,
                 ma_ct, vi_tri, so_ao, clb: CauLacBo):
        super().__init__(ho_ten, tuoi, quoc_tich)
        self.ma_ct = ma_ct
        self.vi_tri = vi_tri
        self.so_ao = so_ao

        # HỢP THÀNH: Cầu thủ CHỨA một đối tượng CâuLacBo
        self.clb = clb

    def __str__(self):
        return (f"Ma CT: {self.ma_ct}, Ten: {self.ho_ten}, Tuoi: {self.tuoi}, "
                f"QT: {self.quoc_tich}, Vi tri: {self.vi_tri}, "
                f"So ao: {self.so_ao}, CLB: {self.clb.ten_clb}")


# ----------------- CÁC HÀM XỬ LÝ -----------------

def nhap_clb():
    print("=== Nhap thong tin CAU LAC BO ===")
    ten = input("Ten CLB: ")
    ma = input("Ma CLB: ")
    hlv = input("Huan luyen vien: ")
    nam = int(input("Nam thanh lap: "))
    return CauLacBo(ten, ma, hlv, nam)


def nhap_danh_sach_cauthu(clb):
    """Nhập danh sách n > 3 cầu thủ thuộc CLB clb (hợp thành)."""
    ds = []
    while True:
        n = int(input("Nhap so cau thu (n > 3): "))
        if n > 3:
            break
        print("n phai > 3, nhap lai!")

    for i in range(n):
        print(f"\nNhap cau thu thu {i+1}:")
        ho_ten = input("  Ho ten: ")
        tuoi = int(input("  Tuoi: "))
        quoc_tich = input("  Quoc tich: ")
        ma_ct = input("  Ma cau thu: ")
        vi_tri = input("  Vi tri: ")
        so_ao = int(input("  So ao: "))

        # Mỗi cầu thủ đều được gắn với cùng 1 đối tượng CLB (hợp thành)
        ct = CauThu(ho_ten, tuoi, quoc_tich, ma_ct, vi_tri, so_ao, clb)
        ds.append(ct)
    return ds


def in_danh_sach(ds):
    print("\n=== DANH SACH CAU THU ===")
    for ct in ds:
        print(ct)


def sua_so_ao_ronaldo(ds):
    """Sửa số áo cầu thủ có tên Cristiano Ronaldo thành 7 (nếu có)."""
    for ct in ds:
        if ct.ho_ten.lower() == "cristiano ronaldo":
            ct.so_ao = 7


def dem_cau_thu_tuoi_nho_20(ds):
    dem = 0
    for ct in ds:
        if ct.tuoi < 20:
            dem += 1
    return dem


def sap_xep_tang_theo_so_ao(ds):
    ds.sort(key=lambda ct: ct.so_ao)


# ----------------- CHƯƠNG TRÌNH CHÍNH -----------------

def main():
    # 1. Khởi tạo thông tin 1 câu lạc bộ (đối tượng CLB)
    clb = nhap_clb()
    print("\nCLB vua tao:")
    print(clb)

    # 2. Nhập danh sách n > 3 cầu thủ thuộc CLB đó
    ds_cauthu = nhap_danh_sach_cauthu(clb)
    in_danh_sach(ds_cauthu)

    # 3. Sửa số áo Cristiano Ronaldo thành 7 (nếu có)
    sua_so_ao_ronaldo(ds_cauthu)

    # 4. Đếm số cầu thủ có tuổi < 20
    so_tre = dem_cau_thu_tuoi_nho_20(ds_cauthu)
    print(f"\nSo cau thu co tuoi nho hon 20: {so_tre}")

    # 5. Sắp xếp danh sách cầu thủ theo số áo tăng dần và in ra
    sap_xep_tang_theo_so_ao(ds_cauthu)
    print("\n=== DANH SACH SAU KHI SAP XEP TANG DAN THEO SO AO ===")
    in_danh_sach(ds_cauthu)


if __name__ == "__main__":
    main()
