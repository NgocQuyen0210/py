def nhap():
    n = int(input("Nhập số tour: "))
    ds = []
    for i in range(n):
        print(f"\nNhập thông tin tour thứ {i + 1}: ")
        tour = {
            "ma": input("Mã tour: "),
            "ten": input("Tên tour: "),
            "diadiem": input("Địa điểm: "),
            "ngay": input("Ngày: "),
            "songay": int(input("Số ngày: "))
        }
        ds.append(tour)

    return ds


def hien_thi(ds):
    print("\nThông tin các tour:")
    for i, tour in enumerate(ds, start=1):
        print(f"Tour {i}: Mã={tour['ma']}, Tên={tour['ten']}, "
              f"Địa điểm={tour['diadiem']}, Ngày={tour['ngay']}, "
              f"Số ngày={tour['songay']}", end="")
        if "giave" in tour:
            print(f", Giá vé={tour['giave']}")
        else:
            print()  # xuống dòng


def them_gia(ds):
    for tour in ds:
        if "giave" not in tour:
            tour["giave"] = float(input(f"Nhập giá vé tour {tour['ma']}: "))


def tinhtb(ds):
    if not ds:   # nếu danh sách rỗng tránh chia cho 0
        return 0
    tong = sum(tour["giave"] for tour in ds)
    return tong / len(ds)


def main():
    ds = nhap()
    hien_thi(ds)

    them_gia(ds)

    print("\nSau khi thêm giá vé:")
    hien_thi(ds)

    tb = tinhtb(ds)
    print("\nTrung bình giá vé:", tb)


if __name__ == "__main__":
    main()
