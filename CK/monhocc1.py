# Hàm 1: Khởi tạo từ điển môn học
def khoi_tao_mon_hoc():
    ds_mon = {}
    while True:
        n = int(input("Nhap so mon hoc (n >= 5): "))
        if n >= 5:
            break
        print("n phai >= 5, nhap lai!")

    for i in range(n):
        print(f"\nNhap thong tin mon hoc thu {i+1}:")
        ma_mon = input("  Ma mon hoc: ")
        ten_mon = input("  Ten mon: ")
        so_tc = int(input("  So tin chi: "))
        hoc_ky = int(input("  Hoc ky: "))
        giang_vien = input("  Giang vien: ")

        # value: [Ten mon, So tin chi, Hoc ky, Giang vien]
        ds_mon[ma_mon] = [ten_mon, so_tc, hoc_ky, giang_vien]

    return ds_mon


# Hàm 2: Nhập số lượng sinh viên đăng ký cho 1 môn
def nhap_so_dang_ky(ma_mon, ds_mon):
    if ma_mon not in ds_mon:
        print("Khong ton tai ma mon:", ma_mon)
        return

    so_dk = int(input(f"  Nhap so sinh vien dang ky cho mon {ma_mon}: "))

    # Nếu chưa có phần tử thứ 5 thì thêm mới, nếu có rồi thì ghi đè
    if len(ds_mon[ma_mon]) == 4:
        ds_mon[ma_mon].append(so_dk)
    else:
        ds_mon[ma_mon][4] = so_dk


# Hàm 3: Kiểm tra môn đã có số lượng đăng ký chưa
def kiem_tra_dang_ky(ma_mon, ds_mon):
    if ma_mon not in ds_mon:
        return False
    # Chưa có phần tử thứ 5 => chưa có đăng ký
    if len(ds_mon[ma_mon]) < 5:
        return False
    # Có phần tử thứ 5 rồi
    return True


# ---------------- CHƯƠNG TRÌNH CHÍNH ----------------
def main():
    # 1. Nhập danh sách môn học
    ds_mon = khoi_tao_mon_hoc()

    # 2. Bổ sung thông tin đăng ký nếu thiếu
    print("\n=== Bo sung thong tin dang ky (neu chua co) ===")
    for ma_mon in ds_mon.keys():
        if not kiem_tra_dang_ky(ma_mon, ds_mon):
            print(f"\nMon {ma_mon} chua co so luong dang ky.")
            nhap_so_dang_ky(ma_mon, ds_mon)

    # 3. Tính tổng số lượt đăng ký
    tong_dk = 0
    for info in ds_mon.values():
        # info = [Ten, SoTC, HocKy, GV, SoDK]
        if len(info) >= 5:
            tong_dk += info[4]

    # 4. In kết quả
    print("\n=== DANH SACH MON HOC SAU KHI BO SUNG ===")
    for ma_mon, info in ds_mon.items():
        ten, so_tc, hoc_ky, gv, so_dk = info
        print(f"Ma: {ma_mon}, Ten: {ten}, Tin chi: {so_tc}, "
              f"Hoc ky: {hoc_ky}, GV: {gv}, So DK: {so_dk}")

    print("\nTong so luot dang ky tat ca cac mon:", tong_dk)


if __name__ == "__main__":
    main()
