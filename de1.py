def nhap_danh_sach_cn():
    n = int(input("Nhap so cong nhan: "))
    ds = []

    for i in range(n):
        print(f"\nNhap thong tin cong nhan thu {i+1}:")
        ma = input("Ma CN: ")
        ten = input("Ho ten: ")
        luong_ngay = float(input("Luong ngay: "))
        so_ngay = int(input("So ngay cong: "))
        phu_cap = float(input("Phu cap: "))

        luong_cb = luong_ngay * so_ngay
        tong_thu_nhap = luong_cb + phu_cap

        cn = {
            "MaCN": ma,
            "HoTen": ten,
            "LuongNgay": luong_ngay,
            "SoNgayCong": so_ngay,
            "PhuCap": phu_cap,
            "LuongCoBan": luong_cb,
            "TongThuNhap": tong_thu_nhap
        }

        ds.append(cn)

    return ds


def hien_thi_bang(ds):
    print("\n+----------+--------------------+------------+------------+------------+----------------+")
    print("| Ma CN    | Ho ten             | Luong ngay | Ngay cong  | Phu cap    | Tong thu nhap  |")
    print("+----------+--------------------+------------+------------+------------+----------------+")

    for cn in ds:
        print("| {:<8} | {:<18} | {:<10} | {:<10} | {:<10} | {:<14} |".format(
            cn["MaCN"], cn["HoTen"], cn["LuongNgay"],
            cn["SoNgayCong"], cn["PhuCap"], cn["TongThuNhap"]
        ))

    print("+----------+--------------------+------------+------------+------------+----------------+")


def tim_thu_nhap_lon_nhat(ds):
    max_tn = max(cn["TongThuNhap"] for cn in ds)
    print("\nCong nhan co tong thu nhap lon nhat:")
    for cn in ds:
        if cn["TongThuNhap"] == max_tn:
            print(cn["MaCN"], cn["HoTen"], cn["TongThuNhap"])


def tim_cn_dieu_kien(ds):
    print("\nCong nhan co tong thu nhap > 15 trieu va khong co khoan = 0:")
    for cn in ds:
        if (cn["TongThuNhap"] > 15000000 and
            cn["LuongNgay"] != 0 and
            cn["SoNgayCong"] != 0 and
            cn["PhuCap"] != 0):
            print(cn["MaCN"], cn["HoTen"], cn["TongThuNhap"])

import pandas as pd

def cau_2_pandas(ds):
    # Tạo DataFrame từ Câu 1
    df = pd.DataFrame(ds)

    print("\nDATAFRAME BAN DAU:")
    print(df.to_string(index=False))

    # -----------------
    # 1. THÊM DỮ LIỆU
    # -----------------
    cn_moi = {
        "MaCN": "CN99",
        "HoTen": "Cong Nhan Moi",
        "LuongNgay": 550000,
        "SoNgayCong": 27,
        "PhuCap": 2500000,
        "LuongCoBan": 550000 * 27,
        "TongThuNhap": 550000 * 27 + 2500000
    }

    df = pd.concat([df, pd.DataFrame([cn_moi])], ignore_index=True)

    print("\nSAU KHI THEM CONG NHAN:")
    print(df.to_string(index=False))

    # -----------------
    # 2. SẮP XẾP THEO THU NHẬP (GIẢM DẦN)
    # -----------------
    df_sorted = df.sort_values(by="TongThuNhap", ascending=False)

    print("\nSAU KHI SAP XEP THEO TONG THU NHAP (GIAM DAN):")
    print(df_sorted.to_string(index=False))

    # -----------------
    # 3. GIÁ TRỊ ĐẦU – CUỐI
    # -----------------
    print("\nCONG NHAN CO THU NHAP CAO NHAT:")
    print(df_sorted.iloc[0])

    print("\nCONG NHAN CO THU NHAP THAP NHAT:")
    print(df_sorted.iloc[-1])

    # -----------------
    # 4. LỌC THEO ĐIỀU KIỆN
    # -----------------
    dk = (
        (df["TongThuNhap"] > 15000000) &
        (df["LuongNgay"] != 0) &
        (df["SoNgayCong"] != 0) &
        (df["PhuCap"] != 0)
    )

    print("\nCONG NHAN THOA DIEU KIEN:")
    print(df[dk].to_string(index=False))

    # -----------------
    # 5. GHI FILE CSV
    # -----------------
    df.to_csv("cong_nhan.csv", index=False, encoding="utf-8-sig")
    print("\nDa ghi file cong_nhan.csv")

def main():
    ds = nhap_danh_sach_cn()   # CÂU 1
    hien_thi_bang(ds)
    tim_thu_nhap_lon_nhat(ds)
    tim_cn_dieu_kien(ds)

    cau_2_pandas(ds)           # CÂU 2


if __name__ == "__main__":
    main()
