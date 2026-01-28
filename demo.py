import os
os.system('cls')

def nhap_sv():
    n=int(input("Nhap vao so luong sinh vien : "))

    sv={}

    for i in range(n):
        print(f"Nhap vao thong tin cua sinh vien thu {i+1} : ")
        msv=input("Nhap vao ma sinh vien : ")
        diem=float(input("Nhap vao diem cua sinh vien : "))
        sv[msv]=diem
    return sv
def nhap_khoa():
    m=int(input("Nhap vao so luong khoa : "))

    ds_khoa={}
    for i in range(m):
        print(f"Nhap vao thong tin khoa thu {i+1} : ")
        ma_khoa=input("Nhap vao ma khoa : ")
        ten_khoa=input("Nhap vao ten khoa : ")
        ds_khoa[ma_khoa]=ten_khoa
    return ds_khoa
def check(sv):
    if "SV001" in sv: 
        sv["SV001"]=8.5
        print("Da co sinh vien SV001, update diem thanh cong ")
    else: 
        diem_sv001=float(input("Nhap vao diem cho sinh vien SV001 : "))
        sv["SV001"]=diem_sv001
        print("Da them sinh vien SV001 thanh cong ")
def update(sv):
    sv_new={}

    for k,v in sv.items():
        if v>=4:
            sv_new[k]=v
    return sv_new
def chia_list(sv):
    list_1=list(sv.keys())
    list_2=list(sv.values())
    print(f"3 phan tu dau cua danh sach list 1 la : ",list_1[:3])
    print(f"3 phan tu cuoi cua danh sach list 2 la : ", list_2[-3:])
def main():
    sinh_vien=nhap_sv()
    khoa=nhap_khoa()
    print(f"\nDanh sach sinh vien da nhap la : ", sinh_vien)
    print(f"\nDanh sach khoa da nhap la : ", khoa) 
    check(sinh_vien)
    sv_kha=update(sinh_vien)
    for k,v in sv_kha.items():
        print("msv : ",k , " , ","diem : " , v )
    print("chia list : ")
    print(chia_list(sinh_vien))
if __name__=="__main__":
    main()

