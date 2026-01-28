import os
os.system("cls")
import pandas as pd

def nhap_data():
    data={
        "Ten hoa chat " : ["Hydrochloric", " ferric", "thuoc thu folin", "stadim cacbonat", "acid"],
        "Don vi tinh " : ["ml", "g", "ml", "g", "ml"],
        "Don gia": [91,100,111,222,333],
        "So luong": [111,222,333,444,555]
    }
    df=pd.DataFrame(data)
    df["Thanh tien"]=df["So luong"]*df["Don gia"]
    return df
def main():
    df=nhap_data()
    print(df)
if __name__=="__main__":
    main()
