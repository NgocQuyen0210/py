class Nguoi : 
    def __init__(self , hoten , ngaysinh , diachi) : 
        self.hoten = hoten 
        self.ngaysinh = ngaysinh 
        self.diachi = diachi 

    def __str__(self) : 
        return f"{self.hoten} - {self.ngaysinh} - {self.diachi}"
    
class NhanVien ( Nguoi) : 
    def __init__(self , hoten , ngaysinh , diachi , ma , phong , luong ) : 
        super().__init__(hoten , ngaysinh , diachi) 
        self.ma = ma 
        self.phong = phong 
        self.luong = luong 
    
    def __str__(self) : 
        return super().__str__() + f"{self.ma} + {self.phong} + {self.luong}" 
    
    def __lt__(self , other ) : 
        return self.luong < other.luong 
    
    def __gt__(self , other ) : 
        return self.luong > other.luong 
    
    def __eq__ ( self , other ) : 
        return self.luong == other.luong 
    
def sap_xep(ds) : 
    ds.sort ( key = lambda nv : nv.luong) 

def ghi_file(ds , ten_file = "Nhanvien.txt") : 
    with open (ten_file , "w" , encoding = "utf-8") as f :
        for nv in ds : 
            f.write(str(nv) + "\n ") 

    
def main() : 
    ds = []
    n = int ( input ("Nhập số nhân viên : ")) 
    for i in range (n) : 
        ten = input ("Tên : ")
        ngay = input ( "Ngày sinh : ")
        diachi = input ("Địa chỉ : ")
        ma = input ("Mã : ")
        phong = input ("Phòng : ")
        luong = float (input ("Lương : ")) 

        nv = NhanVien( ten , ngay , diachi , ma , phong , luong )
        ds.append(nv) 
    
    print("\n=== SO SÁNH LƯƠNG HAI NHÂN VIÊN ===")
    i = int(input("Nhập số thứ tự nhân viên thứ 1: ")) - 1
    j = int(input("Nhập số thứ tự nhân viên thứ 2: ")) - 1

    nv1 = ds[i]
    nv2 = ds[j]

    print(f"\nNhân viên 1: {nv1}")
    print(f"Nhân viên 2: {nv2}")

    # dùng toán tử đã nạp chồng để so sánh
    if nv1 > nv2:
        print("\n=> Nhân viên 1 có lương cao hơn nhân viên 2")
    elif nv1 < nv2:
        print("\n=> Nhân viên 2 có lương cao hơn nhân viên 1")
    else:
        print("\n=> Hai nhân viên có lương bằng nhau")
    sap_xep(ds) 

    print ("Danh sách tăng dần theo lương : ")
    for nv in ds : 
        print ( nv) 


    ghi_file(ds)

if __name__=="__main__" : 
    main()

    
