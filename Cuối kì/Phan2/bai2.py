class GiaoDich : 
    def __init__ (self , ma , loai , ngay , gia , loaits) : 
        self.ma = ma 
        self.loai = loai 
        self.ngay = ngay 
        self.gia = gia 
        self.loaits = loaits 

    def __str__(self) : 
        return f"Mã GD : {self.ma} - Loại GD : {self.loai} - Ngay GD : {self.ngay} - Gia GD : {self.gia} - Loại tài sản : {self.loaits}"
    
    def __gt__(self, other):
        return (self.loai == other.loai
                and self.gia > 500
                and self.gia > other.gia)

def nhap() : 
    n = int (input ("Nhập số giao dịch : ")) 
    ds = [] 
    for i in range (n) : 
        print ( f"Nhập thông tin Giao dịch thứ {i+1} : ")
        ma = input ("Nhập mã : ") 
        loai = input ("Nhập loại : ")
        ngay = input ("Nhập ngày : ") 
        gia = float (input ("Nhập giá : "))
        loaits = input ("Nhập loại tài sản : ") 
        gd = GiaoDich ( ma , loai , ngay , gia , loaits ) 

        ds.append(gd) 

    return ds 

def hien_thi(ds) : 
    for gd in ds : 
        print (gd)

def loc (ds) : 
    return [gd for gd in ds if gd.loaits.lower() =="vàng"]

def sapxep(ds) : 
    ds.sort(key = lambda gd : gd.gia) 

def ghi_file(ds) : 
    with open ("vang,txt" , "w" , encoding = "utf-8" ) as f : 
        for gd in ds : 
            f.write( str(gd) + "\n ")


def main() : 
    ds = nhap() 
    hien_thi(ds) 
    if ds[0] > ds[1] : 
        print ("Giao dịch 1 lớn hơn ! ")
    else : 
        print ("Giao dịch 2 lớn hơn ")

    ds_loc = loc(ds) 
    print("Danh sách đã lọc : ") 
    hien_thi(ds_loc) 

    sapxep(ds) 
    print("Danh sách sau khi sắp xếp : ")
    hien_thi(ds) 

    ghi_file(ds) 



if __name__ =="__main__" : 
    main()