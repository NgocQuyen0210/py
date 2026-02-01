class SanPham:
    def __init__(self, ma, ten, gia):
        self.ma = ma
        self.ten = ten
        self.gia = gia

    def __str__(self):
        return f"{self.ma} - {self.ten} - {self.gia}"


class DonHang:
    def __init__(self, ma, ngay):
        self.ma = ma
        self.ngay = ngay
        self.ds = []              # hợp thành: chứa các SanPham

    # HỢP THÀNH: tự tạo SanPham từ dữ liệu đơn giản
    def them_san_pham(self, ma, ten, gia):
        sp = SanPham(ma, ten, gia)
        self.ds.append(sp)

    def tinh_tong_tien(self):
        return sum(sp.gia for sp in self.ds)

    # nạp chồng toán tử +
    def __add__(self, other):
        dh = DonHang(self.ma + "+" + other.ma, self.ngay)
        dh.ds = self.ds + other.ds
        return dh

    def __str__(self):
        s = f"Đơn {self.ma} ({self.ngay})\n"
        for sp in self.ds:
            s += "  " + str(sp) + "\n"
        s += f"Tổng: {self.tinh_tong_tien()}\n"
        return s


class DonHangOnline(DonHang):
    def __init__(self, ma, ngay, diachi, ship):
        super().__init__(ma, ngay)
        self.diachi = diachi
        self.ship = ship

    # ghi đè: thêm phí ship
    def tinh_tong_tien(self):
        return super().tinh_tong_tien() + self.ship

    def __str__(self):
        s = f"Đơn ONLINE {self.ma} ({self.ngay})\n"
        s += f"Địa chỉ: {self.diachi}\n"
        for sp in self.ds:
            s += "  " + str(sp) + "\n"
        s += f"Tiền hàng: {super().tinh_tong_tien()}\n"
        s += f"Phí ship: {self.ship}\n"
        s += f"==> Tổng: {self.tinh_tong_tien()}\n"
        return s


def nhap_don(stt):
    print(f"\n=== NHẬP ĐƠN ONLINE {stt} ===")
    ma = input("Mã đơn: ")
    ngay = input("Ngày lập: ")
    diachi = input("Địa chỉ: ")
    ship = float(input("Phí ship: "))
    dh = DonHangOnline(ma, ngay, diachi, ship)

    n = int(input("Số sản phẩm: "))
    for i in range(n):
        print(f"  Sản phẩm {i+1}:")
        ma_sp = input("    Mã SP: ")
        ten_sp = input("    Tên SP: ")
        gia_sp = float(input("    Giá: "))
        dh.them_san_pham(ma_sp, ten_sp, gia_sp)
    return dh


def main():
    d1 = nhap_don(1)
    d2 = nhap_don(2)

    print("\n--- ĐƠN 1 ---")
    print(d1)
    print("--- ĐƠN 2 ---")
    print(d2)

    print("--- ĐƠN GỘP (1 + 2) ---")
    print(d1 + d2)


if __name__ == "__main__":
    main()
