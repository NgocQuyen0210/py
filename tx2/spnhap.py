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
        print("Danh sách sản phẩm:")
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
# MAIN – NHẬP TỪ BÀN PHÍM
# =======================
def main():
    # ----- ĐƠN HÀNG 1 -----
    print("NHẬP ĐƠN HÀNG 1")
    ma1 = input("Mã đơn: ")
    ngay1 = input("Ngày lập: ")
    dia_chi1 = input("Địa chỉ: ")
    phi1 = int(input("Phí vận chuyển: "))

    dh1 = DonHangOnline(ma1, ngay1, dia_chi1, phi1)

    n1 = int(input("Số sản phẩm đơn 1: "))
    for i in range(n1):
        print(f"Nhập sản phẩm {i+1}")
        ma_sp = input("  Mã SP: ")
        ten_sp = input("  Tên SP: ")
        gia = int(input("  Giá bán: "))
        dh1.them_san_pham(SanPham(ma_sp, ten_sp, gia))

    # ----- ĐƠN HÀNG 2 -----
    print("\nNHẬP ĐƠN HÀNG 2")
    ma2 = input("Mã đơn: ")
    ngay2 = input("Ngày lập: ")
    dia_chi2 = input("Địa chỉ: ")
    phi2 = int(input("Phí vận chuyển: "))

    dh2 = DonHangOnline(ma2, ngay2, dia_chi2, phi2)

    n2 = int(input("Số sản phẩm đơn 2: "))
    for i in range(n2):
        print(f"Nhập sản phẩm {i+1}")
        ma_sp = input("  Mã SP: ")
        ten_sp = input("  Tên SP: ")
        gia = int(input("  Giá bán: "))
        dh2.them_san_pham(SanPham(ma_sp, ten_sp, gia))

    # ----- IN KẾT QUẢ -----
    print("\n=== ĐƠN HÀNG 1 ===")
    dh1.hien_thi()

    print("=== ĐƠN HÀNG 2 ===")
    dh2.hien_thi()

    # ----- GỘP ĐƠN -----
    dh_gop = gop_don_hang(dh1, dh2, "DH_GOP", "Hôm nay")

    print("=== ĐƠN HÀNG GỘP ===")
    dh_gop.hien_thi()


if __name__ == "__main__":
    main()
