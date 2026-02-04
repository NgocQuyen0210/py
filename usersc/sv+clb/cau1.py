def nhap() : 
    n = int (input ("Nhập số sinh viên :"))
    ds = [] 
    for i in range ( n ) : 
        sv = { 
            "ma" : input ("Nhập mã sinh viên : ") , 
            "ten" : input ("Nhập tên sinh viên : ") , 
            "tuoi" : input ("Nhập tuổi : ") , 
            "que" : input ("Nhập quê quán : ") , 
            "diem" : float (input ("Nhập điểm : ")) 
        }
        ds.append(sv) 

    return ds 

def hien_thi(ds) : 
    for sv in ds : 
        print (sv)
def max_diem(ds) : 
    return max ( sv["diem"] for sv in ds ) 

def xoa(ds) : 
    ma_xoa = input("Nhập mã muốn xóa : ") 
    for sv in ds : 
        if sv["ma"] == ma_xoa : 
            ds.remove(sv) 

        break 

def main() : 
    ds = nhap() 
    print ("Danh sách SV : ") 
    hien_thi(ds) 

    diem = max_diem(ds) 
    print ("Điểm lớn nhất : " , diem )

    for sv in ds : 
        if sv["diem"] == diem : 
            print (sv)

    xoa(ds) 

    print("danh sách sau xóa : ") 
    hien_thi(ds)

if __name__=="__main__" : 
    main()

