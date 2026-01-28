import os
os.system('cls')

def nhap_sinh_vien():
    n=int(input("Nhap vao so luong sinh vien : "))
    sinh_vien={}

    for i in range(n):
        print(f"\nNhap vao sinh vien thu {i+1}")
        msv=input(f"\nNhap  vao ma sinh vien : ")
        diem=float(input(f"\nNhap vao diem trung binh cua sinh vien : "))
        sinh_vien[msv]=diem
    return sinh_vien
def nhap_khoa():
    m=int(input(f"\nNhap vao so luong khoa : "))
    khoa={}
    for i in range(m):
        print(f"\nNhap vao thong tin cua khoa thu {i+1} : ")
        ma_khoa=input("Nhap vao ma khoa : ")
        ten_khoa=input("Nhap vao ten khoa : ")
        khoa[ma_khoa]=ten_khoa
    return khoa
def update_sv001(sinh_vien):
    if "SV001" in sinh_vien:
        sinh_vien["SV001"]=8.5
        print("da co sinh vien sv001, cap nhat diem thanh cong ")
    else:
        diem_sv001=float(input("Nhap vao diem cho sinh vein ma SV001 : "))
        sinh_vien["SV001"]=diem_sv001
        print("da them vao sinh vien ma sv001")
def sinh_vien_4(sinh_vien):
    ds_new={}
    for k,v in sinh_vien.items():
        if v>=4:
            ds_new[k]=v   
    return ds_new
def chia_list(sinh_vien):
    list_1=list(sinh_vien.keys())
    list_2=list(sinh_vien.values())
    print(f"\n3 phan tu list_1 sau khi tach la : ", list_1[:3])
    print(f"\n3 phan tu list_2 sau khi tach la : ", list_1[-3:])

def main():
    dssv=nhap_sinh_vien()
    ds_khoa=nhap_khoa()
    print(f"\nDanh sach sinh vien da nhap la : ", dssv)
    print(f"\nDanh sach khoa da nhap la : ",ds_khoa) 
    update_sv001(dssv)  
    print(dssv)
    sinh_vien_kha=sinh_vien_4(dssv)
    print(f"\ndanh sach sinh vien diem lon hon 4 la : ")
    for k, v in sinh_vien_kha.items():
        print("msv : ", k , "  " , "diem : " , v)
    print(chia_list(dssv))    
if __name__=="__main__":
    main()
