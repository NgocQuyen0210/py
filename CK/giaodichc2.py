import os
os.system('cls')


class GiaoDich:
    def __init__(self, ma_gd, loai_gd, ngay_gd, gia_tri_gd, loai_ts):
        self.ma_gd = ma_gd
        self.loai_gd = loai_gd
        self.ngay_gd = ngay_gd
        self.gia_tri_gd = gia_tri_gd
        self.loai_ts = loai_ts

    def __str__(self):
        return (f"Ma GD: {self.ma_gd}, Loai GD: {self.loai_gd}, "
                f"Ngay GD: {self.ngay_gd}, Gia tri GD: {self.gia_tri_gd}, "
                f"Loai TS: {self.loai_ts}")

    # Nạp chồng toán tử >
    def __gt__(self, other):
        if not isinstance(other, GiaoDich):
            return NotImplemented
        if self.loai_ts != other.loai_ts:
            return False
        return self.gia_tri_gd > 500_000_000 and other.gia_tri_gd <= 500_000_000


def nhap_danh_sach():
    ds = []
    while True:
        n = int(input("Nhap so luong giao dich (n > 3): "))
        if n > 3:
            break
        print("n phai > 3, nhap lai!")

    for i in range(n):
        print(f"\nNhap giao dich thu {i+1}:")
        ma = input("  Ma GD: ")
        loai_gd = input("  Loai GD (Mua/Ban): ")
        ngay = input("  Ngay GD: ")
        gia_tri = float(input("  Gia tri GD: "))
        loai_ts = input("  Loai tai san: ")

        ds.append(GiaoDich(ma, loai_gd, ngay, gia_tri, loai_ts))
    return ds


def sap_xep(ds):
    # SẮP XẾP TOÀN BỘ DANH SÁCH
    ds.sort(key=lambda gd: gd.gia_tri_gd)


def loc_vang(ds):
    return [gd for gd in ds if gd.loai_ts.lower() in ["vang", "vàng"]]


def hien_thi_va_ghi_file(ds, ten_file):
    print("\nDanh sach giao dich VANG:")
    for gd in ds:
        print(gd)

    with open(ten_file, "w", encoding="utf-8") as f:
        for gd in ds:
            f.write(str(gd) + "\n")

    print(f"\nDa ghi file {ten_file}")


def main():
    ds = nhap_danh_sach()

    # Sắp xếp TOÀN BỘ danh sách
    sap_xep(ds)

    # Lọc giao dịch Vàng sau khi đã sắp xếp
    ds_vang = loc_vang(ds)

    hien_thi_va_ghi_file(ds_vang, "VANG.TXT")


if __name__ == "__main__":
    main()





    
        