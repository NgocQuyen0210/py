import pandas as pd

# ================== TẠO DỮ LIỆU ==================
def tao_du_lieu():
    data = {
        "Ten hoa chat": [
            "Hydrochloric acid",
            "Ferric chloride",
            "Thuoc thu Folin",
            "Sodium carbonate",
            "Acetic acid"
        ],
        "Don vi tinh": ["mL", "g", "mL", "g", "mL"],
        "Don gia": [91, 221, 4023, 139, 126],
        "So luong": [500, 200, 150, 300, 325]
    }

    df = pd.DataFrame(data)
    df["Thanh tien"] = df["Don gia"] * df["So luong"]
    return df


# ================== IN ==================
def in_du_lieu(df):
    print("\n=== BANG DU LIEU ===")
    print(df)


# ================== LỌC ==================
def loc_don_vi_ml(df):
    print("\n=== HOA CHAT DON VI mL ===")
    print(df[df["Don vi tinh"] == "mL"])


def loc_thanh_tien_lon(df):
    print("\n=== HOA CHAT CO THANH TIEN > 100000 ===")
    print(df[df["Thanh tien"] > 100000])


# ================== THÊM ==================
def them_hoa_chat(df):
    new_row = {
        "Ten hoa chat": "Copper sulfate",
        "Don vi tinh": "g",
        "Don gia": 180,
        "So luong": 250,
        "Thanh tien": 180 * 250
    }

    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    print("\n=== SAU KHI THEM HOA CHAT ===")
    print(df)
    return df


# ================== SỬA ==================
def sua_don_gia(df):
    df.loc[df["Ten hoa chat"] == "Acetic acid", "Don gia"] = 150
    df.loc[df["Ten hoa chat"] == "Acetic acid", "Thanh tien"] = \
        df["Don gia"] * df["So luong"]

    print("\n=== SAU KHI SUA DON GIA ACETIC ACID ===")
    print(df)
    return df


# ================== XÓA ==================
def xoa_don_vi_g(df):
    df = df[df["Don vi tinh"] != "g"]

    print("\n=== SAU KHI XOA HOA CHAT DON VI g ===")
    print(df)
    return df


# ================== THỐNG KÊ ==================
def thong_ke(df):
    tong_tien = df["Thanh tien"].sum()
    print("\nTong tien:", tong_tien)

    max_tien = df["Thanh tien"].max()
    print("\n=== HOA CHAT CO THANH TIEN LON NHAT ===")
    print(df[df["Thanh tien"] == max_tien])


# ================== MAIN ==================
def main():
    df = tao_du_lieu()
    in_du_lieu(df)

    loc_don_vi_ml(df)
    loc_thanh_tien_lon(df)

    df = them_hoa_chat(df)
    df = sua_don_gia(df)
    df = xoa_don_vi_g(df)

    thong_ke(df)


main()
