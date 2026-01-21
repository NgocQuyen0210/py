# =========================
# CÂU 2: XỬ LÝ TỪ ĐIỂN SẢN PHẨM
# =========================

# 1. Nhập vào từ điển gồm n sản phẩm
def nhap_san_pham():
    n = int(input("Nhap so san pham: "))
    san_pham = {}

    for i in range(n):
        print(f"\nNhap san pham thu {i+1}:")
        ma_sp = input("Ma san pham: ")
        so_luong = int(input("So luong ton kho: "))
        san_pham[ma_sp] = so_luong

    return san_pham


# 2. Khởi tạo từ điển thứ 2 gồm m item (loại sản phẩm)
def nhap_loai_san_pham():
    m = int(input("\nNhap so loai san pham: "))
    loai_sp = {}

    for i in range(m):
        print(f"\nNhap loai san pham thu {i+1}:")
        ma_loai = input("Ma loai san pham: ")
        ten_loai = input("Ten loai san pham: ")
        loai_sp[ma_loai] = ten_loai

    print("\nTu dien loai san pham:")
    for k, v in loai_sp.items():
        print(k, ":", v)

    return loai_sp


# 3. Kiểm tra sản phẩm SP01
def xu_ly_sp01(san_pham):
    if "SP01" in san_pham:
        san_pham["SP01"] = 100
        print("\nSP01 da ton tai -> cap nhat so luong = 100")
    else:
        so_luong = int(input("\nSP01 chua ton tai, nhap so luong cho SP01: "))
        san_pham["SP01"] = so_luong
        print("Da them SP01 vao tu dien")


# 4. Xóa các sản phẩm có số lượng = 0
def xoa_san_pham_het_hang(san_pham):
    san_pham_moi = {}
    for ma, sl in san_pham.items():
        if sl != 0:
            san_pham_moi[ma] = sl
    return san_pham_moi


# 5. Chuyển từ điển sang 2 danh sách
def chuyen_sang_list(san_pham):
    ds_ma_sp = list(san_pham.keys())
    ds_so_luong = list(san_pham.values())
    return ds_ma_sp, ds_so_luong


# 6. In 3 phần tử đầu và 3 phần tử cuối
def in_phan_tu_dau_cuoi(ds_ma_sp):
    print("\n3 phan tu dau tien cua danh sach ma san pham:")
    print(ds_ma_sp[:3])

    print("\n3 phan tu cuoi cua danh sach ma san pham:")
    print(ds_ma_sp[-3:])


# =========================
# HÀM MAIN
# =========================
def main():
    san_pham = nhap_san_pham()
    loai_sp = nhap_loai_san_pham()

    xu_ly_sp01(san_pham)

    san_pham = xoa_san_pham_het_hang(san_pham)

    print("\nTu dien san pham sau khi xu ly:")
    for ma, sl in san_pham.items():
        print(ma, ":", sl)

    ds_ma_sp, ds_so_luong = chuyen_sang_list(san_pham)

    print("\nDanh sach ma san pham:", ds_ma_sp)
    print("Danh sach so luong:", ds_so_luong)

    in_phan_tu_dau_cuoi(ds_ma_sp)


if __name__ == "__main__":
    main()
