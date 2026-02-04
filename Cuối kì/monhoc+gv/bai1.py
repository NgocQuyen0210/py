def nhap() : 
    n = int ( input ("Nhập số môn học : "))
    ds = {} 
    for i in range (n) : 
        ma = input ("Mã môn học : ")
        ten = input ("Tên môn học : ")
        tc = input ("Số tín chỉ : ")
        hk = input ("Học kì :")
        gv = input ("Giảng viên : ")

        ds[ma] = [ten , tc , hk , gv ]

    return ds 

def nhap_so_dang_ky(ma_mon , ds_mon) : 
    so_sv = int(input (f"Nhập số sinh viên đăng kí môn {ma_mon} : "))
    ds_mon[ma_mon].append(so_sv) 

def kiem_tra_dang_ky (ma_mon , ds_mon) : 
    return len (ds_mon[ma_mon] >= 5 )

def main() : 
    ds_mon = nhap() 

    for ma in ds_mon : 
        if not kiem_tra_dang_ky(ma, ds_mon):
            nhap_so_dang_ky(ma, ds_mon)
    
    tong = sum(mon[4] for mon in ds_mon.values())
    print("\nTổng số lượt đăng ký tất cả các môn:", tong)

if __name__=="__main__" : 
    main()