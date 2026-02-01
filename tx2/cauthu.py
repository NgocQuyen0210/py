import os
os.system('cls')

# =======================
# Lớp Cầu Thủ
# =======================
class CauThu:
    def __init__(self, ho_ten, vi_tri, quoc_tich):
        self.ho_ten = ho_ten
        self.vi_tri = vi_tri
        self.quoc_tich = quoc_tich

    def __str__(self):
        return f"{self.ho_ten} - {self.vi_tri} - {self.quoc_tich}"


# =======================
# Lớp Đội Bóng (HỢP THÀNH)
# =======================
class DoiBong:
    def __init__(self, ten_doi, huan_luyen_vien):
        self.ten_doi = ten_doi
        self.huan_luyen_vien = huan_luyen_vien
        self.danh_sach_cau_thu = []   # HỢP THÀNH

    def them_cau_thu(self, cau_thu):
        self.danh_sach_cau_thu.append(cau_thu)

    def __str__(self):
        s = f"Đội: {self.ten_doi}\n"
        s += f"HLV: {self.huan_luyen_vien}\n"
        s += "Danh sách cầu thủ:\n"
        for ct in self.danh_sach_cau_thu:
            s += "- " + str(ct) + "\n"
        return s

    def __add__(self, other):
        doi_moi = DoiBong(
            self.ten_doi + " + " + other.ten_doi,
            self.huan_luyen_vien
        )
        doi_moi.danh_sach_cau_thu = self.danh_sach_cau_thu + other.danh_sach_cau_thu
        return doi_moi


# =======================
# Lớp Đội Tuyển Quốc Gia (KẾ THỪA)
# =======================
class DoiTuyenQuocGia(DoiBong):
    def __init__(self, ten_doi, huan_luyen_vien, quoc_gia):
        super().__init__(ten_doi, huan_luyen_vien)
        self.quoc_gia = quoc_gia

    def __str__(self):
        return f"Quốc gia: {self.quoc_gia}\n" + super().__str__()


# =======================
# MAIN – NHẬP TỪ BÀN PHÍM
# =======================
def main():
    print("NHẬP ĐỘI TUYỂN 1")
    doi1 = DoiTuyenQuocGia(
        input("Tên đội: "),
        input("HLV: "),
        input("Quốc gia: ")
    )

    n1 = int(input("Số cầu thủ: "))
    for i in range(n1):
        print(f"Cầu thủ {i+1}")
        doi1.them_cau_thu(
            CauThu(
                input("  Họ tên: "),
                input("  Vị trí: "),
                input("  Quốc tịch: ")
            )
        )

    print("\nNHẬP ĐỘI TUYỂN 2")
    doi2 = DoiTuyenQuocGia(
        input("Tên đội: "),
        input("HLV: "),
        input("Quốc gia: ")
    )

    n2 = int(input("Số cầu thủ: "))
    for i in range(n2):
        print(f"Cầu thủ {i+1}")
        doi2.them_cau_thu(
            CauThu(
                input("  Họ tên: "),
                input("  Vị trí: "),
                input("  Quốc tịch: ")
            )
        )

    print("\n=== ĐỘI TUYỂN 1 ===")
    print(doi1)

    print("=== ĐỘI TUYỂN 2 ===")
    print(doi2)

    doi_gop = doi1 + doi2
    print("=== ĐỘI SAU KHI GỘP ===")
    print(doi_gop)


if __name__ == "__main__":
    main()
