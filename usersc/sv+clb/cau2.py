class Nguoi:
    def __init__(self, ho_ten, tuoi, quoc_tich):
        self.ho_ten = ho_ten
        self.tuoi = tuoi
        self.quoc_tich = quoc_tich


class CauLacBo:
    def __init__(self, ten, ma, hlv, nam_tl):
        self.ten = ten
        self.ma = ma
        self.hlv = hlv
        self.nam_tl = nam_tl
        self.ds_cau_thu = []      # CLB có danh sách cầu thủ (hợp thành)


class CauThu(Nguoi):
    def __init__(self, ho_ten, tuoi, quoc_tich, ma_ct, vi_tri, so_ao, clb):
        super().__init__(ho_ten, tuoi, quoc_tich)
        self.ma_ct = ma_ct
        self.vi_tri = vi_tri
        self.so_ao = so_ao
        self.clb = clb

    def __str__(self):
        return f"{self.ma_ct} - {self.ho_ten} - {self.tuoi} tuổi - Số áo {self.so_ao} - {self.clb.ten}"


def nhap_cau_thu(clb):
    n = int(input("Nhập số cầu thủ (n > 3): "))
    while n <= 3:
        n = int(input("n phải > 3, nhập lại: "))
    for i in range(n):
        print(f"\nCầu thủ {i+1}")
        ho_ten = input("Họ tên: ")
        tuoi = int(input("Tuổi: "))
        quoc_tich = input("Quốc tịch: ")
        ma_ct = input("Mã cầu thủ: ")
        vi_tri = input("Vị trí: ")
        so_ao = int(input("Số áo: "))
        ct = CauThu(ho_ten, tuoi, quoc_tich, ma_ct, vi_tri, so_ao, clb)
        clb.ds_cau_thu.append(ct)


def hien_thi(clb):
    for ct in clb.ds_cau_thu:
        print(ct)


def sua_so_ao_ronaldo(clb):
    for ct in clb.ds_cau_thu:
        if ct.ho_ten == "Cristiano Ronaldo":
            ct.so_ao = 7


def dem_duoi_20(clb):
    return sum(1 for ct in clb.ds_cau_thu if ct.tuoi < 20) 


def sap_xep_theo_so_ao(clb):
    clb.ds_cau_thu.sort(key=lambda ct: ct.so_ao)


def main():
    # Khởi tạo sẵn 1 CLB
    clb = CauLacBo("Real Madrid", "RM", "Ancelotti", 1902)

    nhap_cau_thu(clb)

    print("\nDanh sách ban đầu:")
    hien_thi(clb)

    sua_so_ao_ronaldo(clb)
    print("\nSau khi sửa số áo Cristiano Ronaldo (nếu có):")
    hien_thi(clb)

    print("\nSố cầu thủ dưới 20 tuổi:", dem_duoi_20(clb))

    sap_xep_theo_so_ao(clb)
    print("\nDanh sách sau khi sắp xếp theo số áo:")
    hien_thi(clb)


if __name__ == "__main__":
    main()
