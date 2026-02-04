class Nguoi : 
    def __init__ (self , hoten , gioitinh ) : 
        self.hoten = hoten 
        self.gioitinh = gioitinh 

    def __str__(self) : 
        return f"Họ tên : {self.hoten} - Giới tính : {self.gioitinh}" 
    
class DichVu : 
    def __init__(self , madv , tendv , dongia , solan ) : 
        self.madv = madv 
        self.tendv = tendv 
        self.dongia = dongia 
        self.solan = solan 

    def thanhtien(self) : 
        return self.solan * self.dongia 
    
    def __str__(self) : 
        return f" Mã : {self.madv} - Tên : {self.tendv} - Đơn giá : {self.dongia} - Số lần : {self.solan} - Thành tiền : {self.thanhtien()}"
    

class BenhNhan(Nguoi) : 
    def __init__(self , hoten , gioitinh , mabn , ds_dv = None ) : 
        super().__init__(hoten , gioitinh ) 
        self.mabn = mabn 
        self.ds_dv = ds_dv if ds_dv is not None else [] 


def nhap() : 
    n = int ( input ("Nhập số dịch vụ khám : "))
    ds = [] 
    for i in range (n) : 
        print ( f"Thông tin dịch vụ thứ {i+1 } : " )
        ma = input ("Nhập mã dịch vụ : ")
        ten = input ("Tên dịch vụ : ") 
        solan = int ( input ("Số lần : "))
        gia = int (input ("Đơn giá : "))

        dv = DichVu(ma , ten , solan , gia )
        ds.append(dv) 

    return ds 

def hien_thi(ds) : 
    print ("===Danh sách dịch vụ ===")
    for dv in ds : 
        print (dv)

def capnhat(ds) : 
    for dv in ds : 
        if dv.tendv.lower() == "xét nghiệm máu" : 
            dv.dongia = 300 

def tim_max ( ds ) : 
    max_tien = max ( dv.dongia for dv in ds ) 
    return [dv for dv in ds if dv.dongia == max_tien ] 

def sap_xep (ds) : 
    ds.sort ( key = lambda dv : dv.thanhtien())

def main() : 
    hoten = input ("Nhập họ tên : ") 
    gioitinh = input ("Nhập giới tính : ")
    mabn = input ("Nhập mã bệnh nhân : ") 
    bn = BenhNhan ( hoten , gioitinh , mabn ) 

    bn.ds_dv = nhap() 
    print ("Danh sách dịch vụ : ")
    hien_thi(bn.ds_dv) 
    
    capnhat(bn.ds_dv) 
    print ("Danh sách sau cập nhật : ")
    hien_thi(bn.ds_dv) 

    print ("Danh sách max : ")
    max_gia = tim_max(bn.ds_dv) 
    hien_thi(max_gia) 

    sap_xep(bn.ds_dv) 
    print ("Danh sách sau khi sắp xếp : ") 
    hien_thi(bn.ds_dv)

if __name__ =="__main__" : 
    main()