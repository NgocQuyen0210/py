import os
os.system('cls')

# =======================
# LỚP SẢN PHẨM
# =======================
class SanPham:
    def __init__(self, ma_sp, ten_sp, gia_ban):
        self.ma_sp = ma_sp
        self.ten_sp = ten_sp
        self.gia_ban = gia_ban

    def hien_thi(self):
        print(f"  {self.ma_sp} - {self.ten_sp} - {self.gia_ban}")


# =======================
# LỚP ĐƠN HÀNG (HỢP THÀNH)
# =======================
class DonHang:
    def __init__(self, ma_don, ngay_lap):
        self.ma_don = ma_don
        self.ngay_lap = ngay_lap
        self.ds_san_pham = []   # HỢP THÀNH

    def them_san_pham(self, sp):
        self.ds_san_pham.append(sp)

    def tinh_tong_tien(self):
        tong = 0
        for sp in self.ds_san_pham:
            tong += sp.gia_ban
        return tong

    def hien_thi(self):
        print(f"Đơn hàng: {self.ma_don}")
        print(f"Ngày lập: {self.ngay_lap}")
        print("Sản phẩm:")
        for sp in self.ds_san_pham:
            sp.hien_thi()
        print(f"Tổng tiền: {self.tinh_tong_tien()}")


# =======================
# LỚP ĐƠN HÀNG ONLINE (KẾ THỪA)
# =======================
class DonHangOnline(DonHang):
    def __init__(self, ma_don, ngay_lap, dia_chi, phi_van_chuyen):
        super().__init__(ma_don, ngay_lap)
        self.dia_chi = dia_chi
        self.phi_van_chuyen = phi_van_chuyen

    def tinh_tong_tien(self):
        return super().tinh_tong_tien() + self.phi_van_chuyen

    def hien_thi(self):
        super().hien_thi()
        print(f"Địa chỉ: {self.dia_chi}")
        print(f"Phí vận chuyển: {self.phi_van_chuyen}")
        print(f"Tổng thanh toán: {self.tinh_tong_tien()}")
        print()


# =======================
# HÀM GỘP 2 ĐƠN HÀNG
# =======================
def gop_don_hang(dh1, dh2, ma_don_moi, ngay_lap):
    don_moi = DonHangOnline(
        ma_don_moi,
        ngay_lap,
        dh1.dia_chi,
        dh1.phi_van_chuyen + dh2.phi_van_chuyen
    )

    for sp in dh1.ds_san_pham:
        don_moi.them_san_pham(sp)

    for sp in dh2.ds_san_pham:
        don_moi.them_san_pham(sp)

    return don_moi


# =======================
# MAIN
# =======================
def main():
    # Sản phẩm
    sp1 = SanPham("SP01", "Chuột", 300000)
    sp2 = SanPham("SP02", "Bàn phím", 800000)
    sp3 = SanPham("SP03", "Tai nghe", 500000)

    # Đơn hàng 1
    dh1 = DonHangOnline("DH01", "01/02/2026", "Hà Nội", 30000)
    dh1.them_san_pham(sp1)
    dh1.them_san_pham(sp2)

    # Đơn hàng 2
    dh2 = DonHangOnline("DH02", "02/02/2026", "Hà Nội", 40000)
    dh2.them_san_pham(sp3)

    print("=== ĐƠN HÀNG 1 ===")
    dh1.hien_thi()

    print("=== ĐƠN HÀNG 2 ===")
    dh2.hien_thi()

    # Gộp đơn
    dh_gop = gop_don_hang(dh1, dh2, "DH_GOP", "03/02/2026")

    print("=== ĐƠN HÀNG GỘP ===")
    dh_gop.hien_thi()


if __name__ == "__main__":
    main()
