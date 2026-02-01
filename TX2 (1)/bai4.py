class DoiBong:
    def __init__(self, ma, quoc_gia, lien_doan, so_lan_tham_du, thanh_tich):
        self.ma = ma
        self.quoc_gia = quoc_gia
        self.lien_doan = lien_doan
        self.so_lan_tham_du = so_lan_tham_du
        self.thanh_tich = thanh_tich

    def da_vo_dich(self):
        return self.thanh_tich.strip().lower() == "vô địch"


class BangDau:
    def __init__(self, ten_giai, to_chuc, ten_bang,
                 ngay_khai_mac, chu_nha, so_luong_doi, ds_doi):
        self.ten_giai = ten_giai
        self.to_chuc = to_chuc
        self.ten_bang = ten_bang
        self.ngay_khai_mac = ngay_khai_mac
        self.chu_nha = chu_nha
        self.so_luong_doi = so_luong_doi
        self.ds_doi = ds_doi  # list[DoiBong]

    # (1d) sửa nước chủ nhà
    def sua_chu_nha(self, chu_moi):
        self.chu_nha = chu_moi

    # (2d) trả về các đội từng vô địch
    def cac_doi_vo_dich(self):
        return [d for d in self.ds_doi if d.da_vo_dich()]

    # (2e) sắp xếp giảm dần theo số lần tham dự
    def sap_xep_giam_tham_du(self):
        self.ds_doi.sort(key=lambda d: d.so_lan_tham_du, reverse=True)

    # in bảng ra màn hình (form giống đề)
    def in_bang(self):
        print(self.ten_giai.center(80))
        print(self.ten_bang.center(80))
        print()

        print(f"Giải đấu: {self.ten_giai:<35}Ngày khai mạc: {self.ngay_khai_mac}")
        print(f"Tổ chức: {self.to_chuc:<37}Chủ nhà: {self.chu_nha}")
        print(f"Số lượng đội: {self.so_luong_doi}")
        print()

        print("-" * 80)
        print(f"| {'Mã':^6} | {'Quốc gia':^15} | {'Liên đoàn':^15} | "
              f"{'Số lần tham dự':^16} | {'Thành tích tốt nhất':^17} |")
        print("-" * 80)

        for d in self.ds_doi:
            print(f"| {d.ma:^6} | {d.quoc_gia:^15} | {d.lien_doan:^15} | "
                  f"{d.so_lan_tham_du:^16} | {d.thanh_tich:^17} |")

        print("-" * 80)

    # (4) ghi bảng ra file
    def ghi_file(self, ten_file="BANGB.TXT"):
        with open(ten_file, "w", encoding="utf-8") as f:
            f.write(self.ten_giai.center(80) + "\n")
            f.write(self.ten_bang.center(80) + "\n\n")

            f.write(f"Giải đấu: {self.ten_giai:<35}Ngày khai mạc: {self.ngay_khai_mac}\n")
            f.write(f"Tổ chức: {self.to_chuc:<37}Chủ nhà: {self.chu_nha}\n")
            f.write(f"Số lượng đội: {self.so_luong_doi}\n\n")

            f.write("-" * 80 + "\n")
            f.write(f"| {'Mã':^6} | {'Quốc gia':^15} | {'Liên đoàn':^15} | "
                    f"{'Số lần tham dự':^16} | {'Thành tích tốt nhất':^17} |\n")
            f.write("-" * 80 + "\n")

            for d in self.ds_doi:
                f.write(f"| {d.ma:^6} | {d.quoc_gia:^15} | {d.lien_doan:^15} | "
                        f"{d.so_lan_tham_du:^16} | {d.thanh_tich:^17} |\n")

            f.write("-" * 80 + "\n")


# ===== HÀM NHẬP DỮ LIỆU =====
def nhap_bang_dau():
    print("=== NHẬP THÔNG TIN BẢNG ĐẤU ===")
    ten_giai = input("Tên giải đấu: ")
    to_chuc = input("Tổ chức: ")
    ten_bang = input("Tên bảng (ví dụ: BẢNG B): ")
    ngay_khai_mac = input("Ngày khai mạc: ")
    chu_nha = input("Chủ nhà: ")
    so_luong_doi = int(input("Số lượng đội: "))

    ds = []
    print("\n=== NHẬP CÁC ĐỘI BÓNG ===")
    for i in range(so_luong_doi):
        print(f"\nĐội thứ {i+1}:")
        ma = input("  Mã đội: ")
        quoc_gia = input("  Quốc gia: ")
        lien_doan = input("  Liên đoàn: ")
        so_lan = int(input("  Số lần tham dự VCK: "))
        thanh_tich = input("  Thành tích tốt nhất: ")

        ds.append(DoiBong(ma, quoc_gia, lien_doan, so_lan, thanh_tich))

    return BangDau(ten_giai, to_chuc, ten_bang,
                   ngay_khai_mac, chu_nha, so_luong_doi, ds)


# ===== MAIN =====
def main():
    # 1) Nhập dữ liệu bảng đấu từ bàn phím
    bang = nhap_bang_dau()

    print("\n=== BẢNG ĐẤU VỪA NHẬP ===")
    bang.in_bang()

    # 2) Sửa chủ nhà thành "Qatar"
    bang.sua_chu_nha("Qatar")
    print("\n=== SAU KHI SỬA CHỦ NHÀ THÀNH 'Qatar' ===")
    bang.in_bang()

    # 3) Kiểm tra đội từng vô địch
    print("\n=== CÁC ĐỘI ĐÃ TỪNG VÔ ĐỊCH WORLD CUP TRONG BẢNG ===")
    champions = bang.cac_doi_vo_dich()
    if champions:
        for d in champions:
            print(f"- {d.ma} - {d.quoc_gia} ({d.thanh_tich})")
    else:
        print("Không có đội nào từng vô địch.")

    # 4) Sắp xếp giảm dần theo số lần tham dự và in lại
    bang.sap_xep_giam_tham_du()
    print("\n=== BẢNG SAU KHI SẮP XẾP GIẢM DẦN THEO SỐ LẦN THAM DỰ ===")
    bang.in_bang()

    # 5) Ghi bảng đấu ra file
    bang.ghi_file("BANGB.TXT")
    print("\nĐã ghi dữ liệu bảng đấu vào file BANGB.TXT")


if __name__ == "__main__":
    main()
