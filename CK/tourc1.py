# -------------------------------------
# Hàm khởi tạo danh sách tour
# -------------------------------------
def khoi_tao_tour():
    n = int(input("Nhập số lượng tour (n >= 5): "))
    while n < 5:
        n = int(input("Nhập lại n (n >= 5): "))

    ds_tour = []

    for i in range(n):
        print(f"\nNhập thông tin tour thứ {i+1}")
        tour = {}
        tour["ma_tour"] = input("Mã tour: ")
        tour["ten_tour"] = input("Tên tour: ")
        tour["dia_diem"] = input("Địa điểm: ")
        tour["ngay_khoi_hanh"] = input("Ngày khởi hành: ")
        tour["so_ngay"] = int(input("Số ngày: "))

        # CHƯA CÓ GIÁ VÉ
        ds_tour.append(tour)

    return ds_tour


# -------------------------------------
# Hàm thêm giá vé cho tour
# -------------------------------------
def them_gia_ve(ds_tour):
    for tour in ds_tour:
        if "gia_ve" not in tour:
            gia = float(input(f"Nhập giá vé cho tour {tour['ma_tour']}: "))
            tour["gia_ve"] = gia


# -------------------------------------
# Hàm tính giá vé trung bình
# -------------------------------------
def tinh_gia_ve_trung_binh(ds_tour):
    tong = 0
    dem = 0

    for tour in ds_tour:
        if "gia_ve" in tour:
            tong += tour["gia_ve"]
            dem += 1

    if dem == 0:
        return 0

    return tong / dem



# -------------------------------------
# Chương trình chính
# -------------------------------------
def main():
    ds_tour = khoi_tao_tour()
    them_gia_ve(ds_tour)
    gia_tb = tinh_gia_ve_trung_binh(ds_tour)

    print("\nGiá vé trung bình của các tour:", gia_tb)


main()
