# =======================
# Lớp Đội Bóng
# =======================
class DoiBong:
    def __init__(self, ma, quoc_gia, lien_doan, so_lan_tham_du, thanh_tich):
        self.ma = ma
        self.quoc_gia = quoc_gia
        self.lien_doan = lien_doan
        self.so_lan_tham_du = so_lan_tham_du
        self.thanh_tich = thanh_tich

    def la_vo_dich(self):
        return self.thanh_tich.lower() == "vô địch"

    def __str__(self):
        return f"{self.ma:5} | {self.quoc_gia:10} | {self.lien_doan:10} | {self.so_lan_tham_du:3} | {self.thanh_tich}"


# =======================
# Lớp Bảng Đấu
# =======================
class BangDau:
    def __init__(self, ten_bang, giai_dau, to_chuc, ngay_khai_mac, chu_nha):
        self.ten_bang = ten_bang
        self.giai_dau = giai_dau
        self.to_chuc = to_chuc
        self.ngay_khai_mac = ngay_khai_mac
        self.chu_nha = chu_nha
        self.ds_doi = []

    def them_doi(self, doi):
        self.ds_doi.append(doi)

    def sua_chu_nha(self, chu_nha_moi):
        self.chu_nha = chu_nha_moi

    def sap_xep_giam_dan_tham_du(self):
        self.ds_doi.sort(key=lambda x: x.so_lan_tham_du, reverse=True)

    def in_doi_vo_dich(self):
        for doi in self.ds_doi:
            if doi.la_vo_dich():
                print("Đội từng vô địch World Cup:")
                print(doi)
                return
        print("Không có đội nào từng vô địch World Cup")

    def ghi_file(self, ten_file):
        with open(ten_file, "w", encoding="utf-8") as f:
            f.write(str(self))

    def __str__(self):
        s = "VÒNG CHUNG KẾT CÚP BÓNG ĐÁ THẾ GIỚI 2022\n"
        s += f"{self.ten_bang}\n"
        s += f"Giải đấu: {self.giai_dau}\n"
        s += f"Tổ chức: {self.to_chuc}\n"
        s += f"Ngày khai mạc: {self.ngay_khai_mac}\n"
        s += f"Chủ nhà: {self.chu_nha}\n"
        s += f"Số lượng đội: {len(self.ds_doi)}\n"
        s += "-" * 60 + "\n"
        s += f"{'Mã':5} | {'Quốc gia':10} | {'Liên đoàn':10} | {'SL':3} | Thành tích\n"
        s += "-" * 60 + "\n"
        for doi in self.ds_doi:
            s += str(doi) + "\n"
        return s


# =======================
# MAIN
# =======================
def main():
    bang_b = BangDau(
        "BẢNG B",
        "FIFA World Cup 2022",
        "FIFA",
        "20/11/2022",
        "Pháp"
    )

    # Nhập sẵn theo đề
    bang_b.them_doi(DoiBong("ENG", "Anh", "UEFA", 16, "Vô địch"))
    bang_b.them_doi(DoiBong("IRN", "Iran", "AFC", 6, "Vòng bảng"))
    bang_b.them_doi(DoiBong("USA", "Mỹ", "CONCACAF", 11, "Hạng ba"))
    bang_b.them_doi(DoiBong("WAL", "Wales", "UEFA", 2, "Tứ kết"))

    print("=== THÔNG TIN BAN ĐẦU ===")
    print(bang_b)

    # Sửa chủ nhà
    bang_b.sua_chu_nha("Qatar")

    # Kiểm tra vô địch
    bang_b.in_doi_vo_dich()

    # Sắp xếp
    bang_b.sap_xep_giam_dan_tham_du()
    print("\n=== SAU KHI SẮP XẾP ===")
    print(bang_b)

    # Ghi file
    bang_b.ghi_file("BANGB.TXT")
    print("Đã ghi dữ liệu vào file BANGB.TXT")


if __name__ == "__main__":
    main()
