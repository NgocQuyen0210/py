import os
os.system('cls')

def nhap_danh_sach():
    ds = []
    n = int(input("Nhap so sinh vien (n >= 5): "))

    for i in range(n):
        print(f"\nNhap sinh vien thu {i+1}:")
        sv = {
            "ma_sv": input("Ma sinh vien: "),
            "ho_ten": input("Ho ten: "),
            "nam_sinh": int(input("Nam sinh: ")),
            "gioi_tinh": input("Gioi tinh: "),
            "que_quan": input("Que quan: "),
            "diem_thi": float(input("Diem thi: "))
        }
        ds.append(sv)
    return ds


# ---------------- HÀM 2: Tìm điểm thi cao nhất ----------------
def diem_cao_nhat(ds):
    max_diem = ds[0]["diem_thi"]
    for sv in ds:
        if sv["diem_thi"] > max_diem:
            max_diem = sv["diem_thi"]
    return max_diem


# ---------------- HÀM 3: Xóa sinh viên theo mã ----------------
def xoa_sinh_vien(ds, ma_sv):
    for sv in ds:
        if sv["ma_sv"] == ma_sv:
            ds.remove(sv)
            return


# ---------------- CHƯƠNG TRÌNH CHÍNH ----------------
def main():
    ds = nhap_danh_sach()

    max_diem = diem_cao_nhat(ds)

    print("\nSinh vien co diem cao nhat:")
    for sv in ds:
        if sv["diem_thi"] == max_diem:
            print(sv)
            xoa_sinh_vien(ds, sv["ma_sv"])
            break

    print("\nDanh sach sinh vien sau khi xoa:")
    for sv in ds:
        print(sv)


if __name__ == "__main__":
    main()
