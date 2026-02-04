import os
os.system('cls')
def nhap():
    n = int(input("Nhập số môn học: "))
    ds = {}
    for i in range(n):
        print(f"\nMôn học thứ {i+1}:")
        ma = input("Mã môn học: ")
        ten = input("Tên môn học: ")
        tc = int(input("Số tín chỉ: "))
        hk = input("Học kì: ")
        gv = input("Giảng viên: ")

        # Lưu: [tên, tín chỉ, học kì, giảng viên]
        ds[ma] = [ten, tc, hk, gv]

    return ds


def nhap_so_dang_ky(ma_mon, ds_mon):
    so_sv = int(input(f"Nhập số sinh viên đăng ký môn {ma_mon}: "))
    ds_mon[ma_mon].append(so_sv)   # thêm vào vị trí thứ 5 (index 4)


def kiem_tra_dang_ky(ma_mon, ds_mon):
    """
    Trả về True nếu môn này ĐÃ có số sinh viên đăng ký (tức là list có 5 phần tử),
    False nếu CHƯA có (mới chỉ có 4 phần tử).
    """
    return len(ds_mon[ma_mon]) == 5


def main():
    ds_mon = nhap()

    # Nếu môn nào chưa có số SV đăng ký thì mới hỏi nhập
    for ma in ds_mon:
        if not kiem_tra_dang_ky(ma, ds_mon):
            nhap_so_dang_ky(ma, ds_mon)

    # Tính tổng số lượt đăng ký (mon[4] chính là so_sv)
    tong = sum(mon[4] for mon in ds_mon.values())
    print("\nTổng số lượt đăng ký tất cả các môn:", tong)


if __name__ == "__main__":
    main()
