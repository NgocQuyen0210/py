from abc import ABC, abstractmethod

# --------- Lớp trừu tượng ---------
class SanPham(ABC):
    def __init__(self, ma, ten, don_gia, so_luong):
        self.ma = ma
        self.ten = ten
        self.don_gia = don_gia
        self.so_luong = so_luong

    @abstractmethod
    def tinh_thue(self):
        pass

    @abstractmethod
    def thanh_tien(self):
        pass


class Phieu(ABC):
    def __init__(self, ma_phieu, ten_khach):
        self.ma_phieu = ma_phieu
        self.ten_khach = ten_khach

    @abstractmethod
    def tong_tien(self):
        pass

    @abstractmethod
    def hien_thi(self):
        pass


# --------- Các lớp con ---------
class SanPhamThuong(SanPham):     # thuế 5%
    def tinh_thue(self):
        return self.don_gia * self.so_luong * 0.05

    def thanh_tien(self):
        return self.don_gia * self.so_luong + self.tinh_thue()


class SanPhamCaoCap(SanPham):     # thuế 10%
    def tinh_thue(self):
        return self.don_gia * self.so_luong * 0.10

    def thanh_tien(self):
        return self.don_gia * self.so_luong + self.tinh_thue()


class PhieuDonHang(Phieu):        # phiếu CHỨA danh sách sản phẩm (hợp thành)
    def __init__(self, ma_phieu, ten_khach):
        super().__init__(ma_phieu, ten_khach)
        self.ds_sp = []

    def them_san_pham(self, sp: SanPham):
        self.ds_sp.append(sp)

    def tong_tien(self):
        return sum(sp.thanh_tien() for sp in self.ds_sp)

    def hien_thi(self):
        print("PHIẾU ĐƠN HÀNG".center(50))
        print(f"Mã phiếu  : {self.ma_phieu}")
        print(f"Khách hàng: {self.ten_khach}")
        print("-" * 50)
        print(f"{'Mã':<6}{'Tên':<15}{'SL':>5}{'ĐG':>8}{'Thành tiền':>12}")
        print("-" * 50)
        for sp in self.ds_sp:
            print(f"{sp.ma:<6}{sp.ten:<15}{sp.so_luong:>5}"
                  f"{sp.don_gia:>8.0f}{sp.thanh_tien():>12.0f}")
        print("-" * 50)
        print(f"{'Tổng tiền':>38}{self.tong_tien():>12.0f}")


# --------- Chương trình chính ---------
def main():
    phieu = PhieuDonHang("PD01", "Nguyễn Việt Nam")

    sp1 = SanPhamThuong("K01", "Sữa hộp", 15000, 10)
    sp2 = SanPhamCaoCap("K02", "Sữa lon", 20000, 5)

    phieu.them_san_pham(sp1)
    phieu.them_san_pham(sp2)

    phieu.hien_thi()


if __name__ == "__main__":
    main()
