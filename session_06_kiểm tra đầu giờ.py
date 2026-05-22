# CÂU 1
So_luong = int(input("Nhập vào số lượng tồn kho :"))
if So_luong >=50 :
    print ("Tình trạng: Hàng đầy kho")
elif So_luong >=10 and So_luong < 50 :
    print ("Tình trạng: Mức an toàn")
else :
    print ("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")

# CÂU 2
tong_hang_loi = 0

while True:

    hang_loi = int(input("Nhập số lượng hàng lỗi: "))

    if hang_loi == -1 :
        print("Đã thống kê xong")
        break

    tong_hang_loi += hang_loi

print("Tổng số hàng lỗi thu hồi trong ngày là:", tong_hang_loi)

# CÂu 3
Ton_kho = 100

while True:
    Xuat_kho= int (input("nhập vào số lượng muốn xuất kho "))
    if Xuat_kho <0 :
        print ("Không được nhập số âm, vui lòng nhập lại!")
        continue
    if Xuat_kho >Ton_kho :
        print ("Kho không đủ hàng, vui lòng nhập lại!" )
        continue
    if 0 <= Xuat_kho and Xuat_kho <=100:
            Ton_kho -= Xuat_kho

            print("=> Xuất kho thành công!")
            print("Tồn kho còn lại:", Ton_kho)

            break