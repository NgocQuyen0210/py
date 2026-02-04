def nhap() : 
    n = int ( input ("Nhập số sinh viên : "))
    ds = {} 
    for i in range ( n ) : 
        ma = input ( "Nhập mã : ")
        diem = float ( input ("Nhập điểm : ")) 
        ds [ma] = diem 

    return ds 

def hien_thi (ds) : 
    for ma , diem in ds.items() : 
        print ( ma , ":" , diem ) 

def khoi_tao() : 
    khoa = { 
        "001" : "CNTT" , 
        "002" : "Khoa tiếng "
    } 
    return khoa 

def hien_thi_khoa(khoa) : 
    print ( khoa)

def check(ds) : 
    if "SV01" in ds.items() : 
        ds["SV01"] = 8.5 
    else : 
        diem = float ( input ("Nhập điểm : ") ) 
        ds["SV01"] = diem 

def xoa (ds) : 
    return { ma : diem for ma , diem in ds.items() if diem > 4.0 }

def chuyen_lst ( ds) : 
    lst_ma = list ( ds.keys()) 
    lst_diem = list ( ds.values()) 

    print ( " 3 phần tử đầu : " , lst_ma[:3]) 
    print ( " 3 phần tử sau : " , lst_diem[-3 :])
def main() : 
    ds = nhap() 
    print ("===== Danh sách sinh viên ====")
    hien_thi(ds) 

    khoa = khoi_tao() 
    print ("==== Danh sách khoa ====")
    hien_thi_khoa(khoa)
    
    check(ds) 
    print ("==== Danh sách sau update ====") 
    hien_thi(ds) 

    xoa(ds) 
    print ("==== Danh sách sau xóa ==== ") 
    hien_thi(ds) 

    chuyen_lst (ds) 


if __name__ =="__main__" : 
    main()