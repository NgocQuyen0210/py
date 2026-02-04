def nhap() : 
    n = int (input ("Nhập số tour : " ) ) 
    ds = [] 
    for i in range (n ) : 
        print (f"Nhập thông tin tour thứ {i + 1 } : ")
        tour = { 
            "ma" : input ("Mã tuor : ") , 
            "ten" : input ("Tên tour : ") , 
            "diadiem" : input ("Địa điểm : ") , 
            "ngay" : input ("Ngày : ") , 
            "songay" : int (input ("Số ngày : "))
        }
        ds.append(tour) 

    return ds 

def hien_thi (ds) : 
    print ("Thông tin tour : ") 
    print (ds) 

def them_gia(ds) : 
    for tour in ds : 
        if "giave" not in tour : 
            tour["giave"] = float (input(f"Nhập giá vé tour {tour["ma"]} : "))

def tinhtb (ds) : 
    tong = sum ( tour["giave"] for tour in ds )
    return tong / len(ds) 

def main() : 
    ds = nhap() 
    hien_thi(ds) 

    them_gia(ds) 

    tb = tinhtb (ds) 
    print ("Trung bình giá vé : " , tb)

if __name__ =="__main__" : 
    main()