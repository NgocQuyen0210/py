class Nguoi:
    def __init__(self, hoten, ngaysinh, diachi):
        self.hoten = hoten
        self.ngaysinh = ngaysinh
        self.diachi = diachi


class GiaoVien(Nguoi):
    def __init__(self, hoten, ngaysinh, diachi, mon, trinhdo, sonam):
        super().__init__(hoten, ngaysinh, diachi)
        self.mon = mon
        self.trinhdo = trinhdo
        self.sonam = sonam     # số năm công tác

    def __lt__(self, other):
        return self.sonam < other.sonam

    def __str__(self):
        return (f"Ho ten: {self.hoten} - NS: {self.ngaysinh} - "
                f"Dia chi: {self.diachi} - Mon: {self.mon} - "
                f"Trinh do: {self.trinhdo} - So nam CT: {self.sonam}")


def nhap():
    n = int(input("Nhap so giao vien: "))
    ds = []
    for i in range(n):
        print(f"\nNhap giao vien thu {i+1}:")
        hoten = input("  Ho ten: ")
        ngaysinh = input("  Ngay sinh: ")
        diachi = input("  Dia chi: ")
        mon = input("  Mon day: ")
        trinhdo = input("  Trinh do: ")
        sonam = int(input("  So nam cong tac: "))
        gv = GiaoVien(hoten, ngaysinh, diachi, mon, trinhdo, sonam)
        ds.append(gv)
    return ds


def hien_thi(ds):
    for gv in ds:
        print(gv)


def sapxep(ds):
    ds.sort()        # dùng __lt__ theo so nam cong tac


def ghi_file(ds):
    with open("GIAOVIEN.TXT", "w", encoding="utf-8") as f:
        for gv in ds:
            f.write(str(gv) + "\n")


def main():
    ds = nhap()
    print("\nDanh sach giao vien vua nhap:")
    hien_thi(ds)

    sapxep(ds)
    print("\nDanh sach sau khi sap xep tang dan theo so nam cong tac:")
    hien_thi(ds)

    ghi_file(ds)
    print("\nDa ghi ket qua vao tep GIAOVIEN.TXT")


if __name__ == "__main__":
    main()
