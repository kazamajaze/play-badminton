def kiem_tra_so_set_thang(diem_1, diem_2):
    if diem_1 < diem_2:
        return "B" #Trả tên người thứ 2 về so sánh
    elif diem_1 > diem_2:
        return "A" #Trả tên người thứ 1 về so sánh

while True: #Chạy vòng lặp ép người chơi nhập đúng tên
    A = str(input("Nhập tên người thứ 1: "))
    if A.isalpha(): #Nhập tên có số hoặc toàn số phải nhập lại
        break 
    else:
        print("Nhập lại")

while True: #Chạy vòng lặp ép người chơi nhập đúng tên
    B = str(input("Nhập tên người thứ 2: "))
    if B.isalpha(): #Nhập tên có số hoặc toàn số phải nhập lại
        break
    else:
        print("Nhập lại")

so_set_A_thang = 0 #Chưa đấu nên số set thắng là 0
so_set_B_thang = 0 #Chưa đấu nên số set thắng là 0

for i in range(1, 4):
    print(f"Set {i}")
    diem_set_nay_nguoi_A = int(input(f"Nhập điểm của {A}: "))
    diem_set_nay_nguoi_B = int(input(f"Nhập điểm của {B}: "))
    if kiem_tra_so_set_thang(diem_set_nay_nguoi_A, diem_set_nay_nguoi_B) == "A": #So sánh người chơi A thắng
        so_set_A_thang += 1 #Cộng điểm cho người chơi A
        print(f"Set {i} {A} chiến thắng")
    elif kiem_tra_so_set_thang(diem_set_nay_nguoi_A, diem_set_nay_nguoi_B) == "B": #So sánh người chơi B thắng
        so_set_B_thang += 1 #Cộng điểm cho người chơi B
        print(f"Set {i} {B} chiến thắng")
    
    if so_set_A_thang == 2:
        print(f"{A} chiến thắng cả trận") #Thắng 2 set thì phá vòng lặp không chơi set 3
        break
    elif so_set_B_thang == 2:
        print(f"{B} chiến thắng cả trận") #Thắng 2 set thì phá vòng lặp không chơi set 3
        break

    if so_set_A_thang == 3 and so_set_B_thang == 1: #Chơi sang set 3
        print(f"{A} chiến thắng cả trận")
    elif so_set_B_thang == 3 and so_set_A_thang == 1: #Chơi sang set 3
        print(f"{B} chiến thắng cả trận")